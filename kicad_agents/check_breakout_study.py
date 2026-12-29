"""Audit one built breakout study after make <id> --check. No writes."""

import argparse
from collections import Counter
import csv
import json
from math import dist
from pathlib import Path
import re
from xml.etree import ElementTree

import yaml

from breakout_pinout import inventory
from breakout_mixed import connector_groups
from breakout_checks import has_errors
from kicad_agents.hobby_catalogue import EvidenceLoader, populated
from oomp_labels import board_labels
from kicad_agents.oomp_library import parts_path
from part_details import definition_id, SOURCE

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_pad_map(pcb, pins, locations=()):
    """Read the project's generated KiCad rows, keeping pad numbers local to Jn."""
    nets = {}
    for footprint in re.split(r'\(footprint "', pcb)[1:]:
        ref = re.search(r'\(property "Reference" "(J\d+)"', footprint)
        if not ref:
            continue
        if ref[1] in locations:
            contacts = re.findall(r'\(property "Contact (\d+)" "([^"]+)" \(at 0 ([.\d]+) 0\) \(layer "[FB]\.Fab"\)', footprint)
            require(contacts and '(pad ' not in footprint and contacts[0][0] == "1"
                    and float(contacts[0][2]) == 0,
                    f"Expected nonconductive contact drawings for {ref[1]}")
            for pad, signal, _ in contacts:
                key = (ref[1], int(pad))
                require(key not in nets, f"Repeated contact {key}")
                nets[key] = signal
            continue
        for pad, signal in re.findall(r'\(pad "(\d+)" [^\n]*?\(net "/([^"]+)"\)', footprint):
            key = (ref[1], int(pad))
            require(key not in nets, f"Repeated physical pad {key}")
            nets[key] = signal
    expected = {(ref, pad): signal for _, ref, pad, signal, *_ in pins}
    require(nets == expected, f"Check connector pad assignments: {nets} versus {expected}")


def check_label_spacing(sch):
    """Different contacts cannot share a schematic connection point."""
    seen = {}
    for signal, x, y in re.findall(r'\(label "([^"]+)"\s+\(at ([-.\d]+) ([-.\d]+)', sch):
        point = float(x), float(y)
        require(point not in seen, f"Overlapping schematic labels {seen.get(point)} and {signal} at {point}")
        seen[point] = signal


def location_contacts(spec, sch):
    """Schematic-only external contacts must pair with the same named drawing."""
    refs = set()
    for group in connector_groups(spec):
        if not group.get("location_only"):
            continue
        ref = group["ref"]
        if group["family"] == "contact_row":
            require(len(group["pads"]) >= 2 and group.get("location_basis") and group.get("inventory_item"),
                    f"Check surveyed row evidence for {ref}")
        else:
            require(group["family"] == "solder_land" and group["pads"] == [1] and
                    spec.get("land_location_note"), f"Check location-only evidence for {ref}")
        symbols = [s for s in sch.split('(symbol (lib_id "')[1:]
                   if f'(property "Reference" "{ref}"' in s]
        require(len(symbols) == 1 and '(in_bom no) (on_board no)' in symbols[0]
                and '(property "Footprint" ""' in symbols[0]
                and re.findall(r'\(label "([^"]+)"', symbols[0]) == group["signals"],
                f"Check schematic contact and signal for {ref}")
        refs.add(ref)
    return refs


def check_matches(spec, pins, matches):
    """A valid catalogue ID on the wrong row must not pass a study."""
    refs = {}
    for number, ref, *_ in pins:
        refs.setdefault(ref, []).append(number)
    rows = [m for m in matches if m.get("scope") != "inventory only"]
    require(Counter(m.get("reference") for m in rows) == Counter(refs.keys()),
            "Missing, repeated or unexpected connector matches")
    candidates = {group["ref"]: group for group in connector_groups(spec)}
    for row in rows:
        ref = row["reference"]
        require(row.get("board_pins") == refs[ref], f"Board pin order differs for {ref}")
        if ref in candidates:
            group = candidates[ref]
            if group.get("family") in ("solder_land", "contact_row"):
                scope = "contact location only" if group.get("location_only") else "generated land pattern"
                require(row.get("scope") == scope and row.get("status") == "unmatched"
                        and row.get("accepted") is False and not row.get("oomp_id")
                        and not row.get("proposed_oomp_id"), f"Check generated land status for {ref}")
            else:
                require(row.get("proposed_oomp_id") == group["id"] and
                        row.get("accepted") is False and not row.get("oomp_id"),
                        f"Check candidate ID and status for {ref}")


