"""Inspect exported mixed drawing-only STEP solids. Read-only, optional cadquery-ocp."""
import argparse
from math import dist, pi
from pathlib import Path
import re
import sys

import yaml

from breakout_mixed import connector_groups, pad_positions
from kicad_agents.hobby_catalogue import EvidenceLoader
from part_details import SOURCE, definition_id

ROOT = Path(__file__).resolve().parents[1]


def read_solids(path):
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
    while explorer.More():
        box, props = Bnd_Box(), GProp_GProps()
        BRepBndLib.AddOptimal_s(explorer.Current(), box, False, False)
        BRepGProp.VolumeProperties_s(explorer.Current(), props)
        solids.append((box.Get(), props.Mass()))
        explorer.Next()
    return solids


def check(board, bare, assembly):
    if len(bare) != 1 or bare[0][1] <= 0:
        raise ValueError("Expected a single board core")
    bounds, volume = bare[0]
    x0,y0,z0,x1,y1,z1 = bounds
    if dist((x1-x0, y1-y0), (board["breakout_pcb_width"], board["breakout_pcb_height"])) > .002:
        raise ValueError("STEP bounds differ from the bare PCB")
    geometry = board["study_geometry"]
    allowance = board["thickness_mm"] - (z1-z0)
    if allowance < -.002:
        raise ValueError("STEP core thicker than the defined stackup")
    if board.get("breakout_outline") or board.get("corner_radius_mm"):
        from breakout_outline import for_board
        region = for_board(board).region
        drills = len(board["mounting_holes"]) * pi * (board.get("hole_diameter_mm",0)/2)**2
        # Use the exported core thickness, excluding mask. Allow for sampled
        # arc sag and STEP rounding over the full routed perimeter.
        if z1 <= z0 or abs(volume/(z1-z0) - (region.area-drills)) > .002*region.length:
            raise ValueError("STEP core area differs from the routed outline, cutouts and bores")
    elif board.get("mounting_holes"):
        area = (x1-x0)*(y1-y0)-len(board["mounting_holes"])*pi*(board["hole_diameter_mm"]/2)**2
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
    from breakout_envelopes import matrix_windows

    def body(name, x, y, z, width, depth, height, volume):
        xy = (x0+x-width/2, y1-y-depth/2, x0+x+width/2, y1-y+depth/2)
        def matches(box, mass):
            u, v, start, p, q, end = box
            return (dist((u,v,p,q),xy)<.002 and abs(end-start-height)<.002
                    and -.002 <= start-z1-z <= allowance+.002 and abs(mass-volume)<.005)
        take(name, matches)

    for name, _, x, y, z, w, d, h in geometry.get("boxes", []):
        body(name, x, y, z, w, d, h, w*d*h)
    for name, _, x, y, z, r, h in [*geometry.get("cylinders", []), *matrix_windows(geometry)]:
        body(name, x, y, z, 2*r, 2*r, h, pi*r*r*h)
    for name, _, x, y, z, r, length in geometry.get("shafts", []):
        body(name, x, y-length/2, z-r, 2*r, length, 2*r, pi*r*r*length)
    markers = len(remaining)
    relief = geometry["contact_relief_mm"]
    for group in connector_groups(board["interface"]):
        if not group.get("location_only"):
            raise ValueError("Requires drawing-only contacts")
        diameter = group.get("marker_mm")
        w,h = (diameter,diameter) if diameter else group["size_mm"]
        area = pi*w*h/4 if diameter or group.get("outline")=="circle" else w*h
        rear = group.get("face")=="rear"
        for pad,(x,y) in zip(group["pads"],pad_positions(group)):
            xy = (x0+x-w/2, y1-y-h/2, x0+x+w/2, y1-y+h/2)
            def matches(box, mass):
                u,v,z,p,q,end = box
                gap = z0-end if rear else z-z1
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
    count, core = check(board, read_solids(path/"bare.step"), read_solids(path/"interface.step"))
    print(f"STEP core {core:g} mm. {count} markers checked by face, position, dimensions and volume.")


if __name__ == "__main__":
    main()
