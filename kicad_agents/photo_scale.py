"""Convert observations from one straight-on, dimensioned PCB image. No file writes."""
import argparse
from math import isfinite


def scale(size, bounds, points, rear=False):
    w, h = size
    left, top, right, bottom = bounds
    if not all(map(isfinite, (*size, *bounds))) or min(w, h, right-left, bottom-top) <= 0:
        raise ValueError("Use positive PCB dimensions and increasing pixel bounds")
    sx, sy = w/(right-left), h/(bottom-top)
    positions = []
    for u, v in points:
        if not (left <= u <= right and top <= v <= bottom):
            raise ValueError(f"Point {(u, v)} lies outside the PCB bounds")
        x, y = (right-u if rear else u-left)*sx, (v-top)*sy
        positions.append((x, y))
    return (sx, sy), positions


def row_check(positions, axis):
    """Use all observed positions. Never interpolate a hidden contact."""
    a = 0 if axis == "x" else 1
    if len(positions) < 2:
        raise ValueError("Supply at least two observed centres for a row")
    along = [p[a] for p in positions]
    cross = [p[1-a] for p in positions]
    gaps = [q-p for p, q in zip(along, along[1:])]
    if min(gaps) <= 0:
        raise ValueError("Give points in component-side physical order after mirroring")
    return gaps, max(cross)-min(cross)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=float, nargs=2, required=True, metavar=("W", "H"))
    parser.add_argument("--bounds", type=float, nargs=4, required=True, metavar=("L", "T", "R", "B"))
    parser.add_argument("--point", type=float, nargs=2, action="append", required=True, metavar=("U", "V"))
    parser.add_argument("--rear", action="store_true", help="Mirror X once, same edge up")
    parser.add_argument("--row", choices=("x", "y"), help="Report spacing for a single observed row")
    args = parser.parse_args()
    try:
        (sx, sy), points = scale(args.size, args.bounds, args.point, args.rear)
        if args.row:
            gaps, drift = row_check(points, args.row)
    except ValueError as exc:
        parser.error(str(exc))
    w, h = args.size
    print(f"Photo estimates only. X {sx:.6f} and Y {sy:.6f} mm/px. Rear mirror: {args.rear}")
    for i, (x, y) in enumerate(points, 1):
        print(f"{i}  top-left mm [{x:.3f}, {y:.3f}]  centre-origin mm [{x-w/2:.3f}, {h/2-y:.3f}]"
              f"  nearest edge to centre {min(x, y, w-x, h-y):.3f} mm")
    if args.row:
        print("Observed gaps in mm", [round(g, 3) for g in gaps])
        print(f"Cross-axis spread {drift:.3f} mm. Check scale and alignment before assuming equal pitch.")


if __name__ == "__main__":
    main()
