"""A4 connection guide. The diagram, pad table and CSV share one pin inventory."""
import csv
from html import escape
from PIL import ImageFont
from breakout_interface import connector_rows
from oomp_labels import board_labels

INK, DARK, TEAL, LIGHT = "#121212", "#00676B", "#00B1B7", "#E0F4F3"
GREY, RULE, PAPER = "#586462", "#CBD9D7", "#F6F5F0"
COLUMNS = ["Board pin", "Connector", "Local pad", "Signal", "Pin name", "Description"]


def inventory(board):
    spec = board["interface"]
    names = spec.get("pin_names", {})
    descriptions = spec.get("pin_descriptions", {})
    result = []
    for row in connector_rows(spec):
        for pin in row:
            name = names.get(pin.signal, pin.signal)
            detail = descriptions.get(pin.signal)
            if not detail and spec.get("legend"):
                detail = spec["legend"][pin.pad-1]
            if not detail and descriptions:
                raise ValueError(f"Add interface.pin_descriptions for {pin.signal}")
            result.append((*pin, name, detail or "Function unverified"))
    return result


def write_csv(board, path):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(COLUMNS)
        writer.writerows(inventory(board))


class Drawing:
    def __init__(self):
        self.body = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                     'width="297mm" height="210mm" viewBox="0 0 1680 1188">',
                     '<rect width="1680" height="1188" fill="white"/>']

    def rect(self, x, y, w, h, fill, line="none", r=0, stroke=2):
        self.body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{line}" stroke-width="{stroke}"/>')

    def path(self, points, colour=TEAL, stroke=2):
        coords = " ".join(f"{x},{y}" for x,y in points)
        self.body.append(f'<polyline points="{coords}" fill="none" stroke="{colour}" stroke-width="{stroke}"/>')

    def label(self, x, y, value, size=22, fill=INK, bold=False, anchor="start", limit=None, rotation=0):
        value = " ".join(str(value).split())
        if limit:
            face = ImageFont.truetype("arialbd.ttf" if bold else "arial.ttf", size)
            size = min(size, size * limit / max(1, face.getlength(value)))
        transform = f' transform="rotate({rotation} {x} {y})"' if rotation else ""
        self.body.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" '
                         f'font-weight="{700 if bold else 400}" fill="{fill}" text-anchor="{anchor}"{transform}>{escape(value)}</text>')

    def contact(self, x, y, pin, radius=16):
        fill = "#FEC601" if pin.number == 1 else "white"
        self.body.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{DARK}" stroke-width="2"/>')
        self.label(x, y+radius*.37, pin.number, int(radius*1.05), DARK, True, "middle")


def dual_headers(d, b, rows, names):
    spec = b["interface"]
    w, h = b["breakout_pcb_width"], b["breakout_pcb_height"]
    k = min(754/w, 368/h)
    cx, cy = 406, 565
    d.rect(cx-h*k/2, cy-w*k/2, h*k, w*k, "white", INK, 9, 3)
    for u,v in b.get("mounting_holes") or []:
        x,y = cx-v*k, cy-u*k
        r = b["hole_diameter_mm"]*k/2
        d.body.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{RULE}" stroke-width="2" fill="{PAPER}"/>')
    for side, row in zip((-1,1), rows):
        x = cx+side*spec["row_spacing_mm"]*k/2
        step = spec["pitch_mm"]*k
        length = step*len(row)
        d.rect(x-step/2,cy-length/2,step,length,LIGHT,DARK,5)
        for j,pin in enumerate(row if side < 0 else reversed(row)):
            y = cy + step*(j-(len(row)-1)/2)
            d.path([(x,y),(x+side*60,y)])
            d.contact(x,y,pin,min(17,step*.4))
            d.label(x+side*73,y+8,names[pin.number],25,INK,True,"end" if side<0 else "start",125)
        d.label(x-side*50,cy-length/2+24,row[0].connector,19,GREY,True,"middle")
    if spec.get("port_label"):
        y = cy+w*k/2
        d.rect(cx-66,y-41,132,53,PAPER,INK,6)
        d.label(cx,y-8,spec["port_label"],20,INK,True,"middle",120)
    aux = b.get("electronics",{}).get("icsp_classic_pin_order")
    if aux:
        d.label(80,1005,"Classic ICSP order. Confirm pin 1 on the board.",19,GREY,True,limit=646)
        for i,signal in enumerate(aux):
            d.label(80+i*110,1036,f"{i+1}  {signal}",19,INK,True,limit=105)


