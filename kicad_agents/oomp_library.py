"""Locate the local OOMP parts tree and check the catalogue's connector dependencies."""
import json
import os
from functools import lru_cache
from pathlib import Path


def parts_path(root):
    override = os.environ.get("OOMP_ELECTRONIC_PARTS")
    if override:
        return Path(override).resolve()
    primary = root.parent/"oomp_electronic_version_5"/"parts"
    local = root/"build"/"oomp_connector_check"/"parts"
    if local.is_dir():
        names = referenced_connectors(root)
        if not names:
            return primary if primary.is_dir() else local
        # A fresh checkout can have populated headers but no terminals.
        # Select one complete library, never mix files between versions.
        if not complete(primary, names) and complete(local, names):
            return local
    return primary


@lru_cache(maxsize=4)
def referenced_connectors(root):
    names = set()
    for path in (root/"parts").glob("*/oomp_normalized/oomp/matches.json"):
        for match in json.loads(path.read_bytes()):
            if match.get("scope") in ("generated land pattern", "contact location only"):
                continue
            name = match.get("oomp_id") or match.get("proposed_oomp_id")
            if name and name.startswith("electronic_connector_"):
                names.add(name)
    return frozenset(names)


def assets(parts, names):
    for name in sorted(names):
        data = parts/name/"data"/"kicad"
        yield data/(name+".kicad_sym"), "(kicad_symbol_lib"
        yield data/"machine_solder"/(name+".kicad_mod"), "(footprint"


def complete(parts, names):
    return all(path.is_file() for path, _ in assets(parts, names))


def connector_assets(root):
    """Only validate connectors actually referenced by existing studies."""
    parts = parts_path(root)
    if not parts.is_dir():
        raise ValueError(f"OOMP parts missing at {parts}. Check the checkout or OOMP_ELECTRONIC_PARTS.")
    names = referenced_connectors(root)
    missing = [path.name for path, token in assets(parts, names)
               if not path.is_file() or not path.read_text(encoding="utf-8-sig").lstrip().startswith(token)]
    if missing:
        raise ValueError(f"Missing or unreadable OOMP connector assets at {parts}: " + ", ".join(missing))
    return names


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    try:
        names = connector_assets(root)
        print(f"Checked {len(names)} referenced connector symbols and footprints in {parts_path(root)}")
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc
