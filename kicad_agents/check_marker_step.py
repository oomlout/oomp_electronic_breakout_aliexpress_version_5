"""Inspect mixed STEP solids with markers and optional straight OOMP strips."""
import argparse
from math import dist, pi
from pathlib import Path
import re
import sys

import yaml

from breakout_mixed import connector_groups, display_geometry, pad_positions
from kicad_agents.hobby_catalogue import EvidenceLoader
from part_details import SOURCE, definition_id

ROOT = Path(__file__).resolve().parents[1]


def drill_walls(shape, *, axis="z"):
    """Read cylindrical walls normal to the PCB or through a vertical tab."""
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    from OCP.GeomAbs import GeomAbs_Cylinder
    from OCP.TopAbs import TopAbs_FACE
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS
    walls = set()
    explorer = TopExp_Explorer(shape, TopAbs_FACE)
    while explorer.More():
        surface = BRepAdaptor_Surface(TopoDS.Face_s(explorer.Current()))
        if surface.GetType() == GeomAbs_Cylinder:
            cylinder = surface.Cylinder()
            direction = cylinder.Axis().Direction()
            i,j,k = {"z":(1,2,3),"y":(1,3,2),"x":(2,3,1)}[axis]
            if abs(direction.Coord(k)) > .999999:
                centre = cylinder.Location()
                a,b = surface.FirstVParameter(), surface.LastVParameter()
                ends = (surface.Value(0,a), surface.Value(0,b))
                span = sorted(p.Coord(k) for p in ends)
                walls.add(tuple(round(v,5) for v in (centre.Coord(i), centre.Coord(j), cylinder.Radius()*2, *span)))
        explorer.Next()
    return walls



def check_tab_bores(geometry, bounds, walls):
    """Test tab position independently of the solid volume and extents."""
    from breakout_envelopes import tab_bores
    for name,(radius,z,axis) in tab_bores(geometry).items():
        _,_,x,y,base,w,d,h = next(b for b in geometry["boxes"] if b[0]==name)
        cx, cy = bounds[0]+x, bounds[4]-y
        for (u,v,bottom,p,q,top), candidates in walls[axis]:
            if dist((u,v,p,q,top-bottom),(cx-w/2,cy-d/2,cx+w/2,cy+d/2,h))<.002:
                expected = (cx, bottom+z-base, 2*radius, cy-d/2, cy+d/2)
                if axis=="x":
                    expected = (cy, bottom+z-base, 2*radius, cx-w/2, cx+w/2)
                if any(dist(a,expected)<.002 for a in candidates):
                    break
        else:
            raise ValueError(f"Check {name} transverse STEP bore")


def edge_reliefs(board):
    """Find inward semicircles opening on a straight side of the board bounds."""
    from breakout_outline import loop
    outer = (board.get("breakout_outline") or {}).get("outer")
    if not isinstance(outer, list):
        return
    size = (board["breakout_pcb_width"], board["breakout_pcb_height"])
    for edge in loop(outer).edges:
        if edge[0] != "arc":
            continue
        _, a, via, b = edge
        centre = tuple((u+v)/2 for u,v in zip(a,b))
        diameter = dist(a,b)
        if abs(2*dist(centre,via)-diameter) > .00001:
            continue
        for axis, limit in enumerate(size):
            if (a[axis] == b[axis] and a[axis] in (0,limit)
                    and 0 < via[axis] < limit):
                yield (*centre,diameter)
                break


