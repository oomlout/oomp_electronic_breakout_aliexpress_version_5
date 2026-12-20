"""Populate one definition, build its interface and publish the normalized package."""
import argparse
import csv
from hashlib import sha256
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

import yaml

from helper.dimension.breakout_board.working import action
from part_details import SOURCE, definition_id
import breakout_interface
from relay_study import expand as expand_relay

ROOT = Path(__file__).resolve().parent
BASE = Path(os.getenv("KICAD_ROOT", "C:/Program Files/KiCad/10.99"))
CLI = BASE / "bin/kicad-cli.exe"


def clean_svg_styles(path):
    # KiCad emits trailing blanks on multiline CSS declarations.
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines)+"\n", encoding="utf-8", newline="\n")


def run(*args):
    print(Path(args[0]).name, *[Path(arg).name if isinstance(arg,Path) else arg for arg in args[1:3]], flush=True)
    result = subprocess.run(args, capture_output=True, timeout=180)
    if result.returncode:
        raise RuntimeError((result.stdout + result.stderr).decode(errors="replace")[-1700:])


def export_svg(svg, out, width=1520):
    run("inkscape", str(svg), "--export-filename="+str(out), "--export-width="+str(width))


def drawings(b, images):
    w, h = b["breakout_pcb_width"], b["breakout_pcb_height"]
    holes = [[round(w/2+x,3), round(h/2-y,3)] for x,y in b["mounting_holes"]]
    for paper, name in [("standalone","dimensions"),("a4","dimensions_a4")]:
        diagram = action(b["id"],w,h,b["thickness_mm"],b["corner_radius_mm"],
                         b["hole_diameter_mm"] if holes else 0,holes,paper)
        svg = images / (name+".svg")
        svg.write_text(diagram.replace("AI-generated example. Verify dimensions before drilling.",
                                      "Provisional geometry. Verify against a sample before drilling."),encoding="utf-8")
        export_svg(svg, svg.with_suffix(".png"))
        if paper == "a4":
            export_svg(svg, svg.with_suffix(".pdf"))


def render(pcb, output, width, height, side, rotation, args):
    # Long knobs and projecting connectors can exceed KiCad's board-centred framing.
    from PIL import Image
    zoom = (0.52 if output.stem == "pcb_isometric" else 0.32) if "--quality" in args else 0.87
    print("Rendering", output.name, flush=True)
    for _ in range(5):
        run(CLI,"pcb","render","--width",width,"--height",height,"--side",side,"--rotate",rotation,
            *args,"--zoom",str(round(zoom, 3)),"-o",output,pcb)
        with Image.open(output) as image:
            bounds = image.convert("RGBA").getbbox()
            if bounds and min(bounds[0], bounds[1], image.width-bounds[2], image.height-bounds[3]) > 1:
                return
        zoom *= 0.75
    raise ValueError(f"Empty or cropped render {output.name}")


def study_gaps(b):
    interface = b.get("interface") or {}
    terminal = interface.get("kind") == "screw_terminal"
    required = ("terminal_id","pitch_mm","pad_inset_mm","J1") if terminal else ("header_id","pitch_mm","row_spacing_mm","J1","J2")
    missing = [key for key in ("title","breakout_pcb_width","breakout_pcb_height",
                               "thickness_mm","corner_radius_mm","hole_diameter_mm","components")
               if b.get(key) is None or b[key] in ("", [])]
    if b.get("relay_count"):
        if interface.get("kind") != "relay_bank":
            return ["interface.kind (relay_bank, see AGENT_RELAY.md)", *missing]
        if b.get("mounting_holes") == [] and interface.get("mounting_note"):
            missing = [key for key in missing if key != "hole_diameter_mm"]
        elif len(b.get("mounting_holes") or []) not in (2,4):
            missing.append("mounting_holes (2 or 4, or [] with mounting_note for omitted bores)")
        missing.extend("interface."+key for key in ("terminal_id","channel_spacing_mm","pad_inset_mm","mask","orientation","model_note","survey")
                       if not interface.get(key))
        if not isinstance(interface.get("headers"), list):
            missing.append("interface.headers")
        if not (b.get("study_geometry") or {}).get("channel_boxes"):
            missing.append("study_geometry.channel_boxes")
        return missing
    if len(b.get("mounting_holes") or []) not in (2,4):
        missing.append("mounting_holes (2 or 4)")
    if not (terminal or interface.get("header_id") or interface.get("J2")):
        missing.append("interface (dual headers or screw_terminal)")
    else:
        missing.extend("interface."+key for key in required if not interface.get(key))
    return missing


