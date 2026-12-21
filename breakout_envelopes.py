"""Optional coloured, non-electrical clearance solids. Dimensions come from working.yaml."""
from math import cos, sin, tau
from pathlib import Path
import sys

PALETTE = {
    "silver": (0.74, 0.75, 0.78), "ivory": (1, .94, .76), "amber": (.76, .25, .09),
    "turquoise": (.06, .73, .61), "charcoal": (.16, .15, .16), "graphite": (.25, .24, .25),
    "green": (.05, .29, .25), "blue": (.08, .25, .8), "red": (.8, .06, .05), "yellow": (.95, .75, .05),
}


def write_step(spec, path):
    sys.path.append(str(Path(__file__).parent / "build/cadlib"))
    try:
        from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
        from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
        from OCP.Message import Message, Message_Gravity
        from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
        from OCP.TDocStd import TDocStd_Document
        from OCP.TCollection import TCollection_ExtendedString as String
        from OCP.TDataStd import TDataStd_Name
        from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorGen
        from OCP.STEPCAFControl import STEPCAFControl_Writer
        from OCP.IFSelect import IFSelect_RetDone
    except ImportError as exc:
        raise RuntimeError("Install the clearance model dependency with py -3.12 -m pip install --target build/cadlib cadquery-ocp-novtk==7.9.3.1.1") from exc

    doc = TDocStd_Document(String("BinXCAF"))
    shapes = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    colours = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())

    def add(name, colour, solid):
        label = shapes.AddShape(solid.Shape(), False)
        TDataStd_Name.Set_s(label, String(name))
        colours.SetColor(label, Quantity_Color(*PALETTE[colour], Quantity_TOC_sRGB), XCAFDoc_ColorGen)

    def shaft(name, colour, x, y, z, radius, length):
        axis = gp_Ax2(gp_Pnt(x, -y, z), gp_Dir(0, 1, 0))
        add(name, colour, BRepPrimAPI_MakeCylinder(axis, radius, length))

    for name, colour, x, y, z, width, depth, height in spec.get("boxes", []):
        add(name, colour, BRepPrimAPI_MakeBox(gp_Pnt(x-width/2, -y-depth/2, z), width, depth, height))
    ribs = spec.get("ribs", {})
    for name, colour, x, y, z, radius, length in spec.get("shafts", []):
        shaft(name, colour, x, y, z, radius, length)
        if name == ribs.get("shaft"):
            count = ribs["count"]
            if not 1 <= count <= 100:
                raise ValueError("Expected 1–100 shaft ribs")
            for i in range(count):
                a = tau*i/count
                shaft(f"rib{i}", colour, x+radius*cos(a), y, z+radius*sin(a), ribs["radius"], length)

    writer = STEPCAFControl_Writer()
    printers = [(p, p.GetTraceLevel()) for p in Message.DefaultMessenger_s().Printers()]
    try:
        for printer, _ in printers:
            printer.SetTraceLevel(Message_Gravity.Message_Warning)
        if not writer.Transfer(doc) or writer.Write(str(path)) != IFSelect_RetDone:
            raise RuntimeError("Could not export clearance solids")
    finally:
        for printer, level in printers:
            printer.SetTraceLevel(level)