def check_guide(guide, pins, board=None):
    """Check associations, not just the presence of each word in the print SVG."""
    labels = {str(number): name for number, _, _, _, name, _ in pins}
    elements = list(guide.getroot())
    keys = guide.findall('.//{*}g[@class="index-label"]')
    indexed = bool(keys)
    single_table = indexed and any(
        el.text == "Pin" and float(el.get("x")) == 1150 and float(el.get("y")) == 154
        for el in guide.findall(".//{*}text"))
    if board is not None and indexed:
        require(single_table == board["interface"].get("single_table", False),
                "Incorrect indexed pin table layout")
    if board is not None:
        require(indexed == (board["interface"].get("guide_layout")=="indexed_rows"), "Incorrect key layout")
    if indexed:
        require(len(keys)==len(pins),"Check indexed key length")
        for key,(number,ref,pad,_,name,_) in zip(keys,pins):
            require(key.get("data-ref")==f"{ref}.{pad}" and [t.text for t in key]==[str(number),name]
                    and key[0].get("x")==key[1].get("x"),f"Check key for {ref}.{pad}")
        if board is not None:
            from breakout_mixed import pad_positions
            w,h=board["breakout_pcb_width"],board["breakout_pcb_height"]
            from breakout_pinout import indexed_frame, detail_keys
            separate=board["interface"].get("split_faces",False)
            key_rows=[g["pads"] for g in connector_groups(board["interface"])]
            if "key_wrap" in board["interface"]:
                key_rows=detail_keys(board["interface"],connector_groups(board["interface"]),key_rows)
            k,center,_=indexed_frame(w,h,len(key_rows),separate,
                                     board["interface"].get("key_columns",2),
                                     board["interface"].get("wide_outline",False),single_table,
                                     board["interface"].get("compact_key",False))
            if separate:
                texts={(t.text,float(t.get("x"))) for t in guide.findall(".//{*}text")}
                require({("Front",239),("Rear viewed through front",573)} <= texts,"Check face captions")
            def origin(g):
                return (573 if g.get("face")=="rear" else 239) if separate else (590 if single_table else 406)
            locations=[(origin(g)+(x-w/2)*k,center+(y-h/2)*k)
                       for g in connector_groups(board["interface"]) for x,y in pad_positions(g)]
            spec = board["interface"]
            dots = guide.findall('.//{*}circle[@class="detail-point"]')
            if "detail_refs" in spec:
                from breakout_pinout import detail_frame, detail_panels
                groups = connector_groups(spec)
                frames = {}
                for key,_,cx,cy,_,_ in detail_panels(spec):
                    k,zoom,mx,my = detail_frame(spec,w,h,len(key_rows),groups,key)
                    frames.update({ref:(cx,cy,zoom,mx,my) for ref in spec[key]})
                locations, expected_dots = [], []
                origin_x,origin_y = (590,483) if spec.get("landscape_details") else (230,448)
                if spec.get("side_detail"):
                    origin_x,origin_y = 452,337
                for group in groups:
                    for x,y in pad_positions(group):
                        point = (origin_x+(x-w/2)*k,origin_y+(y-h/2)*k)
                        if group["ref"] in frames:
                            cx,cy,zoom,mx,my = frames[group["ref"]]
                            expected_dots.append(point)
                            point = (cx+(x-mx)*zoom,cy+(y-my)*zoom)
                        locations.append(point)
                require(spec["detail_title"] in [el.text for el in elements],
                        "Missing detail title")
                require(len(dots)==len(expected_dots) and all(
                    dist(tuple(float(dot.get(a)) for a in ("cx","cy")),point)<.001
                    for dot,point in zip(dots,expected_dots)), "Check detail locator positions")
            else:
                require(not dots,"Unexpected detail locator")
    seen = set()
    # Drawing.contact emits a circle, its board number and the leader label.
    for i, element in enumerate(elements):
        if not element.tag.endswith("}circle") or element.get("fill") not in ("white", "#FEC601"):
            continue
        require(i+2 < len(elements), "Missing numbered contact label")
        number = elements[i+1].text
        if indexed:
            require(number in labels and int(number)==len(seen)+1,"Check indexed outline order")
            name=keys[int(number)-1][1].text
            if board is not None:
                position=tuple(float(element.get(k)) for k in ("cx","cy"))
                require(dist(position,locations[int(number)-1])<.001,"Check indexed outline position")
        else:
            name=elements[i+2].text
        require(number in labels and number not in seen and name == labels[number],
                f"Check outline contact {number} and leader name {name}")
        require((element.get("fill") == "#FEC601") == (number == "1"), "Check yellow board pin 1")
        seen.add(number)
    require(seen == set(labels), "Missing contacts on the pin drawing")
    # Read the table by page position. Swapped labels can pass a word count.
    cells = sorted(((float(t.get("y")), float(t.get("x")), t.text)
                   for t in guide.findall(".//{*}text")
                   if float(t.get("x")) >= (1150 if single_table else 780) and 167 < float(t.get("y")) < 1068),
                   key=lambda cell: (indexed and not single_table and cell[1]>=1200,cell[0],cell[1]))
    require(len(cells) == 4*len(pins), "Check printed pin table length")
    for i, (number, ref, pad, _, name, description) in enumerate(pins):
        row = cells[4*i:4*i+4]
        expected = [str(number), f"{ref}.{pad}", name, " ".join(description.split())]
        require(len({y for y, _, _ in row}) == 1 and [v for _, _, v in row] == expected,
                f"Check printed table row for {ref}.{pad}")


def check_layout(board, pcb):
    """Verify positions in the generated mixed connector format, in board mm."""
    if board["interface"].get("kind") != "mixed":
        return
    from breakout_mixed import pad_positions
    from breakout_outline import for_board
    profile = for_board(board)
    w, h = board["breakout_pcb_width"], board["breakout_pcb_height"]
    if profile:
        x0, y0 = 100, 80
        for edge in profile.kicad(x0, y0):
            require(pcb.count(edge) == 1, "Missing or changed PCB contour")
            pcb = pcb.replace(edge, "", 1)
        require(not re.search(r'\(gr_(?!circle)', pcb), "Unexpected PCB contour")
    else:
        rect = re.search(r'\(gr_rect \(start ([-.\d]+) ([-.\d]+)\) \(end ([-.\d]+) ([-.\d]+)\)', pcb)
        require(rect, "Expected a rectangular mixed board")
        x0, y0, x1, y1 = map(float, rect.groups())
        require(dist((x1-x0, y1-y0), (w, h)) < .001, "PCB outline differs from source")
    holes = []
    for x, y, ex, ey in re.findall(r'\(gr_circle \(center ([-.\d]+) ([-.\d]+)\) \(end ([-.\d]+) ([-.\d]+)\)', pcb):
        cx, cy = float(x), float(y)
        holes.append((cx-x0, cy-y0, 2*dist((cx, cy), (float(ex), float(ey)))))
    for u, v in board.get("mounting_holes") or []:
        expected = (w/2+u, h/2-v, board["hole_diameter_mm"])
        match = next((p for p in holes if dist(expected, p) < .001), None)
        require(match, f"Check mounting hole {expected}")
        holes.remove(match)
    require(not holes, "Unexpected mounting holes")
    footprints = {}
    for fp in pcb.split('(footprint "')[1:]:
        ref = re.search(r'\(property "Reference" "(J\d+)"', fp)
        if ref:
            footprints[ref[1]] = fp
    for group in connector_groups(board["interface"]):
        ref = group["ref"]
        fp = footprints[ref]
        if group.get("pads_only"):
            require("(model " not in fp, f"{ref} shows an unconfirmed fitted connector")
        placement = re.search(r'\(at ([-.\d]+) ([-.\d]+) ([-.\d]+)\)', fp)
        require(placement, f"Missing placement for {ref}")
        x, y, angle = map(float, placement.groups())
        require(angle in (0, 90, 180, 270), f"Check rotation for {ref}")
        if group.get("face")=="rear" and not group.get("location_only"):
            require('(layer "B.Cu")' in fp and '(layer "B.CrtYd")' in fp and
                    angle == (group["angle"]+180)%360, f"Check rear header for {ref}")
        if group.get("location_only"):
            layer = "B.Fab" if group.get("face")=="rear" else "F.Fab"
            require(re.findall(r'\(property "Contact \d+" "[^"]+" \(at [^)]*\) \(layer "([^"]+)"\)', fp)
                    == [layer]*len(group["pads"]), f"Check drawing face for {ref}")
            if layer == "B.Fab":
                require('(layer "F.Fab")' not in fp.split("(attr board_only")[-1], f"Check rear outline for {ref}")
                fp = fp.replace('"B.Fab"', '"F.Fab"')
        if group["family"] == "contact_row":
            require(group.get("location_only") is True and angle == group["angle"] and angle in (0, 90)
                    and '(attr board_only exclude_from_pos_files exclude_from_bom)' in fp
                    and all(term not in fp for term in ('(pad ', '(drill ', '(model ')),
                    f"Check drawing-only row for {ref}")
            circles = re.findall(r'\(fp_circle \(center 0 ([.\d]+)\) \(end ([.\d]+) ([.\d]+)\) [^\n]*?\(layer "F.Fab"\)', fp)
            require(len(circles) == len(group["pads"]), f"Check marker count for {ref}")
            for pad, point, circle in zip(group["pads"], pad_positions(group), circles):
                dy, radius, end = map(float, circle)
                at = (x-x0+dy, y-y0) if angle == 90 else (x-x0, y-y0+dy)
                expected = f'(property "Contact {pad}" "{group["signals"][pad-1]}" (at 0 {circle[0]} 0)'
                require(end == dy and radius*2 == group["marker_mm"] and dist(point, at) < .001
                        and expected in fp, f"Check row drawing for {ref}.{pad}")
            continue
        if group.get("location_only"):
            require(angle == 0 and dist((x-x0, y-y0), group["pad1_mm"]) < .001,
                    f"Check drawing centre for {ref}")
            dx, dy = (v/2 for v in group["size_mm"])
            if group.get("outline") == "circle":
                require(dx == dy, f"Unequal diameters for {ref}")
                outline = f'(fp_circle (center 0 0) (end {dx} 0)'
            else:
                outline = f'(fp_rect (start {-dx} {-dy}) (end {dx} {dy})'
            require('(attr board_only exclude_from_pos_files exclude_from_bom)' in fp and
                    any(outline in line and '(layer "F.Fab")' in line for line in fp.splitlines())
                    and '(pad ' not in fp and '(drill ' not in fp,
                    f"Check non-copper outline for {ref}")
            continue
        pads = {}
        for pad, dx, dy in re.findall(r'\(pad "(\d+)" \w+ \w+ \(at ([-.\d]+) ([-.\d]+)', fp):
            a, b = float(dx), float(dy)
            rx, ry = {0:(a,b), 90:(b,-a), 180:(-a,-b), 270:(-b,a)}[angle]
            pads[int(pad)] = (x-x0+rx, y-y0+ry)
        for pad, point in zip(group["pads"], pad_positions(group)):
            require(pad in pads and dist(point, pads[pad]) < .001,
                    f"Check physical position of {ref}.{pad}")


