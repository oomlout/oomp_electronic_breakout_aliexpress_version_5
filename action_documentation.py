"""Regenerate the catalogue, dimension book and optional Blender photograph."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from action_generate_navigation import ROOT, OUTPUTS, records
from action_generate_readmes import generate
from tools.catalogue_layout import LAYOUT


def run(*args):
    print(" ".join(map(str,args)),flush=True)
    subprocess.run(args,cwd=ROOT,check=True)


def render(preview=False):
    kicad = Path(os.environ.get("KICAD_ROOT","C:/Program Files/KiCad/10.99"))/"bin/kicad-cli.exe"
    blender = os.environ.get("BLENDER_EXE") or shutil.which("blender") or "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"
    cache = ROOT/"build/gallery"
    cache.mkdir(parents=True,exist_ok=True)
    for pattern,*_ in LAYOUT:
        part, = (ROOT/"parts").glob(pattern)
        # KiCad creates view preferences beside its input. Keep those out of published packages.
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            work = Path(tmp)/"oomp"
            shutil.copytree(part/"oomp_normalized/oomp",work)
            run(kicad,"pcb","export","glb","--force","--include-pads","--include-silkscreen",
                "--include-soldermask","--user-origin","100x80mm","-o",cache/(part.name+".glb"),work/"working.kicad_pcb")
    run(blender,"-b","--factory-startup","--python-exit-code","1","-P",ROOT/"tools/render_catalogue.py","--",
        *(["--preview"] if preview else []))


def book(root):
    from PyPDF2 import PdfReader, PdfWriter
    from io import BytesIO
    out = root/"presentation/dimensions.pdf"
    writer = PdfWriter()
    # PyPDF2 caches imported objects by reader identity until the writer closes.
    readers = []
    writer.add_metadata({"/Title":"AliExpress breakout boards | Dimension drawings"})
    for row in records(root):
        if "Dimensions" not in row.files or row.status=="Rebuild needed":
            continue
        pdf = PdfReader(BytesIO((row.folder/OUTPUTS["Dimensions"]).read_bytes()))
        readers.append(pdf)
        page, = pdf.pages
        if abs(float(page.mediabox.width)-842)>2 or abs(float(page.mediabox.height)-595)>2:
            raise ValueError("Expected one landscape A4 drawing for "+row.title)
        writer.add_page(page)
        writer.add_outline_item(row.title+"   "+row.size,len(writer.pages)-1)
    if not writer.pages:
        raise ValueError("No current A4 drawings")
    out.parent.mkdir(exist_ok=True)
    data=BytesIO()
    writer.write(data)
    proof=PdfReader(data)
    if len(proof.pages)!=len(readers) or any(
        page.get_contents().get_data()!=source.pages[0].get_contents().get_data()
        for page,source in zip(proof.pages,readers)
    ):
        raise ValueError("Merged drawings differ from their sources")
    if not out.exists() or out.read_bytes()!=data.getvalue():
        out.write_bytes(data.getvalue())
    print(f"Dimension book: {len(writer.pages)} drawings",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    options=parser.add_mutually_exclusive_group()
    options.add_argument("--render",action="store_true",help="Export the examples, save the packed Blender scene and render the full image")
    options.add_argument("--preview",action="store_true",help="Render a quick lighting proof in build/gallery only")
    args=parser.parse_args()
    if args.render or args.preview:
        render(args.preview)
    if not args.preview:
        book(ROOT)
        generate(ROOT)
