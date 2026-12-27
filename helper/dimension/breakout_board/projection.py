"""Oblique view of a rounded PCB with visible hole walls. No CAD dependency."""

from math import cos, sin, radians, sqrt


def angled(s, b, cx, cy, area_width, area_height):
    # Rotate the top plane, then foreshorten it. Project thickness along page Y.
    a, t = radians(29), 0.59
    c, q = cos(a), sin(a)
    w, h, r = b.width, b.height, b.corner_radius
    depth = b.thickness*sqrt(1-t*t)
    k = min(area_width/(c*w+q*h), area_height/(t*(q*w+c*h)+depth))
    left = cx - (c*w-q*h)*k/2
    top = cy - (t*(q*w+c*h)+depth)*k/2
    shift = depth/t
    stroke = 0.42/k
    # Vertical projected edges start at the left and right tangent points.
    p = (r*(1-c), h-r+r*q)
    z = (w-r+r*c, r*(1-q))
    s.elements.append(f'<g id="board-profile" transform="matrix({k*c} {k*t*q} {-k*q} {k*t*c} {left} {top})">')
    if b.profile:
        # Project the actual routed walls. A bounding rectangle would fill
        # annular centres, concave corners and through-slots.
        import shapely
        dx, dy = q*shift, c*shift
        region = b.profile.region
        walls = [region]
        for ring in [region.exterior, *region.interiors]:
            for (x1,y1),(x2,y2) in zip(ring.coords, ring.coords[1:]):
                quad = shapely.Polygon([(x1,y1),(x2,y2),(x2+dx,y2+dy),(x1+dx,y1+dy)])
                if quad.area > 1e-10:
                    walls.append(quad)
        silhouette = shapely.union_all(walls)
        path = "".join("M"+"L".join(f"{x:.5f} {y:.5f}" for x,y in ring.coords)+"Z"
                       for ring in [silhouette.exterior, *silhouette.interiors])
        s.elements.append(f'<path d="{path}" fill-rule="evenodd" fill="#ececec" stroke="black" stroke-width="{stroke}"/>')
        s.elements.append(b.profile.svg(0,0,1,stroke,fill="white"))
    else:
        rectangle(s, p, z, w, h, r, stroke, q, c, shift)
    bores(s,b,q,c,shift,stroke)
    s.elements.append("</g>")


def rectangle(s, p, z, w, h, r, stroke, q, c, shift):
    s.rect(q*shift, c*shift, w, h, stroke, fill="#ececec", r=r)
    s.path(f"M{p[0]} {p[1]}L{z[0]} {z[1]}l{q*shift} {c*shift}"
           f"L{p[0]+q*shift} {p[1]+c*shift}Z", 0, fill="#ececec")
    for x, y in (p, z):
        s.line(x, y, x+q*shift, y+c*shift, stroke)
    s.rect(0, 0, w, h, stroke, fill="white", r=r)


def bores(s,b,q,c,shift,stroke):
    for i, (x, y) in enumerate(b.holes):
        radius = b.hole_diameter/2
        clip = f"bore-{i}"
        s.elements.append(f'<clipPath id="{clip}"><circle cx="{x}" cy="{y}" r="{radius}"/></clipPath>')
        s.circle(x, y, radius, 0, fill="#dadada")
        s.elements.append(f'<g clip-path="url(#{clip})">')
        s.circle(x+q*shift, y+c*shift, radius, stroke*0.65, fill="white")
        s.elements.append("</g>")
        s.circle(x, y, radius, stroke)
