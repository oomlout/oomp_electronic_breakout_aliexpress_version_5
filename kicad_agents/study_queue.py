"""Resume the fixed Terra study list. Never opens a supplier, builds or edits a board."""
import argparse
import csv
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

import yaml

from action_generate_navigation import Record
from kicad_agents.check_breakout_study import audit, require
from kicad_agents.hobby_catalogue import EvidenceLoader, item_number, rank_key
from part_details import definition_id, SOURCE

ROOT = Path(__file__).resolve().parents[1]
SCOPE = "kicad_agents/remaining_studies.csv"
RETRIES = "kicad_agents/study_retries.csv"
GEOMETRY_RETRIES = "kicad_agents/geometry_retries.csv"
METROLOGY_RETRIES = "kicad_agents/metrology_retries.csv"
FULL_RETRIES = "kicad_agents/full_retries.csv"
PROVISIONAL_RETRIES = "kicad_agents/provisional_retries.csv"
SCOPE_SIZE = 87
LOG = "report/terra_study_reviews.json"
REPORT = "report/terra_studies.md"


def targets(root):
    with (root / SCOPE).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    ids = [row["id"] for row in rows]
    require(rows and len(set(ids)) == len(ids), "Empty or duplicate study queue")
    for row in rows:
        require(re.fullmatch("electronic_breakout_[a-z0-9_]+", row["id"]), "Invalid study ID")
        require(item_number(row["webpage_aliexpress"]), "Missing configured item")
    return rows


def source(root, row):
    identity = row["id"]
    path = root / SOURCE / identity / "working.yaml"
    board = yaml.load(path.read_bytes(), Loader=EvidenceLoader)
    require(definition_id(board) == identity and str(board.get(rank_key(row), "")) == row["rank"],
            f"Check taxonomy and rank for {identity}")
    require(board.get("webpage_aliexpress") == row["webpage_aliexpress"],
            f"Configured item changed for {identity}. Reconcile before proceeding.")
    return Record(root / "parts" / identity, path, board)


def stamp(root, identity):
    """Invalidate the review when the source or the published manifest changes."""
    folder = root / "parts" / identity / "oomp_normalized"
    paths = [root / SOURCE / identity / "working.yaml", folder / "generated.json"]
    if not all(p.is_file() for p in paths):
        return None
    return [sha256(p.read_bytes()).hexdigest() for p in paths]


def remaining(root, rows, log):
    require(set(log) <= {r["id"] for r in rows}, "Unexpected ID in Terra review log")
    result = []
    for row in rows:
        identity = row["id"]
        if identity in log:
            saved = log[identity]
            if saved.get("status") == "blocked":
                require(saved.get("reason") and saved.get("needed") and saved.get("stage"),
                        f"Incomplete block for {identity}")
                continue
            if (saved.get("review") and saved.get("stamp")
                    and saved["stamp"] == stamp(root, identity)
                    and display_status(root, row) == "Interface study"):
                continue
        result.append(row)
    return result


def display_status(root, row):
    try:
        return source(root, row).status
    except (ValueError, KeyError, OSError, yaml.YAMLError) as exc:
        return f"Check source ({exc})"


def verify_one(root, row):
    from action_generate_breakout import verify
    record = source(root, row)
    require(record.status == "Interface study", f"{row['id']} is {record.status}")
    board = record.data
    study = board.get("study_review") or {}
    require(study.get("checked") and study.get("option") and study.get("evidence"),
            "Record the live option, date and evidence in study_review")
    item = item_number(row["webpage_aliexpress"])
    require(board.get("part_number_aliexpress") == item and
            board.get("listing_review", {}).get("item") == item and
            board.get("sources", {}).get("listing") == row["webpage_aliexpress"],
            "Check the recorded item, listing review and source link")
    verify(row["id"], board, record.source)
    return audit(root, row["id"])