def check_bores(board, bounds, walls):
    """Use the STEP frame, not the KiCad placement offset, to locate each bore."""
    x0,y0,z0,x1,y1,z1 = bounds
    remaining = set(walls)
    for i,(x,y) in enumerate(board.get("mounting_holes", []), 1):
        expected = ((x1+x0)/2+x, (y1+y0)/2+y, board["hole_diameter_mm"], z0, z1)
        wall = next((w for w in remaining if dist(w, expected) < .002), None)
        if wall is None:
            raise ValueError(f"Check STEP mounting bore H{i} position, diameter and depth")
        remaining.remove(wall)
    for i, cut in enumerate((board.get("breakout_outline") or {}).get("cutouts", []), 1):
        if not isinstance(cut, dict) or set(cut) != {"center", "diameter"}:
            continue
        x,y = cut["center"]
        expected = (x0+x, y1-y, cut["diameter"], z0, z1)
        wall = next((w for w in remaining if dist(w, expected) < .002), None)
        if wall is None:
            raise ValueError(f"Check STEP cutout C{i} position, diameter and depth")
        remaining.remove(wall)
    for i,(x,y,diameter) in enumerate(edge_reliefs(board), 1):
        expected = (x0+x, y1-y, diameter, z0, z1)
        wall = next((w for w in remaining if dist(w, expected) < .002), None)
        if wall is None:
            raise ValueError(f"Check STEP edge relief {i} position, diameter and depth")
        remaining.remove(wall)
    if "interface" in board:
        for group in header_groups(board):
            for pad,(x,y) in zip(group["pads"],pad_positions(group),strict=True):
                expected = (x0+x,y1-y,1,z0,z1)
                wall = next((w for w in remaining if dist(w,expected)<.002),None)
                if wall is None:
                    raise ValueError(f"Check {group['ref']}.{pad} STEP header bore")
                remaining.remove(wall)


def read_solids(path, *, bore_board=None, core_bounds=None):
    sys.path.append(str(ROOT / "build/cadlib"))
    from OCP.Bnd import Bnd_Box
    from OCP.BRepBndLib import BRepBndLib
    from OCP.BRepCheck import BRepCheck_Analyzer
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer

    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone or not reader.TransferRoots():
        raise ValueError(f"Cannot read {path.name}")
    shape = reader.OneShape()
    if not BRepCheck_Analyzer(shape).IsValid():
        raise ValueError(f"Invalid STEP topology in {path.name}")
    explorer = TopExp_Explorer(shape, TopAbs_SOLID)
    solids = []
    geometry = (bore_board or {}).get("study_geometry", {})
    tabs = core_bounds is not None and geometry.get("tab_bores")
    transverse = {}
    if tabs:
        from breakout_envelopes import tab_bores
        transverse = {axis:[] for _,_,axis in tab_bores(geometry).values()}
    inspect_drills = bore_board and (bore_board.get("mounting_holes") or
                                    (bore_board.get("breakout_outline") or {}).get("cutouts") or
                                    any(edge_reliefs(bore_board)) or
                                    ("interface" in bore_board and any(header_groups(bore_board))))
    while explorer.More():
        box, props = Bnd_Box(), GProp_GProps()
        BRepBndLib.AddOptimal_s(explorer.Current(), box, False, False)
        BRepGProp.VolumeProperties_s(explorer.Current(), props)
        solids.append((box.Get(), props.Mass()))
        for axis, candidates in transverse.items():
            candidates.append((box.Get(), drill_walls(explorer.Current(),axis=axis)))
        if inspect_drills and (core_bounds is None or dist(box.Get(), core_bounds)<.002):
            check_bores(bore_board, box.Get(), drill_walls(explorer.Current()))
        explorer.Next()
    if tabs:
        check_tab_bores(geometry,core_bounds,transverse)
    return solids


def header_groups(board):
    """Recognise only the single-row 2.54 mm footprint checked below."""
    for g in connector_groups(board["interface"]):
        if g.get("location_only"):
            continue
        n = len(g["pads"])
        if (g["family"] != "header" or "row_spacing_mm" in g or g["pitch_mm"] != 2.54
                or g["id"] != f"electronic_connector_header_2_54_mm_pitch_through_hole_{n}_pin"):
            raise ValueError("Requires drawing-only contacts or standard straight 2.54 mm headers")
        yield g


