"""Printable index of the generated reference, made from the actual KiCad views."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import os


def font(size, bold=False):
    path = Path(os.environ.get("WINDIR","C:/Windows")) / "Fonts"
    file = path / ("segoeuib.ttf" if bold else "segoeui.ttf")
    return ImageFont.truetype(str(file) if file.exists() else "DejaVuSans.ttf",size)


def create(board,presentation):
    images = presentation/"images"
    paper = Image.new("RGB",(2400,2130),"#e8edf0")
    d = ImageDraw.Draw(paper)
    navy, muted, teal = "#102d40","#476573","#00695f"
    def label(x,y,s,size=28,colour=navy,bold=False,maxw=2100):
        face = font(size,bold)
        while face.getlength(s)>maxw and size>14:
            size -= 1
            face=font(size,bold)
        d.text((x,y),s,fill=colour,font=face)
    d.rectangle((0,0,2400,225),fill=navy)
    label(64,28,"OOMP     /     ALIEXPRESS     /     BOARD REFERENCE",26,"#83e1ce",True)
    label(62,68,board["title"],64,"white",True,1920)
    label(65,159,"Nominal dimensions   •   Header interface only   •   Physical sample and internal circuit pending",30,"#dbebf1")
    label(2060,66,"01   /   01",42,"#83e1ce",True)
    def card(x,y,w,h,title,file=None):
        d.rounded_rectangle((x,y,x+w,y+h),radius=18,fill="white")
        label(x+30,y+18,title,30,teal,True,w-58)
        if file:
            im=Image.open(images/(file+".png")).convert("RGBA")
            if file.startswith("pcb_"):
                im=im.crop(im.getbbox())
            if file=="schematic":
                # The two connector symbols occupy the centre of the A4 sheet.
                im=im.crop((int(im.width*.27),int(im.height*.32),int(im.width*.73),int(im.height*.63)))
            im.thumbnail((w-58,h-94),Image.Resampling.LANCZOS)
            paper.paste(im,(x+(w-im.width)//2,y+61+(h-72-im.height)//2),im)
    card(48,255,1270,545,"01    /    STEP assembly     •     header fit study","pcb_isometric")
    card(1342,255,1010,545,"02    /    Mounting plan     •     mm","dimensions")
    card(48,825,752,485,"03    /    Top     •     USB end left","pcb_front")
    card(824,825,752,485,"04    /    Underside","pcb_back")
    card(1600,825,752,485,"05    /    A4 drawing","dimensions_a4")
    card(48,1335,980,675,"06    /    KiCad header schematic","schematic")
    card(1052,1335,570,675,"07    /    Pin map")
    card(1646,1335,706,675,"08    /    Component survey")
    label(1090,1400,"FROM USB          J1             J2",24,muted,True)
    for i,(left,right) in enumerate(zip(board["interface"]["J1"],board["interface"]["J2"])):
        y=1445+i*35
        for x,s in [(1090,str(i+1).zfill(2)),(1300,left),(1450,right)]:
            label(x,y,s,24,navy,True)
    for i,row in enumerate(board["components"][:8]):
        y=1405+i*73
        label(1676,y,row["item"],25,navy,True,635)
        label(1676,y+30,"   /   ".join(filter(None,[row.get("marking"),row.get("status")])),23,muted,False,630)
    label(54,2040,"KiCad PCB + schematic   /   OOMP libraries   /   STEP × 2   /   SVG + A4 PDF   /   BOM + pinout CSV   /   ERC + DRC",29,navy,True)
    label(54,2080,board["id"],21,muted)
    paper.save(presentation/"contact_sheet.png")
    paper.save(presentation/"contact_sheet.pdf",resolution=180,quality=94)
