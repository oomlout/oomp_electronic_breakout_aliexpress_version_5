"""PCB-style callouts for a pin bank. All distances are SVG viewBox units.

Adapted from Electronic Project's boards/presentation/pinout/layout/working.py.
The breakout sheet retains the board's own orientation and chosen exit edges.
"""

from math import isfinite


def _lanes(xs, targets):
    """Nested horizontal runs turn in outside-to-inside order on each side."""
    depth = [0] * len(xs)
    for direction in (-1, 1):
        order = range(len(xs)) if direction < 0 else reversed(range(len(xs)))
        routed = []
        for i in order:
            if direction * (targets[i]-xs[i]) <= 0:
                continue
            # Overlapping routes need distinct lanes. Leave a stroke gap
            # between a corner and a neighbouring straight section.
            depth[i] = max((depth[j]+1 for j in routed
                            if direction*(targets[i]-xs[j]) > -5), default=0)
            routed.append(i)
    return depth


def route_bank(points, targets, edge, sign, run=82, bevel=10):
    """Route ordered top/bottom leaders with at most two short 45-degree bends."""
    if len(points) != len(targets) or sign not in (-1, 1):
        raise ValueError("Provide an exit edge and one target for each pin")
    if not points:
        return []
    xs = [x for x, _ in points]
    if (not all(isfinite(v) for p in points for v in p) or
            not all(isfinite(v) for v in [*targets, edge, run, bevel]) or
            bevel <= 0 or run <= 2*bevel or xs != sorted(xs) or
            any(a >= b for a, b in zip(targets, targets[1:]))):
        raise ValueError("Check ordered pins, label positions and bend dimensions")
    levels = _lanes(xs, targets)
    maximum = max(levels)
    pitch = min(15, (run-2*(bevel+5))/max(1, maximum))
    paths = []
    for (x,y), tx, depth in zip(points, targets, levels):
        lane = edge + sign*(run/2 + pitch*(depth-maximum/2))
        stop = edge + sign*run
        if abs(tx-x) < 1e-6:
            paths.append([(x,y), (x,stop)])
            continue
        dx = 1 if tx > x else -1
        cut = min(bevel, abs(tx-x)/2, abs(lane-y), abs(stop-lane))
        path = [(x,y), (x,lane-sign*cut), (x+dx*cut,lane)]
        if abs(tx-x) > 2*cut+1e-6:
            path.append((tx-dx*cut,lane))
        path.extend([(tx,lane+sign*cut), (tx,stop)])
        paths.append(path)
    return paths