def check_strip(g, bounds, take, library):
    """Match each plated barrel and both annuli, then the optional native STEP."""
    x0,_,z0,_,y1,z1 = bounds
    points = pad_positions(g)
    for pad, (x,y) in zip(g["pads"], points, strict=True):
        cx,cy = x0+x,y1-y
        # KiCad exports 25 micron plating into the 1 mm drill and 40 micron
        # pad faces. The rectangular pin-one land has a distinct solid volume.
        land = (1.7**2 if pad == 1 else pi*.85**2) - pi*.475**2
        for start,end,width,area in [(z0-.04,z0,1.7,land), (z1,z1+.04,1.7,land),
                                     (z0-.04,z1+.04,1,pi*(.5**2-.475**2))]:
            expected = (cx-width/2,cy-width/2,start,cx+width/2,cy+width/2,end)
            take(f"{g['ref']}.{pad} copper",
                 lambda box, mass: dist(box,expected)<.002 and abs(mass-area*(end-start))<.001)
    if g.get("pads_only"):
        return
    (source, volume), = read_solids(library/(g["id"]+".step"))
    a,b,c,d,e,f = source
    if dist((a,b,d,e),(-1.27,1.27-2.54*len(points),1.27,1.27)) > .002:
        raise ValueError("Check header STEP origin and pitch")
    xs,ys = zip(*points)
    rear = g.get("face") == "rear"
    def placed(box,mass):
        u,v,start,p,q,end = box
        offset = z0-f-start if rear else start-c-z1
        return (dist((u,v,p,q),(x0+min(xs)-1.27,y1-max(ys)-1.27,
                                 x0+max(xs)+1.27,y1-min(ys)+1.27))<.002
                and abs(end-start-(f-c))<.002 and -.002 <= offset <= .092
                and abs(volume-mass)<.005)
    take(g["ref"]+" fitted header",placed)


