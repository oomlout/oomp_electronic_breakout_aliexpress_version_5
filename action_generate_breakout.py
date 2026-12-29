"""Populate one definition, build its interface and publish the normalized package."""
import argparse
from collections import Counter
from contextlib import contextmanager
from contextvars import ContextVar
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
from time import monotonic

import yaml

from helper.dimension.breakout_board.working import action, MAX_MOUNTING_HOLES
from part_details import SOURCE, definition_id
import breakout_interface
import breakout_pinout
from breakout_checks import has_errors, provisional_label
from oomp_labels import link_pdf
from kicad_agents.oomp_library import parts_path

ROOT = Path(__file__).resolve().parent
BASE = Path(os.getenv("KICAD_ROOT", "C:/Program Files/KiCad/10.99"))
CLI = BASE / "bin/kicad-cli.exe"
_tool_times = ContextVar("tool_times", default=None)


@contextmanager
def build_timing(part, mode):
    """Report one invocation, including failed work, without changing generated files."""
    times = Counter()
    token = _tool_times.set(times)
    started = monotonic()
    status = "interrupted"
    try:
        yield
        status = "finished"
    finally:
        total = monotonic() - started
        _tool_times.reset(token)
        times["other"] = max(0, total - times.total())
        print(f"Timing {part} {mode} {status} total={total:.1f}s",
              *(f"{k}={v:.1f}s" for k, v in times.most_common()), flush=True)


def clean_svg_styles(path):
    # KiCad emits trailing blanks on multiline CSS declarations.
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines)+"\n", encoding="utf-8", newline="\n")


def run(*args):
    started = monotonic()
    print(Path(args[0]).name, *[Path(arg).name if isinstance(arg,Path) else arg for arg in args[1:3]], flush=True)
    # Some Windows KiCad runs stall during library loading. Only retry a
    # timed-out parity check, never a completed check with violations.
    parity = args[:4] == (CLI, "pcb", "drc", "--schematic-parity")
    # Let a high-resolution render finish on a busy workstation. Restarting
    # it from scratch loses all the ray tracing already completed.
    render_high = (args[:3] == (CLI, "pcb", "render") and
                   (("--quality", "high") in zip(args, args[1:]) or
                    ("--width", "3200") in zip(args, args[1:])))
    # Even a clean parity check can take over five minutes. Give the first
    # attempt the full window so it can finish without reloading the libraries.
    limit = 360 if render_high or parity else 180
    try:
        result = subprocess.run(args, capture_output=True, timeout=limit)
    except subprocess.TimeoutExpired:
        if not parity:
            raise
        print(f"KiCad parity check timed out after {limit} s. Retrying once with {limit} s.", flush=True)
        Path(args[args.index("-o")+1]).unlink(missing_ok=True)
        result = subprocess.run(args, capture_output=True, timeout=limit)
    finally:
        elapsed = monotonic() - started
        print(f"Elapsed {elapsed:.1f} s", flush=True)
        times = _tool_times.get()
        if times is not None:
            stage = "inkscape" if args[0] == "inkscape" else "_".join(args[1:3])
            times[stage] += elapsed
    if result.returncode:
        raise RuntimeError((result.stdout + result.stderr).decode(errors="replace")[-1700:])
    return result


def export_svg(svg, out, width=1520):
    run("inkscape", str(svg), "--export-filename="+str(out), "--export-width="+str(width))


def dimension_diagrams(b):
    w, h = b["breakout_pcb_width"], b["breakout_pcb_height"]
    holes = [[round(w/2+x,3), round(h/2-y,3)] for x,y in b["mounting_holes"]]
    for paper, name in [("standalone","dimensions"),("a4","dimensions_a4")]:
        diagram = action(b["id"],w,h,b["thickness_mm"],b["corner_radius_mm"],
                         b.get("hole_diameter_mm"),holes,paper, outline=b.get("breakout_outline"),
                         scale_note=provisional_label(b))
        yield paper,name,diagram.replace("AI-generated example. Verify dimensions before drilling.",
                                        "Provisional geometry. Verify against a sample before drilling.")