def save(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def update(root, log, identity, **entry):
    previous = log.get(identity, {})
    history = previous.get("history", [])
    if previous.get("status") == "blocked":
        history = history + [{k:v for k,v in previous.items() if k != "history"}]
    if history:
        entry["history"] = history
    log[identity] = entry
    save(root / LOG, json.dumps(log, indent=2, ensure_ascii=False) + "\n")


def block(root, pending, log, identity, stage, reason, needed):
    require(pending and identity == pending[0]["id"], "Only block the next outstanding ID")
    stage, reason, needed = (" ".join(s.split()) for s in (stage, reason, needed))
    require(stage and reason and needed, "Supply the failing stage, reason and recovery step")
    row = pending[0]
    update(root, log, identity, status="blocked", stage=stage, reason=reason, needed=needed,
           rank=row["rank"], url=row["webpage_aliexpress"],
           logged_at=datetime.now(timezone.utc).isoformat(timespec="seconds"))


def retry(root, log, identity):
    require(log.get(identity, {}).get("status") == "blocked", "Only retry a blocked ID")
    update(root, log, identity, status="pending")


def retry_plan(root, rows, log, apply=False, geometry=False, metrology=False, full=False, provisional=False):
    """Reopen only the exact failures reviewed for this pass, once in queue order."""
    require(sum((geometry, metrology, full, provisional)) <= 1, "Select a single recovery plan")
    plan = METROLOGY_RETRIES if metrology else RETRIES
    if full:
        plan = FULL_RETRIES
    if provisional:
        plan = PROVISIONAL_RETRIES
    with (root / plan).open(encoding="utf-8", newline="") as stream:
        entries = list(csv.DictReader(stream))
    if geometry:
        with (root / GEOMETRY_RETRIES).open(encoding="utf-8", newline="") as stream:
            entries.extend(csv.DictReader(stream))
    # Two legacy boards have no rank. Their exact item numbers distinguish them.
    def key(rank, item):
        return rank or "legacy-"+item
    by_rank = {key(entry["rank"], entry["item"]): entry for entry in entries}
    require(entries and len(entries) == len(by_rank), "Invalid retry ranks")
    changes = {}
    for row in rows:
        case = by_rank.pop(key(row["rank"], item_number(row["webpage_aliexpress"])), None)
        # Historical snapshots must never reopen a replacement item.
        if (case and case["item"] != item_number(row["webpage_aliexpress"])) or (not row["rank"] and not case):
            for old in source(root, row).data.get("registration_history", []):
                previous_item = item_number(old["webpage_aliexpress"])
                if not row["rank"]:
                    by_rank.pop(key("",previous_item), None)
                elif case["item"] == previous_item:
                    case = None
                    break
        if not case:
            continue
        identity = row["id"]
        entry = log.get(identity, {})
        require(item_number(row["webpage_aliexpress"]) == case["item"] and
                case["action"].strip() and case["logged_at"], f"Check retry plan for {identity}")
        if entry.get("status") != "blocked" or entry.get("logged_at") != case["logged_at"]:
            continue
        require(entry["url"] == row["webpage_aliexpress"] and entry["rank"] == row["rank"],
                f"Block identity changed for {identity}")
        source(root, row)
        previous = {k: v for k, v in entry.items() if k != "history"}
        changes[identity] = dict(status="pending", retry_action=case["action"],
                                 history=entry.get("history", []) + [previous])
    require(not by_rank, "Unknown rank in retry plan")
    if apply and changes:
        # Validate all rows before replacing the log. A restart must never
        # select a newer block, including one from this same pass.
        require(not remaining(root, rows, log), "Finish pending work before applying a new plan")
        save(root / LOG, json.dumps({**log, **changes}, indent=2, ensure_ascii=False) + "\n")
        log.update(changes)
    return changes


def record_review(root, pending, log, identity, review):
    require(pending and identity == pending[0]["id"], "Only record the next outstanding ID")
    review = " ".join(review.split())
    require(review, "Describe the visual check, model omissions and outstanding checks")
    findings = verify_one(root, pending[0])
    update(root, log, identity, status="reviewed", review=review, stamp=stamp(root, identity), **findings)


def report(root, rows, log):
    from collections import Counter
    blocked = [r for r in rows if log.get(r["id"], {}).get("status") == "blocked"]
    reviewed = [r for r in rows if log.get(r["id"], {}).get("review")]
    retries = [(r,log[r["id"]]) for r in rows if log.get(r["id"],{}).get("status")=="pending"
               and log[r["id"]].get("history")]
    inferred = sum(bool(log[r["id"]].get("scale_warning")) for r in reviewed)
    lines = ["# Terra interface studies", "",
             f"{len(reviewed)} reviewed · {len(blocked)} blocked · {len(rows)-len(reviewed)-len(blocked)} pending", "",
             "[Dimension book](../presentation/dimensions.pdf) · [Gallery](../presentation/README.md)", ""]
    if inferred:
        lines += [f"Studies using provisional connector pitch among the reviewed boards — **{inferred}**.",
                  "Verify the scale on a sample before using these dimensions for fit.", ""]
    if retries:
        counts = Counter(e["history"][-1].get("stage","unspecified") for _,e in retries)
        lines += ["## Pending retries", "",
                  "Previous failure stages for the reopened boards include " +
                  ", ".join(f"{stage} ({count})" for stage,count in counts.most_common()) + ".",
                  "These boards remain pending until the new inspection is recorded.", "",
                  "| Rank | Board | Previous finding | Next check |","| --- | --- | --- | --- |"]
        for row,entry in retries:
            prior = entry["history"][-1]
            url = row["webpage_aliexpress"]
            link = f'[{row["id"]}](../config/part_details/{row["id"]}/working.yaml) · [Item {item_number(url)}]({url})'
            finding = prior.get("reason","Unknown").replace("|","&#124;")
            action = (entry.get("retry_action") or prior.get("needed","Check source")).replace("|","&#124;")
            lines.append(f"| {row['rank'] or 'Legacy'} | {link} | {finding} | {action} |")
        lines.append("")
    if blocked:
        lines.extend(["## Blocked boards", "", "These boards need follow-up and have not passed review.", "",
                      "| Rank | Board and listing | Stage | Reason | Needed to retry |",
                      "| --- | --- | --- | --- | --- |"])
        for row in blocked:
            identity = row["id"]
            entry = log[identity]
            links = f"`{identity}` · [Item {item_number(entry['url'])}]({entry['url']})"
            details = " | ".join(entry[k].replace("|", "&#124;") for k in ("stage", "reason", "needed"))
            lines.append(f"| {row['rank'] or 'Legacy'} | {links} | {details} |")
        lines.append("")
    if reviewed:
        lines.extend(["## Reviewed boards", "",
                      "| Rank | Study | Contacts | KiCad findings | Review and remaining checks |",
                      "| --- | --- | ---: | --- | --- |"])
    for row in reviewed:
        identity = row["id"]
        entry = log[identity]
        folder = f"../parts/{identity}"
        pres = folder + "/oomp_normalized/presentation"
        links = (f"[{source(root, row).title}]({folder}/README.md) · "
                 f"[YAML](../config/part_details/{identity}/working.yaml) · "
                 f"[Survey]({pres}/survey.png) · [PDF]({pres}/contact_sheet.pdf) · "
                 f"[Pins]({pres}/images/pinout.pdf) · [Source]({row['webpage_aliexpress']})")
        issues = ", ".join(f"{k.upper()} {name} × {n}" for k in ("drc", "erc")
                           for name, n in entry[k].items()) or "None"
        note = entry["review"].replace("|", "&#124;")
        if entry.get("scale_warning"):
            note = f"**{entry['scale_warning']}**. " + note
        contacts = str(entry["contacts"])
        if entry.get("location_only"):
            contacts += f" ({entry['location_only']} drawing only)"
        lines.append(f"| {row['rank'] or 'Legacy'} | {links} | {contacts} | {issues} | {note} |")
    save(root / REPORT, "\n".join(lines) + "\n")


def finish(root, rows):
    if not rows:
        return
    from PyPDF2 import PdfReader
    from collections import Counter
    catalogue = json.loads((root / "navigation/catalogue.json").read_bytes())
    published = {entry["id"]: entry["status"] for entry in catalogue}
    gallery = (root / "presentation/README.md").read_text(encoding="utf-8")
    pages = Counter(sha256(p.get_contents().get_data()).digest()
                    for p in PdfReader(root / "presentation/dimensions.pdf").pages)
    for row in rows:
        identity = row["id"]
        verify_one(root, row)
        require(published.get(identity) == "Interface study" and f"/parts/{identity}/" in gallery,
                f"It's time to refresh navigation and gallery for {identity}")
        path = root / "parts" / identity / "oomp_normalized/presentation/images/dimensions_a4.pdf"
        page, = PdfReader(path).pages
        key = sha256(page.get_contents().get_data()).digest()
        require(pages[key] > 0, f"Missing A4 sheet for {identity}")
        pages[key] -= 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("next", "list", "blocked", "finish"):
        commands.add_parser(command)
    defer = commands.add_parser("block", help="Log the current obstacle and advance without a pass")
    defer.add_argument("identity")
    for field in ("stage", "reason", "needed"):
        defer.add_argument("--" + field, required=True)
    commands.add_parser("retry", help="Reopen one blocked board in queue order").add_argument("identity")
    plan = commands.add_parser("retry-plan", help="Preview the reviewed subset of historical failures")
    plan.add_argument("--apply", action="store_true", help="Reopen only unchanged blocks from that plan")
    mode = plan.add_mutually_exclusive_group()
    mode.add_argument("--geometry", action="store_true", help="Include the 49 additional geometry and evidence checks")
    mode.add_argument("--metrology", action="store_true", help="Only the selected photo and solder-tail retries")
    mode.add_argument("--full", action="store_true", help="One pass over the post-trial snapshot of outstanding blocks")
    mode.add_argument("--provisional", action="store_true", help="Recheck the remaining cases for provisional geometry")
    record = commands.add_parser("record")
    record.add_argument("identity")
    record.add_argument("--review", required=True)
    args = parser.parse_args()
    rows = targets(ROOT)
    require(len(rows) == SCOPE_SIZE, f"Expected the fixed {SCOPE_SIZE}-board scope")
    path = ROOT / LOG
    log = json.loads(path.read_bytes()) if path.is_file() else {}
    pending = remaining(ROOT, rows, log)
    if args.command == "record":
        record_review(ROOT, pending, log, args.identity, args.review)
    elif args.command == "block":
        block(ROOT, pending, log, args.identity, args.stage, args.reason, args.needed)
    elif args.command == "retry":
        retry(ROOT, log, args.identity)
    elif args.command == "retry-plan":
        selected = retry_plan(ROOT, rows, log, args.apply, args.geometry, args.metrology, args.full, args.provisional)
        print(f"{len(selected)} {'reopened' if args.apply else 'eligible for retry (preview only)'}.")
        if not args.apply:
            for row in rows:
                if row["id"] in selected:
                    print(row["rank"], row["id"], selected[row["id"]]["retry_action"])
            return
    if args.command in ("record", "block", "retry", "retry-plan"):
        pending = remaining(ROOT, rows, log)
    current = {row["id"] for row in pending}
    blocked = {k for k,v in log.items() if v.get("status") == "blocked"}
    reviewed = [r for r in rows if r["id"] not in (current | blocked)]
    print(f"{len(reviewed)}/{len(rows)} reviewed. {len(blocked)} blocked. {len(pending)} pending.")
    if args.command == "blocked":
        for row in rows:
            if row["id"] in blocked:
                entry = log[row["id"]]
                print(row["rank"] or "Legacy", row["id"], entry["url"], entry["stage"],
                      entry["reason"], "Needed:", entry["needed"])
        return
    if args.command == "finish":
        require(not pending, f"{len(pending)} reviews outstanding. Run next.")
        finish(ROOT, reviewed)
    if args.command in ("finish", "record", "block", "retry", "retry-plan"):
        report(ROOT, rows, {k:v for k,v in log.items() if k not in current or v.get("status")=="pending"})
    for row in pending if args.command == "list" else pending[:1]:
        print(row["rank"] or "Legacy", display_status(ROOT, row), row["id"], row["webpage_aliexpress"])
        entry = log.get(row["id"], {})
        if entry.get("retry_action"):
            print("Previous block:", entry["history"][-1]["reason"])
            print("Recheck:", entry["retry_action"])
    if not pending:
        if args.command == "finish":
            print(f"Pass ended. Verified {len(reviewed)} studies. {len(blocked)} blocked and unverified.")
        else:
            print("Refresh the catalogue and run finish.")


def cli():
    # Windows pipes may default to cp1252. Printing the next board's
    # polarity marks must not turn a successful queue write into a failure.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        main()
    except (ValueError, OSError, KeyError) as exc:
        raise SystemExit(str(exc)) from exc


if __name__ == "__main__":
    cli()