def connector_bank(d, b, rows, names):
    spec = b["interface"]
    w,h = b["breakout_pcb_width"], b["breakout_pcb_height"]
    k = min(608/w, (465 if sum(map(len, rows))>15 else 630)/h)
    cx,cy = 406,600
    x0,y0 = cx-w*k/2,cy-h*k/2
    d.rect(x0,y0,w*k,h*k,"white",INK,9,3)
    groups = {True: [], False: []}
    for index, row in enumerate(rows):
        if spec.get("kind") == "mixed":
            group = spec["connectors"][index]
            pitch, y = group["pitch_mm"], group["pad1_mm"][1]
            left = min(group["pad1_mm"][0], group["pad1_mm"][0]+group["direction"]*(len(row)-1)*pitch)
        else:
            pitch, y = spec["pitch_mm"], h-spec["pad_inset_mm"]
            left = (w-(len(row)-1)*pitch)/2
        x, y = x0+left*k, y0+y*k
        top = y < cy
        step = pitch*k
        radius = min(18,step*.425)
        width = step*len(row)
        d.rect(x-step/2,y-step/2,width,step,LIGHT,DARK,4)
        d.label(x+(len(row)-1)*step/2,y+(step/2+28 if top else -step/2-12),row[0].connector,21,GREY,True,"middle")
        for i,pin in enumerate(row):
            groups[top].append((x+i*step,y,pin,radius))
    for top, group in groups.items():
        sign = -1 if top else 1
        dense = len(group)>7
        step = min(108,665/max(1,len(group)))
        for j,(x,y,pin,r) in enumerate(sorted(group)):
            tx = cx+step*(j-(len(group)-1)/2)
            edge = cy+sign*h*k/2
            d.path([(x,y),(x,edge+sign*7),(tx,edge+sign*48),(tx,edge+sign*60)])
            d.contact(x,y,pin,r)
            if dense:
                d.label(tx+6,edge+sign*70,names[pin.number],19,DARK,True,"start" if top else "end",104,-90)
            else:
                d.label(tx,edge+sign*81+8,names[pin.number],22,INK,True,"middle",step-6)


def svg(board):
    d = Drawing()
    spec = board["interface"]
    rows = connector_rows(spec)
    pins = inventory(board)
    names = {p[0]:p[4] for p in pins}
    bank = spec.get("kind") in ("screw_terminal", "mixed")
    title, _, variant = board["title"].partition(" · ")
    heading = title + " pinout" + (f" ({variant})" if variant else "")
    d.label(80,92,heading,51,INK,True,limit=1510)
    caption = spec.get("orientation")
    if not bank:
        caption = "Top view, pin 1 at upper left. Count counterclockwise."
    d.label(406,154,caption or "Component side",20,GREY,False,"middle",650)
    if bank:
        connector_bank(d,board,rows,names)
    else:
        dual_headers(d,board,rows,names)
    columns = (780,850,963,1112)
    for x,title in zip(columns,("Pin","Pad","Name","Description")):
        d.label(x,154,title,22,INK,True)
    d.path([(780,167),(1600,167)],TEAL,3)
    step = min(62,880/len(pins))
    size = min(22,int(step*.7))
    for i,(number,ref,pad,signal,name,desc) in enumerate(pins):
        y = 168+i*step
        if i:
            separate = pins[i-1][1]!=ref
            d.path([(780,y),(1600,y)],TEAL if separate else RULE,2 if separate else 1)
        for j,(value,limit) in enumerate(zip((number,f"{ref}.{pad}",name,desc),(58,100,139,485))):
            d.label(columns[j],y+step*.5+size*.34,value,size,INK,j==2,limit=limit)
    codes = board_labels(board)
    d.path([(80,1068),(1600,1068)],RULE)
    for key,x,label in [("url",80,codes["short_url"]),("holder_url",894,"OOBB holder")]:
        if codes.get(key):
            d.body.append(f'<a xlink:href="{escape(codes[key],quote=True)}">')
            d.label(x,1101,label,20,DARK,True)
            d.body.append('</a>')
    d.label(275,1101,"BIP39  "+codes["bip39"],18,INK,limit=395)
    d.label(696,1101,"MD5-6  "+codes["md5_6"],18,INK)
    if codes.get("holder_note"):
        d.label(1045,1101,"Check fit. Holder dimensions differ.",18,GREY)
    d.label(80,1136,spec.get("pinout_note","Check against the physical board."),18,GREY,limit=1220)
    d.label(1600,1136,"AI-generated reference",17,GREY,anchor="end")
    return "\n".join(d.body+["</svg>"])+"\n"
