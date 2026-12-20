"""Generate an editable two-row interface. Never infer the circuit behind the pins."""
import json
import re
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

FAMILY = "OOMP_MachineSolder"


def build(board, target, catalog, share):
    spec = board["interface"]
    part = spec["header_id"]
    if not re.fullmatch(r"electronic_connector_header_[a-z0-9_]+", part):
        raise ValueError("Expected a catalogue header ID")
    src = catalog / part / "data/kicad"
    mod = (src / "machine_solder" / (part + ".kicad_mod")).read_text(encoding="utf-8")
    sym = (src / (part + ".kicad_sym")).read_text(encoding="utf-8")
    libs = target / "libraries"
    pretty = libs / (FAMILY + ".pretty")
    pretty.mkdir(parents=True, exist_ok=True)
    model = re.search(r'\(model "\$\{KICAD\d+_3DMODEL_DIR\}/([^"]+)"', mod)
    if not model:
        raise ValueError("Expected the native KiCad header model")
    (libs / "header.step").write_bytes((share / "3dmodels" / model[1]).read_bytes())
    mod = mod.replace(model[0], '(model "\u0024{KIPRJMOD}/libraries/header.step"')
    # Edge-mounted rows leave no room for the library's external silkscreen.
    mod = "\n".join(line for line in mod.splitlines()
                    if not ('"F.SilkS"' in line and line.strip().startswith(("(fp_line", "(fp_text"))))
    (pretty / (part + ".kicad_mod")).write_text(mod, encoding="utf-8")
    (libs / "OOMP.kicad_sym").write_text(sym, encoding="utf-8")
    for kind, name, file in [("fp", FAMILY, pretty.name), ("sym", "OOMP", "OOMP.kicad_sym")]:
        (target / (kind + "-lib-table")).write_text(
            f'({kind}_lib_table (version 7)\n (lib (name "{name}") (type "KiCad") '
            f'(uri "\u0024{{KIPRJMOD}}/libraries/{file}") (options "") (descr "Local OOMP")))\n')
    def uid(key):
        return str(uuid5(NAMESPACE_URL, board["id"] + "/" + key))

    w, h = board["breakout_pcb_width"], board["breakout_pcb_height"]
    pitch, gap = spec["pitch_mm"], spec["row_spacing_mm"]
    rows = [spec["J1"], spec["J2"]]
    pads = re.findall(r'\(pad "(\d+)" thru_hole \w+ \(at 0 ([\d.]+)\)', mod)
    pins = re.findall(r'\(pin passive line \(at ([-.\d]+) ([-.\d]+) 0\)', sym)
    n = len(pads)
    if not n or len(pins) != n or any(len(row) != n for row in rows):
        raise ValueError("Header pin count disagrees with the OOMP footprint or symbol")
    if any(int(num) != i+1 or abs(float(y)-pitch*i) > 0.001 for i,(num,y) in enumerate(pads)):
        raise ValueError("Header pitch disagrees with the footprint")
    nets = sorted(set(rows[0] + rows[1]))
    if not all(re.fullmatch(r"[A-Za-z0-9_+./-]{1,32}", net) for net in nets):
        raise ValueError("Use short pin labels with no spaces")
    ox, oy = 100, 80
    pcb = ['(kicad_pcb (version 20260206) (generator "oomp")',
           f'(general (thickness {board["thickness_mm"]})) (paper "A4")',
           '(layers (0 "F.Cu" signal) (2 "B.Cu" signal) (5 "F.SilkS" user) (7 "B.SilkS" user) '
           '(1 "F.Mask" user) (3 "B.Mask" user) (25 "Edge.Cuts" user) (35 "F.Fab" user) (31 "F.CrtYd" user))',
           f'(gr_rect (start {ox} {oy}) (end {ox+w} {oy+h}) (stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))']
    for x, y in board["mounting_holes"]:
        pcb.append(f'(gr_circle (center {ox+w/2+x} {oy+h/2-y}) (end {ox+w/2+x+board["hole_diameter_mm"]/2} {oy+h/2-y}) '
                   '(stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))')
    lib = sym[sym.index('(symbol "'):sym.rindex(')')].replace(f'(symbol "{part}"',f'(symbol "OOMP:{part}"',1)
    root = uid("sheet")
    sch = [f'(kicad_sch (version 20250114) (generator "oomp") (uuid "{root}") (paper "A4")',
           '(title_block (title "Header interface only") (comment 1 "Unverified reference | No internal circuit"))',
           f'(lib_symbols {lib})']
    matches = []
    for j, row in enumerate(rows):
        ref = "J" + str(j+1)
        x, y = ox+(w-(n-1)*pitch)/2, oy+(h+gap*(2*j-1))/2
        fp = mod[mod.index('(attr '):mod.rindex(')')]
        def pad(m):
            return m[1] + ' (net "/' + row[int(m[2])-1] + '"))'
        fp = re.sub(r'(\(pad "(\d+)" [^\n]+)\)', pad, fp)
        fp = re.sub(r'(\(at 0 [\d.]+)\)',r'\1 90)',fp)
        pcb.append(f'(footprint "{FAMILY}:{part}" (layer "F.Cu") (uuid "{uid("fp"+ref)}") (at {x} {y} 90) '
                   f'(property "Reference" "{ref}" (at 0 0 0) (layer "F.SilkS") (hide yes)) '
                   f'(property "Value" "Header {n}P" (at 0 0 0) (layer "F.Fab") (hide yes)) '
                   f'(path "/{uid(ref)}") (sheetname "/") (sheetfile "working.kicad_sch") {fp})')
        sx, sy = 114.3+76.2*j, 99.06
        sch.append(f'(symbol (lib_id "OOMP:{part}") (at {sx} {sy} 0) (unit 1) (in_bom yes) (on_board yes) (uuid "{uid(ref)}")')
        for key, val, dy in [('Reference',ref,-21.59), ('Value','Header '+str(n)+'P',21.59), ('Footprint', FAMILY+":"+part,0)]:
            hide = '(hide yes)' if not dy else ''
            sch.append(f'(property "{key}" "{val}" (at {sx} {sy+dy} 0) {hide} (effects (font (size 1.27 1.27))))')
        for i in range(n):
            sch.append(f'(pin "{i+1}" (uuid "{uid(ref+":"+str(i))}"))')
        sch.append(f'(instances (project "working" (path "/{root}" (reference "{ref}") (unit 1)))))')
        for i, net in enumerate(row):
            px, py = float(pins[i][0])+sx, sy-float(pins[i][1])
            sch.append(f'(label "{net}" (at {px:.4f} {py:.4f} 180) (effects (font (size 1.27 1.27)) (justify right bottom)))')
            pcb.append(f'(gr_text "{net}" (at {x+i*pitch:.4f} {y+(3.8 if not j else -3.8):.4f} 90) '
                       '(layer "F.SilkS") (effects (font (size 0.8 0.8) (thickness 0.11))))')
        matches.append(dict(reference=ref, oomp_id=part, footprint=FAMILY+":"+part, status="interface only"))
    sch += ['(sheet_instances (path "/" (page "1")))',' )']
    pcb += [f'(gr_text "INTERFACE ONLY" (at {ox+w/2} {oy+h/2}) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.17))))',')']
    for ext, data in [('pcb',pcb),('sch',sch),('pro',['{}'])]:
        (target / ("working.kicad_"+ext)).write_text("\n".join(data)+"\n",encoding="utf-8")
    (target / "matches.json").write_text(json.dumps(matches,indent=2))