def drawings(b, images, diagrams=None):
    for paper,name,diagram in diagrams if diagrams is not None else dimension_diagrams(b):
        svg = images / (name+".svg")
        svg.write_text(diagram,encoding="utf-8")
        export_svg(svg, svg.with_suffix(".png"))
        if paper == "a4":
            export_svg(svg, svg.with_suffix(".pdf"))
            link_pdf(svg.with_suffix(".pdf"), b, (297,210), {"url":(120,172,149,177)})


def render(pcb, output, width, height, side, rotation, args):
    # Long knobs and projecting connectors can exceed KiCad's board-centred framing.
    from PIL import Image
    zoom = (0.52 if output.stem == "pcb_isometric" else 0.32) if "--quality" in args else 0.87
    print("Rendering", output.name, flush=True)
    retried = False
    for crop in range(5):
        while True:
            # Never let a previous clipped render satisfy a later attempt.
            candidate = output.with_name(f"{output.stem}-{crop}-{int(retried)}.png")
            if candidate.exists():
                raise FileExistsError(candidate)
            result = run(CLI,"pcb","render","--width",width,"--height",height,"--side",side,"--rotate",rotation,
                         *args,"--zoom",str(round(zoom, 3)),"-o",candidate,pcb)
            if candidate.is_file() and candidate.stat().st_size:
                break
            message = (result.stdout + result.stderr).decode(errors="replace")[-1700:]
            candidate.unlink(missing_ok=True)
            print(f"KiCad returned success without {candidate.name}. {message}", flush=True)
            if retried:
                raise RuntimeError(f"Missing KiCad render after retry: {output.name}")
            retried = True
        with Image.open(candidate) as image:
            bounds = image.convert("RGBA").getbbox()
            complete = bounds and min(bounds[0], bounds[1], image.width-bounds[2], image.height-bounds[3]) > 1
        if complete:
            candidate.replace(output)
            return
        candidate.unlink()
        zoom *= 0.75
    raise ValueError(f"Empty or cropped render {output.name}")


def study_gaps(b):
    interface = b.get("interface") or {}
    terminal = interface.get("kind") == "screw_terminal"
    mixed = interface.get("kind") == "mixed"
    required = ("connectors",) if mixed else (("terminal_id","pitch_mm","pad_inset_mm","J1") if terminal else ("header_id","pitch_mm","row_spacing_mm","J1","J2"))
    missing = [key for key in ("title","breakout_pcb_width","breakout_pcb_height",
                               "thickness_mm","corner_radius_mm","components")
               if b.get(key) is None or b[key] in ("", [])]
    holes = b.get("mounting_holes")
    if not (mixed and holes == [] and str(interface.get("mounting_note") or "").strip()):
        if len(holes or []) not in (range(1, MAX_MOUNTING_HOLES+1) if mixed else (2, 4)):
            missing.append(f"mounting_holes (1 to {MAX_MOUNTING_HOLES} for mixed studies)")
        if b.get("hole_diameter_mm") in (None, "", []):
            missing.append("hole_diameter_mm")
    if not (mixed or terminal or interface.get("header_id") or interface.get("J2")):
        missing.append("interface (dual headers or screw_terminal)")
    else:
        missing.extend("interface."+key for key in required if not interface.get(key))
    return missing


def normalized(b, dst, source):
    """Keep received native CAD separate from the generated interface study."""
    oomp = dst/"oomp"
    interface = b.get("interface") or {}
    terminal = interface.get("kind") in ("screw_terminal", "mixed")
    interface_study = not study_gaps(b)
    if interface_study:
        print("Building connector model and local libraries", flush=True)
        breakout_interface.build(b, oomp, parts_path(ROOT), BASE/"share/kicad")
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
    generated_origin = "generated mixed connector interface" if interface.get("kind") == "mixed" else ("generated terminal interface" if terminal else "generated header interface")
    manifest = dict(format="kicad", origin="user supplied" if uploaded.exists() and any(uploaded.glob("working.kicad_*")) else generated_origin,
                    scope="OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.", files=files)
    (original/"source_manifest.yaml").write_text(yaml.safe_dump(manifest),encoding="utf-8")
    if not interface_study:
        return
    images = dst/"presentation/images"
    images.mkdir(parents=True)
    # Reject invalid dimension layouts before spending minutes rendering the PCB.
    diagrams = list(dimension_diagrams(b))
    breakout_pinout.svg(b)
    pcb = oomp/"working.kicad_pcb"
    sch = oomp/"working.kicad_sch"
    iso = "325,0,60" if terminal else "330,0,345"
    for name, side, rotation in [("pcb_isometric","top",iso), ("pcb_front","top","0,0,0"), ("pcb_back","bottom","0,0,0")]:
        width, height = ("3200", "1700") if name == "pcb_isometric" else ("1600", "850")
        args = ["--use-board-stackup-colors"] if interface.get("mask") else []
        if terminal:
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
    drawings(b, images, diagrams)
    presentation_files(b, dst)


