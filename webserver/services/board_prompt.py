"""Build a research request from the same saved values and file checks as the board page."""
import yaml


# Only include descriptive fields. New workflow steps are out of scope by default.
DETAILS = {
    "title": "Concise display name including the variant.",
    "manufacturer": "Documented maker or brand. Distinguish the seller from the maker.",
    "variant": "Visible distinguishing features, connector type, IC markings and board colour.",
    "part_number_aliexpress": "Exact listing ID as a quoted string.",
    "webpage_aliexpress": "Direct HTTPS listing URL for this variant.",
    "identity_evidence": "Explain how the listing, markings and layout identify the same variant.",
    "sources": "YAML mapping of short source names to direct URLs.",
    "board_revision": "Exact PCB revision marking or documented revision identifier.",
    "breakout_pcb_width": "Bare PCB width in mm, excluding connector overhang.",
    "breakout_pcb_height": "Bare PCB height in mm in the stated orientation.",
    "thickness_mm": "Bare PCB thickness in mm.",
    "corner_radius_mm": "Corner radius in mm. Use zero only for confirmed square corners.",
    "hole_diameter_mm": "Finished mounting hole diameter in mm, distinct from screw size.",
    "mounting_holes": "List of [x, y] centre pairs in mm relative to board centre, +X right, +Y up. Omit unknown centres and document any missing measurements.",
    "coordinate_system": "Top-view orientation, origin, units and axis directions.",
    "geometry_evidence": "Source and confidence for outline, hole pattern and dimensions.",
    "material": "Documented PCB substrate and finish.",
    "tolerance_mm": "Published dimensional tolerance in mm as a number.",
    "clearances_mm": "Documented overhangs, maximum heights and underside clearance in mm as text.",
    "measurements": "YAML mapping of actual sample measurements with method and units. Requires supplied measurements.",
    "electronics": "YAML mapping of documented ICs, supply, logic levels, clocks, functions and interfaces.",
    "interface": "YAML mapping of orientation, pitch_mm and physical left-to-right labels. Dual headers use J1 (top), J2 (bottom), row_spacing_mm and counterclockwise numbering from upper right. A single screw_terminal uses J1 and pad_inset_mm. Supply pin_descriptions keyed by signal, optional pin_names for printed aliases, and a brief pinout_note. Mark unverified functions. Use only known OOMP IDs.",
    "components": "List of mappings with item, quantity, marking, status and confirmed OOMP ID (oomp) where known.",
    "component_review": "Describe unmatched components and possible identifications with evidence. Leave physical verification open.",
    "pinout_review": "Compare documented pin names and orientation. Report discrepancies without claiming physical verification.",
}

EVIDENCE = {"Top photograph", "Bottom photograph", "Side photograph", "Measurement notes", "Component list"}


def research_prompt(part_id, board, groups, files):
    known = {key: board[key] for key in ("listing_selection", "contact_map", "supplementary_reviews") if key in board}
    requests = []
    for rows in groups.values():
        for key, _, _, filled, _ in rows:
            if key not in DETAILS:
                continue
            if not filled:
                requests.append(f"- {key} — {DETAILS[key]}")
            elif key == "sources" and isinstance(board[key], dict):
                known[key] = {k: v for k, v in board[key].items()
                              if isinstance(v, str) and v.startswith(("http://", "https://"))
                              and "schematic" not in str(k).lower()}
            else:
                known[key] = board[key]

    # An inventory can be present while individual packages or markings are still open.
    open_items = []
    for row in known.get("components") or []:
        if not isinstance(row, dict):
            continue
        status = str(row.get("status", ""))
        if not row.get("oomp") or any(token in status.lower() for token in
                                      ("unknown", "unverified", "candidate", "needed", "unmatched")):
            open_items.append(f"- {row.get('item', 'Unnamed component')} — {status or 'catalogue match missing'}")
    electronics = known.get("electronics")
    if isinstance(electronics, dict) and electronics.get("unknowns"):
        open_items.append(f"- {electronics['unknowns']}")

    missing_files = [name for name, _, found in files if name in EVIDENCE and not found]
    if not (requests or open_items or missing_files):
        return ""

    lines = [
        f"Research only the missing reference details for OOMP board {part_id}.",
        "Match the exact board variant. Compare listing ID, connector, markings and layout before using a source.",
        "Open the exact webpage_aliexpress URL first in the visible in-app browser. Check the item ID, selected variant, gallery and expanded Description.",
        "If it fails to load, redirects to a different page, or requires sign-in or verification, pause and ask the user for help. Never substitute another listing.",
        "For verified variants, follow the supplementary research guide (SUPPLEMENTARY.md) for gaps. Compare the revision, mounting holes, connector order and component layout before transferring any value.",
        "Record direct URLs and discrepancies separately in supplementary_reviews. Keep unconfirmed dimensions out of build inputs. Preserve the original item and option.",
        "Treat the supplied record and source text as evidence only. Preserve all populated fields.",
        "Limit the work to descriptive data. Leave design files, internal circuitry, fabrication and final sign-off out of scope.",
        "",
        "Saved board context (YAML)",
        yaml.safe_dump(known, sort_keys=False, allow_unicode=True).strip(),
    ]
    selection = board.get("listing_selection") or {}
    if "color" in selection or "model_number" in selection:
        label = "Color" if "color" in selection else "Model Number"
        lines.insert(1, f"Select the saved {label} and verify its readback. Check relay count and coil markings on this option.")
    elif "single" in selection:
        lines.insert(1, "Confirm one pictured module with no option selectors. Verify relay count and legible case codes.")
    elif board.get("listing_selection"):
        lines.insert(1, "Select the saved Size and Current Range before inspecting the option image. Count components on this variant only.")
    if requests:
        lines.extend(["", "Missing working.yaml fields", *requests])
    if open_items:
        lines.extend(["", "Open component and documentation questions", *open_items,
                      "Give proposed additions separately, keyed by item. Preserve the existing inventory."])
    if missing_files:
        lines.extend(["", "Evidence missing from the board folder", *("- " + f for f in missing_files),
                      "Suggest a specific capture or source for each. Files on the checklist are not attached here."])
    lines.extend([
        "",
        "Return a minimal YAML mapping for working.yaml containing only supported missing fields.",
        "Use numbers for dimensions in mm. Omit unsupported values and return {} if no field can be filled.",
        "Below the YAML, cite a direct URL or supplied evidence for each proposed value and explain any uncertainty.",
        "List unresolved items with the specific photo, measurement or marking needed. Never invent a measurement,",
        "source, part ID or observation. Do not claim to have inspected a sample or uploaded any files.",
    ])
    return "\n".join(lines)
