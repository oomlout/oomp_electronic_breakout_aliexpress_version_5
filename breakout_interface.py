"""Generate an editable connector interface. Never infer the circuit behind the pins."""
import json
import re
from typing import NamedTuple
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

FAMILY = "OOMP_MachineSolder"


class Pin(NamedTuple):
    number: int
    connector: str
    pad: int
    signal: str


def header_rows(spec):
    """The source arrays are physical left to right. Count CCW from upper right."""
    top, bottom = spec["J1"], spec["J2"]
    if not top or len(top) != len(bottom):
        raise ValueError("Two non-empty header rows of equal length are required")
    return (
        [Pin(i, "J1", i, net) for i, net in enumerate(reversed(top), 1)],
        [Pin(len(top) + i, "J2", i, net) for i, net in enumerate(bottom, 1)],
    )


def connector_rows(spec):
    if spec.get("kind") == "relay_bank":
        rows, start = [], 1
        for j, connector in enumerate(spec["rows"], 1):
            labels = connector["labels"]
            pads = range(1, len(labels)+1)
            if connector["direction"] < 0:
                pads = reversed(pads)
            rows.append([Pin(start+i, f"J{j}", pad, net) for i,(pad,net) in enumerate(zip(pads, labels))])
            start += len(labels)
        return rows
    if spec.get("kind") != "screw_terminal":
        return header_rows(spec)
    if not spec.get("J1") or spec.get("J2") or "header_id" in spec:
        raise ValueError("Use one terminal row, J1, in component-side order")
    if "legend" in spec and len(spec["legend"]) != len(spec["J1"]):
        raise ValueError("Supply one legend per terminal")
    return ([Pin(i, "J1", i, net) for i, net in enumerate(spec["J1"], 1)],)


def load_connector(spec, part, pitch, target, catalog, share, filename):
    terminal = part.startswith("electronic_connector_terminal_block_")
    family = "terminal_block" if terminal else "header"
    if not re.fullmatch(rf"electronic_connector_{family}_[a-z0-9_]+", part):
        raise ValueError("Expected a catalogue connector ID")
    src = catalog / part / "data/kicad"
    mod = (src / "machine_solder" / (part + ".kicad_mod")).read_text(encoding="utf-8")
    sym = (src / (part + ".kicad_sym")).read_text(encoding="utf-8")
    libs = target / "libraries"
    pretty = libs / (FAMILY + ".pretty")
    pretty.mkdir(parents=True, exist_ok=True)
    model = re.search(r'\(model "\$\{KICAD\d+_3DMODEL_DIR\}/([^"]+)"', mod)
    if not model:
        raise ValueError("Expected a native KiCad connector model")
    model_data = (share / "3dmodels" / model[1]).read_bytes()
    if terminal and "body_rgb" in spec:
        # Only tint green mouldings, leaving the metal contacts unchanged.
        r, g, b = map(float, spec["body_rgb"])
        def tint(m):
            red, green, blue = map(float, m.groups())
            if green > max(red, blue) + 0.1:
                return f"COLOUR_RGB('',{r},{g},{b})".encode()
            return m[0]
        model_data = re.sub(rb"COLOUR_RGB\('',([\d.]+),([\d.]+),([\d.]+)\)", tint, model_data)
    (libs / (filename + ".step")).write_bytes(model_data)
    mod = mod.replace(model[0], '(model "\u0024{KIPRJMOD}/libraries/' + filename + '.step"')
    # Edge-mounted rows leave no room for the library's external silkscreen.
    mod = "\n".join(line for line in mod.splitlines()
                    if not ('"F.SilkS"' in line and line.strip().startswith(("(fp_line", "(fp_text"))))
    (pretty / (part + ".kicad_mod")).write_text(mod, encoding="utf-8")
    pads = re.findall(r'\(pad "(\d+)" thru_hole \w+ \(at ([-\d.]+) ([-\d.]+)\)', mod)
    pins = re.findall(r'\(pin passive line \(at ([-.\d]+) ([-.\d]+) 0\)', sym)
    n = len(pads)
    if not n or len(pins) != n:
        raise ValueError("Connector pin count disagrees with the OOMP footprint or symbol")
    for i, (num, px, py) in enumerate(pads):
        along, across = (px, py) if terminal else (py, px)
        if int(num) != i+1 or abs(float(along)-pitch*i) > 0.001 or abs(float(across)) > 0.001:
            raise ValueError("Connector pitch or axis disagrees with the footprint")
    value = ("Terminal " if terminal else "Header ") + str(n) + "P"
    return mod, sym, pins, value


