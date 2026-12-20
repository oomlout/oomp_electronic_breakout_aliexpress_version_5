"""Create both views from the same top-view geometry, in millimetres."""

from dataclasses import dataclass
from html import escape
from math import isfinite, hypot

from helper.dimension.a4 import Sheet, fit_scale, ratio
from oomp_labels import board_labels, digest_for, printed_codes
from .views import plan, sheet_views, number


@dataclass(frozen=True)
class Board:
    width: float
    height: float
    thickness: float
    corner_radius: float
    hole_diameter: float
    holes: tuple

    def validate(self):
        w, h, r, d = self.width, self.height, self.corner_radius, self.hole_diameter
        if 2*r >= min(w, h):
            raise ValueError("Leave straight edges between the corner radii")
        if len(self.holes) not in (0, 2, 4):
            raise ValueError("Provide four grid holes or a pair of holes")
        if not self.holes:
            for v in (w, h, r, d, self.thickness):
                if type(v) not in (int, float) or not isfinite(v) or round(v, 3) != v:
                    raise ValueError("Use finite dimensions with up to three decimal places")
            if min(w, h, d, self.thickness) <= 0 or r < 0:
                raise ValueError("Use positive board dimensions and a nonnegative radius")
            return
        for point in self.holes:
            if not isinstance(point, (tuple, list)) or len(point) != 2:
                raise ValueError("Each mounting centre needs an X and a Y coordinate")
            if any(type(v) not in (float, int) or not isfinite(v) for v in point):
                raise ValueError("Hole coordinates must be finite millimetre values")
            x, y = point
            # Signed distance to the rounded outline, including the curved corners.
            dx, dy = abs(x-w/2) - (w/2-r), abs(y-h/2) - (h/2-r)
            clearance = r - (hypot(max(dx, 0), max(dy, 0)) + min(max(dx, dy), 0))
            if clearance <= d/2:
                raise ValueError("A mounting hole reaches the board edge")
        for i, (x, y) in enumerate(self.holes):
            for u, v in self.holes[:i]:
                if hypot(x-u, y-v) <= d:
                    raise ValueError("Overlapping mounting holes")
        xs, ys = zip(*self.holes)
        single_row = len(xs) == 2 and ys[0] == ys[1]
        if len(set(xs)) != 2 or (not single_row and len(set(ys)) != 2):
            raise ValueError("Use two columns with one or two rows")
        if not min(xs) < w/2 < max(xs) or (not single_row and not min(ys) < h/2 < max(ys)):
            raise ValueError("Place the holes on opposite sides of each centre line")
        for v in (w, h, r, d, self.thickness, *xs, *ys):
            if round(v, 3) != v:
                raise ValueError("Use dimensions with up to three decimal places")


def action(part_id, width, height, thickness, corner_radius, hole_diameter, holes,
           paper="standalone"):
    board = Board(width, height, thickness, corner_radius, hole_diameter, tuple(holes))
    board.validate()
    code = digest_for(part_id)[:6].upper()
    words = printed_codes({"id": part_id})[1].replace("_", " ")
    scale = fit_scale(width, height, 158, 104)
    w, h = width*scale, height*scale
    x, y = 111-w/2, 90-h/2
    s = Sheet()
    s.elements.append('<g id="mounting-plan">')
    plan(s, board, x, y, scale)
    s.elements.append("</g>")
    if paper == "standalone":
        # Crop to the dimension lanes without rescaling the geometry.
        area = f"{x-26:g} {y-22:g} {w+47:g} {h+43:g}"
        body = "\n".join(s.elements)
        return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="{area}" width="{w+47:g}mm" height="{h+43:g}mm">
<title>{escape(part_id)} · Mounting outline · mm · {code} · {words}</title>
<rect x="{x-26:g}" y="{y-22:g}" width="{w+47:g}" height="{h+43:g}" fill="white"/>
{body}
</svg>
"""
    sheet_views(s, board)
    return s.finish(
        brand_url=board_labels({"id":part_id})["url"] if part_id.startswith("electronic_breakout_") else None,
        brand=f"oom.lt/{code.lower()}", title={4: "Four-hole breakout board", 2: "Two-hole breakout board", 0: "PCB outline only"}[len(holes)],
        subtitle=f"{number(width)} × {number(height)} × {number(thickness)} mm  ·  Bare PCB  ·  Top view",
        scale=ratio(scale), code=code, phrase=words,
        notes=[
            "Local origin at the upper left of the board bounding box.",
            "KiCad top view. X increases right and Y increases down.",
            "Bare board only. Components and copper omitted.",
            "AI-generated example. Verify dimensions before drilling.",
        ],
    )


def preview(result):
    return result
