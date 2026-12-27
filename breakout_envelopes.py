"""Optional coloured, non-electrical clearance solids. Dimensions come from working.yaml."""
from math import cos, sin, tau, isfinite
from pathlib import Path
import sys

PALETTE = {
    "silver": (0.74, 0.75, 0.78), "ivory": (1, .94, .76), "amber": (.76, .25, .09),
    "turquoise": (.06, .73, .61), "charcoal": (.16, .15, .16), "graphite": (.25, .24, .25),
    "green": (.05, .29, .25), "blue": (.08, .25, .8), "red": (.8, .06, .05), "yellow": (.95, .75, .05),
}


def matrix_windows(spec):
    """Yield circular lenses on the upper face of identified display bodies."""
    boxes = {row[0]:row[2:] for row in spec.get("boxes", [])}
    seen = set()
    for group in spec.get("matrix_windows", []):
        rows, cols = group["rows"], group["columns"]
        pitch, radius, relief = group["pitch_mm"], group["diameter_mm"]/2, group["relief_mm"]
        if (any(type(n) is not int or not 1 <= n <= 64 for n in (rows, cols))
                or not all(isfinite(v) and v > 0 for v in (pitch, radius, relief))
                or 2*radius >= pitch or not group["bodies"]):
            raise ValueError("Invalid matrix window grid")
        for name in group["bodies"]:
            if name not in boxes or name in seen:
                raise ValueError("Identify each matrix body once")
            seen.add(name)
            x,y,z,width,depth,height = boxes[name]
            if (cols-1)*pitch+2*radius > width or (rows-1)*pitch+2*radius > depth:
                raise ValueError("Matrix windows outside display body")
            for i in range(rows):
                for j in range(cols):
                    yield (f"{name}_{i}_{j}", group["colour"], x+(j-(cols-1)/2)*pitch,
                           y+(i-(rows-1)/2)*pitch, z+height, radius, relief)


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
    for name, colour, x, y, z, radius, height in [*spec.get("cylinders", []), *matrix_windows(spec)]:
        axis = gp_Ax2(gp_Pnt(x, -y, z), gp_Dir(0, 0, 1))
        add(name, colour, BRepPrimAPI_MakeCylinder(axis, radius, height))
    for display in spec.get("segment_windows", []):
        w, h, t = display["width"], display["height"], display["stroke"]
        y, z = display["y"], display["z"]
        if not 0 < 3*t < min(w, h):
            raise ValueError("Check the segment window dimensions")
        for i, x in enumerate(display["centres"]):
            def segment(name, cx, cy, width, depth):
                base = gp_Pnt(cx - width/2, -cy - depth/2, z)
                add(f'{display["name"]}{i}_{name}', display["colour"],
                    BRepPrimAPI_MakeBox(base, width, depth, display["relief"]))
            for j in (-1, 0, 1):
                segment(f"bar{j}", x, y+j*(h-t)/2, w-2*t, t)
            for side in (-1, 1):
                for half in (-1, 1):
                    segment(f"leg{side}_{half}", x+side*(w-t)/2, y+half*(h-t)/4, t, (h-3*t)/2)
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
