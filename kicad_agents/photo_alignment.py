"""Compare two rectangular PCB faces without assigning a physical scale."""
import argparse
from math import dist
from pathlib import Path

import yaml

from kicad_agents.hobby_catalogue import EvidenceLoader
from kicad_agents.photo_measure import plane_projector, point, positive


def fractions(view):
    corners = [point(p) for p in view["corners_px"]]
    error = positive(view["error_px"])
    if len(corners) != 4 or any(dist(a,b) <= 2*error for a,b in zip(corners,corners[1:]+corners[:1])):
        raise ValueError("Identify four separated bare corners")
    # The destination is the unit square. Neither the aspect nor the
    # dimensions can be inferred from this map.
    project = plane_projector(dict(px=corners, mm=[[0,0],[1,0],[1,1],[0,1]]))
    result = {}
    for name,p in view["points_px"].items():
        x,y = project(p)
        if not (0 <= x <= 1 and 0 <= y <= 1):
            raise ValueError(f"{name} outside the observed outline")
        result[name] = [x,y]
    return result


def compare(data):
    front, rear = data["front"], data["rear"]
    if (not front["image"] or not rear["image"] or front["image"]==rear["image"]
            or not front["option"] or front["option"]!=rear["option"]):
        raise ValueError("Identify two distinct views of the same option")
    axis = data["rear_reflection"]
    if axis not in ("x","y"):
        raise ValueError("Specify which coordinate reverses on the rear")
    a,b = fractions(front),fractions(rear)
    for p in b.values():
        i = 0 if axis=="x" else 1
        p[i] = 1-p[i]
    shared = sorted(a.keys() & b.keys())
    if len(shared) < 2:
        raise ValueError("Identify at least two shared landmarks apart from the corners")
    for view in (front,rear):
        used = list(view["corners_px"])
        for key in shared:
            pos = view["points_px"][key]
            if any(dist(pos,p) <= 2*view["error_px"] for p in used):
                raise ValueError("Separate the shared observations from each other and the controls")
            used.append(pos)
    return dict(front=a,rear_in_front_frame=b,
                absolute_fraction_differences={k:[abs(x-y) for x,y in zip(a[k],b[k])] for k in shared})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=Path)
    args = parser.parse_args()
    try:
        result = compare(yaml.load(args.file.read_bytes(),Loader=EvidenceLoader)["photo_alignment"])
    except (ValueError,TypeError,KeyError,OSError,yaml.YAMLError) as exc:
        parser.error(str(exc))
    print("Fractions of width and height only. No scale, aspect or build approval.")
    for group,points in result.items():
        print(group)
        for name,(x,y) in points.items():
            print(f"  {name} {x:.4f} {y:.4f}")


if __name__ == "__main__":
    main()