def build(board, target, catalog, share):
    spec = board["interface"]
    bank = spec.get("kind") == "relay_bank"
    terminal = spec.get("kind") == "screw_terminal"
    rows = connector_rows(spec)
    if bank:
        connectors = spec["rows"]
    else:
        part = spec["terminal_id" if terminal else "header_id"]
        connectors = [dict(part=part, pitch=spec["pitch_mm"])] * len(rows)
    libraries = {}
    symbols, embedded = [], []
    for row, connector in zip(rows, connectors):
        part, pitch = connector["part"], connector["pitch"]
        if part not in libraries:
            filename = f"connector_{len(libraries)+1}" if bank else "terminal_block" if terminal else "header"
            libraries[part] = load_connector(spec, part, pitch, target, catalog, share, filename)
            sym = libraries[part][1]
            symbol = sym[sym.index('(symbol "'):sym.rindex(')')]
            symbols.append(symbol)
            embedded.append(symbol.replace(f'(symbol "{part}"', f'(symbol "OOMP:{part}"', 1))
        if len(row) != len(libraries[part][2]):
            raise ValueError(f"Pin count disagrees with {part}")
    libs = target / "libraries"
    pretty = libs / (FAMILY + ".pretty")
    lib = "\n".join(embedded)
    (libs / "OOMP.kicad_sym").write_text(sym[:sym.index('(symbol "')]+"\n".join(symbols)+")\n", encoding="utf-8")
    for kind, name, file in [("fp", FAMILY, pretty.name), ("sym", "OOMP", "OOMP.kicad_sym")]:
        (target / (kind + "-lib-table")).write_text(
            f'({kind}_lib_table (version 7)\n (lib (name "{name}") (type "KiCad") '
            f'(uri "\u0024{{KIPRJMOD}}/libraries/{file}") (options "") (descr "Local OOMP")))\n')
    def uid(key):
        return str(uuid5(NAMESPACE_URL, board["id"] + "/" + key))

    w, h = board["breakout_pcb_width"], board["breakout_pcb_height"]
    nets = {pin.signal for row in rows for pin in row}
    if not all(re.fullmatch(r"[A-Za-z0-9_+./-]{1,32}", net) for net in nets):
        raise ValueError("Use short pin labels with no spaces")
    ox, oy = 100, 80
    pcb = ['(kicad_pcb (version 20260206) (generator "oomp")',
           f'(general (thickness {board["thickness_mm"]})) (paper "A4")',
           '(layers (0 "F.Cu" signal) (2 "B.Cu" signal) (5 "F.SilkS" user) (7 "B.SilkS" user) '
           '(1 "F.Mask" user) (3 "B.Mask" user) (25 "Edge.Cuts" user) (35 "F.Fab" user) (31 "F.CrtYd" user))',
           f'(gr_rect (start {ox} {oy}) (end {ox+w} {oy+h}) (stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))']
    if spec.get("mask"):
        mask = spec["mask"]
        if mask not in ("Green", "Red", "Black", "Blue", "White", "Purple", "Yellow"):
            raise ValueError("Unknown mask colour")
        pcb.insert(3, f'(setup (stackup (layer "F.SilkS" (type "Top Silk Screen") (color "White")) '
                   f'(layer "F.Mask" (type "Top Solder Mask") (color "{mask}") (thickness 0.01)) '
                   f'(layer "F.Cu" (type "copper") (thickness 0.035)) '
                   f'(layer "dielectric 1" (type "core") (thickness {board["thickness_mm"]-0.09:.4f})) '
                   f'(layer "B.Cu" (type "copper") (thickness 0.035)) '
                   f'(layer "B.Mask" (type "Bottom Solder Mask") (color "{mask}") (thickness 0.01)) '
                   f'(layer "B.SilkS" (type "Bottom Silk Screen") (color "White"))))')
    if board.get("study_geometry"):
        from breakout_envelopes import write_step
        write_step(board["study_geometry"], libs / "envelopes.step")
        pcb.append(f'(footprint "Clearance" (layer "F.Cu") (at {ox} {oy}) '
                   '(property "Reference" "G1" (at 0 0) (layer "F.Fab") (hide yes)) '
                   '(attr board_only exclude_from_pos_files exclude_from_bom) '
                   '(model "${KIPRJMOD}/libraries/envelopes.step" (offset (xyz 0 0 0)) '
                   '(scale (xyz 1 1 1)) (rotate (xyz 0 0 0))))')
    for x, y in board["mounting_holes"]:
        pcb.append(f'(gr_circle (center {ox+w/2+x} {oy+h/2-y}) (end {ox+w/2+x+board["hole_diameter_mm"]/2} {oy+h/2-y}) '
                   '(stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))')
    root = uid("sheet")
    sch = [f'(kicad_sch (version 20250114) (generator "oomp") (uuid "{root}") (paper "A4")',
           '(title_block (title "Connector interface only") (comment 1 "Unverified reference | No internal circuit"))',
           f'(lib_symbols {lib})']
    matches = []
    for j, row in enumerate(rows):
        ref = "J" + str(j+1)
        connector = connectors[j]
        part, pitch = connector["part"], connector["pitch"]
        mod, _, pins, value = libraries[part]
        n = len(row)
        if bank:
            direction = connector["direction"]
            angle = 180 if direction < 0 else 90
            x, y = ox+connector["x"], oy+connector["y"]
        else:
            direction = 1 if j or terminal else -1
            angle = 0 if terminal else 90 * direction
            x = ox + (w - direction*(n-1)*pitch)/2
            y = oy + (h - spec["pad_inset_mm"] if terminal else (h + direction*spec["row_spacing_mm"])/2)
        by_pad = {pin.pad:pin for pin in row}
        fp = mod[mod.index('(attr '):mod.rindex(')')]
        def pad(m):
            return m[1] + ' (net "/' + by_pad[int(m[2])].signal + '"))'
        fp = re.sub(r'(\(pad "(\d+)" [^\n]+)\)', pad, fp)
        fp = re.sub(r'(\(at 0 [\d.]+)\)',lambda m: f"{m[1]} {angle})",fp)
        pcb.append(f'(footprint "{FAMILY}:{part}" (layer "F.Cu") (uuid "{uid("fp"+ref)}") (at {x} {y} {angle}) '
                   f'(property "Reference" "{ref}" (at 0 0 0) (layer "F.SilkS") (hide yes)) '
                   f'(property "Value" "{value}" (at 0 0 0) (layer "F.Fab") (hide yes)) '
                   f'(path "/{uid(ref)}") (sheetname "/") (sheetfile "working.kicad_sch") {fp})')
        sx, sy = (148.59 if terminal else 114.3+76.2*j), 99.06
        if bank:
            sx, sy = 101.6+31.75*(j%4), 71.12+30.48*(j//4)
        dy_value = (n/2+1.5)*2.54 if terminal or bank else 21.59
        sch.append(f'(symbol (lib_id "OOMP:{part}") (at {sx} {sy} 0) (unit 1) (in_bom yes) (on_board yes) (uuid "{uid(ref)}")')
        for key, val, dy in [('Reference',ref,-dy_value), ('Value',value,dy_value), ('Footprint', FAMILY+":"+part,0)]:
            hide = '(hide yes)' if not dy else ''
            sch.append(f'(property "{key}" "{val}" (at {sx} {sy+dy} 0) {hide} (effects (font (size 1.27 1.27))))')
        for i in range(n):
            sch.append(f'(pin "{i+1}" (uuid "{uid(ref+":"+str(i))}"))')
        sch.append(f'(instances (project "working" (path "/{root}" (reference "{ref}") (unit 1)))))')
        for i, pin in enumerate(row):
            net = pin.signal
            px, py = float(pins[pin.pad-1][0])+sx, sy-float(pins[pin.pad-1][1])
            sch.append(f'(label "{net}" (at {px:.4f} {py:.4f} 180) (effects (font (size 1.27 1.27)) (justify right bottom)))')
            sch.append(f'(text "Pin {pin.number}" (at {sx+5.08:.4f} {py:.4f} 0) (effects (font (size 1.1 1.1)) (justify left)))')
            if bank:
                # Unknown output contact functions stay neutral in both CAD files.
                continue
            if terminal:
                pcb.append(f'(gr_text "{net}" (at {x+i*pitch:.4f} {y-2.8:.4f} 0) '
                           '(layer "B.SilkS") (effects (font (size 1 1) (thickness 0.16)) (justify mirror)))')
                continue
            pcb.append(f'(gr_text "{net}" (at {x+direction*i*pitch:.4f} {y-3.8*direction:.4f} 90) '
                       '(layer "F.SilkS") (effects (font (size 0.8 0.8) (thickness 0.11))))')
        candidate = terminal or bank
        matches.append(dict(reference=ref, oomp_id=None if candidate else part, footprint=FAMILY+":"+part,
                            proposed_oomp_id=part if candidate else None, accepted=not candidate,
                            status="candidate" if candidate else "interface only",
                            board_pins=[pin.number for pin in row]))
    sch += ['(sheet_instances (path "/" (page "1")))',' )']
    if terminal or bank:
        pcb.append(f'(gr_text "FIT STUDY" (at {ox+w/2} {oy+h/2}) (layer "B.SilkS") (effects (font (size 1 1) (thickness 0.17)) (justify mirror)))')
    else:
        pcb.append(f'(gr_text "INTERFACE ONLY" (at {ox+w/2} {oy+h/2}) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.17))))')
    pcb.append(")")
    for ext, data in [('pcb',pcb),('sch',sch),('pro',['{}'])]:
        (target / ("working.kicad_"+ext)).write_text("\n".join(data)+"\n",encoding="utf-8")
    # Catalogue matches need no invented PCB reference, position or net assignment.
    for component in board.get("components", []):
        code = component.get("oomp")
        status = component.get("status", "")
        if not code or code in libraries or status == "interface model":
            continue
        accepted = status in ("matched", "confirmed", "accepted")
        matches.append(dict(item=component["item"], scope="inventory only", status=status,
                            accepted=accepted, oomp_id=code if accepted else None,
                            proposed_oomp_id=None if accepted else code))
    (target / "matches.json").write_text(json.dumps(matches,indent=2))

