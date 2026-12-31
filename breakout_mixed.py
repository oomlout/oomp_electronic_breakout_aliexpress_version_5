"""Build mixed connector interfaces from explicit physical rows."""
import json
from copy import deepcopy
from math import isfinite
import re
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL
from breakout_interface import Pin, FAMILY


def display_geometry(board):
    """Give location-only markers a visible relief, independent of actual copper thickness."""
    geometry = deepcopy(board.get("study_geometry") or {})
    geometry.setdefault("contact_relief_mm", 0.04)
    return geometry


def pad_positions(group):
    """Return XY in physical order (left to right or top to bottom), in mm."""
    vectors = {
        "header": {0: (0, 1), 90: (1, 0), 180: (0, -1), 270: (-1, 0)},
        "terminal_block": {0: (1, 0), 90: (0, -1), 180: (-1, 0), 270: (0, 1)},
        "solder_land": {0: (0, 1)},
        "contact_row": {0: (0, 1), 90: (1, 0)},
    }
    dx, dy = vectors[group["family"]][group["angle"]]
    if group["direction"] != dx + dy:
        raise ValueError(f'{group["ref"]}: angle and direction disagree')
    x, y = group["pad1_mm"]
    pitch = group["pitch_mm"]
    if "row_spacing_mm" in group:
        spacing = group["row_spacing_mm"]
        if (group["family"] != "header" or len(group["pads"]) % 2 or len(group["pads"]) < 4
                or type(spacing) not in (int, float) or not isfinite(spacing) or spacing <= 0
                or group.get("bank_faces")):
            raise ValueError("Dual headers need a positive row spacing and two complete rows")
        return [(x + dx*((pad-1)//2)*pitch + dy*((pad-1)%2)*spacing,
                 y + dy*((pad-1)//2)*pitch - dx*((pad-1)%2)*spacing) for pad in group["pads"]]
    return [(x + dx * (pad-1) * pitch, y + dy * (pad-1) * pitch) for pad in group["pads"]]


def connector_groups(spec):
    """Expand a uniform array from its origin and explicitly observed row list."""
    result = []
    for raw in spec.get("connectors", []):
        if "repeat" not in raw and "repeat_offset_mm" not in raw:
            result.append(raw)
            continue
        template = dict(raw)
        step = template.pop("repeat_offset_mm", None)
        extra = template.pop("repeat", None)
        if (not isinstance(step,list) or len(step)!=2 or not any(step)
                or not all(type(v) in (float,int) and isfinite(v) for v in step)
                or not isinstance(extra,list) or not extra):
            raise ValueError("A repeated bank needs a nonzero XY offset and observed rows")
        result.append(template)
        occupied = {tuple(round(value,6) for value in p) for p in pad_positions(template)}
        for i, row in enumerate(extra,1):
            if (not isinstance(row,dict) or set(row)-{"ref","signals","label_edge","ref_side"}
                    or not row.get("ref") or len(row.get("signals",[]))!=len(template["pads"])):
                raise ValueError("Give each repeated row its own reference and all signals")
            origin = [round(p+i*d,6) for p,d in zip(template["pad1_mm"],step)]
            group = {**template, **row, "pad1_mm":origin}
            centers = {tuple(round(value,6) for value in p) for p in pad_positions(group)}
            if not occupied.isdisjoint(centers):
                raise ValueError("Repeated bank shares contact positions")
            occupied.update(centers)
            result.append(group)
    return result


def rows(spec):
    result = []
    count = 0
    seen = set()
    for group in connector_groups(spec):
        ref, labels, pads = group['ref'], group['signals'], group['pads']
        if not re.fullmatch(r'J[1-9][0-9]*', ref) or ref in seen:
            raise ValueError('Connector references must be unique J numbers')
        seen.add(ref)
        if not labels or sorted(pads) != list(range(1, len(labels)+1)):
            raise ValueError(f'{ref}: pad order must be a permutation of 1..N')
        expected = list(range(1, len(labels)+1))
        if group['direction'] == -1:
            expected.reverse()
        if "row_spacing_mm" in group:
            # Read left column then right, or top row then bottom, even when
            # the native footprint interleaves odd and even pad numbers.
            vertical = group["angle"] in (0,180)
            expected = [p for _,p in sorted(zip(pad_positions(group),pads),
                                            key=lambda pair: pair[0] if vertical else pair[0][::-1])]
        if pads != expected:
            raise ValueError(f'{ref}: physical order disagrees with pad direction')
        row = [Pin(count+i, ref, p, s) for i,(s,p) in enumerate(zip(labels,pads),1)]
        count += len(row)
        result.append(row)
    if not result:
        raise ValueError('At least one connector is required')
    return tuple(result)


def bank_footprint(group, local):
    """Abutting 0.1-inch headers share a housing boundary on the named local faces."""
    part = group["id"]
    faces = group.get("bank_faces")
    if not faces:
        return part, local
    if (group["family"] != "header" or group["pitch_mm"] != 2.54 or
            faces not in ("left", "right", "ends")):
        raise ValueError("Unsupported header bank")
    end = round((len(group["pads"]) - .5)*2.54, 3)
    def bound(match):
        x0,y0,x1,y1 = match.groups()
        if faces == "left":
            x0 = "-1.27"
        elif faces == "right":
            x1 = "1.27"
        else:
            y0,y1 = "-1.27", str(end)
        return f'(fp_rect (start {x0} {y0}) (end {x1} {y1})'
    local, count = re.subn(r'\(fp_rect \(start ([-.\d]+) ([-.\d]+)\) \(end ([-.\d]+) ([-.\d]+)\)(?=[^\n]*"F.CrtYd")', bound, local)
    if count != 1:
        raise ValueError("Expected one rectangular header courtyard")
    name = part + "_bank_" + faces
    return name, local.replace(f'"{part}"', f'"{name}"', 1)


def location_outline(group, geometry, width, height, thickness):
    """A surveyed contact without an established copper pattern or drill."""
    x, y = group["pad1_mm"]
    w, h = group["size_mm"]
    relief = geometry.get("contact_relief_mm")
    if type(relief) not in (float, int) or not isfinite(relief) or relief <= 0:
        raise ValueError("Set a positive contact_relief_mm for the display model")
    if not (w/2 <= x <= width-w/2 and h/2 <= y <= height-h/2):
        raise ValueError(f'{group["ref"]}: estimated contact extends outside the board')
    shape = group.get("outline", "rect")
    z = -thickness-relief if group.get("face")=="rear" else 0
    marker = [group["ref"] + "_location", "silver", x, y, z]
    if shape == "circle" and w == h:
        geometry.setdefault("cylinders", []).append(marker + [w/2, relief])
        outline = f'(fp_circle (center 0 0) (end {w/2} 0)'
    elif shape == "rect":
        geometry.setdefault("boxes", []).append(marker + [w, h, relief])
        outline = f'(fp_rect (start {-w/2} {-h/2}) (end {w/2} {h/2})'
    else:
        raise ValueError("Use a rectangle or an equal-diameter circle for contact locations")
    return (f'(attr board_only exclude_from_pos_files exclude_from_bom)\n'
            f'{outline} (stroke (width 0.08) (type solid)) (fill no) (layer "F.Fab"))')


def survey_row(board, group, geometry):
    """Draw a row of observed centres, with no assertion of a land pattern."""
    ref = group["ref"]
    count = len(group["pads"])
    pitch = group["pitch_mm"]
    marker = group.get("marker_mm")
    relief = geometry.get("contact_relief_mm")
    if (group["id"] != f"study_contact_row_{count}" or count < 2 or
            group.get("location_only") is not True or group["angle"] not in (0, 90)
            or group["direction"] != 1 or any(k in group for k in ("pads_only", "bank_faces", "size_mm"))):
        raise ValueError(f"{ref}: use a drawing-only row numbered in physical order")
    if not all(type(v) in (int, float) and isfinite(v) and v > 0 for v in (pitch, marker, relief)) or marker >= pitch:
        raise ValueError(f"{ref}: check pitch, marker_mm and contact_relief_mm")
    signals = [s for g in connector_groups(board["interface"]) for s in g["signals"]]
    if any(not isinstance(s, str) or not s.strip() or signals.count(s) != 1 for s in group["signals"]):
        raise ValueError(f"{ref}: surveyed positions need distinct signal IDs. Use pin_names for shared legends")
    if not str(group.get("location_basis") or "").strip() or not any(
            c.get("item") and c["item"] == group.get("inventory_item") and c.get("status") == "unmatched"
            for c in board["components"]):
        raise ValueError(f"{ref}: describe the row evidence and link an unmatched inventory item")
    radius = marker / 2
    mod = ['(attr board_only exclude_from_pos_files exclude_from_bom)']
    pins, lines = [], []
    for i, (x, y) in enumerate(pad_positions(group)):
        if not (radius <= x <= board["breakout_pcb_width"] - radius and
                radius <= y <= board["breakout_pcb_height"] - radius):
            raise ValueError(f"{ref}.{i+1}: marker outside board")
        z = (-board["thickness_mm"]-relief-group.get("rear_offset_mm",0)
             if group.get("face") == "rear" else 0)
        geometry.setdefault("cylinders", []).append(
            [f"{ref}_{i+1}_location", "silver", x, y, z, radius, relief])
        offset = round(i * pitch, 6)
        mod.append(f'(fp_circle (center 0 {offset}) (end {radius} {offset}) '
                   '(stroke (width 0.08) (type solid)) (fill no) (layer "F.Fab"))')
        py = round(((count-1)/2-i)*2.54, 3)
        pins.append(("-5.08", str(py)))
        lines.append(f'(pin passive line (at -5.08 {py} 0) (length 3.81) '
                     '(name "Position" (effects (font (size 1.27 1.27)))) '
                     f'(number "{i+1}" (effects (font (size 1.27 1.27)))))')
    part = group["id"]
    half = round(count * 1.27, 3)
    symbol = (f'(symbol "{part}" (pin_names (offset 1.016) (hide yes)) '
              '(property "Reference" "J" (at 0 0 0) (effects (font (size 1.27 1.27)))) '
              '(property "Value" "Positions" (at 0 0 0) (effects (font (size 1.27 1.27)))) '
              f'(symbol "{part}_1_1" (rectangle (start -1.27 {half}) (end 1.27 {-half}) '
              '(stroke (width 0.254) (type default)) (fill (type background))) '
              + ' '.join(lines) + '))')
    return '\n'.join(mod), symbol, pins


def check_land_inventory(board, groups):
    if not any(g["family"] == "solder_land" for g in groups):
        return
    if not any(c.get("item") == "Solder lands" and c.get("status") == "unmatched"
               for c in board.get("components", [])):
        raise ValueError("Solder lands must be recorded as unmatched inventory "
                         "(components entry with item: Solder lands and status: unmatched)")
    if any(g.get("location_only") for g in groups if g["family"] == "solder_land"):
        if not board["interface"].get("land_location_note"):
            raise ValueError("Explain unknown copper dimensions in interface.land_location_note")


def contact_tiers(pin_counts):
    """Keep four symbols per line with room for references and values on A4."""
    heights = [max(pin_counts[i:i+4]) for i in range(0,len(pin_counts),4)]
    # A symbol's reference and value are 1.5 grid steps beyond each end.
    # Leave at least one full step between the two labels on successive tiers.
    gaps = [(a+b+1)//2+4 for a,b in zip(heights,heights[1:])]
    step = min(12,38//len(gaps))
    if step >= max(gaps) and heights[0] <= 14 and heights[-1] <= 8:
        return [round((22+i*step)*2.54,2) for i in range(len(heights))]
    first = 11+(heights[0]+4)//2
    spare = 66-(heights[-1]+4)//2-first-sum(gaps)
    if spare < 0:
        raise ValueError('Too many independent contacts for the A4 schematic')
    return [round(2.54*(first+sum(gaps[:i])+i*spare//len(gaps)),2)
            for i in range(len(heights))]


def build(board, target, catalog, share):
    from breakout_outline import for_board
    profile = for_board(board)
    spec = board['interface']
    groups = connector_groups(spec)
    check_land_inventory(board, groups)
    pin_rows = rows(spec)
    w,h = board['breakout_pcb_width'],board['breakout_pcb_height']
    geometry = display_geometry(board)
    libs=target/'libraries'; pretty=libs/(FAMILY+'.pretty'); pretty.mkdir(parents=True,exist_ok=True)
    symbols=[]; prepared=[]; codes=set()
    def uid(s): return str(uuid5(NAMESPACE_URL,board['id']+'/'+s))
    for group,row in zip(groups,pin_rows):
        part=group['id']; family=group['family']; pitch=group['pitch_mm']; angle=group['angle']
        if group.get("face","front") not in ("front","rear"):
            raise ValueError("Use front or rear for the connector face")
        if "rear_offset_mm" in group:
            offset = group["rear_offset_mm"]
            if (group.get("face") != "rear" or family != "contact_row" or
                    type(offset) not in (int,float) or not isfinite(offset) or offset <= 0):
                raise ValueError("Use a positive rear_offset_mm for surveyed rear rows only")
        if group.get("face") == "rear" and not group.get("location_only"):
            if (family != "header" or "row_spacing_mm" in group or group.get("bank_faces")
                    or not re.fullmatch(r'electronic_connector_header_2_54_mm_pitch_through_hole_\d+_pin',part)):
                raise ValueError("Rear bodies require a straight single-row 2.54 mm OOMP pin header")
        if family == "contact_row":
            body, symbol, pins = survey_row(board, group, geometry)
            if group.get("face") == "rear":
                body = body.replace("F.Fab","B.Fab")
            footprint = f'study_positions_{group["ref"]}'
            mod = f'(footprint "{footprint}" (layer "F.Cu") {body}\n)'
            (pretty/(footprint+'.kicad_mod')).write_text(mod, encoding='utf-8')
            if part not in codes:
                symbols.append(symbol)
                codes.add(part)
            prepared.append((group,row,mod,symbol,pins,footprint))
            continue
        if 'location_only' in group and (family != 'solder_land' or type(group['location_only']) is not bool):
            raise ValueError('location_only is a boolean for independent solder lands only')
        if family == 'solder_land':
            if part != 'study_solder_land' or len(row) != 1 or angle != 0 or group['direction'] != 1:
                raise ValueError('A solder land must be one independently located contact')
            size = group.get('size_mm')
            if not isinstance(size, list) or len(size) != 2 or any(type(v) not in (int, float) or not isfinite(v) or v <= 0 for v in size):
                raise ValueError('Solder land needs positive X and Y sizes')
            if group.get("location_only"):
                footprint = f'study_contact_location_{group["ref"]}'
                body = location_outline(group, geometry, w, h, board["thickness_mm"])
                if group.get("face") == "rear":
                    body = body.replace("F.Fab","B.Fab")
            else:
                footprint = f'study_solder_land_{len(prepared)}'
                body = (f'(attr smd)\n(pad "1" smd rect (at 0 0) (size {size[0]} {size[1]}) '
                        '(layers "F.Cu" "F.Paste" "F.Mask"))')
            mod = f'(footprint "{footprint}" (layer "F.Cu") {body}\n)'
            sym = ('(kicad_symbol_lib (version 20241209) (generator "oomp")\n'
                   '(symbol "study_solder_land" (pin_names (offset 1.016) (hide yes)) '
                   '(property "Reference" "J" (at 0 2.54 0) (effects (font (size 1.27 1.27)))) '
                   '(property "Value" "Solder land" (at 0 -2.54 0) (effects (font (size 1.27 1.27)))) '
                   '(symbol "study_solder_land_1_1" (rectangle (start -1.27 1.27) (end 1.27 -1.27) '
                   '(stroke (width 0.254) (type default)) (fill (type background))) '
                   '(pin passive line (at -5.08 0 0) (length 3.81) '
                   '(name "Pad" (effects (font (size 1.27 1.27)))) '
                   '(number "1" (effects (font (size 1.27 1.27)))))))\n)')
            (pretty/(footprint+'.kicad_mod')).write_text(mod, encoding='utf-8')
            if part not in codes:
                symbols.append(sym[sym.index('(symbol "'):sym.rindex(')')])
                codes.add(part)
            prepared.append((group,row,mod,sym,[('-5.08','0')],footprint))
            continue
        if family not in ('header','terminal_block') or not re.fullmatch(r'electronic_connector_'+family+r'_[a-z0-9_]+',part):
            raise ValueError('Invalid catalogue connector')
        if angle not in (0,90,180,270): raise ValueError('Unsupported connector rotation')
        src=catalog/part/'data/kicad'
        mod=(src/'machine_solder'/(part+'.kicad_mod')).read_text(encoding='utf-8')
        sym=(src/(part+'.kicad_sym')).read_text(encoding='utf-8')
        pads=re.findall(r'\(pad "(\d+)" thru_hole \w+ \(at ([-\d.]+) ([-\d.]+)\)',mod)
        pins=re.findall(r'\(pin passive line \(at ([-.\d]+) ([-.\d]+) 0\)',sym)
        if "row_spacing_mm" in group:
            records = re.findall(r'\(pin passive line \(at ([-.\d]+) ([-.\d]+) (0|180)\).*?\(number "(\d+)"',sym)
            if any(int(n)!=i+1 or int(rot)!=180*(i%2) for i,(_,_,rot,n) in enumerate(records)):
                raise ValueError("Unsupported dual header symbol numbering")
            pins = [(x,y) for x,y,_,_ in records]
        if len(pads)!=len(row) or len(pins)!=len(row): raise ValueError(f"{group['ref']}: pin count mismatch")
        for i,(num,px,py) in enumerate(pads):
            along,across=(px,py) if family=='terminal_block' else (py,px)
            row_count = 2 if "row_spacing_mm" in group else 1
            if (int(num)!=i+1 or abs(float(along)-pitch*(i//row_count))>0.001
                    or abs(float(across)-group.get("row_spacing_mm",0)*(i%row_count))>0.001):
                raise ValueError(f"{group['ref']}: footprint pitch or axis mismatch")
        if not any(c.get('oomp')==part and c.get('status')=='candidate' for c in board['components']):
            raise ValueError(f'{part}: connector must be an inventory candidate')
        model=re.search(r'\(model "\$\{KICAD\d+_3DMODEL_DIR\}/([^"]+)"',mod)
        if not model: raise ValueError('Missing native connector model')
        if part not in codes:
            model_path = share/'3dmodels'/model[1]
            omit_missing_model = (not model_path.exists() and all(
                g.get('pads_only') for g in groups if g['id'] == part))
            if omit_missing_model:
                # An explicitly omitted body cannot require an unavailable STEP.
                local = re.sub(r'(?m)^\s*\(model [^\n]+$', '', mod)
                if '(model ' in local:
                    raise ValueError('Unexpected model block in pads-only footprint')
            else:
                data=model_path.read_bytes()
                local=mod.replace(model[0], '(model "${KIPRJMOD}/libraries/'+part+'.step"')
            if not omit_missing_model and family=='terminal_block' and spec.get('body_rgb'):
                r,g,b=map(float,spec['body_rgb'])
                def tint(m):
                    red,green,blue=map(float,m.groups())
                    return f"COLOUR_RGB('',{r},{g},{b})".encode() if green>max(red,blue)+0.1 else m[0]
                data=re.sub(rb"COLOUR_RGB\('',([\d.]+),([\d.]+),([\d.]+)\)",tint,data)
            if not omit_missing_model:
                (libs/(part+'.step')).write_bytes(data)
            local='\n'.join(line for line in local.splitlines() if not ('"F.SilkS"' in line and line.strip().startswith(('(fp_line','(fp_text'))))
            (pretty/(part+'.kicad_mod')).write_text(local,encoding='utf-8')
            symbols.append(sym[sym.index('(symbol "'):sym.rindex(')')])
            codes.add(part)
        local=(pretty/(part+'.kicad_mod')).read_text(encoding='utf-8')
        footprint, local = bank_footprint(group, local)
        if footprint != part:
            (pretty/(footprint+'.kicad_mod')).write_text(local,encoding='utf-8')
        if group.get('pads_only'):
            # Retain the candidate land pattern without a misleading fitted body.
            local = re.sub(r'(?m)^\s*\(model [^\n]+$', '', local)
            if '(model ' in local:
                raise ValueError('Unexpected model block in pads-only footprint')
        prepared.append((group,row,local,sym,pins,footprint))
    (libs/'OOMP.kicad_sym').write_text('(kicad_symbol_lib (version 20241209) (generator "oomp")\n'+'\n'.join(symbols)+'\n)',encoding='utf-8')
    for kind,name,file in [('fp',FAMILY,pretty.name),('sym','OOMP','OOMP.kicad_sym')]:
        (target/(kind+'-lib-table')).write_text(f'({kind}_lib_table (version 7)\n (lib (name "{name}") (type "KiCad") (uri "${{KIPRJMOD}}/libraries/{file}") (options "") (descr "Local OOMP")))\n')
    ox,oy=100,80
    pcb=['(kicad_pcb (version 20260206) (generator "oomp")',f'(general (thickness {board["thickness_mm"]})) (paper "A4")',
         '(layers (0 "F.Cu" signal) (2 "B.Cu" signal) (5 "F.SilkS" user) (7 "B.SilkS" user) (1 "F.Mask" user) (3 "B.Mask" user) (25 "Edge.Cuts" user) (35 "F.Fab" user) (31 "F.CrtYd" user))',
         f'(setup (stackup (layer "F.SilkS" (type "Top Silk Screen") (color "White")) (layer "F.Mask" (type "Top Solder Mask") (color "{spec.get("mask","Green")}") (thickness 0.01)) (layer "F.Cu" (type "copper") (thickness 0.035)) (layer "dielectric 1" (type "core") (thickness {board["thickness_mm"]-0.09:.4f})) (layer "B.Cu" (type "copper") (thickness 0.035)) (layer "B.Mask" (type "Bottom Solder Mask") (color "{spec.get("mask","Green")}") (thickness 0.01)) (layer "B.SilkS" (type "Bottom Silk Screen") (color "White"))))',
         f'(gr_rect (start {ox} {oy}) (end {ox+w} {oy+h}) (stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))']
    if any(g.get("face")=="rear" for g in groups):
        pcb[2] = pcb[2][:-1]+' (33 "B.Fab" user) (29 "B.CrtYd" user))'
    if profile:
        pcb[-1:] = profile.kicad(ox, oy)
    if any(geometry.get(k) for k in ("boxes","rotated_boxes","cylinders","segment_windows","matrix_windows","ribs","shafts")):
        from breakout_envelopes import write_step
        write_step(geometry,libs/'envelopes.step')
        pcb.append(f'(footprint "Clearance" (layer "F.Cu") (at {ox} {oy}) (property "Reference" "G1" (at 0 0) (layer "F.Fab") (hide yes)) (attr board_only exclude_from_pos_files exclude_from_bom) (model "${{KIPRJMOD}}/libraries/envelopes.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0))))')
    for x,y in board['mounting_holes']:
        pcb.append(f'(gr_circle (center {ox+w/2+x} {oy+h/2-y}) (end {ox+w/2+x+board["hole_diameter_mm"]/2} {oy+h/2-y}) (stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))')
    root=uid('sheet')
    libsyms=' '.join(s.replace('(symbol "','(symbol "OOMP:',1) for s in symbols)
    sch=[f'(kicad_sch (version 20250114) (generator "oomp") (uuid "{root}") (paper "A4")', '(title_block (title "Connector interface only") (comment 1 "Unverified reference | No internal circuit"))',f'(lib_symbols {libsyms})']
    from breakout_checks import provisional_label
    if provisional_label(board):
        warning = provisional_label(board)
        pcb.insert(2, f'(title_block (title "Interface study") (comment 1 "{warning}"))')
        sch[1] = sch[1][:-1] + f' (comment 2 "{warning}"))'
    matches=[]
    for j,(group,row,mod,sym,pins,footprint) in enumerate(prepared):
        ref=group['ref']; part=group['id']; angle=group['angle']; x,y=group['pad1_mm']; pitch=group['pitch_mm']; family=group['family']
        if any(not (0 < px < w and 0 < py < h) for px,py in pad_positions(group)):
            raise ValueError(f'{ref}: row outside board')
        x+=ox; y+=oy
        by_pad={p.pad:p for p in row}
        fp=mod[mod.index('(attr '):mod.rindex(')')]
        rear_header = family=="header" and group.get("face")=="rear"
        if rear_header:
            # KiCad mirrors local Y on the back. Rotate a straight header
            # another half turn to keep the specified front-view pad order.
            angle = (angle+180)%360
            fp = re.sub(r'(?m)^\s*\(fp_text [^\n]+$', '', fp)
            if re.search(r'\(fp_(?!line|rect)',fp):
                raise ValueError("Unsupported rear header graphics")
            fp = re.sub(r'(\((?:at|start|end) [-.\d]+ )([-.\d]+)(?=\))',
                        lambda m: m[1]+str(-float(m[2])), fp)
            fp = fp.replace('"F.Fab"', '"B.Fab"').replace('"F.CrtYd"', '"B.CrtYd"')
        fp=re.sub(r'(\(pad "(\d+)" [^\n]+)\)',lambda m:m[1]+' (net "/'+by_pad[int(m[2])].signal+'"))',fp)
        fp=re.sub(r'(\(pad "\d+" thru_hole \w+ \(at [-\d.]+ [-\d.]+)\)',lambda m:f'{m[1]} {angle})',fp)
        location = group.get("location_only", False)
        link = f'(path "/{uid(ref)}") (sheetname "/") (sheetfile "working.kicad_sch")'
        if family == "contact_row":
            link = ' '.join(f'(property "Contact {p.pad}" "{p.signal}" (at 0 {round((p.pad-1)*pitch,6)} 0) '
                            '(layer "F.Fab") (hide yes) (effects (font (size 0.22 0.22) (thickness 0.035))))'
                            for p in row)
        elif location:
            justify = ' (justify mirror)' if group.get("face")=="rear" else ''
            link = (f'(property "Contact 1" "{row[0].signal}" (at 0 0 0) (layer "F.Fab") '
                    f'(effects (font (size 0.22 0.22) (thickness 0.035)){justify}))')
        if group.get("face")=="rear":
            link = link.replace("F.Fab","B.Fab")
        pcb.append(f'(footprint "{FAMILY}:{footprint}" (layer "F.Cu") (uuid "{uid("fp"+ref)}") (at {x} {y} {angle}) (property "Reference" "{ref}" (at 0 0 0) (layer "F.SilkS") (hide yes)) (property "Value" "{family}" (at 0 0 0) (layer "F.Fab") (hide yes)) {link} {fp})')
        if rear_header:
            pcb[-1] = pcb[-1].replace('(layer "F.', '(layer "B.')
        if len(prepared) > 12 and all(g.get('location_only') for g, *_ in prepared):
            # Keep independent contacts on-grid and above the A4 title block.
            tiers = contact_tiers([len(entry[1]) for entry in prepared])
            sx,sy=76.2+38.1*(j%4),tiers[j//4]
        elif 6 <= len(prepared) <= 8 and max(len(entry[1]) for entry in prepared)>12:
            # Two tiers of long single-row symbols need more than 15 grid steps.
            # Reserve the A4 title block below the second tier.
            if max(len(entry[1]) for entry in prepared)>24:
                raise ValueError("Long connector banks exceed the two-tier A4 layout")
            sx,sy=76.2+38.1*(j%4),57.15+73.66*(j//4)
        elif len(prepared) > 5:
            sx,sy=76.2+38.1*(j%4),80.01+38.1*(j//4)
        else:
            sx,sy=76.2+38.1*j,99.06
        n=len(row)
        fitted = 'no' if location else 'yes'
        sch.append(f'(symbol (lib_id "OOMP:{part}") (at {sx} {sy} 0) (unit 1) (in_bom {fitted}) (on_board {fitted}) (uuid "{uid(ref)}")')
        value = 'Contact location' if location else family
        assignment = '' if location else FAMILY+':'+footprint
        for key,val,dy in [('Reference',ref,-(n/2+1.5)*2.54),('Value',value,(n/2+1.5)*2.54),('Footprint',assignment,0)]:
            hide='(hide yes)' if not dy else ''
            sch.append(f'(property "{key}" "{val}" (at {sx} {sy+dy} 0) {hide} (effects (font (size 1.27 1.27))))')
        for p in row: sch.append(f'(pin "{p.pad}" (uuid "{uid(ref+":"+str(p.pad))}"))')
        sch.append(f'(instances (project "working" (path "/{root}" (reference "{ref}") (unit 1)))))')
        for i,(px,py) in enumerate(pins):
            pin=by_pad[i+1]; xx=float(px)+sx; yy=sy-float(py)
            if "row_spacing_mm" in group:
                side = "left" if i%2 else "right"
                sch.append(f'(label "{pin.signal}" (at {xx:.4f} {yy:.4f} {0 if i%2 else 180}) (effects (font (size 1.27 1.27)) (justify {side} bottom)))')
                continue
            sch.append(f'(label "{pin.signal}" (at {xx:.4f} {yy:.4f} 180) (effects (font (size 1.27 1.27)) (justify right bottom)))')
            sch.append(f'(text "Pin {pin.number}" (at {sx+5.08:.4f} {yy:.4f} 0) (effects (font (size 1.1 1.1)) (justify left)))')
        if family in ('solder_land', 'contact_row'):
            scope = 'contact location only' if location else 'generated land pattern'
            matches.append(dict(reference=ref,oomp_id=None,footprint=FAMILY+':'+footprint,proposed_oomp_id=None,accepted=False,status='unmatched',scope=scope,board_pins=[p.number for p in row]))
        else:
            matches.append(dict(reference=ref,oomp_id=None,footprint=FAMILY+':'+footprint,proposed_oomp_id=part,accepted=False,status='candidate',board_pins=[p.number for p in row]))
    pcb.append(')'); sch+=['(sheet_instances (path "/" (page "1")))',')']
    for ext,data in [('pcb',pcb),('sch',sch),('pro',['{}'])]: (target/('working.kicad_'+ext)).write_text('\n'.join(data)+'\n',encoding='utf-8')
    (target/'matches.json').write_text(json.dumps(matches,indent=2),encoding='utf-8')
