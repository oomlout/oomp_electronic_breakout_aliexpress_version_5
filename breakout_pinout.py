"""A4 connection guide. The diagram, pad table and CSV share one pin inventory."""
import csv
from html import escape
from PIL import ImageFont
from breakout_interface import connector_rows
from breakout_leaders import route_bank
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

    def contact(self, x, y, pin, radius=16, *, compact=False):
        fill = "#FEC601" if pin.number == 1 else "white"
        stroke=1.2 if compact else 2
        self.body.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{DARK}" stroke-width="{stroke}"/>')
        size=round(radius*1.24) if compact else int(radius*1.05)
        self.label(x, y+(size*.35 if compact else radius*.37), pin.number, size, DARK, True, "middle")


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
    from breakout_mixed import connector_groups, pad_positions
    spec = b["interface"]
    w,h = b["breakout_pcb_width"], b["breakout_pcb_height"]
    connectors = connector_groups(spec)
    positions = [pad_positions(g) for g in connectors]
    def vertical(points):
        return points[0][1] != points[-1][1]
    has_vertical = any(g["angle"] in (0,180) if "row_spacing_mm" in g else vertical(pts)
                       for g,pts in zip(connectors,positions))
    k = min((436 if has_vertical else 608)/w, (465 if sum(map(len, rows))>15 else 630)/h)
    cx,cy = 406,600
    # A single dense top bank has no labels below. Leave space for the
    # rotated names (92 offset + 104 maximum length) below the caption.
    if (len(connectors) == 1 and len(rows) == 1 and len(rows[0]) > 7
            and not has_vertical and connectors[0].get("label_edge") == "top"):
        cy = max(cy, 154 + 24 + 92 + 104 + h*k/2)
    x0,y0 = cx-w*k/2,cy-h*k/2
    from breakout_outline import for_board
    profile = for_board(b)
    if profile:
        d.body.append(profile.svg(x0,y0,k,3,INK,"white"))
    else:
        d.rect(x0,y0,w*k,h*k,"white",INK,9,3)
    inline_refs, obstacles = [], []
    for u,v in b.get("mounting_holes") or []:
        r = b["hole_diameter_mm"]*k/2
        obstacles.append((cx+u*k,cy-v*k,r,r))
        d.body.append(f'<circle cx="{cx+u*k}" cy="{cy-v*k}" r="{r}" stroke="{RULE}" stroke-width="2" fill="{PAPER}"/>')
    groups = {True: [], False: []}
    for index, row in enumerate(rows):
        if spec.get("kind") == "mixed":
            group = connectors[index]
            pitch = group["pitch_mm"]
            left, y = positions[index][0]
            if group.get("label_edge")=="inline":
                if "row_spacing_mm" in group or len(row)<2:
                    raise ValueError("Inline labels need one regular row")
                step = pitch*k
                # When two rows share the edge, route the inner row into the
                # board instead of squeezing names between adjacent markers.
                if not vertical(positions[index]) and step < 48:
                    pts = [(x0+u*k,y0+v*k) for u,v in positions[index]]
                    sign = -1 if pts[0][1] > cy else 1
                    gap = min(68, (w*k-60)/len(pts))
                    half = gap*(len(pts)-1)/2
                    middle = max(x0+half+30,min(x0+w*k-half-30,(pts[0][0]+pts[-1][0])/2))
                    targets = [middle-half+i*gap for i in range(len(pts))]
                    paths = route_bank(pts,targets,pts[0][1],sign)
                    for path in paths:
                        d.path(path)
                    for pin,path in zip(row,paths):
                        d.contact(*path[0],pin,min(15,step*.4))
                        tx,ty = path[-1]
                        d.label(tx,ty+sign*18+7,names[pin.number],22,DARK,True,"middle",gap-4)
                        obstacles.append((tx,ty+sign*18,min(gap/2,7*len(names[pin.number])),12))
                    inline_refs.append((group,pts,step,sign))
                    continue
                for pin,(u,v) in zip(row,positions[index]):
                    x,py = x0+u*k,y0+v*k
                    radius=min(12,step*.22)
                    d.contact(x,py,pin,radius)
                    d.label(x,py+radius*2.18,names[pin.number],min(14,int(step*.26)),
                            DARK,True,"middle",step-2)
                d.label(x0+left*k-step*.55,y0+y*k+4,group["ref"],14,GREY,True,"end")
                continue
            if "row_spacing_mm" in group:
                # Preserve a single housing and reference. Each lane has its
                # own leaders and keeps the footprint's odd/even numbering.
                pts = positions[index]
                xs, ys = zip(*pts)
                x1, x2 = x0+min(xs)*k, x0+max(xs)*k
                y1, y2 = y0+min(ys)*k, y0+max(ys)*k
                lane = len(row)//2
                step = min(pitch, group["row_spacing_mm"])*k
                d.rect(x1-step/2,y1-step/2,x2-x1+step,y2-y1+step,LIGHT,DARK,4)
                upright = group["angle"] in (0,180)
                if upright:
                    d.label((x1+x2)/2,y1-step/2-9,group["ref"],18,GREY,True,"middle")
                else:
                    d.label(x2+step/2+9,(y1+y2)/2+6,group["ref"],18,GREY,True)
                for j, (pin,(u,v)) in enumerate(zip(row,pts)):
                    x, py = x0+u*k, y0+v*k
                    radius = min(18,step*.425)
                    if upright:
                        sign = -1 if j<lane else 1
                        edge = cx+sign*w*k/2
                        d.path([(x,py),(edge+sign*23,py)])
                        d.contact(x,py,pin,radius)
                        d.label(edge+sign*30,py+7,names[pin.number],min(21,int(step*.8)),DARK,True,
                                "end" if sign < 0 else "start",100)
                    elif group.get("label_edge") == ("top" if j>=lane else "bottom"):
                        # A second connector or a slot may obstruct the long
                        # leader to the far side. Label this inner lane locally.
                        sign = 1 if j>=lane else -1
                        d.path([(x,py),(x,py+sign*(step/2+6))])
                        d.contact(x,py,pin,radius)
                        d.label(x,py+sign*(step/2+18)+6,names[pin.number],17,DARK,True,"middle",step-2)
                    else:
                        groups[j<lane].append((x,py,pin,radius))
                continue
            if vertical(positions[index]):
                x, y = x0+left*k, y0+y*k
                sign = -1 if x < cx else 1
                edge = cx + sign*w*k/2
                step = pitch*k
                if group["family"] != "contact_row":
                    d.rect(x-step/2,y-step/2,step,step*len(row),LIGHT,DARK,4)
                if group.get("label_edge") == "split":
                    if len(row) != 2:
                        raise ValueError("Split leaders require a vertical pair")
                    side = -1 if group.get("bank_faces") == "right" else 1
                    if group["family"] == "contact_row":
                        # A surveyed pair has no housing. Keep its reference by
                        # the two markers, clear of the board edge and leaders.
                        default_side = "left" if x > cx+w*k/3 else "right"
                        side = -1 if group.get("ref_side", default_side) == "left" else 1
                        d.label(x+side*(step*.425+8), y+step/2+5, row[0].connector, 16, GREY,
                                True, "end" if side < 0 else "start")
                    else:
                        d.label(x+side*22,y-step/2-8,row[0].connector,17,GREY,True,"middle")
                    for j,pin in enumerate(row):
                        groups[j == 0].append((x,y+j*step,pin,min(18,step*.425)))
                    continue
                tx = x-sign*(step/2+25)
                # A split pair routes its two leaders along the same X column.
                # Leave a text-width gap on the inside of each such column.
                for col in sorted((x0+pts[0][0]*k for g,pts in zip(connectors,positions)
                                   if g.get("label_edge") == "split" and vertical(pts)),
                                  reverse=sign > 0):
                    if abs(tx-col) < 19:
                        tx = col-sign*19
                # Move the reference beside an observed pin if an interior
                # land occupies the midpoint of this vertical row.
                ref_index = (len(row)-1)/2
                if "ref_pin" in group:
                    pin_number = group["ref_pin"]
                    if type(pin_number) is not int or not 1 <= pin_number <= len(row):
                        raise ValueError("ref_pin must be a one-based position in the row")
                    ref_index = pin_number-1
                d.label(tx,y+ref_index*step+6,row[0].connector,18,GREY,True,"middle")
                for j,pin in enumerate(row):
                    py = y+j*step
                    d.path([(x,py),(edge+sign*23,py)])
                    d.contact(x,py,pin,min(18,step*.425))
                    d.label(edge+sign*30,py+7,names[pin.number],min(21,int(step*.8)),DARK,True,
                            "end" if sign < 0 else "start",100)
                continue
        else:
            pitch, y = spec["pitch_mm"], h-spec["pad_inset_mm"]
            left = (w-(len(row)-1)*pitch)/2
        x, y = x0+left*k, y0+y*k
        if (spec.get("kind") == "mixed" and len(row) == 1
                and group.get("location_only") and group.get("label_edge") in ("left", "right")):
            # Closely spaced independent locations in a vertical column need
            # separate horizontal leaders; routing them all to the top merges them.
            sign = -1 if group["label_edge"] == "left" else 1
            edge = cx + sign*w*k/2
            isolated = sum(g.get("label_edge") == group["label_edge"] for g in connectors) == 1
            radius = min(12 if isolated else 7, pitch*k*.42)
            d.path([(x, y), (edge+sign*12, y)])
            d.label(x-sign*(radius+5), y+(4 if isolated else 3), row[0].connector, 12 if isolated else 9, GREY, True,
                    "end" if sign > 0 else "start")
            d.contact(x, y, row[0], radius)
            d.label(edge+sign*18, y+(5 if isolated else 4), names[row[0].number], 16 if isolated else 11, DARK, True,
                    "start" if sign > 0 else "end", 100)
            continue
        top = y < cy
        if spec.get("kind") == "mixed" and "label_edge" in group:
            if group["label_edge"] not in ("top", "bottom"):
                raise ValueError("Horizontal leaders require top or bottom")
            top = group["label_edge"] == "top"
        step = pitch*k
        radius = min(18,step*.425)
        width = step*len(row)
        surveyed = spec.get("kind") == "mixed" and group["family"] == "contact_row"
        if not surveyed:
            d.rect(x-step/2,y-step/2,width,step,LIGHT,DARK,4)
        if surveyed:
            # The row reference must not occupy the next row of a shared housing.
            left_side = group.get("ref_side") == "left"
            if "ref_side" not in group:
                right = x+width-step+radius
                left_side = any(g.get("label_edge") == "split" and
                                right < x0+pts[0][0]*k < right+34
                                for g,pts in zip(connectors,positions))
            tx = x-radius-9 if left_side else x+width-step+radius+9
            # A near-full-width row can leave less than one reference
            # label between the last marker and the vertical outline.
            clearance = 12*len(row[0].connector)+6
            if left_side and tx < x0+clearance:
                tx = min(tx,x0-9)
            elif not left_side and tx > x0+w*k-clearance:
                tx = max(tx,x0+w*k+9)
            d.label(tx,y+6,row[0].connector,18,GREY,True,"end" if left_side else "start")
        elif len(row) == 1 and spec.get("kind") == "mixed" and group.get("ref_side") in ("left", "right"):
            sign = -1 if group["ref_side"] == "left" else 1
            d.label(x+sign*(step/2+10),y+6,row[0].connector,18,GREY,True,"end" if sign < 0 else "start")
        elif len(row) == 1:
            ty = y+(step/2+28 if top else -step/2-12)
            adjacent = next((g["label_edge"] for g,pts in zip(connectors,positions)
                             if len(pts) == 1 and g.get("label_edge") in ("left", "right")
                             and abs(y0+pts[0][1]*k-ty) < 18 and abs(x0+pts[0][0]*k-x) < 50), None)
            if adjacent:
                side = 1 if adjacent == "left" else -1
                d.label(x+side*(radius+10),y+6,row[0].connector,18,GREY,True,"start" if side > 0 else "end")
            else:
                d.label(x,ty,row[0].connector,18,GREY,True,"middle")
        elif top != (y < cy):
            d.label(x+width-step/2+9,y+6,row[0].connector,18,GREY,True)
        else:
            d.label(x+(len(row)-1)*step/2,y+(step/2+28 if top else -step/2-12),row[0].connector,21,GREY,True,"middle")
        for i,pin in enumerate(row):
            groups[top].append((x+i*step,y,pin,radius))
    # Resolve references after every inline label is placed, independent of
    # inventory order. A second bank can send its leaders towards this row.
    for group, pts, step, sign in inline_refs:
        name = group["ref"]
        half = 6*len(name)
        y = pts[0][1]
        left = pts[0][0]-step*.75-half
        right = pts[-1][0]+step*.75+half
        sides = [left,right] if group.get("ref_side") != "right" else [right,left]
        options = [(x,y) for x in sides] + [((pts[0][0]+pts[-1][0])/2,y-sign*34)]
        for x,py in options:
            if all(abs(x-u)>half+rx+5 or abs(py-v)>ry+14 for u,v,rx,ry in obstacles):
                break
        else:
            raise ValueError(f"Check inline reference clearance for {name}")
        d.label(x,py+6,name,18,GREY,True,"middle")
        obstacles.append((x,py,half,10))
    for top, group in groups.items():
        sign = -1 if top else 1
        dense = len(group)>7
        step = min(108,665/max(1,len(group)))
        ordered = sorted(group, key=lambda p: (p[0], p[1], p[2].number))
        edge = cy+sign*h*k/2
        targets = [cx+step*(j-(len(group)-1)/2) for j in range(len(group))]
        # Avoid a tiny dogleg when the entire bank fits at its physical pitch.
        if ordered and max(abs(p[0]-t) for p,t in zip(ordered,targets)) < min(14,step/6):
            targets = [p[0] for p in ordered]
        paths = route_bank([(x,y) for x,y,_,_ in ordered], targets, edge, sign)
        # The narrow white clearance follows the Electronic Project guide.
        # Paint all leaders beneath the numbered contacts.
        for path in paths:
            d.path(path, "white", 5)
        for path in paths:
            d.path(path)
        for (x,y,pin,r), tx in zip(ordered,targets):
            d.contact(x,y,pin,r)
            if dense:
                d.label(tx+6,edge+sign*92,names[pin.number],19,DARK,True,"start" if top else "end",104,-90)
            else:
                d.label(tx,edge+sign*103+8,names[pin.number],22,INK,True,"middle",step-6)


