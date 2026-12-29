"""Optional PCB perimeter and internal routing, in top-left millimetres, Y down.

Lines, three-point arcs and circles stay analytic in KiCad and SVG. Only
containment checks and the shaded profile use a sampled boundary.
"""
from dataclasses import dataclass
from math import atan2, ceil, cos, dist, isfinite, pi, sin, sqrt, tau
from pathlib import Path
import sys


def _geometry():
    lib = str(Path(__file__).parent / "build/outline_lib")
    if lib not in sys.path:
        sys.path.append(lib)
    try:
        import shapely
    except ImportError as exc:
        raise RuntimeError("Install the outline dependencies in kicad_agents/requirements.txt") from exc
    return shapely


def _number(n):
    if type(n) not in (int, float) or not isfinite(n) or round(n, 6) != n:
        raise ValueError("Use finite millimetres to at most six decimal places")
    return n


def _xy(value):
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError("Expected an [x, y] outline coordinate")
    return tuple(map(_number, value))


def _fmt(v):
    return f"{v:.6f}".rstrip("0").rstrip(".") or "0"


def _arc(a, m, b):
    x, y = m[0]-a[0], m[1]-a[1]
    u, v = b[0]-a[0], b[1]-a[1]
    det = 2*(x*v-y*u)
    if abs(det) < 1e-9:
        raise ValueError("An arc needs three noncollinear points")
    k, j = x*x+y*y, u*u+v*v
    center = (a[0]+(k*v-j*y)/det, a[1]+(j*x-k*u)/det)
    start, mid, end = [atan2(p[1]-center[1], p[0]-center[0]) for p in (a, m, b)]
    sweep = (end-start) % tau
    if (mid-start) % tau > sweep:
        sweep -= tau
    return center, dist(a, center), start, sweep


@dataclass
class Loop:
    edges: list
    points: list
    path: str


def loop(spec):
    def xy(p):
        return " ".join(map(_fmt, p))

    def sample(c, r, angle, sweep):
        # Maximum chord sag 0.0005 mm. Include exact extrema for bounds.
        count = max(8, ceil(abs(sweep)*sqrt(r/.004)))
        if count > 50000:
            raise ValueError("Outline arc too large")
        t = {i/count for i in range(1, count)}
        for i in range(-6, 7):
            fraction = (i*pi/2-angle)/sweep
            if 0 < fraction < 1:
                t.add(fraction)
        return [(c[0]+r*cos(angle+sweep*f), c[1]+r*sin(angle+sweep*f)) for f in sorted(t)]

    if isinstance(spec, dict) and set(spec) == {"center", "diameter"}:
        x, y = c = _xy(spec["center"])
        r = _number(spec["diameter"])/2
        if r <= 0:
            raise ValueError("A circular outline needs a positive diameter")
        right, left = (x+r, y), (x-r, y)
        arc = f"A{_fmt(r)} {_fmt(r)} 0 1 1 "
        path = f"M{xy(right)}{arc}{xy(left)}{arc}{xy(right)}Z"
        return Loop([("circle", c, right)], [right, *sample(c, r, 0, tau)], path)
    if not isinstance(spec, list) or len(spec) < 2:
        raise ValueError("Supply an outline path or a circle with center and diameter")
    a = first = _xy(spec[0])
    points, edges, path = [a], [], "M"+xy(a)
    for step in spec[1:]:
        if a == first and edges:
            raise ValueError("A contour cannot continue after closing")
        if isinstance(step, dict) and set(step) == {"via", "to"}:
            m, b = _xy(step["via"]), _xy(step["to"])
            c, r, angle, sweep = _arc(a, m, b)
            points.extend(sample(c, r, angle, sweep))
            edges.append(("arc", a, m, b))
            path += f"A{_fmt(r)} {_fmt(r)} 0 {int(abs(sweep)>pi)} {int(sweep>0)} {xy(b)}"
        else:
            b = _xy(step)
            if b == a:
                raise ValueError("Repeated outline vertex")
            edges.append(("line", a, b))
            path += "L"+xy(b)
        points.append(b)
        a = b
    if a != first:
        edges.append(("line", a, first))
    if len(points) < 3:
        raise ValueError("Incomplete outline")
    return Loop(edges, points, path+"Z")


