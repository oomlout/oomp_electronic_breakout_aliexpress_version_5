"""Create both views from the same top-view geometry, in millimetres."""

from dataclasses import dataclass
from html import escape
from math import isfinite, hypot

from helper.dimension.a4 import Sheet, fit_scale, ratio
from oomp_labels import board_labels, digest_for, printed_codes
from .views import plan, sheet_views, number, schedule_only

HOLE_COUNTS = ("Zero", "One", "Two", "Three", "Four", "Five", "Six",
               "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve",
               "Thirteen", "Fourteen", "Fifteen", "Sixteen")
MAX_MOUNTING_HOLES = len(HOLE_COUNTS) - 1


@dataclass(frozen=True)
class Board:
    width: float
    height: float
    thickness: float
    corner_radius: float
    hole_diameter: float | None
    holes: tuple
    profile: object = None

    def validate(self):
        w, h, r, d = self.width, self.height, self.corner_radius, self.hole_diameter
        if 2*r >= min(w, h):
            raise ValueError("Leave straight edges between the corner radii")
        if len(self.holes) > MAX_MOUNTING_HOLES:
            raise ValueError(f"Provide up to {MAX_MOUNTING_HOLES} mounting holes")
        if not self.holes:
            dimensions = (w, h, self.thickness) if d is None else (w, h, self.thickness, d)
            for v in (*dimensions, r):
                if type(v) not in (int, float) or not isfinite(v) or round(v, 3) != v:
                    raise ValueError("Use finite dimensions with up to three decimal places")
            if min(dimensions) <= 0 or r < 0:
                raise ValueError("Use positive board dimensions and a nonnegative radius")
            return
        if type(d) not in (int, float) or not isfinite(d) or d <= 0:
            raise ValueError("Mounting holes require a positive diameter")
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
            if self.profile:
                self.profile.check((x, y), d/2, name="Mounting hole")
            for u, v in self.holes[:i]:
                if hypot(x-u, y-v) <= d:
                    raise ValueError("Overlapping mounting holes")
        xs, ys = zip(*self.holes)
        # Centre-line symmetry is a dimensioning choice, not a physical constraint.
        # Off-centre patterns use a coordinate schedule in views.schedule_only.
        for v in (w, h, r, d, self.thickness, *xs, *ys):
            if round(v, 3) != v:
                raise ValueError("Use dimensions with up to three decimal places")


def action(part_id, width, height, thickness, corner_radius, hole_diameter, holes,
           paper="standalone", *, outline=None, scale_note=""):
    profile = None
    if outline is not None:
        from breakout_outline import Outline
        if corner_radius != 0:
            raise ValueError("Encode all corners in the outline")
        profile = Outline(outline, width, height)
    board = Board(width, height, thickness, corner_radius, hole_diameter, tuple(holes), profile)
    board.validate()
    code = digest_for(part_id)[:6].upper()
    words = printed_codes({"id": part_id})[1].replace("_", " ")
    scale = fit_scale(width, height, 158, 104)
    dense = len(board.holes) > 6
    if dense:
        scale = fit_scale(width, height, 158, 86)
    elif schedule_only(board, scale) and width*scale > 110:
        scale = fit_scale(width, height, 110, 104)
    w, h = width*scale, height*scale
    x, y = 111-w/2, 90-h/2
    s = Sheet()
    s.elements.append('<g id="mounting-plan">')
    plan(s, board, x, y, scale)
    s.elements.append("</g>")
    if paper == "standalone":
        # Crop to the dimension lanes without rescaling the geometry.
        extra = 50 if schedule_only(board, scale) else 0
        content_height = max(h, 65 if board.holes else 32) if profile else h
        if extra and board.holes:
            content_height = max(content_height, 14 + 5*len(board.holes))
        if dense:
            from .views import hole_table
            hole_table(s, board, x+w+12, y-10)
            extra, content_height = 72, max(h+10, 90)
        top = y-30 if dense else y-22
        page_height = content_height+(51 if dense else 43)
        area = f"{x-26:g} {top:g} {w+47+extra:g} {page_height:g}"
        if scale_note:
            s.text(x-23, y+content_height+18, scale_note, min(3.2, (w+40)/len(scale_note)), bold=True)
        body = "\n".join(s.elements)
        return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="{area}" width="{w+47+extra:g}mm" height="{page_height:g}mm">
<title>{escape(part_id)} · Mounting outline · mm · {code} · {words}</title>
<rect x="{x-26:g}" y="{top:g}" width="{w+47+extra:g}" height="{page_height:g}" fill="white"/>
{body}
</svg>
"""
    sheet_views(s, board)
    return s.finish(
        brand_url=board_labels({"id":part_id})["url"] if part_id.startswith("electronic_breakout_") else None,
        brand=f"oom.lt/{code.lower()}",
        title=f"{HOLE_COUNTS[len(holes)]}-hole breakout board" if holes else "PCB outline only",
        subtitle=f"{number(width)} × {number(height)} × {number(thickness)} mm  ·  Bare PCB  ·  Top view",
        scale=ratio(scale), code=code, phrase=words,
        notes=[
            "Local origin at the upper left of the board bounding box.",
            "KiCad top view. X increases right and Y increases down.",
            "Bare board only. Components and copper omitted.",
            scale_note + ". Check before use." if scale_note else "AI-generated example. Verify dimensions before drilling.",
        ],
    )


def preview(result):
    return result
