"""Draw a one-page interface reference and a second page of supporting evidence."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from breakout_interface import header_rows


FONTS = Path(__file__).parent / "webserver/static/fonts"
INK, MUTED, RULE = "#121212", "#586462", "#CBD9D7"
TEAL, DEEP, YELLOW = "#00B1B7", "#00676B", "#FEC601"
WIDTH, HEIGHT = 2400, 1697
LEFT, RIGHT = 100, 2300


@lru_cache(maxsize=64)
def font(size, role):
    family = {"title": "space-grotesk", "text": "inter", "number": "ibm-plex-mono"}[role]
    try:
        face = ImageFont.truetype(str(FONTS / (family + ".woff2")), size)
        if role == "title":
            face.set_variation_by_axes([700])
        return face
    except OSError:
        return ImageFont.truetype("arialbd.ttf" if role == "title" else "arial.ttf", size)


class Page:
    def __init__(self, images, title, subtitle, number):
        self.images = images
        self.paper = Image.new("RGB", (WIDTH, HEIGHT), "white")
        self.draw = ImageDraw.Draw(self.paper)
        self.text(LEFT, 78, title, 82, "title", limit=2200)
        self.text(LEFT, 184, subtitle, 36, colour=MUTED, limit=2200)
        self.rule(LEFT, 1588, RIGHT)
        self.text(LEFT, 1613, "AI-generated reference. Check dimensions and pin assignments on the actual board.", 26, colour=MUTED)
        self.text(RIGHT, 1613, str(number), 26, "number", MUTED, anchor="rt")

    def text(self, x, y, value, size=32, role="text", colour=INK, limit=2200, anchor="lt"):
        value = " ".join(str(value).split())
        while size > 18 and font(size, role).getlength(value) > limit:
            size -= 1
        face = font(size, role)
        if face.getlength(value) > limit:
            while value and face.getlength(value + "…") > limit:
                value = value[:-1]
            value += "…"
        self.draw.text((x, y), value, fill=colour, font=face, anchor=anchor)

    def rule(self, x, y, end, colour=RULE, width=2):
        self.draw.line((x, y, end, y), fill=colour, width=width)

    def figure(self, name, x, y, width, height):
        with Image.open(self.images / (name + ".png")) as source:
            im = source.convert("RGBA")
        if name.startswith("pcb_"):
            im = im.crop(im.getbbox())
        elif name == "schematic":
            # Both header symbols sit in the middle of the exported A4 sheet.
            im = im.crop((int(im.width*.29), int(im.height*.34),
                          int(im.width*.71), int(im.height*.61)))
        scale = min(width / im.width, height / im.height)
        im = im.resize((round(im.width*scale), round(im.height*scale)), Image.Resampling.LANCZOS)
        self.paper.paste(im, (x + (width-im.width)//2, y + (height-im.height)//2), im)


def overview(board, images):
    interface = board["interface"]
    top, bottom = header_rows(interface)
    rows = list(zip(top, reversed(bottom)))
    size = f'{board["breakout_pcb_width"]} × {board["breakout_pcb_height"]} mm'
    title = board["title"].replace(" · ", " ")
    page = Page(images, title,
                f'Nominal size {size}. Two {len(rows)}-pin headers on a {interface["pitch_mm"]} mm pitch, {interface["row_spacing_mm"]} mm apart.', 1)
    page.draw.rectangle((LEFT, 280, 1500, 1070), fill="#F6F5F0")
    page.figure("pcb_isometric", 145, 312, 1310, 726)
    page.text(LEFT, 1100, "Header fit study. Only the connectors are modelled.", 32, "title")
    page.figure("pcb_front", LEFT, 1210, 642, 268)
    page.figure("dimensions", 830, 1142, 670, 372)
    page.text(LEFT, 1520, "Top view with pin 1 at upper right", 29, colour=MUTED, limit=680)
    page.text(830, 1520, "Proposed mounting pattern in mm", 29, colour=MUTED)

    page.text(1600, 280, "Pinout", 47, "title")
    page.text(1600, 358, "Top view turned 90° counterclockwise", 31, colour=MUTED, limit=710)
    step = min(70, 1030 / len(rows))
    end = round(500 + step*len(rows))
    page.draw.rounded_rectangle((1820, 426, 2080, end), radius=18, fill="#E0F4F3", outline=DEEP, width=4)
    page.draw.line((1950, 501, 1950, end-18), fill=RULE, width=2)
    for x, name in ((1885,"J1"), (2015,"J2")):
        page.text(x, 450, name, 31, "title", DEEP, anchor="mt")
    page.rule(1820, 500, 2080, DEEP, 3)
    for i, (left, right) in enumerate(rows):
        y = round(500 + (i+.5)*step)
        for pin, sign in ((left,-1), (right,1)):
            x = 1950+130*sign
            page.rule(min(x,x+42*sign), y, max(x,x+42*sign), TEAL, 4)
            page.draw.ellipse((x-11,y-11,x+11,y+11), fill=YELLOW if pin.number==1 else "white",
                              outline=INK if pin.number==1 else DEEP, width=3)
            size = min(37, int(step*.62))
            page.text(x-65*sign, y, pin.number, size, "number", DEEP, anchor="mm")
            page.text(x+61*sign, y, pin.signal, size, "number", limit=175, anchor="rm" if sign<0 else "lm")
    return page.paper


def details(board, images):
    page = Page(images, "Mounting and components",
                f'{board["title"]}. Confirm the hole pattern and component markings on a sample.', 2)
    page.figure("dimensions", LEFT, 260, 1160, 630)
    page.text(LEFT, 902, "Nominal mounting dimensions in mm", 32, "title")
    page.figure("schematic", LEFT, 1000, 670, 440)
    page.figure("pcb_back", 810, 1000, 450, 440)
    page.text(LEFT, 1470, "Header connections only", 32, "title")
    page.text(810, 1470, "Underside", 32, "title")
    page.text(1370, 280, "Component survey", 48, "title")
    page.text(1370, 365, "Candidate parts include unconfirmed packages.", 31, colour=MUTED, limit=930)
    page.rule(1370, 430, RIGHT, DEEP, 5)
    items = board["components"]
    for i, row in enumerate(items[:9]):
        y = 465 + 117*i
        qty = row.get("quantity")
        name = row["item"] + (f"  × {qty}" if qty and qty != 1 else "")
        page.text(1370, y, name, 35, "title", limit=910)
        detail = " — ".join(str(row[k]) for k in ("marking", "status") if row.get(k))
        page.text(1370, y+47, detail, 30, colour=MUTED, limit=910)
        page.rule(1370, y+89, RIGHT)
    if len(items) > 9:
        page.text(1370, 1530, f"See bom.csv for all {len(items)} entries.", 28, colour=DEEP)
    return page.paper


def thumbnail(image, presentation, name):
    """Use a consistent print-page aspect ratio for the linked README grid."""
    folder = presentation / "previews"
    folder.mkdir(exist_ok=True)
    view = image.convert("RGBA")
    if name.startswith("pcb_"):
        view = view.crop(view.getbbox())
    view.thumbnail((490, 346), Image.Resampling.LANCZOS)
    page = Image.new("RGB", (490, 346), "#F6F5F0" if name.startswith("pcb_") else "white")
    page.paste(view, ((490-view.width)//2, (346-view.height)//2), view)
    page.save(folder / (name+".webp"), quality=90, method=6)


def save_summary(first, title, presentation):
    presentation.mkdir(exist_ok=True, parents=True)
    first.save(presentation / "contact_sheet.png")
    thumbnail(first, presentation, "contact_sheet")
    first.save(presentation / "board_reference.pdf", resolution=WIDTH*25.4/297, quality=96, title=title)


def worksheet(board, source, presentation):
    """A printable measuring sheet for boards without a complete interface model."""
    title = board.get("title") or board["id"].replace("_", " ")
    page = Page(None, title, board.get("variant") or "Board measurements and identification", 1)
    page.text(LEFT, 300, "Top view", 44, "title")
    page.text(1500, 300, "Sample record", 44, "title")
    # Use only the fixed upload locations, never an arbitrary path supplied in YAML.
    photos = [source/"reference/top.jpg", source/"reference/top.png"]
    preferred = board.get("evidence_files", {}).get("Top photograph", {}).get("path")
    if preferred == "reference/top.png":
        photos.reverse()
    photo = next((p for p in photos if p.is_file() and p.resolve().parent == source/"reference"), None)
    if photo:
        with Image.open(photo) as image:
            view = ImageOps.exif_transpose(image).convert("RGB")
            view.thumbnail((1270, 820), Image.Resampling.LANCZOS)
            page.paper.paste(view, (740-view.width//2, 805-view.height//2))
    else:
        for x in range(LEFT, 1381, 40):
            for y in range(408, 1210, 40):
                page.draw.ellipse((x-2,y-2,x+2,y+2),fill=RULE)
    caption = "Check orientation and scale on the sample." if photo else "Sketch the outline and mark pin 1. Grid is for notes only."
    page.text(LEFT, 1250, caption, 31, colour=MUTED)
    fields = [("Manufacturer","manufacturer"), ("Listing","part_number_aliexpress"),
              ("Revision","board_revision"), ("Width (mm)","breakout_pcb_width"),
              ("Height (mm)","breakout_pcb_height"), ("Thickness (mm)","thickness_mm"),
              ("Hole diameter (mm)","hole_diameter_mm"), ("Material","material")]
    page.rule(1500, 390, RIGHT, DEEP, 5)
    for index, (label, key) in enumerate(fields):
        y = 430 + 112*index
        page.text(1500, y, label, 32, limit=365)
        if board.get(key) is not None:
            page.text(RIGHT, y, board[key], 32, "number", DEEP, limit=400, anchor="rt")
        page.rule(1500, y+69, RIGHT)
    page.text(LEFT, 1360, "Markings and measurements", 38, "title")
    page.rule(LEFT, 1470, RIGHT)
    page.rule(LEFT, 1550, RIGHT)
    save_summary(page.paper, title, presentation)


def preview_gallery(first, second, presentation):
    thumbnail(second, presentation, "survey")
    thumbnail(first.crop((1570, 410, 2340, 1555)), presentation, "pinout")
    for path in (presentation / "images").glob("*.png"):
        with Image.open(path) as view:
            thumbnail(view, presentation, path.stem)


def create(board, presentation):
    images = presentation / "images"
    first = overview(board, images)
    second = details(board, images)
    save_summary(first, board["title"], presentation)
    preview_gallery(first, second, presentation)
    first.save(presentation / "contact_sheet.pdf", resolution=WIDTH*25.4/297, quality=96,
               save_all=True, append_images=[second], title=board["title"])
