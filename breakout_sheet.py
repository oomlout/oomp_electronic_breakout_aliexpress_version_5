"""Draw a one-page interface reference and a second page of supporting evidence."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from PIL import JpegImagePlugin  # Register the RGB PDF encoder even after PNG/WebP-only input.
from oomp_labels import board_labels, link_pdf
from breakout_interface import connector_rows, header_rows


FONTS = Path(__file__).parent / "webserver/static/fonts"
INK, MUTED, RULE = "#121212", "#586462", "#CBD9D7"
TEAL, DEEP, YELLOW = "#00B1B7", "#00676B", "#FEC601"
WIDTH, HEIGHT = 2400, 1697
LEFT, RIGHT = 100, 2300
LINKS = {"url":(94,1600,365,1655), "holder_url":(1910,1600,2240,1655)}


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
    def __init__(self, images, title, subtitle, number, board):
        self.images = images
        self.paper = Image.new("RGB", (WIDTH, HEIGHT), "white")
        self.draw = ImageDraw.Draw(self.paper)
        name, _, variant = title.partition(" · ")
        self.text(LEFT, 82, name + (f" ({variant})" if variant else ""), 74, "title", limit=2200)
        self.text(LEFT, 179, subtitle, 32, colour=MUTED, limit=2200)
        self.rule(LEFT, 1588, RIGHT)
        labels = board_labels(board)
        self.text(LEFT, 1613, labels["short_url"], 29, "title", DEEP)
        self.text(395, 1613, "BIP39  " + labels["bip39"], 26, "number", limit=605)
        self.text(1050, 1613, "MD5-6  " + labels["md5_6"], 26, "number")
        self.text(1335, 1613, "AI study. Verify on a physical board.", 26, colour=MUTED, limit=555)
        if labels["holder_url"]:
            caption = "OOBB holder (check fit)" if labels["holder_note"] else "OOBB holder"
            self.text(1915, 1613, caption, 26, "title", DEEP, limit=320)
        self.text(RIGHT, 1613, str(number), 26, "number", MUTED, anchor="rt")

    def text(self, x, y, value, size=32, role="text", colour=INK, limit=2200, anchor="lt"):
        value = " ".join(str(value).split()).replace("kΩ", "kOhm").replace("Ω", "ohm")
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

    def figure(self, name, x, y, width, height, wide=False):
        with Image.open(self.images / (name + ".png")) as source:
            im = source.convert("RGBA")
        if name.startswith("pcb_"):
            im = im.crop(im.getbbox())
        elif name == "schematic":
            # Exclude the A4 frame and trim whitespace around the interface.
            from PIL import ImageChops
            bottom = (.78 if wide > 8 else .72) if wide else .78
            im = im.crop((int(im.width*(.10 if wide else .29)), int(im.height*(.15 if wide else .20)),
                          int(im.width*(.95 if wide else .71)), int(im.height*bottom)))
            flat = Image.new("RGB", im.size, "white")
            flat.paste(im, mask=im.getchannel("A"))
            background = Image.new("RGB", im.size, flat.getpixel((0, 0)))
            bounds = ImageChops.difference(flat, background).getbbox()
            if bounds:
                left, top, right, bottom = bounds
                im = im.crop((left-6, top-6, right+6, bottom+6))
        scale = min(width / im.width, height / im.height)
        im = im.resize((round(im.width*scale), round(im.height*scale)), Image.Resampling.LANCZOS)
        self.paper.paste(im, (x + (width-im.width)//2, y + (height-im.height)//2), im)


def terminal_overview(board, images):
    spec = board["interface"]
    pins = connector_rows(spec)[0]
    size = f'{board["breakout_pcb_width"]} × {board["breakout_pcb_height"]} mm'
    summary = f'{len(pins)} terminals'
    page = Page(images, board["title"], f'Estimated board size {size} with {summary}.', 1, board)
    page.figure("pcb_isometric", 142, 309, 1316, 782)
    page.text(LEFT, 1148, "Fit study with estimated component sizes and positions", 34, "title", limit=1400)
    for i, (name, caption) in enumerate([("pcb_front", spec.get("front_view_caption", "Component side")), ("pcb_back", spec.get("back_view_caption", "Reverse")), ("dimensions", "Provisional mounting plan")]):
        x = LEFT + i * 432
        page.figure(name, x, 1218, 380 if i < 2 else 535, 266)
        page.text(x + (190 if i < 2 else 267), 1517, caption, 28, colour=MUTED, anchor="mt")
    x = 1600
    page.text(x, 280, "Terminal order", 48, "title")
    page.text(x, 362, spec.get("orientation", "Top view, J1 at bottom"), 30, colour=MUTED, limit=700)
    step = 700 / len(pins)
    for i, pin in enumerate(pins):
        cx = round(x + step * (i+0.5))
        page.draw.rectangle((round(x+i*step)+1, 433, round(x+(i+1)*step)-1, 575), fill=DEEP)
        r = min(41, round(step*.36))
        page.draw.ellipse((cx-r,504-r,cx+r,504+r), fill=YELLOW if i==0 else "white")
        page.text(cx, 503, pin.number, min(37, r), "number", anchor="mm")
        page.text(cx, 619, pin.signal, 43, "number", limit=step-8, anchor="mm")
    labels = spec.get("legend", [])
    step = min(64, 280 / len(pins))
    for i, (pin, label) in enumerate(zip(pins, labels)):
        y = round(694 + step*i)
        page.text(x, y, f"J1.{pin.pad}", min(30, int(step*.7)), "number", DEEP)
        page.text(x+150, y, label, min(32, int(step*.7)), limit=550)
    page.rule(x, 960, RIGHT, TEAL, 6)
    for i, (label, note) in enumerate(spec.get("survey", [])[:4]):
        page.text(x, 999+i*136, label, 35, "title", limit=700)
        page.text(x, 1054+i*136, note, 31, colour=MUTED, limit=700)
    return page.paper


def overview(board, images):
    interface = board["interface"]
    if interface.get("kind") == "mixed":
        return mixed_overview(board, images)
    if interface.get("kind") == "screw_terminal":
        return terminal_overview(board, images)
    top, bottom = header_rows(interface)
    rows = list(zip(top, reversed(bottom)))
    size = f'{board["breakout_pcb_width"]} × {board["breakout_pcb_height"]} mm'
    page = Page(images, board["title"],
                f'Nominal size {size}. Two {len(rows)}-pin headers on a {interface["pitch_mm"]} mm pitch, {interface["row_spacing_mm"]} mm apart.', 1, board)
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


def mixed_overview(board, images):
    spec = board["interface"]
    names = spec.get("pin_names", {})
    rows = connector_rows(spec)
    size = f'{board["breakout_pcb_width"]} × {board["breakout_pcb_height"]} mm'
    markers = bool(rows) and all(c.get("location_only") for c in spec["connectors"])
    heading = "Estimated contact positions" if markers else "Provisional connector fit study"
    from breakout_checks import provisional_label
    page = Page(images, board["title"], f'{provisional_label(board) or heading} · {size}', 1, board)
    page.figure("pcb_isometric", 142, 309, 1316, 782)
    caption = ("Markers show estimated centres. Copper and drills are unknown." if markers
               else "Fit study with estimated component sizes and positions")
    page.text(LEFT, 1148, caption, 34, "title", limit=1400)
    for i, (name, caption) in enumerate([("pcb_front", spec.get("front_view_caption", "Component side")), ("pcb_back", spec.get("back_view_caption", "Reverse")), ("dimensions", "Provisional mounting plan")]):
        x = LEFT + i * 432
        page.figure(name, x, 1218, 380 if i < 2 else 535, 266)
        page.text(x + (190 if i < 2 else 267), 1517, caption, 28, colour=MUTED, anchor="mt")
    page.text(1600, 280, "Connector positions", 48, "title")
    page.text(1600, 360, spec.get("orientation", "Component side"), 26, colour=MUTED, limit=700)
    if spec.get("guide_layout")=="indexed_rows":
        split=(len(rows)+1)//2
        for i,row in enumerate(rows):
            x=1600+362*(i//split)
            y=round(425+(i%split)*540/split)
            page.text(x,y,row[0].connector,24,"title",DEEP)
            span = str(row[0].number) if len(row)==1 else f"{row[0].number}–{row[-1].number}"
            page.text(x+68,y,span,23,"number")
            first,last=(names.get(p.signal,p.signal) for p in (row[0],row[-1]))
            label=first if all(names.get(p.signal,p.signal)==first for p in row) else f"{first} … {last}"
            page.text(x+166,y,label,23,limit=180)
        rows=[]
    if len(rows) > 8 and all(len(row) == 1 for row in rows):
        page.text(1600, 435, f'{len(rows)} individual contact locations', 32, 'title', DEEP)
        page.text(1600, 490, 'See the pinout guide for positions and descriptions.', 26, colour=MUTED, limit=700)
        rows = []
    row_step = min(130, 510/len(rows)) if rows else 0
    bar_height = min(56, round(row_step*.48))
    for i, row in enumerate(rows):
        y = round(430+i*row_step)
        page.text(1600, y, row[0].connector, min(30, round(row_step*.4)), "title", DEEP)
        step = 605/len(row)
        for j, pin in enumerate(row):
            x = 1695+step*j
            page.draw.rectangle((round(x),y,round(x+step-3),y+bar_height),fill=DEEP)
            page.text(x+step/2,y+bar_height/2,pin.number,min(25,round(row_step*.28)),"number", "white",anchor="mm")
            page.text(x+step/2,y+bar_height+min(28,round(row_step*.24)),names.get(pin.signal, pin.signal),
                      min(24,round(row_step*.25)),"number",limit=step-4,anchor="mm")
    if len(rows) == 1 and len(rows[0]) <= 5:
        for i, pin in enumerate(rows[0]):
            y = 600 + i*72
            page.text(1600, y, names.get(pin.signal, pin.signal), 25, "number", DEEP, limit=140)
            page.text(1750, y, spec["pin_descriptions"][pin.signal], 24, limit=560)
    page.rule(1600, 985, RIGHT, TEAL, 5)
    for i,(label,note) in enumerate(spec.get("survey",[])[:4]):
        page.text(1600, 1000+i*130, label, 32, "title", limit=700)
        page.text(1600, 1050+i*130, note, 27, colour=MUTED, limit=700)
    return page.paper


def details(board, images):
    page = Page(images, "Mounting and components",
                f'{board["title"]}. Confirm the hole pattern and component markings on a sample.', 2, board)
    page.figure("dimensions", LEFT, 260, 1160, 630)
    page.text(LEFT, 902, board["interface"].get("mounting_note") or "Provisional mounting dimensions in mm", 32, "title", limit=1160)
    spec = board["interface"]
    page.figure("schematic", LEFT, 1000, 670, 440,
                wide=len(connector_rows(spec)) if spec.get("kind") == "mixed" else 0)
    page.figure("pcb_back", 810, 1000, 450, 440)
    page.text(LEFT, 1470, "External connections only", 32, "title")
    page.text(810, 1470, spec.get("back_view_caption", "Underside"), 32, "title")
    page.text(1370, 280, "Component survey", 48, "title")
    page.text(1370, 365, "Candidate parts include unconfirmed packages.", 31, colour=MUTED, limit=930)
    page.rule(1370, 430, RIGHT, DEEP, 5)
    items = board["components"]
    step = min(117, 1060 // min(12, max(1, len(items))))
    for i, row in enumerate(items[:12]):
        y = 458 + step*i
        qty = row.get("quantity")
        name = row["item"] + (f"  × {qty}" if qty and qty != 1 else "")
        page.text(1370, y, name, min(35, step//3), "title", limit=910)
        detail = " — ".join(str(row[k]) for k in ("marking", "status") if row.get(k))
        page.text(1370, y+round(step*.42), detail, min(30, round(step*.3)), colour=MUTED, limit=910)
        page.rule(1370, y+step-14, RIGHT)
    if len(items) > 12:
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


def save_summary(first, title, presentation, board):
    presentation.mkdir(exist_ok=True, parents=True)
    first.save(presentation / "contact_sheet.png")
    thumbnail(first, presentation, "contact_sheet")
    first.save(presentation / "board_reference.pdf", resolution=WIDTH*25.4/297, quality=96, title=title)
    link_pdf(presentation / "board_reference.pdf", board, (WIDTH, HEIGHT), LINKS)


def worksheet(board, source, presentation):
    """A printable measuring sheet for boards without a complete interface model."""
    title = board.get("title") or board["id"].replace("_", " ")
    page = Page(None, title, board.get("variant") or "Board measurements and identification", 1, board)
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
    save_summary(page.paper, title, presentation, board)


def preview_gallery(first, second, presentation):
    thumbnail(second, presentation, "survey")
    for path in (presentation / "images").glob("*.png"):
        with Image.open(path) as view:
            thumbnail(view, presentation, path.stem)


def create(board, presentation):
    images = presentation / "images"
    first = overview(board, images)
    second = details(board, images)
    save_summary(first, board["title"], presentation, board)
    preview_gallery(first, second, presentation)
    # Both pages in one image for inline review. Keep the printable overview separate.
    combined = Image.new("RGB", (WIDTH, 2*HEIGHT+14), DEEP)
    combined.paste(first)
    combined.paste(second, (0, HEIGHT+14))
    combined.save(presentation / "survey.png")

    first.save(presentation / "contact_sheet.pdf", resolution=WIDTH*25.4/297, quality=96,
               save_all=True, append_images=[second], title=board["title"])
    link_pdf(presentation / "contact_sheet.pdf", board, (WIDTH, HEIGHT), LINKS)
