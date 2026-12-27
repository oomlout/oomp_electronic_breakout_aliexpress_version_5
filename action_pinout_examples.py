"""Print five connector guides and a comparison sheet from current source YAML."""
import argparse
from pathlib import Path
import csv
from html import escape
import subprocess
from xml.etree import ElementTree as ET

import yaml

from breakout_pinout import Drawing, connector_bank, connector_rows, inventory, svg
from kicad_agents.check_breakout_study import check_guide
from oomp_labels import board_labels


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "report" / "pinout_examples"
# The guide inventory and dimensions always come from the registered board.
PANELS = [
    ("10", "microSD · SPI", "Card reader", 60, 160, 660, 700),
    ("24", "BTS7960", "Motor driver", 765, 160, 660, 700),
    ("40", "INA219", "Current and voltage monitor", 60, 880, 660, 630),
    ("94", "4-channel level shifter", "Bidirectional interface", 765, 880, 660, 630),
    ("95", "RCWL-0516", "Microwave motion sensor", 60, 1530, 1365, 475),
]


def sheet():
    with (ROOT / "kicad_agents/remaining_studies.csv").open(encoding="utf8") as f:
        ids = {r["rank"]:r["id"] for r in csv.DictReader(f)}
    OUT.mkdir(exist_ok=True, parents=True)
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1485 2100" width="297mm" height="420mm">',
           '<rect width="1485" height="2100" fill="#f3f6f5"/>']
    def text(x,y,message,size,colour="#122b32",weight=400,anchor="start"):
        doc.append(f'<text x="{x}" y="{y}" font-family="Arial" font-weight="{weight}" font-size="{size}" fill="{colour}" text-anchor="{anchor}">{escape(message)}</text>')
    text(60,64,"OOMP   /   BREAKOUT BOARDS",21,"#00676b",700)
    text(60,125,"Connector pinouts",54,weight=700)
    text(1425,71,"COMPONENT VIEW     /     05 BOARDS",20,"#00676b",700,"end")
    doc.append('<circle cx="1037" cy="112" r="10" fill="#fec601" stroke="#00676b" stroke-width="2"/>')
    text(1057,120,"Pin 1",22)
    doc.append('<path d="M1150 117h30l9 -9h35" fill="none" stroke="#00a2a9" stroke-width="3"/>')
    text(1238,120,"Label leader",22)
    for idx,(rank,title,caption,x,y,w,h) in enumerate(PANELS,1):
        key = ids[rank]
        board = dict(yaml.safe_load((ROOT/"config/part_details"/key/"working.yaml").read_bytes()),id=key)
        pins = inventory(board)
        guide = svg(board)
        check_guide(ET.ElementTree(ET.fromstring(guide)),pins)
        (OUT/f"{rank}.svg").write_text(guide,encoding="utf8",newline="\n")
        d = Drawing()
        d.body.clear()
        connector_bank(d,board,connector_rows(board["interface"]),{p[0]:p[4] for p in pins})
        diagram = "\n".join(d.body)
        if diagram not in guide:
            raise ValueError(f"Guide mismatch for {key}")
        doc.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white"/>')
        doc.append(f'<path d="M{x} {y}h{w}" fill="none" stroke="#00757a" stroke-width="4"/>')
        text(x+26,y+49,f"{idx:02}",25,"#00757a",700)
        text(x+82,y+49,title,31,weight=700)
        text(x+26,y+84,caption,22,"#52686b")
        text(x+w-26,y+47,f"{len(pins)} pins",21,"#52686b",400,"end")
        codes = board_labels(board)
        doc.append(f'<a xlink:href="{escape(codes["url"])}">')
        text(x+w-26,y+84,codes["short_url"],21,"#00757a",700,"end")
        doc.append("</a>")
        # Preserve aspect, pad orientation and all leaders from the live renderer.
        rect = ET.fromstring('<g>'+diagram+'</g>')
        labels = [(float(t.get("x")),float(t.get("y"))) for t in rect.findall("text")]
        top = min(v for u,v in labels)-33
        bottom = max(v for u,v in labels)+20
        # Include the board edges and bores even when only one side has contacts.
        for node in rect.findall("rect"):
            top = min(top,float(node.get("y"))-8)
            bottom = max(bottom,float(node.get("y"))+float(node.get("height"))+8)
        bounds = max(610, 2*max(abs(u-406)+58 for u,v in labels))
        scale = min((w-44)/bounds,(h-134)/(bottom-top))
        doc.append(f'<g transform="translate({x+w/2} {y+(h+94)/2}) scale({scale}) translate(-406 {-(top+bottom)/2})">')
        doc.extend([diagram,'</g>'])
        if w > 1000:
            # Reuse the names and local pad numbers from this same guide.
            for left,heading,contacts in [(x+34,"Edge row",pins[:5]),(x+w-318,"Auxiliary and rear",pins[5:])]:
                text(left,y+152,heading,23,"#00757a",700)
                for j,(number,ref,pad,signal,name,detail) in enumerate(contacts):
                    line = y+192+j*32
                    text(left,line,str(number).zfill(2),20,"#52686b")
                    text(left+56,line,f"{ref}.{pad}",20,"#52686b")
                    text(left+140,line,name,21,weight=700)
    text(60,2060,"Illustrative contact locations. Check the board revision and pin functions before wiring.",21,"#52686b")
    text(1425,2060,"OOMP   /   A3",20,"#00757a",700,"end")
    path = OUT/"contact_sheet.svg"
    path.write_text("\n".join([*doc,"</svg>"]),encoding="utf8",newline="\n")
    return path


def bundle():
    """Append only the five published pin tables that match this comparison."""
    from PyPDF2 import PdfReader, PdfWriter
    with (ROOT / "kicad_agents/remaining_studies.csv").open(encoding="utf8") as f:
        ids = {r["rank"]:r["id"] for r in csv.DictReader(f)}
    doc = PdfWriter()
    doc.add_metadata({"/Title":"OOMP connector pinouts · Five breakout boards"})
    cover, = PdfReader(OUT/"contact_sheet.pdf").pages
    doc.add_page(cover)
    for rank,title,*_ in PANELS:
        images = ROOT/"parts"/ids[rank]/"oomp_normalized/presentation/images"
        if (images/"pinout.svg").read_bytes() != (OUT/f"{rank}.svg").read_bytes():
            raise ValueError(f"Check the published guide for {title} against this layout")
        guide, = PdfReader(images/"pinout.pdf").pages
        doc.add_page(guide)
        doc.add_outline_item(title, len(doc.pages)-1)
    with (OUT/"five_pinouts.pdf").open("wb") as f:
        doc.write(f)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", action="store_true", help="Append verified, matching published pin guides")
    args = parser.parse_args()
    path = sheet()
    subprocess.run(["inkscape",str(path),"--export-filename="+str(path.with_suffix(".pdf"))],check=True)
    subprocess.run(["pdftoppm","-singlefile","-scale-to","2100","-png",str(path.with_suffix(".pdf")),
                    str(path.with_suffix(""))],check=True)
    if args.bundle:
        bundle()
