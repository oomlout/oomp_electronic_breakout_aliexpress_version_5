"""Bridge reviewed shortlist items to the project's actual Make All inputs.

Never fetch a listing or infer a part identity from a similar board. Only
"define" creates a new definition. Only "populate" writes generated metadata.
"""

from datetime import date
from pathlib import Path
import re
import sys

import yaml

from part_details import SOURCE, create_definition, definition_id, load_definitions


BRANCHES = ("input", "interface", "microcontroller", "output", "power", "sensor", "wireless")

# These are paths, not flattened IDs. For example motor_dc_driver and
# motor / dc / driver produce identical IDs but different navigation.
REPLACEMENTS = {
    "audio": "output / audio",
    "display": "output / display",
    "timekeeping": "interface / timekeeping",
    "input distance": "sensor / distance",
    "input motion": "sensor / motion",
    "input environmental": "sensor / environmental",
    "input capacitive_touch": "input / touch / capacitive",
    "input rfid": "interface / rfid / reader",
    "interface nfc_rfid": "interface / rfid / reader",
    "sensor environment": "sensor / environmental",
    "sensor temperature_humidity": "sensor / environmental / temperature_humidity",
    "output audio_amplifier": "output / audio / amplifier",
    "output buzzer": "output / audio / buzzer",
    "output motor_dc_driver": "output / motor / dc / driver",
    "output motor_stepper_driver": "output / motor / stepper / driver",
    "output servo_controller": "output / motor / servo / controller",
    "power dc_dc_converter": "power / dc_to_dc",
    "power dc_to_dc buck": "power / dc_to_dc / step_down",
    "power dc_to_dc boost": "power / dc_to_dc / step_up",
}


def validate_taxonomy(part):
    """Check intake fields without rewriting evidence or changing issued IDs."""
    path = tuple(part.get(f"taxonomy_{n}") for n in range(3, 14) if part.get(f"taxonomy_{n}"))
    for length in (1, 2, 3):
        replacement = REPLACEMENTS.get(" ".join(path[:length]))
        if replacement:
            raise ValueError(f"Use separate taxonomy levels starting with {replacement}")
    if not path or path[0] not in BRANCHES:
        raise ValueError("Choose taxonomy_3 from " + ", ".join(BRANCHES))
    if any(token.endswith("_pcb") for token in path[:-1]):
        raise ValueError("Put the PCB colour last before aliexpress")
    if path[:2] == ("output", "motor") and path[2:4] not in {
        ("dc", "driver"), ("dc", "controller"), ("stepper", "driver"), ("servo", "controller")
    }:
        raise ValueError("Under output / motor use dc / driver, dc / controller, stepper / driver or servo / controller")


class ExistingBoard(ValueError):
    """A proposed ID is already owned by another catalogue entry."""


class EvidenceLoader(yaml.SafeLoader):
    """Reject duplicate keys instead of silently losing a seller observation."""

    def construct_mapping(self, node, deep=False):
        values = super().construct_mapping(node, deep)
        if len(values) != len(node.value):
            raise ValueError(f"Duplicate YAML key near line {node.start_mark.line + 1}")
        return values


def item_number(url):
    match = re.search(r"/item/([0-9]+)\.html(?:[?#]|$)", str(url))
    return match[1] if match else None


def text_fields(mapping, *keys):
    for key in keys:
        if not isinstance(mapping.get(key), str) or not mapping[key].strip():
            raise ValueError(f"Supply non-empty text for {key}")


def rank_key(row):
    """Keep independent CSV IDs out of the original numeric shortlist."""
    return "intake_queue_id" if "queue_id" in row else "shortlist_rank"


