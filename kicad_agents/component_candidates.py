"""Search the local OOMP inventory and inspect KiCad assets. No auto-accepts."""
import argparse
from pathlib import Path
import re


def candidates(catalog, share, words, pins=None, pitch=None, rows=None, *, exact=None):
    if exact is not None and not re.fullmatch(r"electronic_connector_[a-z0-9_]+", exact):
        raise ValueError("Expected one local connector ID")
    for folder in sorted(catalog.glob(exact or "electronic_*")):
        name = folder.name
        if not all(word.lower() in name.lower() for word in words):
            continue
        path = folder/"data/kicad"
        sym = path/(name+".kicad_sym")
        mod = path/"machine_solder"/(name+".kicad_mod")
        data = mod.read_text(encoding="utf-8") if mod.exists() else ""
        # Read pad coordinates from the machine-solder footprint. An ID
        # containing a package or pitch string is not a geometry match.
        pads = re.findall(r'\(pad "(\d+)" \w+ \w+\s+\(at ([-.\d]+) ([-.\d]+)',data)
        if pins is not None and len(pads) != pins:
            continue
        xs = sorted({float(p[1]) for p in pads})
        ys = sorted({float(p[2]) for p in pads})
        grid = bool(pads) and len(xs)*len(ys)==len(pads)==len({p[1:] for p in pads})
        if rows is not None and (not grid or min(len(xs),len(ys)) != rows):
            continue
        axis = xs if len(xs)>len(ys) else ys
        gaps = [round(b-a,5) for a,b in zip(axis,axis[1:])]
        if pitch is not None and (not grid or not gaps or any(abs(g-pitch)>.001 for g in gaps)):
            continue
        model = re.search(r'\(model "\$\{KICAD\d+_3DMODEL_DIR\}/([^"]+)"',data)
        step = bool(model and (share/"3dmodels"/model[1]).is_file())
        yield name,dict(symbol=sym.is_file(),footprint=mod.is_file(),model=step,
                        pads=len(pads),grid=(len(xs),len(ys)) if grid else None,
                        pitch_mm=gaps[0] if grid and gaps and len(set(gaps))==1 else None)


def main():
    from action_generate_breakout import ROOT, BASE
    from kicad_agents.oomp_library import parts_path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("words",nargs="+",help="Substrings of the OOMP ID")
    parser.add_argument("--pins",type=int)
    parser.add_argument("--rows",type=int)
    parser.add_argument("--pitch",type=float)
    args=parser.parse_args()
    count=0
    catalog = parts_path(ROOT)
    if not catalog.is_dir() or not any(catalog.glob("electronic_connector_*")):
        raise SystemExit(f"Local OOMP connector catalogue unavailable at {catalog}. Check OOMP_ELECTRONIC_PARTS.")
    for name, info in candidates(catalog,BASE/"share/kicad",
                                 args.words,args.pins,args.pitch,args.rows):
        print(name,info)
        count+=1
    print(count,"local candidates. Verify orientation, package, numbering and listing evidence independently.")


if __name__=="__main__":
    main()