def indexed_frame(width, height, row_count, split_faces=False, key_columns=2, wide_outline=False, single_table=False, compact_key=False):
    # A shorter key frees vertical space for fine-pitch rows.
    extra = max(0, 470-66*((row_count+key_columns-1)//key_columns))
    if compact_key:
        if split_faces or key_columns != 1 or single_table or not 1 <= row_count <= 8:
            raise ValueError("Compact key needs one projected outline and up to eight stacked lines")
        extra = 254
    if split_faces:
        return min(306/width,(234+extra)/height),335+extra/2,extra
    # Fine-pitch rows can use the side margins while retaining a gap
    # to the first table at x=780. Keep the key and title aligned.
    span = 1080 if single_table else (680 if wide_outline else 640)
    return min(span/width,(266+extra)/height),319+extra/2,extra


def wrapped_key(rows, width):
    """Wrap only the printed key. Keep all physical rows and their numbering intact."""
    if type(width) is not int or not 2 <= width <= 12:
        raise ValueError("Use a key wrap width from 2 to 12")
    lines = []
    used = 0
    for row in rows:
        # Keep a whole short bank together and allow a slot for each J reference.
        for start in range(0, len(row), width):
            block = row[start:start+width]
            cost = 1 + len(block)
            if not lines or used + cost > width + 1 or start:
                lines.append([])
                used = 0
            lines[-1].append(block)
            used += cost
    if len(lines) > 9:
        raise ValueError("Wrapped row key needs more than nine lines")
    return lines


def detail_keys(spec, groups, rows):
    """A paired detail uses the two sides in physical order, with one key per socket."""
    vertical = spec.get("vertical_details", False)
    adjacent = spec.get("adjacent_details", False)
    if spec.get("landscape_details"):
        refs = [g["ref"] for g in groups]
        if (len(refs) >= 5 and spec.get("detail_refs") == refs[-4:-2] and
                spec.get("second_detail_refs") == refs[-2:] and spec.get("single_table")
                and not vertical and not adjacent):
            return wrapped_key(rows[:-4], spec["key_wrap"]) + [rows[-4:-2], rows[-2:]]
        if (vertical or adjacent or not spec.get("single_table") or len(refs) < 3 or
                spec.get("detail_refs") != refs[-2:-1] or spec.get("second_detail_refs") != refs[-1:]):
            raise ValueError("Landscape details require the last two rows and one table")
        return wrapped_key(rows[:-2],spec["key_wrap"]) + [[r] for r in rows[-2:]]
    if adjacent and (vertical or "detail_refs" not in spec or "second_detail_refs" not in spec):
        raise ValueError("Adjacent details require two horizontal groups")
    if vertical and not ("detail_refs" in spec and "second_detail_refs" in spec):
        raise ValueError("Vertical details require two groups")
    if "second_detail_refs" not in spec:
        return wrapped_key(rows, spec["key_wrap"])
    result = []
    start = 0
    refs = [g["ref"] for g in groups]
    for detail in (spec["detail_refs"], spec["second_detail_refs"]):
        if not detail or detail[0] not in refs[start:]:
            raise ValueError("Check paired detail groups")
        first = refs.index(detail[0], start)
        end = first + len(detail)
        if adjacent and start and first != start:
            raise ValueError("Adjacent details cannot skip intervening rows")
        if ((first == start and not ((vertical or adjacent) and start)) or refs[first:end] != detail or
                sum(len(r) for r in rows[first:end]) > 12 or len(detail) > 3):
            raise ValueError("Each detail follows its own bank with up to 12 positions")
        result.extend(wrapped_key(rows[start:first],spec["key_wrap"]))
        result.append(rows[first:end])
        start = end
    if start != len(rows):
        raise ValueError("Unexpected rows after the second detail")
    return result


def detail_frame(spec, width, height, lines, groups, key="detail_refs"):
    """Keep a portrait outline beside a magnified group in the same orientation."""
    from breakout_mixed import pad_positions
    detail = spec[key]
    landscape = spec.get("landscape_details", False)
    side = spec.get("side_detail", False)
    if side and (landscape or "second_detail_refs" in spec or spec.get("vertical_details")
                 or spec.get("adjacent_details") or detail != [groups[-1]["ref"]]):
        raise ValueError("Side detail requires only the final row")
    if (not isinstance(detail, list) or not detail or len(set(detail)) != len(detail)
            or not 1 <= lines <= (8 if side else 6) or spec.get("split_faces")
            or bool(spec.get("single_table")) != bool(landscape)
            or not spec.get("key_wrap") or spec.get("key_columns") != 1
            or not str(spec.get("detail_title", "")).strip()):
        raise ValueError("Check detail title, rows, wrapped key length and table layout")
    if "second_detail_refs" not in spec and (len(detail) >= len(groups) or detail != [g["ref"] for g in groups[-len(detail):]]):
        raise ValueError("Use the final connector groups in order for the detail")
    points = [pt for g in groups if g["ref"] in detail for pt in pad_positions(g)]
    x, y = zip(*points)
    if side:
        if len(y)<2 or max(x)-min(x)>.001 or any(b <= a for a,b in zip(y,y[1:])):
            raise ValueError("Side detail must read down one column")
        scale = min(572/width,286/height)
        zoom = min(660/(max(y)-min(y)), 8*scale)
        if zoom <= scale:
            raise ValueError("Side detail cannot enlarge the row")
        return scale, zoom, x[0], (min(y)+max(y))/2
    if landscape:
        # Keep a full-width landscape board above the key. The two insets
        # allow a horizontal card socket and vertical USB tails on one page.
        scale = min(1020/width,600/height)
        if len(detail) == 2:
            # For split links, keep both halves at the same magnification.
            pairs = [list(pad_positions(g)) for g in groups if g["ref"] in detail]
            if (len(pairs) != 2 or not 2 <= len(pairs[0]) == len(pairs[1]) <= 4
                    or pairs[0][0][1] >= pairs[1][0][1]
                    or any(abs(v-bank[0][1]) > .001 or u <= prev[0]
                           for bank in pairs for prev,(u,v) in zip(bank,bank[1:]))):
                raise ValueError("Use two horizontal rows in top to bottom order")
            zoom = min(208/(max(x)-min(x)), 76/(max(y)-min(y)), 6*scale)
            if zoom <= scale:
                raise ValueError("Landscape detail cannot enlarge the pair")
            return scale, zoom, (max(x)+min(x))/2, (max(y)+min(y))/2
        horizontal = key == "detail_refs"
        along, across = (x, y) if horizontal else (y, x)
        if len(along)<2 or max(across)-min(across)>.001 or any(b <= a for a,b in zip(along,along[1:])):
            raise ValueError("Landscape details require one horizontal then one vertical row")
        zoom = min((220 if horizontal else 86)/(max(along)-min(along)),6*scale)
        if zoom <= scale:
            raise ValueError("Landscape detail cannot enlarge the row")
        return scale, zoom, (max(x)+min(x))/2, (max(y)+min(y))/2
    scale = min(310/width, 520/height)
    vertical = spec.get("vertical_details", False)
    zoom = min(300/max(max(x)-min(x),.1), (312 if vertical else 240)/max(max(y)-min(y),.1), 6*scale)
    if vertical:
        if max(x)-min(x)>.001 or any(b <= a for a,b in zip(y,y[1:])):
            raise ValueError("Vertical detail contacts must run down one column")
    elif "second_detail_refs" in spec and max(y)-min(y)>.001:
        raise ValueError("Paired details must be horizontal")
    if zoom <= scale:
        raise ValueError("Detail cannot enlarge the selected group")
    mx,my = (max(x)+min(x))/2, (max(y)+min(y))/2
    return scale, zoom, mx, my


def detail_panels(spec):
    """Reference key, caption, centre and half-size for each enlarged view."""
    if "detail_refs" not in spec:
        return []
    if spec.get("side_detail"):
        return [("detail_refs", "A", 115, 587, 35, 384)]
    if spec.get("landscape_details"):
        return [("detail_refs","A",929,888,173,58),("second_detail_refs","B",929,1010,173,58)]
    if spec.get("vertical_details"):
        return [("detail_refs","A",492,476,81,181),("second_detail_refs","B",668,476,81,181)]
    if "second_detail_refs" in spec:
        return [("detail_refs","A",580,356,169,90),("second_detail_refs","B",580,570,169,90)]
    return [("detail_refs","A",580,441,169,148)]


def indexed_rows(d, board, rows, pins, names):
    """Number a dense outline and expand each row in physical order below it."""
    from breakout_mixed import connector_groups, pad_positions
    from breakout_outline import for_board
    from math import dist
    groups = connector_groups(board["interface"])
    columns=board["interface"].get("key_columns",2)
    if type(columns) is not int or columns not in (1,2):
        raise ValueError("Use one or two indexed key columns")
    half=(len(rows)+columns-1)//columns
    # Reserve 45 units per label in the widest row of each key column.
    # A long row can borrow the spare width alongside short rows or tabs.
    left=max(map(len,rows[:half]),default=0)
    right=max(map(len,rows[half:]),default=0)
    wrapped = None
    if "key_wrap" in board["interface"]:
        if columns != 1:
            raise ValueError("Wrapped keys require one key column")
        wrapped = detail_keys(board["interface"], groups, rows)
    def printable(group):
        if group["family"] == "header":
            rear_strip = (group.get("face") == "rear" and group.get("pitch_mm") == 2.54
                          and group.get("id") == f'electronic_connector_header_2_54_mm_pitch_through_hole_{len(group["pads"])}_pin')
            return ((group.get("pads_only") is True or rear_strip) and not group.get("location_only")
                    and "row_spacing_mm" not in group and not group.get("bank_faces"))
        return group["family"] in ("contact_row","solder_land") and group.get("location_only")
    if (not 2 <= len(rows) <= 18 or (not wrapped and (half>9 or left+right>12))
            or not all(map(printable,groups))):
        raise ValueError("Indexed drawing requires 2 to 18 surveyed rows with at most 12 contacts across both key columns")
    w,h=board["breakout_pcb_width"],board["breakout_pcb_height"]
    separate=board["interface"].get("split_faces",False)
    single_table = board["interface"].get("single_table", False)
    if single_table and (separate or len(pins) > 41):
        raise ValueError("Use one face and at most 41 contacts for a single indexed table")
    compact=board["interface"].get("compact_key",False)
    if compact and (not wrapped or "detail_refs" in board["interface"]):
        raise ValueError("Compact key requires wrapped rows without detail panels")
    k,center,extra=indexed_frame(w,h,len(wrapped or rows),separate,columns,
                                 board["interface"].get("wide_outline",False),single_table,compact)
    origins={"front":239,"rear":573} if separate else {"front":(590 if single_table else 406)}
    detail = board["interface"].get("detail_refs")
    second = board["interface"].get("second_detail_refs")
    landscape = board["interface"].get("landscape_details",False)
    side = board["interface"].get("side_detail",False)
    if side and not (detail and wrapped):
        raise ValueError("Provide the side detail row and wrap the key")
    if landscape and not (detail and second and wrapped):
        raise ValueError("Provide both landscape detail rows and wrap the key")
    if second is not None and (not second or not detail):
        raise ValueError("Supply both detail groups")
    if detail is not None:
        k,zoom,mx,my=detail_frame(board["interface"],w,h,len(wrapped or []),groups)
        origins,center,extra=({"front":590},483,295) if landscape else ({"front":230},448,252)
        if side:
            origins,center,extra={"front":452},337,28
    faces=[g.get("face","front") if separate else "front" for g in groups]
    if set(faces)!=set(origins):
        raise ValueError("Separate outlines require both front and rear positions")
    y0=center-h*k/2
    profile=for_board(board)
    occupied=[]
    for face,cx in origins.items():
        x0=cx-w*k/2
        if separate:
            caption="Front" if face=="front" else "Rear viewed through front"
            d.label(cx,199,caption,18,DARK,True,"middle",306)
        if profile:
            d.body.append(profile.svg(x0,y0,k,3,INK,"white"))
        else:
            d.rect(x0,y0,w*k,h*k,"white",INK,0 if board.get("corner_radius_mm")==0 else 9,3)
        for u,v in board.get("mounting_holes") or []:
            x,y,r=cx+u*k,center-v*k,board["hole_diameter_mm"]*k/2
            occupied.append(((x,y),r))
            d.body.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{RULE}" stroke-width="2" fill="{PAPER}"/>')
    starts=[origins[face]-w*k/2 for face,g in zip(faces,groups) for _ in g["pads"]]
    positions=[(x0+u*k,y0+v*k) for x0,(u,v) in zip(starts,(p for g in groups for p in pad_positions(g)),strict=True)]
    refs = [g["ref"] for g in groups for _ in g["pads"]]
    in_detail = [ref in (detail or []) or ref in (second or []) for ref in refs]
    locators = []
    full_positions = positions.copy()
    for key,letter,cx,cy,half_width,half_height in detail_panels(board["interface"]):
        bank = board["interface"][key]
        # Keep a locator dot for every enlarged position on the full outline.
        # Tags distinguish the location from its numbered print callout.
        k,zoom,mx,my=detail_frame(board["interface"],w,h,len(wrapped),groups,key)
        dx,dy=origins["front"]+(mx-w/2)*k,center+(my-h/2)*k
        if side:
            d.label(cx,188,board["interface"]["detail_title"],17,INK,True,"middle",88)
            d.label(cx,cy+half_height-15,bank[0],17,DARK,True,"middle",60)
        elif landscape:
            if letter=="A":
                d.label(cx,816,board["interface"]["detail_title"],18,INK,True,"middle",338)
            for index, ref in enumerate(bank):
                d.label(cx+half_width-13,cy-half_height+23+index*78,ref,16,DARK,True,"end",45)
        elif letter=="A":
            d.label(580,218 if second else 242,board["interface"]["detail_title"],22,INK,True,"middle",326)
            d.label(580,247 if second else 271,"Enlarged view in the same orientation",16,GREY,False,"middle",326)
        flags = [ref in bank for ref in refs]
        hx=max(abs(x-dx) for (x,y),flag in zip(full_positions,flags) if flag)+5
        hy=max(abs(y-dy) for (x,y),flag in zip(full_positions,flags) if flag)+5
        if any(abs(dx-x)<hx+u+2 and abs(dy-y)<hy+v+20 for x,y,u,v in locators):
            raise ValueError("Detail locators overlap")
        locators.append((dx,dy,hx,hy))
        d.rect(dx-hx,dy-hy,2*hx,2*hy,"none",TEAL,2,1.4)
        # Near the top edge, move the letter completely above the outline.
        label_y = dy-hy-9
        if y0-3 < label_y < y0+16:
            label_y = y0-5
        d.label(dx,label_y,letter,16,DARK,True,"middle")
        d.rect(cx-half_width,cy-half_height,2*half_width,2*half_height,"none",RULE,4,1.6)
        d.label(cx-half_width+13,cy-half_height+(22 if second else 25),letter,16,DARK,True)
        for i,(pt,flag) in enumerate(zip(full_positions,flags)):
            x,y=pt
            if flag:
                radius=min(2,min(dist(pt,p) for j,p in enumerate(full_positions) if j!=i)*.4)
                if radius<1 or any(dist(pt,p)<radius+r for p,r in occupied):
                    raise ValueError("Detail locator needs more clearance")
                d.body.append(f'<circle class="detail-point" cx="{x}" cy="{y}" r="{radius}" fill="{DARK}"/>')
        positions=[(cx+(x-dx)*zoom/k,cy+(y-dy)*zoom/k) if flag else (x,y)
                   for (x,y),flag in zip(positions,flags)]
        if landscape or side:
            continue
        if board["interface"].get("vertical_details"):
            for ref in bank:
                ys = [pt[1] for pin,pt in zip((p for row in rows for p in row),positions)
                      if pin.connector==ref]
                d.path([(cx+22,min(ys)-3),(cx+22,max(ys)+3)],TEAL,1.5)
                d.label(cx+29,(min(ys)+max(ys))/2+5,ref,16,DARK,True,limit=45)
            d.label(cx,cy+half_height+25,"Top to bottom",16,GREY,False,"middle",152)
        elif hy < 5.001:
            # A linear detail can carry its group captions above the one row.
            d.label(580,cy+(55 if second else 94),"Read from left to right",16,GREY,False,"middle")
            for ref in bank:
                xs=[pt[0] for pin,pt in zip((p for row in rows for p in row),positions)
                    if pin.connector==ref]
                d.path([(min(xs)-4,cy-29),(max(xs)+4,cy-29)],TEAL,1.5)
                d.label((min(xs)+max(xs))/2,cy-41,ref,16,DARK,True,"middle",max(xs)-min(xs)+8)
    for i,(pin,pt) in enumerate(zip((p for row in rows for p in row),positions,strict=True)):
        x0=starts[i]
        r=min(11,min(dist(pt,p) for j,p in enumerate(positions) if i!=j)*.43)
        x,y=pt
        if not in_detail[i]:
            r=min(r,min(x-x0,y-y0,x0+w*k-x,y0+h*k-y)-2.6)
            if any(abs(x-dx)<hx+r+2 and abs(y-dy)<hy+r+22 for dx,dy,hx,hy in locators):
                raise ValueError("A contact overlaps the detail locator")
        if r<6.3 or any(dist(pt,p)<r+radius for p,radius in occupied):
            raise ValueError(f"Indexed position {pin.number} needs more print clearance")
        d.contact(*pt,pin,r,compact=True)
    if single_table and not landscape:
        d.body.append('<g transform="translate(184 0)">')
    if landscape:
        compact, extra = True, 317
    key_left = 174 if side else 80
    d.path([(key_left,478+extra),(730,478+extra)],RULE)
    d.label(key_left,507+extra,"Row key",20,INK,True)
    d.label(730,507+extra,"Read across from the left or down from the top",16,GREY,anchor="end",limit=510)
    shift=45*(max(0,left-6)-max(0,right-6))
    blocks = []
    if wrapped:
        for i,line in enumerate(wrapped):
            pitch = min(60,230/(len(wrapped)-1 or 1)) if detail else min(66,510/len(wrapped))
            y=536+extra+i*(min(60,(188 if landscape else 242)/(len(wrapped)-1 or 1)) if compact else pitch)
            if side:
                y=570+i*min(68,450/(len(wrapped)-1 or 1))
            x=key_left
            step=(725-key_left-45*len(line))/sum(map(len,line))
            for block in line:
                blocks.append((block,x,y,step))
                x+=45+step*len(block)
    else:
        for i,row in enumerate(rows):
            x=80+(337+shift)*(i//half)
            y=536+extra+(i%half)*min(66,510/half)
            span=600 if columns==1 else (270+shift if i<half else 270-shift)
            blocks.append((row,x,y,span/len(row)))
    for row,x,y,step in blocks:
        d.label(x,y+(9 if compact else 18),row[0].connector,17,DARK,True)
        for j,pin in enumerate(row):
            tx=x+45+step*(j+.5)
            if not compact:
                d.path([(tx,y+4),(tx,y+14)],TEAL,1.6)
            d.body.append(f'<g class="index-label" data-ref="{pin.connector}.{pin.pad}">')
            d.label(tx,y,pin.number,16,INK,False,"middle")
            d.label(tx,y+(17 if compact else 30),names[pin.number],16,DARK,True,"middle",step-2)
            d.body.append("</g>")
    if single_table:
        if not landscape:
            d.body.append("</g>")
        pin_table(d,pins,(1150,1195,1260,1330),1600,(40,62,65,262),
                  min(48,880/len(pins)),16)
        return
    # Balance tables on a connector boundary so a physical row stays together.
    split=min((j for j in range(1,len(pins)) if pins[j][1]!=pins[j-1][1]),
              key=lambda j:abs(2*j-len(pins)))
    step=min(48,880/max(split,len(pins)-split))
    if step<21:
        raise ValueError("Use another sheet for this many contacts")
    for start,items in ((780,pins[:split]),(1200,pins[split:])):
        pin_table(d,items,(start,start+39,start+110,start+177),start+400,
                  (35,68,63,222),step,16)


def pin_table(d,pins,columns,end,limits,step,size):
    for x,title in zip(columns,("Pin","Pad","Name","Description")):
        d.label(x,154,title,17 if end-columns[0]<500 else 22,INK,True)
    d.path([(columns[0],167),(end,167)],TEAL,3)
    for i,(number,ref,pad,signal,name,desc) in enumerate(pins):
        y = 168+i*step
        if i:
            separate = pins[i-1][1]!=ref
            d.path([(columns[0],y),(end,y)],TEAL if separate else RULE,2 if separate else 1)
        for j,(value,limit) in enumerate(zip((number,f"{ref}.{pad}",name,desc),limits)):
            d.label(columns[j],y+step*.5+size*.34,value,size,INK,j==2,limit=limit)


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
    indexed=spec.get("guide_layout")=="indexed_rows"
    if indexed:
        indexed_rows(d,board,rows,pins,names)
    elif bank:
        connector_bank(d,board,rows,names)
    else:
        dual_headers(d,board,rows,names)
    if not indexed:
        step = min(62,880/len(pins))
        pin_table(d,pins,(780,850,963,1112),1600,(58,100,139,485),step,min(22,int(step*.7)))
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
    from breakout_checks import provisional_label
    note = spec.get("pinout_note","Check against the physical board.")
    if provisional_label(board):
        note = provisional_label(board) + ". " + note
    d.label(80,1136,note,18,GREY,limit=1220)
    d.label(1600,1136,"AI-generated reference",17,GREY,anchor="end")
    return "\n".join(d.body+["</svg>"])+"\n"