def presentation_files(b, dst):
    """Build the reference sheets from existing board views and the pin inventory."""
    presentation = dst/"presentation"
    images = presentation/"images"
    with (presentation/"bom.csv").open("w",encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=["item","quantity","marking","status","oomp"])
        writer.writeheader()
        writer.writerows({key:row.get(key,"") for key in writer.fieldnames} for row in b["components"])
    print("Drawing labelled connector guide and pin table", flush=True)
    breakout_pinout.write_csv(b, presentation/"pinout.csv")
    guide = images/"pinout.svg"
    guide.write_text(breakout_pinout.svg(b),encoding="utf-8",newline="\n")
    export_svg(guide, guide.with_suffix(".png"), 2520)
    export_svg(guide, guide.with_suffix(".pdf"))
    link_pdf(guide.with_suffix(".pdf"), b, (1680,1188),
             {"url":(77,1078,235,1110), "holder_url":(890,1078,1035,1110)})
    print("Composing print pages and previews", flush=True)
    from breakout_sheet import create
    create(b,presentation)
    package_notes(b, dst)


def package_notes(b, dst):
    from readme_gallery import gallery
    groups = b["interface"].get("connectors", [])
    if groups and all(g.get("location_only") for g in groups):
        origin = ("All contacts are drawing locations with independent schematic labels. "
                  "The markers do not specify copper, drilling or fitted connector hardware.")
    else:
        origin = ("For catalogue connectors the symbol and footprint come from OOMP Electronics "
                  "and referenced 3D models come from the KiCad library.")
    evidence = b.get("geometry_evidence", "")
    if isinstance(evidence, dict):
        evidence = "\n\n".join(str(value) for value in evidence.values())
    if provisional_label(b):
        evidence = "**" + provisional_label(b) + ". Verify on a sample before use.**\n\n" + evidence
    (dst/"README.md").write_text(f"""# {b['title']}

{b.get('variant','')}

AI-generated reference. Check the physical board before using the dimensions or pinout.

{gallery(dst)}

## Scope

{b.get('identity_evidence','')}

{evidence}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. {b["interface"].get("model_note", "")} Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

{origin} {("Housing colour adapted for this study." if b["interface"].get("body_rgb") else "")} [Library licence](oomp/libraries/LICENSE.md).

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
    if not gaps:
        expected.extend(pres/name for name in ("contact_sheet.pdf","pinout.csv","bom.csv",
                                               "images/dimensions_a4.pdf","images/pcb_front.png",
                                               "images/pcb_back.png","images/pcb_isometric.png","images/schematic.svg"))
        expected.extend(norm/"oomp"/name for name in ("working.kicad_pcb","working.kicad_sch","working.kicad_pro",
                                                      "bare.step","interface.step","matches.json"))
        with (pres/"pinout.csv").open(encoding="utf-8", newline="") as stream:
            columns, *rows = csv.reader(stream)
        guide = pres/"images/pinout.svg"
        current = dict(values, id=part)
        if guide.exists() or current["interface"].get("pin_descriptions"):
            expected.extend([guide, guide.with_suffix(".pdf"), guide.with_suffix(".png"), pres/"previews/pinout.webp"])
            correct = breakout_pinout.inventory(current)
            if columns != breakout_pinout.COLUMNS:
                raise ValueError("Pin table columns have changed. Rebuild this board.")
        else:
            # Older unmodified references only have four columns.
            correct = [pin for row in breakout_interface.connector_rows(current["interface"]) for pin in row]
        if rows != [list(map(str,pin)) for pin in correct]:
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
            if has_errors(ext, report):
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


def mounting_content(svg):
    """Ignore only the coordinates of plain, unrotated H identifiers."""
    from xml.etree import ElementTree as ET
    root = ET.fromstring(svg)
    for node in root.findall(".//{*}text"):
        if not len(node) and re.fullmatch(r"H[1-6]",node.text or ""):
            x,y = node.get("x"),node.get("y")
            if x and y and node.get("transform")==f"rotate(0 {x} {y})":
                for key in ("x","y","transform"):
                    del node.attrib[key]
    return ET.tostring(root)


def reprint_moved_labels(board, images):
    changes=[]
    for paper,name,diagram in dimension_diagrams(board):
        previous = (images/(name+".svg")).read_text(encoding="utf-8")
        if previous == diagram:
            continue
        if mounting_content(previous) != mounting_content(diagram):
            raise ValueError("Mounting drawing content changed. Run a full single-board build.")
        changes.append((paper,name,diagram))
    if changes:
        print("Reprinting mounting labels. Geometry and dimension text unchanged.",flush=True)
        drawings(board, images, changes)


def refresh_presentation(part, values, config):
    """Reprint a verified study after a guide or survey layout change only."""
    if study_gaps(values):
        raise ValueError("A presentation refresh requires a complete interface study")
    folder = ROOT/"parts"/part
    norm = folder/"oomp_normalized"
    manifest = (norm/"generated.json").read_bytes()
    definition = config.read_bytes()
    verify(part, values, config)
    board = yaml.safe_load((folder/"working.yaml").read_bytes())
    with TemporaryDirectory(prefix="breakout-print-") as tmp:
        stage = Path(tmp)
        for name, digest in json.loads(manifest)["files"].items():
            src = (norm/name).resolve()
            target = (stage/name).resolve()
            if (norm.resolve() not in src.parents or stage.resolve() not in target.parents
                    or sha256(src.read_bytes()).hexdigest() != digest):
                raise ValueError(f"Unexpected or changed file: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)
        reprint_moved_labels(board, stage/"presentation/images")
        presentation_files(board, stage)
        if definition != config.read_bytes() or manifest != (norm/"generated.json").read_bytes():
            raise ValueError("Source or package changed during the refresh")
        publish(stage, norm)
    from action_generate_readmes import generate
    generate(ROOT, only=part)
    verify(part, values, config)


def main(part, plan=False, check=False, presentation=False):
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
        if values.get("listing_selection"):
            selection = values["listing_selection"]
            if "color" in selection:
                print("Select Color =", selection["color"])
            elif "model_number" in selection:
                print("Select Model Number =", selection["model_number"])
            elif "single" in selection:
                print("Confirm no option selectors and one pictured module. Verify case markings.")
            else:
                print("Select Size =", selection["size"], "and Current Range =", selection["current_range"])
        print("If unavailable or wrong, log the block and continue in the Terra queue. For single intake, stop and ask for help. For verified variants, check kicad_agents/SUPPLEMENTARY.md for missing evidence.")
        gaps = study_gaps(values)
        if gaps:
            print("Worksheet only. Missing:", ", ".join(gaps))
        else:
            candidate = dict(values, id=part)
            if candidate["interface"].get("kind") == "mixed":
                from breakout_mixed import check_land_inventory, connector_groups
                check_land_inventory(candidate, connector_groups(candidate["interface"]))
            if "provisional" in candidate.get("photo_metrology", {}):
                from kicad_agents.photo_measure import check_board, view_coverage
                reports = check_board(candidate)
                print(provisional_label(candidate))
                for line in view_coverage(candidate, reports):
                    print("COVERAGE:", line)
            list(dimension_diagrams(candidate))
            breakout_pinout.svg(candidate)
            print("Interface inputs present. Dimension and pin layouts generated in memory. Verify evidence and library IDs.")
        return
    if check:
        return verify(part, values, config)
    if presentation:
        return refresh_presentation(part, values, config)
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
    mode.add_argument("--presentation", action="store_true", help="Refresh guide and survey layout on an unchanged, verified study")
    options = parser.parse_args()
    if options.plan or options.check:
        main(**vars(options))
    else:
        with build_timing(options.part, "presentation" if options.presentation else "build"):
            main(**vars(options))