def check_rounded_drawings(board, guide, images):
    """Check analytic guide arcs and the dimensioner's scaled SVG radii."""
    from breakout_outline import for_board
    paths = guide.findall('.//{*}path[@class="pcb-outline"]')
    require(len(paths) == 1 and paths[0].get("d") == for_board(board).path,
            "Check rounded pin guide contour")
    w,h = board["breakout_pcb_width"], board["breakout_pcb_height"]
    for name in ("dimensions", "dimensions_a4"):
        diagram = ElementTree.parse(images / f"{name}.svg")
        rects = diagram.findall('.//{*}g[@id="mounting-plan"]/{*}rect[@rx]')
        require(len(rects) == 1, f"Expected one rounded mounting plan in {name}")
        rect = rects[0]
        scale = float(rect.get("width")) / w
        rx = float(rect.get("rx"))
        require(scale > 0 and abs(float(rect.get("height")) - scale*h) < .001
                and abs(rx - scale*board["corner_radius_mm"]) < .001
                and abs(float(rect.get("ry", rx)) - rx) < .001,
                f"Check scaled corner radius in {name}")


def audit(root, identity):
    require(re.fullmatch(r"electronic_breakout_[a-z0-9_]+", identity), "Use one breakout ID")
    source = root / SOURCE / identity / "working.yaml"
    board = yaml.load(source.read_bytes(), Loader=EvidenceLoader)
    require(definition_id(board) == identity, "Wrong taxonomy or folder")
    from kicad_agents.photo_measure import check_board, contact_warnings, mounting_warnings
    reports = check_board(board)
    for warning in (*contact_warnings(board, reports), *mounting_warnings(board, reports)):
        print("CAUTION:", warning)
    require(populated(root, board), "Refresh parts_source")
    folder = root / "parts" / identity
    record = yaml.safe_load((folder / "working.yaml").read_bytes())
    require(all(record.get(k) == v for k, v in board.items() if k != "oobb_details"),
            "Built metadata differs from source")
    package = folder / "oomp_normalized"
    cad, pres = package / "oomp", package / "presentation"
    for path in [cad / "interface.step", cad / "bare.step", pres / "contact_sheet.pdf",
                 pres / "survey.png", pres / "images/dimensions_a4.pdf", pres / "images/pinout.pdf"]:
        require(path.is_file() and path.stat().st_size, f"Missing study output {path}")
    labels = board_labels(record)
    require(record["md5_6"].upper() == labels["md5_6"] and
            record["bip_39_4_word_space"] == labels["bip39"], "Printed code mismatch")
    guide = ElementTree.parse(pres / "images/pinout.svg")
    if board.get("corner_radius_mm"):
        check_rounded_drawings(board, guide, pres/"images")
    if "breakout_outline" in board:
        from breakout_outline import for_board
        path_data = for_board(board).path
        for name, expected in (("pinout", 1), ("dimensions", 1), ("dimensions_a4", 3)):
            paths = ElementTree.parse(pres / f"images/{name}.svg").findall('.//{*}path[@class="pcb-outline"]')
            require(len(paths) == expected and all(p.get("d") == path_data for p in paths),
                    f"Check custom outline in {name}")
    text = Counter(x.text for x in guide.findall(".//{*}text"))
    urls = [a.get("{http://www.w3.org/1999/xlink}href") for a in guide.findall(".//{*}a")]
    require(labels["url"] in urls and labels["url"].endswith("/"+identity), "Incorrect board link")
    for value in (labels["short_url"], "BIP39  "+labels["bip39"], "MD5-6  "+labels["md5_6"]):
        require(text[" ".join(value.split())], f"Missing printed identifier {value}")
    for readme in ("README.md", "README_AI.md"):
        content = (folder / readme).read_text(encoding="utf-8")
        require(labels["short_url"] in content and labels["url"] in content, f"Check links in {readme}")
    pins = inventory(board)
    with (pres / "pinout.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader(stream))[1:]
    require(rows == [list(map(str, p)) for p in pins], "Pinout CSV differs from source")
    pcb = (cad / "working.kicad_pcb").read_text(encoding="utf-8")
    sch = (cad / "working.kicad_sch").read_text(encoding="utf-8")
    locations = location_contacts(board["interface"], sch)
    check_pad_map(pcb, pins, locations)
    check_guide(guide, pins, board)
    check_layout(board, pcb)
    check_label_spacing(sch)
    for number, ref, pad, signal, name, description in pins:
        require(description and description != "Function unverified", f"Describe {ref}.{pad}")
        require(f'(label "{signal}"' in sch, f"Signal absent from schematic: {signal}")
    matches = json.loads((cad / "matches.json").read_bytes())
    check_matches(board["interface"], pins, matches)
    for match in matches:
        if match.get("scope") in ("generated land pattern", "contact location only"):
            continue
        part = match.get("oomp_id") or match.get("proposed_oomp_id")
        require(part and (parts_path(root) / part).is_dir(),
                f"Missing local part {part}")
    print(identity, labels["short_url"], labels["bip39"], labels["md5_6"])
    print(f"{len(pins)} pins, {len({p[1] for p in pins})} connector rows, {len(board['components'])} inventory groups")
    location_count = sum(ref in locations for _, ref, *_ in pins)
    if locations:
        print(f"{location_count} drawing-only contacts. Copper clearance and drills unverified.")
    findings = {}
    from breakout_checks import provisional_label
    if provisional_label(board):
        require(provisional_label(board) in pcb and provisional_label(board) in sch,
                "Missing provisional scale in KiCad files")
        for name in ("pinout", "dimensions", "dimensions_a4"):
            diagram = ElementTree.parse(pres / f"images/{name}.svg")
            require(any(provisional_label(board) in (node.text or "")
                        for node in diagram.findall(".//{*}text")), f"Missing scale warning in {name}")
        findings["scale_warning"] = provisional_label(board)
        print(findings["scale_warning"])
    for ext in ("drc", "erc"):
        report = (cad / f"working.kicad.{ext}").read_text(encoding="utf-8")
        findings[ext] = dict(Counter(re.findall(r"^\[([^]]+)\]", report, re.M)))
        print(ext.upper(), findings[ext])
        require(not has_errors(ext, report), f"Review {ext.upper()} errors before using the study")
    print("Inspect the survey, drawing and candidate geometry visually before handoff.")
    return {"contacts": len(pins), "location_only": location_count, **findings}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("identity")
    try:
        audit(ROOT, parser.parse_args().identity)
    except (ValueError, OSError, KeyError) as exc:
        parser.error(str(exc))
