"""Source-backed board checklists, also available before the first population."""
from hashlib import sha256
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile
from threading import Lock

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, send_file, url_for
from PIL import Image
import yaml

import part_details
from oomp_labels import board_labels
from webserver.services.board_prompt import research_prompt
from webserver.services.request_security import valid_csrf
from webserver.services.source_writer import write_yaml_atomically

boards = Blueprint("boards", __name__, url_prefix="/breakouts")
lock = Lock()
build_lock = Lock()
FIELDS = {
    "Identity": ["title","manufacturer","variant","part_number_aliexpress","webpage_aliexpress",
                 "identity_evidence","sources","board_revision"],
    "Mechanical reference": ["breakout_pcb_width","breakout_pcb_height","thickness_mm","corner_radius_mm",
                   "hole_diameter_mm","mounting_holes","coordinate_system","geometry_evidence",
                   "material","tolerance_mm","clearances_mm","measurements"],
    "Electronics": ["electronics","interface","components","connections","component_review"],
    "Physical verification": ["continuity_review","pinout_review","schematic_review","verification"],
}
STRUCTURED = {"sources":dict,"mounting_holes":list,"electronics":dict,"interface":dict,
              "components":list,"connections":dict,"measurements":dict}
NUMBERS = {"breakout_pcb_width","breakout_pcb_height","thickness_mm","corner_radius_mm",
           "hole_diameter_mm","tolerance_mm"}
LABELS = {"interface":"Pin map and connectors", "components":"Component inventory", "connections":"Traced nets",
          "measurements":"Measured sample record", "verification":"Final physical sign-off",
          "component_review":"BOM and unmatched parts review", "webpage_aliexpress":"AliExpress URL",
          "mounting_holes":"Mount centres · mm from centre, Y up", "part_number_aliexpress":"Listing ID",
          "breakout_pcb_width":"PCB width · mm","breakout_pcb_height":"PCB height · mm"}
FILES = {
    "Top photograph":"reference/top.jpg","Bottom photograph":"reference/bottom.jpg",
    "Side photograph":"reference/side.jpg","Measurement notes":"reference/measurements.txt",
    "Component list":"electronics/components.csv","Continuity log":"electronics/continuity.csv",
    "Reverse-engineered PCB":"kicad/working.kicad_pcb","Reverse-engineered schematic":"kicad/working.kicad_sch",
    "KiCad project":"kicad/working.kicad_pro",
}
OUTPUTS = {
    "Pin guide":"presentation/images/pinout.png","Pin guide PDF":"presentation/images/pinout.pdf",
    "Pin guide SVG":"presentation/images/pinout.svg",
    "A4 drawing":"presentation/images/dimensions_a4.pdf", "Dimensions":"presentation/images/dimensions.svg",
    "Pin table":"presentation/pinout.csv","BOM survey":"presentation/bom.csv",
    "Bare STEP":"oomp/bare.step","Interface STEP":"oomp/interface.step",
    "Front":"presentation/images/pcb_front.png","Back":"presentation/images/pcb_back.png",
    "Isometric":"presentation/images/pcb_isometric.png","Schematic view":"presentation/images/schematic.svg",
    "Native source":"original/source_manifest.yaml","Converted PCB":"original_converted/working.kicad_pcb",
    "OOMP interface PCB":"oomp/working.kicad_pcb","OOMP interface schematic":"oomp/working.kicad_sch",
    "KiCad project":"oomp/working.kicad_pro","Footprint table":"oomp/fp-lib-table",
    "OOMP matches":"oomp/matches.json","DRC report":"oomp/working.kicad.drc","ERC report":"oomp/working.kicad.erc",
    "Contact sheet":"presentation/contact_sheet.png","Full survey":"presentation/survey.png","Two-page reference":"presentation/contact_sheet.pdf",
    "Print one page":"presentation/board_reference.pdf",
    "Fully populated render":"presentation/images/pcb_3d_populated.png",
    "Interactive BOM":"presentation/ibom.html","Board explorer":"presentation/board_explorer.html",
}


def root():
    return Path(current_app.config["REPO_ROOT"]).resolve()


def safe(path):
    if path.resolve()!=path or root() not in path.parents:
        abort(403)
    return path


def record(part_id):
    if not re.fullmatch(r"electronic_breakout_[a-z0-9_]+",part_id):
        abort(404)
    path = safe(root()/part_details.SOURCE/part_id/"working.yaml")
    if not path.is_file():
        abort(404)
    raw = path.read_bytes()
    b = yaml.safe_load(raw)
    if part_details.definition_id(b)!=part_id:
        abort(409)
    return path,b,sha256(raw).hexdigest()


