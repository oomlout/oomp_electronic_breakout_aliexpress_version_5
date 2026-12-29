"""Paper-space annotation, with the same nominal board in all three views."""

from math import hypot, sqrt
from helper.dimension.a4 import AXIS, DETAIL, OUTLINE, GAP, tangent_inset, fit_scale, ratio
from .projection import angled


def number(value):
    return f"{value:.3f}".rstrip("0").rstrip(".")


def coordinate(value):
    """Use aligned decimals in the schedule without rounding away a third place."""
    return f"{value:.2f}" if round(value, 2) == value else f"{value:.3f}"


def schedule_only(b, k):
    if b.profile:
        return True
    if len(b.holes) in (1, 3) or len(b.holes) > 4:
        return True
    if len(b.holes) in (2,4):
        xs,ys = zip(*b.holes)
        if not min(xs) < b.width/2 < max(xs):
            return True
        if min(ys) != max(ys) and not min(ys) < b.height/2 < max(ys):
            return True
        if len(xs)==2 and min(ys)!=max(ys):
            # Diagonal pairs need room for both centre dimensions and
            # their edge offsets. Keep tight margins in the schedule.
            margin = min(min(xs), b.width-max(xs), min(ys), b.height-max(ys))*k
            diameter = b.hole_diameter*k
            if (margin < max(9, diameter/2+2.5) or
                    (max(xs)-min(xs))*k < diameter+45 or
                    (max(ys)-min(ys))*k < diameter+20 or
                    min(abs(u-b.width/2) for u in xs)*k < diameter/2+21 or
                    min(abs(v-b.height/2) for v in ys)*k < diameter/2+8):
                return True
    if len(b.holes) == 4:
        xs, ys = {p[0] for p in b.holes}, {p[1] for p in b.holes}
        if len(xs) != 2 or len(ys) != 2:
            return True
        diameter = b.hole_diameter*k
        return (max(xs)-min(xs))*k < diameter+45 or (max(ys)-min(ys))*k < diameter+20
    if len(b.holes) == 2 and b.holes[0][1] == b.holes[1][1]:
        return abs(b.holes[0][0]-b.holes[1][0])*k < b.hole_diameter*k+45
    return False


def outline(s, b, x, y, k, weight):
    if b.profile:
        s.elements.append(b.profile.svg(x,y,k,weight))
    else:
        s.rect(x, y, b.width*k, b.height*k, weight, r=b.corner_radius*k)
    for u, v in b.holes:
        s.circle(x+u*k, y+v*k, b.hole_diameter*k/2, weight)


def array_plan(s, b, x, y, k):
    """Route ordered IDs to the nearest long edge of a two-bank carrier."""
    if b.profile:
        raise ValueError("Use a separate detail for a profiled array")
    w, h = b.width*k, b.height*k
    radius = b.hole_diameter*k/2
    outline(s, b, x, y, k, OUTLINE)
    s.horizontal(x, x+w, y, y-20, number(b.width))
    s.vertical(y, y+h, x, x-14, number(b.height))
    for upper in (True, False):
        row = sorted((x+u*k, y+v*k, i) for i, (u, v) in enumerate(b.holes, 1)
                     if (v < b.height/2) == upper)
        if any(q[0]-p[0] < max(2*radius+0.6, 3) for p, q in zip(row, row[1:])):
            raise ValueError("Use a separate detail for overlapping array columns")
        sign, edge = (-1, y) if upper else (1, y+h)
        # Spread neighbours symmetrically without changing their numbering.
        labels = []
        for cx, cy, n in row:
            labels.append(max(cx, labels[-1]+9) if labels else cx)
        offset = max((tx-p[0] for tx,p in zip(labels,row)), default=0)/2
        labels = [min(max(tx-offset, x+5+9*j), x+w-5-9*(len(row)-1-j))
                  for j, tx in enumerate(labels)]
        for (cx, cy, n), tx in zip(row, labels):
            if not x+5 <= tx <= x+w-5:
                raise ValueError("Array labels need more space")
            s.axis(cx-radius,cy,cx+radius,cy)
            s.axis(cx,cy-radius,cx,cy+radius)
            s.line(cx,cy+sign*radius,cx,edge+sign*2,DETAIL)
            s.line(cx,edge+sign*2,tx,edge+sign*7,DETAIL)
            s.text(tx,edge+sign*10+1.1,f"H{n}",3.4,mono=True,anchor="middle")
    s.text(x+w/2, y+h+19, f"{len(b.holes)} × Ø{number(b.hole_diameter)} THRU",
           3.5, mono=True, bold=True, anchor="middle")


