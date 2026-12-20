"""Populate one definition, build its interface and publish the normalized package."""
import argparse
import csv
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

import yaml

from helper.dimension.breakout_board.working import action
from part_details import SOURCE, definition_id
import breakout_interface

ROOT = Path(__file__).resolve().parent
BASE = Path(os.getenv("KICAD_ROOT", "C:/Program Files/KiCad/10.99"))
CLI = BASE / "bin/kicad-cli.exe"


def clean_svg_styles(path):
    # KiCad emits trailing blanks on multiline CSS declarations.
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines)+"\n", encoding="utf-8", newline="\n")


def run(*args):
    print(Path(args[0]).name, *args[1:3], flush=True)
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
                         b["hole_diameter_mm"],holes,paper)
        svg = images / (name+".svg")
        svg.write_text(diagram.replace("AI-generated example. Verify dimensions before drilling.",
                                      "Provisional geometry. Verify against a sample before drilling."),encoding="utf-8")
        export_svg(svg, svg.with_suffix(".png"))
        if paper == "a4":
            export_svg(svg, svg.with_suffix(".pdf"))


def normalized(b, dst, source):
    """Keep received native CAD separate from the synthetic header study."""
    oomp = dst/"oomp"
    interface = b.get("interface") or {}
    header_study = (all(interface.get(key) for key in ("header_id","pitch_mm","row_spacing_mm","J1","J2"))
                    and all(b.get(key) is not None for key in ("title","breakout_pcb_width","breakout_pcb_height",
                                                              "thickness_mm","corner_radius_mm","hole_diameter_mm",
                                                              "components"))
                    and len(b.get("mounting_holes") or []) in (2,4))
    if header_study:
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
    elif header_study:
        # Already native. Preserve the initial interface snapshot, with its relative libraries.
        for folder in [original,dst/"original_converted"]:
            shutil.copytree(oomp,folder,dirs_exist_ok=True,ignore=shutil.ignore_patterns("matches.json"))
        files = [dict(path=p.name,sha256=sha256(p.read_bytes()).hexdigest()) for p in sorted(original.glob("working.*"))]
    else:
        return
    manifest = dict(format="kicad", origin="user supplied" if uploaded.exists() and any(uploaded.glob("working.kicad_*")) else "generated header interface",
                    scope="OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.", files=files)
    (original/"source_manifest.yaml").write_text(yaml.safe_dump(manifest),encoding="utf-8")
    if not header_study:
        return
    images = dst/"presentation/images"
    images.mkdir(parents=True)
    pcb = oomp/"working.kicad_pcb"
    sch = oomp/"working.kicad_sch"
    for name, side, rotation in [("pcb_isometric","top","330,0,345"), ("pcb_front","top","0,0,0"), ("pcb_back","bottom","0,0,0")]:
        width, height = ("3200", "1700") if name == "pcb_isometric" else ("1600", "850")
        run(CLI,"pcb","render","--width",width,"--height",height,"--side",side,"--rotate",rotation,
            "--zoom","0.87","-o",images/(name+".png"),pcb)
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
        for row in breakout_interface.header_rows(b["interface"]):
            writer.writerows(row)
    from breakout_sheet import create
    create(b,presentation)
    (dst/"README.md").write_text(f"""# {b['title']}

{b.get('variant','')}

![Reference contact sheet](presentation/contact_sheet.png)

[Print one A4 page](presentation/board_reference.pdf) · [Two-page reference](presentation/contact_sheet.pdf) · [Mounting drawing](presentation/images/dimensions_a4.pdf) · [Pin map](presentation/pinout.csv) · [Component survey](presentation/bom.csv)

## Scope

{b.get('identity_evidence','')}

{b.get('geometry_evidence','')}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models two header rows only. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

[Bare STEP](oomp/bare.step) · [Header STEP](oomp/interface.step) · [Board](oomp/working.kicad_pcb) · [Schematic](oomp/working.kicad_sch) · [Matches](oomp/matches.json)

Header footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The model is from the KiCad 3D library. [Library licence](oomp/libraries/LICENSE.md).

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


def main(part):
    os.chdir(ROOT)
    source = ROOT / SOURCE / part
    if source.resolve().parent != ROOT/SOURCE:
        raise ValueError("Expected a part ID")
    config = source/"working.yaml"
    values = yaml.safe_load(config.read_bytes())
    if definition_id(values)!=part or values.get("taxonomy_2")!="breakout":
        raise ValueError("Use the breakout definition ID")
    sys.path[1:1] = [str(ROOT.parent/s) for s in ("oomlout_oomp_version_5","oomlout_roboclick")]
    import working_oomp_populate, working_oomp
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


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part")
    main(parser.parse_args().part)