class Outline:
    def __init__(self, spec, width, height):
        if (not isinstance(spec, dict) or "outer" not in spec or set(spec)-{"outer", "cutouts"}
                or not isinstance(spec.get("cutouts", []), list)):
            raise ValueError("Use breakout_outline.outer and optional cutouts")
        self.loops = [loop(shape) for shape in [spec["outer"], *spec.get("cutouts", [])]]
        geo = _geometry()
        self.region = geo.Polygon(self.loops[0].points, [c.points for c in self.loops[1:]])
        if (not self.region.is_valid or self.region.area <= 0 or
                any(not a.disjoint(b) or a.distance(b) <= .001
                    for i, a in enumerate(self.region.interiors)
                    for b in [self.region.exterior, *self.region.interiors[:i]])):
            raise ValueError("Invalid, crossing or touching outline and cutouts")
        if any(abs(a-b) > .00051 for a,b in zip(self.region.bounds, (0, 0, _number(width), _number(height)))):
            raise ValueError("Outline bounds must match breakout_pcb_width and breakout_pcb_height")
        self.path = "".join(c.path for c in self.loops)

    def crosses_boundary(self, point, size):
        """Test a drawing label which can lie entirely inside or outside the board."""
        x, y = point
        w, h = size
        return self.region.boundary.intersects(_geometry().box(x-w/2, y-h/2, x+w/2, y+h/2))

    def edge_web(self, point, radius):
        """Nominal material between a bore and the nearest outside edge or cutout."""
        center = _geometry().Point(*point)
        distance = self.region.boundary.distance(center)
        return (distance if self.region.contains(center) else -distance) - radius

    def check(self, point, radius=0, size=None, name="Contact"):
        geo = _geometry()
        x, y = point
        shape = (geo.box(x-size[0]/2, y-size[1]/2, x+size[0]/2, y+size[1]/2)
                 if size else geo.Point(x, y))
        if not self.region.contains(shape) or self.region.boundary.distance(shape) <= radius+.001:
            raise ValueError(f"{name} reaches the perimeter or a cutout")

    def svg(self, x, y, k, weight, color="black", fill="none"):
        return (f'<path class="pcb-outline" transform="translate({x} {y}) scale({k})" '
                f'd="{self.path}" fill-rule="evenodd" fill="{fill}" stroke="{color}" '
                f'stroke-width="{weight/k}"/>')

    def kicad(self, ox=100, oy=80):
        names = {"circle": ("center", "end"), "line": ("start", "end"), "arc": ("start", "mid", "end")}
        for contour in self.loops:
            for kind, *points in contour.edges:
                coords = " ".join(f"({key} {_fmt(ox+x)} {_fmt(oy+y)})"
                                  for key, (x, y) in zip(names[kind], points))
                fill = " (fill no)" if kind == "circle" else ""
                yield f'(gr_{kind} {coords} (stroke (width 0.05) (type default)){fill} (layer "Edge.Cuts"))'


def rounded_rectangle(w, h, r):
    """Represent each quarter turn by its two tangencies and 45-degree point."""
    if _number(r) <= 0 or 2*r >= min(w, h):
        raise ValueError("Leave straight edges between positive corner radii")
    d = r*(1-1/sqrt(2))
    def p(x, y):
        return [round(x, 6), round(y, 6)]
    return {"outer": [
        p(r,0), p(w-r,0), {"via":p(w-d,d), "to":p(w,r)},
        p(w,h-r), {"via":p(w-d,h-d), "to":p(w-r,h)},
        p(r,h), {"via":p(d,h-d), "to":p(0,h-r)},
        p(0,r), {"via":p(d,d), "to":p(r,0)},
    ]}


def for_board(board):
    radius = board.get("corner_radius_mm", 0)
    if "breakout_outline" not in board and radius == 0:
        return None
    if "breakout_outline" in board and radius != 0:
        raise ValueError("Encode all corners in breakout_outline and set corner_radius_mm to 0")
    if board["interface"].get("kind") != "mixed":
        raise ValueError("Use explicit mixed connector positions with a custom outline")
    w, h = board["breakout_pcb_width"], board["breakout_pcb_height"]
    spec = rounded_rectangle(w, h, radius) if radius else board["breakout_outline"]
    profile = Outline(spec, w, h)
    from breakout_mixed import connector_groups, pad_positions
    holes = [(w/2+u, h/2-v) for u,v in board["mounting_holes"]]
    for p in holes:
        profile.check(p, board["hole_diameter_mm"]/2, name="Mounting hole")
    for group in connector_groups(board["interface"]):
        size = group.get("size_mm")
        radius = group.get("marker_mm", 0)/2
        if size and group.get("outline") == "circle" and group.get("location_only"):
            radius, size = size[0]/2, None
        for p in pad_positions(group):
            profile.check(p, radius, size, group["ref"])
            for center in holes:
                gap = dist(p, center)
                if size:
                    gap = dist([max(0, abs(x-y)-s/2) for x,y,s in zip(p, center, size)], [0, 0])
                if gap <= radius+board["hole_diameter_mm"]/2:
                    raise ValueError(f'{group["ref"]} touches a mounting bore')
    return profile
