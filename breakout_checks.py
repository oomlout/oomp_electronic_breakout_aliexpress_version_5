"""Shared interpretation of the KiCad reports for external-interface studies."""
import re


def provisional_label(board):
    reference = (board.get("photo_metrology") or {}).get("provisional")
    if reference is not None:
        if "dip4_span_mm" in reference:
            return f"Provisional scale · {reference['dip4_span_mm']:g} mm DIP span assumed"
        return f"Provisional scale · {reference['pitch_mm']:g} mm pitch assumed"
    return ""


def has_errors(ext, report):
    # Repeated external labels can deliberately have no internal copper.
    # Keep this exception local to those DRC entries and retain all warnings.
    if ext == "drc":
        report = re.sub(r"(?m)^\[unconnected_items\]:[^\n]*\n(?:[ \t]+[^\n]*\n)*", "", report)
    return bool(re.search(r";\s*error\b|\bErrors [1-9]", report, re.I))
