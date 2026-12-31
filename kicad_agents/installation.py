"""Resolve the same KiCad installation for checks, builds and documentation."""
import os
from pathlib import Path


def kicad_root():
    if override := os.environ.get("KICAD_ROOT"):
        return Path(override)
    base = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "KiCad"
    preferred = base / "10.99"
    if (preferred / "bin/kicad-cli.exe").is_file():
        return preferred
    return base / "11.0"