def validate(row, part):
    """Check the saved evidence and identity. The agent checks the live page."""
    url = row["marketplace"]["aliexpress"]
    item = item_number(url)
    review = part.get("listing_review")
    if not isinstance(review, dict) or not isinstance(part.get("sources"), dict):
        raise ValueError("Expected listing_review and sources mappings")
    if (not item or part.get(rank_key(row)) != row["rank"]
            or part.get("webpage_aliexpress") != url or part["sources"].get("listing") != url
            or part.get("part_number_aliexpress") != item or review.get("item") != item):
        raise ValueError("Rank, listing URL and quoted item numbers must match the exact target")
    text_fields(part, "title", "description", "variant", "identity_evidence")
    text_fields(review, "checked", "store", "selected_variant", "source")
    date.fromisoformat(review["checked"])
    for key in ("observations", "conflicts"):
        notes = review.get(key)
        if (not isinstance(notes, list) or (key == "observations" and not notes)
                or not all(isinstance(s, str) and s.strip() for s in notes)):
            raise ValueError(f"Invalid listing_review.{key}")
    if part.get("taxonomy_1") != "electronic" or part.get("taxonomy_2") != "breakout" \
            or part.get("taxonomy_14") != "aliexpress" or part.get("taxonomy_15"):
        raise ValueError("Expected electronic_breakout_..._aliexpress")
    text_fields(part, "taxonomy_3", "taxonomy_4")
    if "interface" in part and not isinstance(part["interface"], dict):
        raise ValueError("Use an interface mapping for CAD. Keep protocol text in the description.")
    part_id = definition_id(part)
    validate_taxonomy(part)
    if re.search(r"(?:^|_)\d+(?:_\d+)?(?:_?mm|_?cm|_?inch|x\d+_?mm)(?:_|$)", part_id):
        raise ValueError("Keep board sizes out of taxonomy")
    target = re.match(r"(\d+)\s*V single relay\b", row["board_name"], re.I)
    if "listing_selection" in part:
        selection = part["listing_selection"]
        if not isinstance(selection, dict):
            raise ValueError("Expected a listing_selection mapping")
        controls = {"color", "model_number", "single"} & selection.keys()
        if controls:
            key = next(iter(controls))
            text_fields(selection, key)
            text_fields(part, "selector_evidence", "coil_evidence")
            if ("queue_id" not in row or target or "relay_count" not in part
                    or set(selection) != {key}
                    or (key == "single" and selection[key] != "Single pictured module")
                    or selection[key] != review["selected_variant"]
                    or selection[key] != part["variant"]):
                raise ValueError("Expected one verified queue relay selector")
            voltage = re.search(r"\b(\d+)\s*V\b", row["board_name"], re.I)
            if voltage and not re.fullmatch(rf"\s*{voltage[1]}\s*V\s*", selection[key], re.I):
                raise ValueError("Selected voltage conflicts with the queue")
        else:
            text_fields(selection, "size", "current_range")
    if "relay" in row["board_name"].lower() or "relay_count" in part:
        count = part.get("relay_count")
        if (type(count) is not int or count < 1 or part.get("taxonomy_4") != "relay"
                or part.get("taxonomy_5") != f"{count}_channel" or not part.get("listing_selection")):
            raise ValueError("Relay requires count, matching channel taxonomy and verified listing selectors")
        if target:
            option = part["listing_selection"]
            if (count != 1 or not re.search(r"\b(?:1|single)[\s_-]*(?:way|channel|ch)\b", option["size"], re.I)
                    or not re.fullmatch(rf"\s*(?:DC\s*)?{target[1]}\s*V(?:\s*DC)?\s*", option["current_range"], re.I)):
                raise ValueError("Relay channel count or selected voltage conflicts with the shortlist")
    return part_id


def find(row, definitions):
    """Never silently reuse an ID by chip name, or a different option of the same item."""
    item = item_number(row["marketplace"]["aliexpress"])
    return [p for p in definitions if p.get(rank_key(row)) == row["rank"]
            or item_number(p.get("webpage_aliexpress")) == item
            or str(p.get("part_number_aliexpress")) == item]


