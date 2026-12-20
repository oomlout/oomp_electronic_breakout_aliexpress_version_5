"""Expand a compact, evidence-backed relay record into an unverified fit study."""
from copy import deepcopy


def expand(board):
    if (board.get("interface") or {}).get("kind") != "relay_bank":
        return board
    b = deepcopy(board)
    spec = b["interface"]
    count = b["relay_count"]
    if type(count) is not int or not 1 <= count <= 8:
        raise ValueError("Expected one to eight relay channels")
    target = b.get("listing_selection", {})
    if target and (target.get("size") != f"{count} Way" or b.get("listing_review", {}).get("selected_variant") !=
                   f"{target['size']}, {target['current_range']}"):
        raise ValueError("Confirm both AliExpress options and record listing_review.selected_variant exactly")
    width, height = b["breakout_pcb_width"], b["breakout_pcb_height"]
    spacing = spec["channel_spacing_mm"]
    if spacing < 16 or (count-1)*spacing+15 > width:
        raise ValueError("Study requires space for a separate three-way block per channel")
    outputs = spec.get("output_labels")
    if not isinstance(spec["survey"],list) or len(spec["survey"]) != 4 or not all(
            isinstance(pair,list) and len(pair)==2 for pair in spec["survey"]):
        raise ValueError("Supply four [heading, note] pairs in interface.survey")
    if outputs is None:
        outputs = [[f"K{i}_T{j}" for j in range(1,4)] for i in range(1,count+1)]
    if len(outputs) != count or any(not isinstance(r,list) or len(r)!=3 for r in outputs):
        raise ValueError("One left-to-right triplet of labels per relay is required")
    spec["rows"] = []
    geometry = b["study_geometry"]
    boxes = geometry.setdefault("boxes", [])
    def connector(code, labels, x, y, direction, pitch):
        if not isinstance(labels,list) or not labels:
            raise ValueError("Describe a visible connector as a list of pin labels")
        if not 1 < y < height-1 or not 1 < x < width-1 or not 1 < x + direction*(len(labels)-1)*pitch < width-1:
            raise ValueError(f"Connector extends beyond the PCB: {code}")
        if not any(c.get("oomp") == code and "candidate" in c.get("status","") for c in b["components"]):
            raise ValueError(f"Include this study connector as a candidate in components: {code}")
        spec["rows"].append(dict(part=code, labels=labels, x=x, y=y, direction=direction, pitch=pitch))
    for i, labels in enumerate(outputs):
        cx = width/2 + (i-(count-1)/2)*spacing
        # A top-facing terminal is rotated 180 degrees. Its local pad 1 is at right.
        connector(spec["terminal_id"], labels, cx+5, spec["pad_inset_mm"], -1, 5)
        for name, colour, dx, y, z, w, d, h in geometry["channel_boxes"]:
            if cx+dx-w/2 < 0 or cx+dx+w/2 > width or y-d/2 < 0 or y+d/2 > height:
                raise ValueError(f"{name} on lane {i+1} is outside the board")
            boxes.append([f"{name}{i+1}", colour, cx+dx, y, z, w, d, h])
    if not geometry["channel_boxes"]:
        raise ValueError("The fit study needs at least a relay case")
    if len(spec["headers"]) > 2:
        raise ValueError("This layout supports a control header and one jumper header")
    for header in spec["headers"]:
        connector(header["id"], header["labels"], *header["pad1_mm"], 1, 2.54)
    spec["mounting_note"] = spec.get("mounting_note") or "Check the hole pattern on a sample."
    spec.setdefault("model_note", "Estimated relay and connector positions. No internal wiring. Verify dimensions and labels on a sample.")
    return b