def hole_table(s, b, x, y):
    """Use a full-height coordinate table for the longer arrays."""
    s.caption(x, y, "Absolute hole coordinates")
    s.text(x+65, y, "mm", 3.35, mono=True, anchor="end")
    s.text(x, y+6, "(0,0) upper left  ·  +X right  ·  +Y down", 3.05)
    for i, values in enumerate([("ID", "X", "Y", "Ø")] + [
            (f"H{n}", coordinate(u), coordinate(v), coordinate(b.hole_diameter))
            for n, (u, v) in enumerate(b.holes, 1)]):
        ty = y+13+i*4.7
        for dx, value in zip((4,23,43,61), values):
            s.text(x+dx, ty, value, 3.2, bold=i==0, mono=True, anchor="middle")
        s.line(x-1, ty+1.35, x+66, ty+1.35, AXIS if i else DETAIL)


def plan(s, b, x, y, k):
    if len(b.holes) > 6:
        return array_plan(s, b, x, y, k)
    w, h = b.width*k, b.height*k
    right, bottom = x+w, y+h
    if b.profile:
        lines = []
        for i, contour in enumerate(b.profile.loops):
            tag = f"Cut {i}" if i else "PCB"
            if contour.edges[0][0] == "circle":
                _, c, end = contour.edges[0]
                lines.append(f"{tag}  Ø{number(2*(end[0]-c[0]))}")
                if i:
                    lines.append(f"X {number(c[0])}  Y {number(c[1])}")
            elif i:
                xs, ys = zip(*contour.points)
                lines.append(f"{tag}  {number(max(xs)-min(xs))} × {number(max(ys)-min(ys))}")
        if len(lines) > 6:
            lines = [f"{len(b.profile.loops)-1} cuts in CAD"]
        start = y + max(45, 20+5*len(b.holes)) if b.holes else y+8
        for i, line in enumerate(lines):
            s.text(right+6, start+i*5, line, 3.1, mono=True)
    if not b.holes:
        outline(s, b, x, y, k, OUTLINE)
        s.horizontal(x, right, y, y-14, number(b.width))
        s.vertical(y, bottom, x, x-14, number(b.height))
        if not b.profile:
            s.text(x+w/2, y+h/2, "Outline only", 3.5, anchor="middle")
        return
    r = b.hole_diameter*k/2
    xs, ys = zip(*b.holes)
    if schedule_only(b, k):
        # Staggered patterns and tightly spaced holes need a coordinate schedule.
        if right + 50 > 216:
            raise ValueError("Use a separate detail for this wide staggered hole layout")
        outline(s, b, x, y, k, OUTLINE)
        s.horizontal(x, right, y, y-14, number(b.width))
        s.vertical(y, bottom, x, x-14, number(b.height))
        for n, (u, v) in enumerate(b.holes, 1):
            cx, cy = x+u*k, y+v*k
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                s.axis(cx, cy, cx+dx*(r+2), cy+dy*(r+2))
            if b.profile:
                # Put identifiers beyond the local rim on projecting ears.
                direction = -1 if u < b.width/2 else 1
                tx = cx+direction*(r+7)
                schedule = tx+3 >= right+6 and y+4 <= cy <= y+18+5*len(b.holes)
                if schedule or b.profile.crosses_boundary(((tx-x)/k,v), (7/k,5/k)):
                    # Avoid the outline as well as the schedule. Check the
                    # inward label against the actual profile and all bores.
                    tx = cx-direction*(r+7)
                    try:
                        b.profile.check(((tx-x)/k,v), size=(7/k,5/k), name=f"H{n} label")
                        if any(hypot(x+i*k-tx,y+j*k-cy)<r+6 for i,j in b.holes):
                            raise ValueError(f"Check H{n} clearance from adjacent holes")
                    except ValueError:
                        # A recess can remove the inward lane. Outside the
                        # bounding box, reserve space for arrows and schedule.
                        if direction < 0 and cy >= y+5:
                            tx = x-5
                        elif direction > 0 and cy > y+18+5*len(b.holes) and len(b.profile.loops)==1:
                            tx = right+5
                        else:
                            raise
                s.text(tx,cy+1.2,f"H{n}",3.4,mono=True,anchor="middle")
            else:
                s.text(cx, cy+(r+6 if v < b.height/2 else -r-3.5), f"H{n}", 3.4, mono=True, anchor="middle")
        s.text(right+6, y+8, f"{len(b.holes)} × Ø{number(b.hole_diameter)} THRU", 3.4, mono=True, bold=True)
        s.text(right+6, y+14, "Centres: X, Y (mm)", 3.0)
        for n, (u, v) in enumerate(b.holes, 1):
            s.text(right+6, y+14+5*n, f"H{n}  X {number(u)}  Y {number(v)}", 3.1, mono=True)
        s.text(x-2, y-3.2, "(0,0)", 3.3, mono=True, anchor="end")
        return
    x1, x2 = x+min(xs)*k, x+max(xs)*k
    y1, y2 = y+min(ys)*k, y+max(ys)*k
    # On narrow edge margins leave the offsets to the coordinate schedule.
    single_row = y1 == y2
    compact = (single_row or len(b.holes) == 4) and min(x1-x, right-x2, y1-y, bottom-y2) < 9
    if ((not compact and min(x1-x, right-x2, y1-y, bottom-y2) < r+2.5) or
            x2-x1 < 2*r+45 or (not single_row and y2-y1 < 2*r+20)):
        raise ValueError("Use a separate detail for this closely spaced hole layout")
    if ((not compact and min(x1-x, y1-y) < 9) or x1+r+21 > x+w/2
            or x2-r-21 < x+w/2 or (not single_row and (y1+r+8 > y+h/2 or y2-r-8 < y+h/2))):
        raise ValueError("Move the dimension lanes or use a separate enlarged detail")
    outline(s, b, x, y, k, OUTLINE)
    for n, (u, v) in enumerate(b.holes, 1):
        cx, cy = x+u*k, y+v*k
        # Project across the board only where a dimension has no nearer hole.
        down = not single_row and len(b.holes) == 2 and v == min(ys)
        across = not single_row and len(b.holes) == 2 and u == min(xs)
        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            reach = r+2
            if dx == 1 and across:
                reach = right-cx-GAP
            if dy == 1 and down:
                reach = bottom-cy-GAP
            s.axis(cx, cy, cx+dx*reach, cy+dy*reach)
        if down:
            label_x = cx+(1 if u < b.width/2 else -1)*(r+5)
            label_y = cy+6 if across else cy+1.1
        else:
            label_x = cx
            label_y = cy+r+6 if v < b.height/2 else cy-r-3.5
        s.text(label_x, label_y, f"H{n}", 3.4, mono=True, anchor="middle")

    # Dimension the envelope separately from the centre-to-centre mounting pattern.
    s.horizontal(x, right, y, y-14, number(b.width))
    s.vertical(y, bottom, x, x-14, number(b.height))
    if not compact:
        s.horizontal(x, x1, bottom, bottom+14, number(min(xs)))
    s.horizontal(x1, x2, bottom, bottom+14, number(max(xs)-min(xs)))
    if not compact:
        s.vertical(y, y1, right, right+14, number(min(ys)))
    else:
        s.text(x+w/2, y+h/2+12, f"H1   X {number(xs[0])}   Y {number(ys[0])} mm", 3.1, anchor="middle")
    if not single_row:
        s.vertical(y1, y2, right, right+14, number(max(ys)-min(ys)))

    # Mark the theoretical corner even when there is no material at (0,0).
    tangent = b.corner_radius*k
    if tangent >= 6:
        reach = tangent - GAP - tangent_inset(tangent)
        s.elements.append('<g id="coordinate-origin">')
        if reach > 1:
            s.line(x, y+1, x, y+reach, AXIS)
            s.line(x+1, y, x+reach, y, AXIS)
        s.circle(x, y, 1, 0.25)
        s.elements.append("</g>")
    s.text(x-2, y-3.2, "(0,0)", 3.3, mono=True, anchor="end")

    if b.corner_radius:
        inset = b.corner_radius*k*(1-1/sqrt(2))
        s.leader(x+inset, bottom-inset, x-5, bottom+5, x-22)
        s.text(x-22, bottom+3.4, f"4× R{number(b.corner_radius)}", 3.3, mono=True)

    # Lead from the lower hole towards the free space in the board centre.
    u, v = min(b.holes, key=lambda p: (-p[1], p[0]))
    cx, cy = x+u*k, y+v*k
    sign = 1 if u < b.width/2 else -1
    mx, my = x+w/2, y+h/2+1
    elbow = mx-sign*16
    dx, dy = elbow-cx, my-cy
    f = r / hypot(dx, dy)
    s.leader(cx+dx*f, cy+dy*f, elbow, my, mx+sign*16)
    s.text(mx, my-1.8, f"{len(b.holes)} × Ø{number(b.hole_diameter)} THRU", 4.05,
           anchor="middle", mono=True, bold=True)
    s.text(mx, my+5, "mm  ·  +X right  ·  +Y down", 3.1, anchor="middle")