def define(root, row, values):
    if not isinstance(values, dict):
        raise ValueError("Expected one reviewed YAML mapping")
    url = row["marketplace"]["aliexpress"]
    tokens = values.get("taxonomy")
    if not isinstance(tokens, list) or not 2 <= len(tokens) <= 11:
        raise ValueError("Supply 2–11 taxonomy tokens for levels 3–13")
    if not all(isinstance(token, str) and token.strip() for token in tokens):
        raise ValueError("Use non-empty text for each taxonomy token")
    part = {
        "taxonomy_1": "electronic", "taxonomy_2": "breakout",
        **{f"taxonomy_{i}": token for i, token in enumerate(tokens, 3)},
        "taxonomy_14": "aliexpress", rank_key(row): row["rank"],
        "webpage_aliexpress": url, "part_number_aliexpress": item_number(url),
        "sources": {"listing": url},
    }
    for key, value in values.items():
        if key == "taxonomy":
            continue
        if (not isinstance(key, str) or key in part or key.startswith("taxonomy_")
                or key in {"id", "shortlist_rank", "intake_queue_id", "oobb", "oobb_type", "oobb_details", "run_scad", "run_solidcraft"}):
            raise ValueError(f"Unsupported or reserved definition key: {key}")
        part[key] = value
    part_id = validate(row, part)
    existing = load_definitions(root)
    if find(row, existing):
        raise ValueError("Rank, item or OOMP ID already exists. Read the existing definition first.")
    if any(definition_id(p) == part_id for p in existing):
        raise ExistingBoard(f"{part_id} already exists")
    if any((root / folder / part_id).exists() for folder in ("parts", "parts_source")):
        raise ValueError(f"Generated folder already exists for {part_id}. Review it before registering.")
    target = create_definition(root, part)
    if find(row, load_definitions(root)) != [part]:
        raise ValueError(f"Check Make All discovery for {target}")
    return target


def populated(root, part):
    path = root / "parts_source" / definition_id(part) / "working.yaml"
    if not path.is_file():
        return False
    output = yaml.safe_load(path.read_bytes())
    if not isinstance(output, dict) or definition_id(output) != definition_id(part):
        return False
    if any(k not in output or output[k] != v for k, v in part.items() if k != "oobb_details"):
        return False
    if "oobb_type" in part or "oobb_type" in part.get("oobb_details", {}):
        expected = {k: v for k, v in part.items() if k != "oobb_details"}
        expected.update(part.get("oobb_details", {}))
        details = output.get("oobb_details", {})
        return all(k in details and details[k] == v for k, v in expected.items())
    return output.get("oobb_details") == part.get("oobb_details")


def populate(root, row, part):
    part_id = validate(row, part)
    if Path.cwd().resolve() != root.resolve():
        raise ValueError("Run from the AliExpress repository root")
    # Mirror action_generate_breakout.main's dependency path and single-ID scope.
    original_path = sys.path.copy()
    sys.path[1:1] = [str(root.parent / name) for name in ("oomlout_oomp_version_5", "oomlout_roboclick")]
    try:
        import working_oomp_populate
        working_oomp_populate.main(only_part=part_id)
    except ModuleNotFoundError as exc:
        raise ValueError(f"Missing population dependency {exc.name}. Check the sibling repositories.") from exc
    finally:
        sys.path[:] = original_path
    if not populated(root, part):
        raise ValueError(f"Population did not reproduce the source for {part_id}")
    print("Populated and checked", part_id)


def assess(root, row, definitions, skips):
    """Keep skipped boards distinct from verified, populated registrations."""
    matches = find(row, definitions)
    if len(matches) > 1:
        return "review", "ambiguous listing or rank"
    item = item_number(row["marketplace"]["aliexpress"])
    if not matches:
        existing = skips.get(item)
        if existing and any(definition_id(p) == existing for p in definitions):
            return "skipped existing", existing
        return "missing", ""
    part = matches[0]
    part_id = definition_id(part)
    if ("shortlist_rank" not in part and item_number(part.get("webpage_aliexpress")) == item
            and str(part.get("part_number_aliexpress", item)) == item
            and (row["marketplace"].get("listing_type") != "mixed" or skips.get(item) == part_id)):
        return "skipped existing", part_id
    try:
        validate(row, part)
        if not (root / SOURCE / part_id / "working.yaml").is_file():
            raise ValueError("missing source definition")
        if populated(root, part):
            return "populated", part_id
        return "needs population", part_id
    except ValueError as exc:
        return "review", f"{part_id} ({exc})"