@boards.post("/<part_id>/generate")
def generate(part_id):
    if not valid_csrf() or not editable(part_id):
        abort(403)
    _,b,version=record(part_id)
    if request.form.get("version")!=version:
        abort(409,"Definition changed. Reload before generating.")
    if not build_lock.acquire(blocking=False):
        abort(409,"Another board is building. Refresh after it finishes.")
    try:
        result=subprocess.run([sys.executable, "action_generate_breakout.py",part_id],
                              cwd=root(),capture_output=True,timeout=600,
                              creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        if result.returncode:
            flash("Build failed. "+result.stderr.decode(errors="replace")[-480:],"error")
        else:
            current_app.config["PARTS_CACHE"].reload_changed()
            flash("Board files refreshed." if (built(part_id)/"oomp/interface.step").is_file() else
                  "A4 worksheet ready. Supply the geometry, connector details and component survey for the full study.","success")
    except subprocess.TimeoutExpired:
        flash("Build timed out. Check the local KiCad installation.","error")
    finally:
        build_lock.release()
    return redirect(url_for("boards.detail",part_id=part_id,_anchor="generated"))


def editable(part_id):
    rule=current_app.config["PART_MANUAL_EDIT_ALLOWED"]
    part=current_app.config["PARTS_CACHE"].get_part(part_id)
    return current_app.config["PART_MANUAL_EDIT_ENABLED"] and (rule is None or (part and rule(part)))


def built(part_id):
    return safe(root()/"parts"/part_id/"oomp_normalized")


def evidence(path,b,key):
    file=safe(path.parent/FILES[key])
    saved=b.get("evidence_files",{}).get(key,{}).get("path")
    if file.suffix==".jpg" and saved==Path(FILES[key]).with_suffix(".png").as_posix():
        return safe(file.with_suffix(".png"))
    return file


@boards.get("/")
def index():
    items=[]
    for path in sorted((root()/part_details.SOURCE).glob("electronic_breakout_*/working.yaml")):
        part_id=path.parent.name
        _,b,_=record(part_id)
        choice = b.get("listing_selection") or {}
        label = b.get("title") or part_id
        if "color" in choice:
            label += f" · Color {choice['color']}"
        elif "model_number" in choice:
            label += f" · Model Number {choice['model_number']}"
        elif "single" in choice:
            label += f" · {choice['single']}"
        elif choice:
            label += f" · {choice['size']} · {choice['current_range']}"
        items.append((part_id,label))
    return render_template("breakouts.html",items=items)


@boards.get("/<part_id>")
def detail(part_id):
    path,b,version=record(part_id)
    out=built(part_id)
    groups={}
    for title,keys in FIELDS.items():
        rows=[]
        for key in keys:
            value=b.get(key)
            filled=value not in (None,"",{},[]) or (key=="mounting_holes" and value==[])
            display=yaml.safe_dump(value,allow_unicode=True,sort_keys=False).strip() if filled and key in STRUCTURED else (str(value) if filled else "")
            rows.append((key,LABELS.get(key,key.replace("_"," ").capitalize()),display,filled,key in STRUCTURED))
        groups[title]=rows
    files=[(key,name,evidence(path,b,key).is_file()) for key,name in FILES.items()]
    outputs=[(key,name,safe(out/name).is_file() and (out/name).stat().st_size>0) for key,name in OUTPUTS.items()]
    marker=safe(out/"definition.sha256")
    stale=marker.exists() and marker.read_text()!=version
    listing = str(b.get("webpage_aliexpress") or "")
    if not re.fullmatch(r"https://(?:www\.)?aliexpress\.com/item/\d+\.html", listing):
        listing = None
    return render_template("board.html",part_id=part_id,b=b,groups=groups,files=files,outputs=outputs,
                           codes=board_labels({"id":part_id}),
                           has_pinout=all(safe(out/OUTPUTS[k]).is_file() for k in ("Pin guide","Pin guide PDF")),
                           listing=listing, survey=safe(out/OUTPUTS["Full survey"]).is_file(),
                           printable=safe(out/OUTPUTS["Print one page"]).is_file(),
                           prompt=research_prompt(part_id,b,groups,files),
                           version=version,stale=stale,editable=editable(part_id),
                           count=sum(r[3] for rows in groups.values() for r in rows),
                           total=sum(map(len,groups.values())),sheet=safe(out/OUTPUTS["Contact sheet"]).is_file(),
                           populated=safe(root()/"parts_source"/part_id/"working.yaml").is_file(),
                           published=safe(root()/"parts"/part_id/"working.yaml").is_file())


def parse_field(key,raw):
    if len(raw)>65536:
        raise ValueError("Field too long")
    if not raw:
        return None
    if key in NUMBERS:
        number=float(raw)
        if not isfinite(number) or number<0 or (number==0 and key not in ("corner_radius_mm","tolerance_mm")):
            raise ValueError("Use a positive number of millimetres")
        return number
    if key in STRUCTURED:
        if any(isinstance(tok,(yaml.tokens.AnchorToken,yaml.tokens.AliasToken,yaml.tokens.TagToken))
               for tok in yaml.scan(raw)):
            raise ValueError("Use plain YAML without anchors, aliases or tags")
        value=yaml.safe_load(raw)
        if not isinstance(value,STRUCTURED[key]):
            raise ValueError("Expected a YAML "+("list" if STRUCTURED[key]==list else "mapping"))
        json.dumps(value,allow_nan=False)
        if key=="mounting_holes" and not all(isinstance(x,list) and len(x)==2 and
                all(type(v) in (float,int) for v in x) for x in value):
            raise ValueError("Use a list of numeric [x, y] pairs")
        if key=="components" and not all(isinstance(x,dict) and isinstance(x.get("item"),str) for x in value):
            raise ValueError("Each item needs an item field")
        return value
    if key=="webpage_aliexpress" and not raw.startswith("https://"):
        raise ValueError("Use an HTTPS address")
    return raw


def read_upload(target):
    file=request.files.get("file")
    if not file or (not file.filename.lower().endswith(target.suffix) and target.suffix!=".jpg"):
        raise ValueError("Choose a file of the requested type")
    raw=file.read()
    if not raw:
        raise ValueError("Empty file")
    if target.suffix==".jpg":
        with Image.open(BytesIO(raw)) as img:
            if img.format not in ("JPEG","PNG") or img.width*img.height>36000000:
                raise ValueError("Choose a JPEG or PNG up to 36 megapixels")
            img.verify()
        if img.format=="PNG":
            target=target.with_suffix(".png")
        return target,raw
    text=raw.decode("utf-8-sig").strip()
    if not text or "\x00" in text:
        raise ValueError("Expected a text file")
    if target.suffix==".kicad_pro":
        if not isinstance(json.loads(text),dict):
            raise ValueError("Expected a KiCad project")
    elif target.suffix.startswith(".kicad_"):
        tag=target.suffix[1:]
        required="(footprint" if tag=="kicad_pcb" else "(symbol"
        if not text.startswith("("+tag) or not text.endswith(")") or required not in text:
            raise ValueError("Supply a populated KiCad file of the correct type")
    return target,raw


@boards.post("/<part_id>")
def save(part_id):
    request.max_content_length=32*1024*1024
    if not valid_csrf() or not editable(part_id):
        abort(403)
    key=request.form.get("key")
    with lock:
        path,b,version=record(part_id)
        if request.form.get("version")!=version:
            abort(409,"Definition changed. Reload before saving.")
        try:
            if key in FILES:
                target,raw=read_upload(safe(path.parent/FILES[key]))
                target=safe(target)
                if (target.exists() or evidence(path,b,key).exists()) and not request.form.get("replace"):
                    raise ValueError("Confirm replacement first")
                target.parent.mkdir(parents=True,exist_ok=True)
                with NamedTemporaryFile(dir=target.parent,delete=False) as tmp:
                    tmp.write(raw)
                try:
                    Path(tmp.name).replace(target)
                finally:
                    Path(tmp.name).unlink(missing_ok=True)
                b.setdefault("evidence_files",{})[key]=dict(path=target.relative_to(path.parent).as_posix(),
                                                          sha256=sha256(raw).hexdigest())
            elif any(key in keys for keys in FIELDS.values()):
                b[key]=parse_field(key,request.form["value"].strip())
            else:
                abort(400)
            write_yaml_atomically(path,b)
        except (ValueError,TypeError,yaml.YAMLError,RecursionError,Image.DecompressionBombError,OSError) as exc:
            abort(422,str(exc))
    flash("Saved in config. Rebuild to refresh generated files.","success")
    return redirect(url_for("boards.detail",part_id=part_id,_anchor=request.form.get("section","")))


@boards.get("/<part_id>/file/<kind>/<key>")
def download(part_id,kind,key):
    path,b,_=record(part_id)
    if kind=="output" and key in OUTPUTS:
        file=safe(built(part_id)/OUTPUTS[key])
    elif kind=="source" and key in FILES:
        file=evidence(path,b,key)
    else:
        abort(404)
    if not file.is_file():
        abort(404)
    return send_file(file,as_attachment=file.suffix not in (".jpg",".png",".pdf"))