def sheet_views(s, b):
    s.rule(216, 6, 216, 170)
    s.rule(216, 69, 291, 69)
    if len(b.holes) <= 6:
        s.rule(216, 123, 291, 123)
    s.caption(11, 14, "Mounting outline")
    s.caption(221, 14, "Board profile")
    s.text(286, 14, "NTS", 3.35, mono=True, anchor="end")
    angled(s, b, 253.5, 38, 62, 38)
    s.text(253.5, 64, f"PCB thickness  {number(b.thickness)} mm", 3.5, anchor="middle")

    if len(b.holes) > 6:
        return hole_table(s, b, 221, 77)
    s.caption(221, 77, "Absolute hole coordinates")
    s.text(286, 77, "mm", 3.35, mono=True, anchor="end")
    s.text(221, 83, "(0,0) upper left  ·  +X right  ·  +Y down", 3.05)
    columns = (225, 244, 264, 282)
    for cx, label in zip(columns, ("ID", "X", "Y", "Ø")):
        s.text(cx, 90, label, 3.45, bold=True, mono=True, anchor="middle")
    s.line(220, 92, 287, 92, DETAIL)
    if not b.holes:
        s.text(253.5, 106, "Bores omitted from study", 3.4, anchor="middle")
    step = 28 / max(1, len(b.holes))
    for i, (u, v) in enumerate(b.holes):
        row = (f"H{i+1}", coordinate(u), coordinate(v), coordinate(b.hole_diameter))
        for cx, value in zip(columns, row):
            s.text(cx, 93.5+(i+0.5)*step, value, min(3.65, step*0.7), mono=True, anchor="middle")
        if i+1 < len(b.holes):
            s.line(220, 92.3+(i+1)*step, 287, 92.3+(i+1)*step, AXIS)
    scale = min(1, fit_scale(b.width, b.height, 65, 32))
    s.caption(221, 131, "Actual size" if scale == 1 else "Scaled profile")
    s.text(286, 131, ratio(scale), 3.35, mono=True, anchor="end")
    outline(s, b, 253.5-b.width*scale/2, 150-b.height*scale/2, scale, DETAIL)