def show_target(root, row, definitions, drafts):
    rank = row["rank"]
    print(f"{rank:03} {row['board_name']}\n{row['marketplace']['aliexpress']}")
    print(row["description"])
    for question in drafts.get(rank, {}).get("open_questions", []):
        print("-", question)
    for part in find(row, definitions):
        print("Review existing", root / SOURCE / definition_id(part) / "working.yaml")


def execute(root, rows, drafts, args):
    batch = args.command in {"catalogue", "next-target"}
    limit = args.through if batch else args.rank
    if not 1 <= limit <= len(rows):
        raise ValueError(f"Select a rank between 1 and {len(rows)}")
    definitions = load_definitions(root)
    # Keep the research shortlist immutable. Only redirect an explicitly
    # superseded item on the same rank to its validated current URL.
    rows = list(rows)
    for part in definitions:
        rank = part.get("shortlist_rank")
        if not rank or not part.get("registration_history") or rank > len(rows):
            continue
        row = rows[rank-1]
        if row["rank"] == rank and any(
                p["webpage_aliexpress"] == row["marketplace"]["aliexpress"]
                for p in part["registration_history"]):
            rows[rank-1] = dict(row,marketplace=dict(row["marketplace"],aliexpress=part["webpage_aliexpress"]))
    path = root / "kicad_agents/hobby_existing.yaml"
    skips = yaml.load(path.read_bytes(), Loader=EvidenceLoader) if path.is_file() else {}
    if not isinstance(skips, dict):
        raise ValueError("Expected a mapping of quoted item numbers to IDs in hobby_existing.yaml")
    if batch:
        count = skipped = 0
        for row in rows[:limit]:
            status, detail = assess(root, row, definitions, skips)
            if args.command == "next-target" and status not in {"populated", "skipped existing"}:
                if status != "missing":
                    print(status, detail)
                show_target(root, row, definitions, drafts)
                return
            count += int(status == "populated")
            skipped += int(status == "skipped existing")
            print(f"{row['rank']:03} {row['board_name']} | {status} {detail}".rstrip())
        print(f"{count}/{limit} populated. {skipped} skipped existing. {limit-count-skipped} unresolved. Metadata only.")
        if args.command == "next-target":
            print("No pending registrations in the requested range. Check relay studies separately.")
        elif args.require_populated and count != limit:
            raise ValueError("Some requested definitions are missing, skipped, conflicting or stale")
        elif getattr(args, "require_accounted", False) and count + skipped != limit:
            raise ValueError("Some requested definitions are missing, conflicting or stale")
        return

    row = rows[limit - 1]
    status, detail = assess(root, row, definitions, skips)
    if status == "skipped existing" or (status == "populated" and args.command == "define"):
        print(f"{limit:03} {status} {detail}. No changes. Continue with the next requested rank.")
        return
    if args.command == "target":
        show_target(root, row, definitions, drafts)
    elif args.command == "define":
        if status == "needs population":
            print(f"{limit:03} Already registered {detail}. Resume population for this rank.")
            return
        values = yaml.load(args.input.read_bytes(), Loader=EvidenceLoader)
        try:
            target = define(root, row, values)
        except ExistingBoard as exc:
            print(f"{limit:03} skipped existing: {exc}. Preserve the existing definition.")
            print("Log this item and ID in kicad_agents/hobby_existing.yaml and continue to the next rank.")
            return
        print("Created", target)
    elif args.command == "populate":
        matches = find(row, definitions)
        if len(matches) != 1 or not (root / SOURCE / definition_id(matches[0]) / "working.yaml").is_file():
            raise ValueError("Expected exactly one matching source definition")
        populate(root, row, matches[0])