def check(board, bare, assembly, *, library=None):
    if len(bare) != 1 or bare[0][1] <= 0:
        raise ValueError("Expected a single board core")
    bounds, volume = bare[0]
    x0,y0,z0,x1,y1,z1 = bounds
    if dist((x1-x0, y1-y0), (board["breakout_pcb_width"], board["breakout_pcb_height"])) > .002:
        raise ValueError("STEP bounds differ from the bare PCB")
    geometry = display_geometry(board)
    strips = list(header_groups(board))
    if strips and library is None:
        raise ValueError("Check straight header solids against the exported OOMP library")
    pad_drills = sum(len(g["pads"]) for g in strips)*pi*.5**2
    allowance = board["thickness_mm"] - (z1-z0)
    if allowance < -.002:
        raise ValueError("STEP core thicker than the defined stackup")
    if board.get("breakout_outline") or board.get("corner_radius_mm"):
        from breakout_outline import for_board
        region = for_board(board).region
        drills = len(board["mounting_holes"]) * pi * (board.get("hole_diameter_mm",0)/2)**2 + pad_drills
        # Use the exported core thickness, excluding mask. Allow for sampled
        # arc sag and STEP rounding over the full routed perimeter.
        if z1 <= z0 or abs(volume/(z1-z0) - (region.area-drills)) > .002*region.length:
            raise ValueError("STEP core area differs from the routed outline, cutouts and bores")
    elif board.get("mounting_holes") or strips:
        area = ((x1-x0)*(y1-y0)-len(board.get("mounting_holes",[]))*pi*
                (board.get("hole_diameter_mm",0)/2)**2-pad_drills)
        if z1 <= z0 or abs(volume/(z1-z0)-area) > .004*((x1-x0)+(y1-y0)):
            raise ValueError("STEP core area differs from rectangular board with bores")
    if geometry.get("ribs") or geometry.get("segment_windows"):
        raise ValueError("Inspect shaft ribs and segment windows separately")
    remaining = list(assembly)
    def take(name, rule):
        for i, (box, mass) in enumerate(remaining):
            if rule(box, mass):
                remaining.pop(i)
                return
        raise ValueError(f"STEP geometry mismatch at {name}")
    take("core", lambda box, mass: dist(bounds,box)<.002 and abs(volume-mass)<.005)
    from breakout_envelopes import matrix_windows, rotated_boxes, tab_bores

    def body(name, x, y, z, width, depth, height, volume):
        # Reject solids wholly inside a plain rectangular outline which
        # enter the laminate away from drilled holes. Routed openings and
        # projections across an edge need separate inspection.
        w,h = x1-x0,y1-y0
        if (not board.get("breakout_outline") and not board.get("corner_radius_mm")
                and width/2 < x < w-width/2 and depth/2 < y < h-depth/2
                and z < -.002 and z+height > -board["thickness_mm"]+.002):
            holes = [(w/2+u,h/2-v,board["hole_diameter_mm"]/2)
                     for u,v in board.get("mounting_holes",[])]
            holes.extend((u,v,.5) for g in strips for u,v in pad_positions(g))
            if not any(dist((x,y),(u,v))<=r for u,v,r in holes):
                raise ValueError(f"{name} enters the PCB stack")
        xy = (x0+x-width/2, y1-y-depth/2, x0+x+width/2, y1-y+depth/2)
        def matches(box, mass):
            u, v, start, p, q, end = box
            return (dist((u,v,p,q),xy)<.002 and abs(end-start-height)<.002
                    and -.002 <= start-z1-z <= allowance+.002 and abs(mass-volume)<.005)
        take(name, matches)

    holes = tab_bores(geometry)
    for name, _, x, y, z, w, d, h in geometry.get("boxes", []):
        radius, _, axis = holes.get(name,(0,0,"y"))
        body(name, x, y, z, w, d, h, w*d*h-pi*radius**2*(w if axis=="x" else d))
    for name, _, x, y, z, w, d, h, c, s in rotated_boxes(geometry):
        body(name, x, y, z, abs(c)*w+abs(s)*d, abs(s)*w+abs(c)*d, h, w*d*h)
    for name, _, x, y, z, r, h in [*geometry.get("cylinders", []), *matrix_windows(geometry)]:
        body(name, x, y, z, 2*r, 2*r, h, pi*r*r*h)
    for name, _, x, y, z, r, length in geometry.get("shafts", []):
        body(name, x, y-length/2, z-r, 2*r, length, 2*r, pi*r*r*length)
    for group in strips:
        check_strip(group,bounds,take,library)
    markers = len(remaining)
    for group in connector_groups(board["interface"]):
        if not group.get("location_only"):
            continue  # Checked above by header_groups and check_strip.
        relief = geometry["contact_relief_mm"]
        diameter = group.get("marker_mm")
        w,h = (diameter,diameter) if diameter else group["size_mm"]
        area = pi*w*h/4 if diameter or group.get("outline")=="circle" else w*h
        rear = group.get("face")=="rear"
        for pad,(x,y) in zip(group["pads"],pad_positions(group)):
            xy = (x0+x-w/2, y1-y-h/2, x0+x+w/2, y1-y+h/2)
            def matches(box, mass):
                u,v,z,p,q,end = box
                gap = z0-end-group.get("rear_offset_mm",0) if rear else z-z1
                return (dist((u,v,p,q),xy)<.002 and abs(end-z-relief)<.002
                        and -.002 <= gap <= allowance+.002
                        and abs(mass-area*relief)<.001)
            take(f"{group['ref']}.{pad}", matches)
    if remaining:
        raise ValueError("Unexpected solids in the interface export")
    return markers, z1-z0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("identity")
    key = parser.parse_args().identity
    if not re.fullmatch("electronic_breakout_[a-z0-9_]+",key):
        parser.error("Use one breakout ID")
    board = yaml.load((ROOT / SOURCE / key / "working.yaml").read_bytes(), Loader=EvidenceLoader)
    if definition_id(board)!=key or board["interface"]["kind"]!="mixed":
        parser.error("Check definition ID and mixed interface")
    path = ROOT / "parts" / key / "oomp_normalized/oomp"
    bare = read_solids(path/"bare.step", bore_board=board)
    assembly = read_solids(path/"interface.step", bore_board=board,
                           core_bounds=bare[0][0] if bare else None)
    count, core = check(board, bare, assembly, library=path/"libraries")
    for group in header_groups(board):
        print(group["ref"],len(group["pads"]),"plated positions checked.",
              "Pads only." if group.get("pads_only") else "Fitted STEP checked against local library.")
    if board.get("mounting_holes"):
        print(f"{len(board['mounting_holes'])} mounting bores checked in both STEP cores.")
    circles = sum(isinstance(c, dict) and "diameter" in c
                  for c in (board.get("breakout_outline") or {}).get("cutouts", []))
    if circles:
        print(f"{circles} circular cutouts checked in both STEP cores.")
    reliefs = len(list(edge_reliefs(board)))
    if reliefs:
        print(f"{reliefs} semicircular edge walls checked in both STEP cores.")
    if board.get("study_geometry",{}).get("tab_bores"):
        print("Checked tab opening positions, diameters and depths in assembly STEP.")
    print(f"STEP core {core:g} mm. {count} markers checked by face, position, dimensions and volume.")


if __name__ == "__main__":
    main()