def normalized(b, dst, source):
    """Keep received native CAD separate from the generated interface study."""
    oomp = dst/"oomp"
    interface = b.get("interface") or {}
    terminal = interface.get("kind") == "screw_terminal"
    interface_study = not study_gaps(b)
    if interface_study:
        b = expand_relay(b)
        interface = b["interface"]
        print("Building connector model and local libraries", flush=True)
        breakout_interface.build(b, oomp, ROOT.parent/"oomp_electronic_version_5/parts", BASE/"share/kicad")
        licence = ROOT/"references/easyduino/oomp_normalized/oomp/libraries/LICENSE.md"
        shutil.copyfile(licence,oomp/"libraries/LICENSE.md")
    else:
        from breakout_sheet import worksheet
        worksheet(b, source, dst/"presentation")
    original = dst/"original"
    original.mkdir()
    files = []
    uploaded = source / "kicad"
    for ext in ("pcb","sch","pro"):
        path = uploaded / ("working.kicad_"+ext)
        if path.is_file():
            shutil.copyfile(path, original/path.name)
            files.append(dict(path=path.name,sha256=sha256(path.read_bytes()).hexdigest()))
    if files:
        shutil.copytree(original, dst/"original_converted")
    elif interface_study:
        # Already native. Preserve the initial interface snapshot, with its relative libraries.
        for folder in [original,dst/"original_converted"]:
            shutil.copytree(oomp,folder,dirs_exist_ok=True,ignore=shutil.ignore_patterns("matches.json"))
        files = [dict(path=p.name,sha256=sha256(p.read_bytes()).hexdigest()) for p in sorted(original.glob("working.*"))]
    else:
        return
    manifest = dict(format="kicad", origin="user supplied" if uploaded.exists() and any(uploaded.glob("working.kicad_*")) else ("generated relay interface" if b.get("relay_count") else "generated terminal interface" if terminal else "generated header interface"),
                    scope="OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.", files=files)
    (original/"source_manifest.yaml").write_text(yaml.safe_dump(manifest),encoding="utf-8")
    if not interface_study:
        return
    images = dst/"presentation/images"
    images.mkdir(parents=True)
    pcb = oomp/"working.kicad_pcb"
    sch = oomp/"working.kicad_sch"
    iso = "325,0,60" if terminal else "330,0,345"
    for name, side, rotation in [("pcb_isometric","top",iso), ("pcb_front","top","0,0,0"), ("pcb_back","bottom","0,0,0")]:
        width, height = ("3200", "1700") if name == "pcb_isometric" else ("1600", "850")
        args = ["--use-board-stackup-colors"] if interface.get("mask") else []
        if b.get("relay_count"):
            width, height = ("2100","1480") if name == "pcb_isometric" else ("1600","1200")
            if name == "pcb_isometric":
                args += ["--quality","high"]
                rotation = "325,0,165"
        elif terminal:
            args += ["--quality","high"]
            width, height = ("2400","1550") if name == "pcb_isometric" else ("1600","1960")
        render(pcb, images/(name+".png"), width, height, side, rotation, args)
    run(CLI,"pcb","export","step","--include-pads","-o",oomp/"interface.step",pcb)
    run(CLI,"pcb","export","step","--board-only","-o",oomp/"bare.step",pcb)
    run(CLI,"sch","export","svg","-o",str(images)+os.sep,sch)
    svg = next(images.glob("*.svg")).rename(images/"schematic.svg")
    clean_svg_styles(svg)
    export_svg(svg, images/"schematic.png",3200)
    run(CLI,"sch","erc","-o",oomp/"working.kicad.erc",sch)
    run(CLI,"pcb","drc","--schematic-parity","-o",oomp/"working.kicad.drc",pcb)
    (oomp/"working.kicad_prl").unlink(missing_ok=True)
    drawings(b, images)
    presentation = images.parent
    with (presentation/"bom.csv").open("w",encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=["item","quantity","marking","status","oomp"])
        writer.writeheader()
        writer.writerows({key:row.get(key,"") for key in writer.fieldnames} for row in b["components"])
    with (presentation/"pinout.csv").open("w",encoding="utf-8",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Board pin","Connector","Local pad","Signal"])
        for row in breakout_interface.connector_rows(b["interface"]):
            writer.writerows(row)
    print("Composing print pages and previews", flush=True)
    from breakout_sheet import create
    create(b,presentation)
    package_notes(b, dst)


def package_notes(b, dst):
    from readme_gallery import gallery
    (dst/"README.md").write_text(f"""# {b['title']}

{b.get('variant','')}

AI-generated reference. Check the physical board before using the dimensions or pinout.

{gallery(dst)}

## Scope

{b.get('identity_evidence','')}

{b.get('geometry_evidence','')}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. {b["interface"].get("model_note", "")} Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library. {("Housing colour adapted for this study." if b["interface"].get("body_rgb") else "")} [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/{b['id']}/working.yaml)
""",encoding="utf-8")


def publish(src, dst):
    # Refuse to overwrite hand edits made since our last successful build.
    record = dst/"generated.json"
    previous = json.loads(record.read_text())["files"] if record.exists() else {}
    files = {p.relative_to(src).as_posix():sha256(p.read_bytes()).hexdigest()
             for p in src.rglob("*") if p.is_file()}
    for name in set(previous) | set(files):
        path = (dst/name).resolve()
        if dst.resolve() not in path.parents:
            raise ValueError("Unexpected output path")
        if path.exists() and sha256(path.read_bytes()).hexdigest() not in (previous.get(name),files.get(name)):
            raise ValueError(f"Preserve your edits to {path} in config before rebuilding")
    shutil.copytree(src,dst,dirs_exist_ok=True)
    for name in previous.keys()-files.keys():
        (dst/name).unlink(missing_ok=True)
    record.write_text(json.dumps({"files":files},indent=2))


def verify(part, values, config):
    folder = ROOT/"parts"/part
    norm = folder/"oomp_normalized"
    for record in (ROOT/"parts_source"/part/"working.yaml", folder/"working.yaml"):
        data = yaml.safe_load(record.read_bytes())
        changed = [k for k,v in values.items() if data.get(k) != v and not k.startswith("taxonomy_")]
        if changed:
            raise ValueError(f"Population differs in {record}: {changed}")
    if (norm/"definition.sha256").read_text().strip() != sha256(config.read_bytes()).hexdigest():
        raise ValueError("Changed definition. Rebuild this board.")
    files = json.loads((norm/"generated.json").read_bytes())["files"]
    for rel, digest in files.items():
        path = (norm/rel).resolve()
        if norm.resolve() not in path.parents or not path.is_file() or sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Missing or edited generated file: {rel}")
    pres = norm/"presentation"
    expected = [folder/"README.md", folder/"README_AI.md", pres/"contact_sheet.png", pres/"board_reference.pdf"]
    gaps = study_gaps(values)
    if values.get("relay_count") and gaps:
        raise ValueError("Incomplete relay study: " + ", ".join(gaps))
    if not gaps:
        if values.get("relay_count"):
            expected.extend([pres/"survey.png",norm/"oomp/libraries/envelopes.step"])
        expected.extend(pres/name for name in ("contact_sheet.pdf","pinout.csv","bom.csv",
                                               "images/dimensions_a4.pdf","images/pcb_front.png",
                                               "images/pcb_back.png","images/pcb_isometric.png","images/schematic.svg"))
        expected.extend(norm/"oomp"/name for name in ("working.kicad_pcb","working.kicad_sch","working.kicad_pro",
                                                      "bare.step","interface.step","matches.json"))
        with (pres/"pinout.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.reader(stream))[1:]
        if rows != [list(map(str,pin)) for row in breakout_interface.connector_rows(expand_relay(values)["interface"]) for pin in row]:
            raise ValueError("Pin CSV disagrees with definition")
        with (pres/"bom.csv").open(encoding="utf-8", newline="") as stream:
            if len(list(csv.DictReader(stream))) != len(values["components"]):
                raise ValueError("Component count disagrees with definition")
        for ext in ("drc","erc"):
            report = (norm/"oomp"/("working.kicad."+ext)).read_text(encoding="utf-8")
            for line in report.splitlines():
                if "Found " in line or "ERC messages" in line:
                    print(line.strip(" *"))
            # A connector study deliberately has no copper between repeated labels.
            # Report those gaps, keeping all other DRC and ERC errors fatal.
            if ext == "drc" and "[unconnected_items]" in report:
                print("Open pads reported by KiCad. Check every repeated label against the connector-only scope.")
                report = re.sub(r"(?m)^\[unconnected_items\]:[^\n]*\n(?:[ \t]+[^\n]*\n)*", "", report)
            if re.search(r";\s*error\b|\bErrors [1-9]", report, re.I):
                raise ValueError(f"Review {ext.upper()} errors before using the study")
    for path in expected:
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing output: {path}")
    print(f"Checked both records and {len(files)} generated files")
    print("Mode:", "measurement worksheet only" if gaps else "interface study")
    if gaps:
        print("Still needed for CAD:", ", ".join(gaps))
    print("Contact sheet:", pres/("survey.png" if (pres/"survey.png").exists() else "contact_sheet.png"))
    print("Overview:",folder/"README.md")


def main(part, plan=False, check=False):
    os.chdir(ROOT)
    source = ROOT / SOURCE / part
    if not re.fullmatch(r"electronic_breakout_[a-z0-9_]+",part) or source.resolve().parent != ROOT/SOURCE:
        raise ValueError("Expected a part ID")
    config = source/"working.yaml"
    values = yaml.safe_load(config.read_bytes())
    if definition_id(values)!=part or values.get("taxonomy_2")!="breakout":
        raise ValueError("Use the breakout definition ID")
    if plan:
        print("Definition:", config)
        print("Open this exact item in the visible in-app browser:",values.get("webpage_aliexpress") or "URL MISSING")
        if values.get("relay_count"):
            selection = values["listing_selection"]
            print("Select Size =", selection["size"], "and Current Range =", selection["current_range"])
            print("Follow AGENT_RELAY.md. A worksheet alone is incomplete.")
        print("If unavailable or wrong, stop and ask for help. Never look elsewhere.")
        gaps = study_gaps(values)
        if gaps:
            print("Relay study needs:" if values.get("relay_count") else "Worksheet only. Missing:", ", ".join(gaps))
        else:
            expand_relay(values)
            print("Interface inputs present. Verify evidence and library IDs.")
        return
    if check:
        return verify(part, values, config)
    if values.get("relay_count"):
        if study_gaps(values):
            raise ValueError("Relay study incomplete. See AGENT_RELAY.md and supply: "+", ".join(study_gaps(values)))
        expand_relay(values)
    sys.path[1:1] = [str(ROOT.parent/s) for s in ("oomlout_oomp_version_5","oomlout_roboclick")]
    import working_oomp_populate, working_oomp
    print("Populating", part, flush=True)
    working_oomp_populate.main(only_part=part)
    working_oomp.main(only_part=part, wait_for_completion=True)
    folder = ROOT/"parts"/part
    b = yaml.safe_load((folder/"working.yaml").read_bytes())
    with TemporaryDirectory(prefix="breakout-") as tmp:
        stage = Path(tmp)
        normalized(b,stage,source)
        if values!=yaml.safe_load(config.read_bytes()):
            raise ValueError("Source changed during generation. Please rebuild.")
        (stage/"definition.sha256").write_text(sha256(config.read_bytes()).hexdigest())
        publish(stage,folder/"oomp_normalized")
    from action_generate_readmes import generate
    generate(ROOT, only=part)
    print("Built",folder)
    verify(part, values, config)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--plan", action="store_true", help="Print the exact supplier URL and missing inputs without writing")
    mode.add_argument("--check", action="store_true", help="Verify a published package without rebuilding")
    main(**vars(parser.parse_args()))

