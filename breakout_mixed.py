"""Build mixed connector interfaces from explicit physical rows."""
import json
import re
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL
from breakout_interface import Pin, FAMILY


def rows(spec):
    result = []
    count = 0
    seen = set()
    for group in spec['connectors']:
        ref, labels, pads = group['ref'], group['signals'], group['pads']
        if not re.fullmatch(r'J[1-9][0-9]*', ref) or ref in seen:
            raise ValueError('Connector references must be unique J numbers')
        seen.add(ref)
        if not labels or sorted(pads) != list(range(1, len(labels)+1)):
            raise ValueError(f'{ref}: pad order must be a permutation of 1..N')
        expected = list(range(1, len(labels)+1))
        if group['direction'] == -1:
            expected.reverse()
        if pads != expected:
            raise ValueError(f'{ref}: physical order disagrees with pad direction')
        row = [Pin(count+i, ref, p, s) for i,(s,p) in enumerate(zip(labels,pads),1)]
        count += len(row)
        result.append(row)
    if not result:
        raise ValueError('At least one connector is required')
    return tuple(result)


def build(board, target, catalog, share):
    spec = board['interface']
    groups = spec['connectors']
    pin_rows = rows(spec)
    w,h = board['breakout_pcb_width'],board['breakout_pcb_height']
    libs=target/'libraries'; pretty=libs/(FAMILY+'.pretty'); pretty.mkdir(parents=True,exist_ok=True)
    symbols=[]; prepared=[]; codes=set()
    def uid(s): return str(uuid5(NAMESPACE_URL,board['id']+'/'+s))
    for group,row in zip(groups,pin_rows):
        part=group['id']; family=group['family']; pitch=group['pitch_mm']; angle=group['angle']
        if family not in ('header','terminal_block') or not re.fullmatch(r'electronic_connector_'+family+r'_[a-z0-9_]+',part):
            raise ValueError('Invalid catalogue connector')
        if angle not in (0,90,180,270): raise ValueError('Unsupported connector rotation')
        src=catalog/part/'data/kicad'
        mod=(src/'machine_solder'/(part+'.kicad_mod')).read_text(encoding='utf-8')
        sym=(src/(part+'.kicad_sym')).read_text(encoding='utf-8')
        pads=re.findall(r'\(pad "(\d+)" thru_hole \w+ \(at ([-\d.]+) ([-\d.]+)\)',mod)
        pins=re.findall(r'\(pin passive line \(at ([-.\d]+) ([-.\d]+) 0\)',sym)
        if len(pads)!=len(row) or len(pins)!=len(row): raise ValueError(f"{group['ref']}: pin count mismatch")
        for i,(num,px,py) in enumerate(pads):
            along,across=(px,py) if family=='terminal_block' else (py,px)
            if int(num)!=i+1 or abs(float(along)-pitch*i)>0.001 or abs(float(across))>0.001:
                raise ValueError(f"{group['ref']}: footprint pitch or axis mismatch")
        if not any(c.get('oomp')==part and c.get('status')=='candidate' for c in board['components']):
            raise ValueError(f'{part}: connector must be an inventory candidate')
        model=re.search(r'\(model "\$\{KICAD\d+_3DMODEL_DIR\}/([^"]+)"',mod)
        if not model: raise ValueError('Missing native connector model')
        if part not in codes:
            data=(share/'3dmodels'/model[1]).read_bytes()
            if family=='terminal_block' and spec.get('body_rgb'):
                r,g,b=map(float,spec['body_rgb'])
                def tint(m):
                    red,green,blue=map(float,m.groups())
                    return f"COLOUR_RGB('',{r},{g},{b})".encode() if green>max(red,blue)+0.1 else m[0]
                data=re.sub(rb"COLOUR_RGB\('',([\d.]+),([\d.]+),([\d.]+)\)",tint,data)
            (libs/(part+'.step')).write_bytes(data)
            local=mod.replace(model[0], '(model "${KIPRJMOD}/libraries/'+part+'.step"')
            local='\n'.join(line for line in local.splitlines() if not ('"F.SilkS"' in line and line.strip().startswith(('(fp_line','(fp_text'))))
            (pretty/(part+'.kicad_mod')).write_text(local,encoding='utf-8')
            symbols.append(sym[sym.index('(symbol "'):sym.rindex(')')])
            codes.add(part)
        local=(pretty/(part+'.kicad_mod')).read_text(encoding='utf-8')
        prepared.append((group,row,local,sym,pins))
    (libs/'OOMP.kicad_sym').write_text('(kicad_symbol_lib (version 20241209) (generator "oomp")\n'+'\n'.join(symbols)+'\n)',encoding='utf-8')
    for kind,name,file in [('fp',FAMILY,pretty.name),('sym','OOMP','OOMP.kicad_sym')]:
        (target/(kind+'-lib-table')).write_text(f'({kind}_lib_table (version 7)\n (lib (name "{name}") (type "KiCad") (uri "${{KIPRJMOD}}/libraries/{file}") (options "") (descr "Local OOMP")))\n')
    ox,oy=100,80
    pcb=['(kicad_pcb (version 20260206) (generator "oomp")',f'(general (thickness {board["thickness_mm"]})) (paper "A4")',
         '(layers (0 "F.Cu" signal) (2 "B.Cu" signal) (5 "F.SilkS" user) (7 "B.SilkS" user) (1 "F.Mask" user) (3 "B.Mask" user) (25 "Edge.Cuts" user) (35 "F.Fab" user) (31 "F.CrtYd" user))',
         f'(setup (stackup (layer "F.SilkS" (type "Top Silk Screen") (color "White")) (layer "F.Mask" (type "Top Solder Mask") (color "{spec.get("mask","Green")}") (thickness 0.01)) (layer "F.Cu" (type "copper") (thickness 0.035)) (layer "dielectric 1" (type "core") (thickness {board["thickness_mm"]-0.09:.4f})) (layer "B.Cu" (type "copper") (thickness 0.035)) (layer "B.Mask" (type "Bottom Solder Mask") (color "{spec.get("mask","Green")}") (thickness 0.01)) (layer "B.SilkS" (type "Bottom Silk Screen") (color "White"))))',
         f'(gr_rect (start {ox} {oy}) (end {ox+w} {oy+h}) (stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))']
    if board.get('study_geometry'):
        from breakout_envelopes import write_step
        write_step(board['study_geometry'],libs/'envelopes.step')
        pcb.append(f'(footprint "Clearance" (layer "F.Cu") (at {ox} {oy}) (property "Reference" "G1" (at 0 0) (layer "F.Fab") (hide yes)) (attr board_only exclude_from_pos_files exclude_from_bom) (model "${{KIPRJMOD}}/libraries/envelopes.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0))))')
    for x,y in board['mounting_holes']:
        pcb.append(f'(gr_circle (center {ox+w/2+x} {oy+h/2-y}) (end {ox+w/2+x+board["hole_diameter_mm"]/2} {oy+h/2-y}) (stroke (width 0.05) (type default)) (fill no) (layer "Edge.Cuts"))')
    root=uid('sheet')
    libsyms=' '.join(s.replace('(symbol "','(symbol "OOMP:',1) for s in symbols)
    sch=[f'(kicad_sch (version 20250114) (generator "oomp") (uuid "{root}") (paper "A4")', '(title_block (title "Connector interface only") (comment 1 "Unverified reference | No internal circuit"))',f'(lib_symbols {libsyms})']
    matches=[]
    for j,(group,row,mod,sym,pins) in enumerate(prepared):
        ref=group['ref']; part=group['id']; angle=group['angle']; x,y=group['pad1_mm']; pitch=group['pitch_mm']; family=group['family']
        if not (0<x<w and 0<y<h): raise ValueError(f'{ref}: pad 1 outside board')
        # Validate every pad from the physical row, independent of local numbering.
        direction=group['direction']
        if direction not in (-1,1) or not 0<x+direction*(len(row)-1)*pitch<w: raise ValueError(f'{ref}: row outside board')
        if (family,angle,direction) not in [('terminal_block',180,-1),('terminal_block',0,1),('header',90,1),('header',270,-1)]: raise ValueError(f'{ref}: angle and direction disagree')
        x+=ox; y+=oy
        by_pad={p.pad:p for p in row}
        fp=mod[mod.index('(attr '):mod.rindex(')')]
        fp=re.sub(r'(\(pad "(\d+)" [^\n]+)\)',lambda m:m[1]+' (net "/'+by_pad[int(m[2])].signal+'"))',fp)
        fp=re.sub(r'(\(at 0 [\d.]+)\)',lambda m:f'{m[1]} {angle})',fp)
        pcb.append(f'(footprint "{FAMILY}:{part}" (layer "F.Cu") (uuid "{uid("fp"+ref)}") (at {x} {y} {angle}) (property "Reference" "{ref}" (at 0 0 0) (layer "F.SilkS") (hide yes)) (property "Value" "{family}" (at 0 0 0) (layer "F.Fab") (hide yes)) (path "/{uid(ref)}") (sheetname "/") (sheetfile "working.kicad_sch") {fp})')
        if len(prepared) > 5:
            sx,sy=76.2+38.1*(j%4),80.01+38.1*(j//4)
        else:
            sx,sy=76.2+38.1*j,99.06
        n=len(row)
        sch.append(f'(symbol (lib_id "OOMP:{part}") (at {sx} {sy} 0) (unit 1) (in_bom yes) (on_board yes) (uuid "{uid(ref)}")')
        for key,val,dy in [('Reference',ref,-(n/2+1.5)*2.54),('Value',family,(n/2+1.5)*2.54),('Footprint',FAMILY+':'+part,0)]:
            hide='(hide yes)' if not dy else ''
            sch.append(f'(property "{key}" "{val}" (at {sx} {sy+dy} 0) {hide} (effects (font (size 1.27 1.27))))')
        for p in row: sch.append(f'(pin "{p.pad}" (uuid "{uid(ref+":"+str(p.pad))}"))')
        sch.append(f'(instances (project "working" (path "/{root}" (reference "{ref}") (unit 1)))))')
        for i,(px,py) in enumerate(pins):
            pin=by_pad[i+1]; xx=float(px)+sx; yy=sy-float(py)
            sch.append(f'(label "{pin.signal}" (at {xx:.4f} {yy:.4f} 180) (effects (font (size 1.27 1.27)) (justify right bottom)))')
            sch.append(f'(text "Pin {pin.number}" (at {sx+5.08:.4f} {yy:.4f} 0) (effects (font (size 1.1 1.1)) (justify left)))')
        matches.append(dict(reference=ref,oomp_id=None,footprint=FAMILY+':'+part,proposed_oomp_id=part,accepted=False,status='candidate',board_pins=[p.number for p in row]))
    pcb.append(')'); sch+=['(sheet_instances (path "/" (page "1")))',')']
    for ext,data in [('pcb',pcb),('sch',sch),('pro',['{}'])]: (target/('working.kicad_'+ext)).write_text('\n'.join(data)+'\n',encoding='utf-8')
    (target/'matches.json').write_text(json.dumps(matches,indent=2),encoding='utf-8')
