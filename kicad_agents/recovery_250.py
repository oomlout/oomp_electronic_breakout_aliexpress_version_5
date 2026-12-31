"""Triage blocked N-series entries and recover one original listing at a time."""
import argparse
from collections import defaultdict
from datetime import date, datetime, timezone
import json
from pathlib import Path

from kicad_agents import next_250 as queue, terra_250 as terra
from kicad_agents.check_breakout_study import require

NOTES = "report/recovery_250.json"
REPORT = "report/recovery_250.md"
ROUTES = {
    "carrier": ("Check the physical carrier", "Separate a uniquely pictured PCB from unverified firmware, IC suffix or sensor capability. Record a neutral identity only when the target board is supported."),
    "access": ("Recheck the original URL", "Use one visible tab. A missing item needs a new primary if it remains unavailable. Search results and cached photos cannot verify a listing."),
    "region": ("Regional availability", "Preserve the location restriction. Check for restored access or request a separately reviewed replacement."),
    "variant": ("Missing or conflicting option", "Look for a changed selector, readable device marking or seller correction. Do not trade one model, pinout or memory size for another."),
    "housing": ("Concealed PCB", "Obtain an open unit with the same connectors and revision. Housing dimensions do not establish PCB edges."),
    "product": ("Wrong product or loose component", "Require an actual breakout of the requested design. A different product requires separate review."),
    "geometry": ("PCB geometry and printing", "Check outline, rear contacts and drawing capacity independently. Use calibrated paired views and enlarged details where supported."),
    "relay": ("Relay geometry", "Use the same listing only. Require the terminal and control joints, hole pattern and relay study checks."),
    "manual": ("Other evidence", "Read the recorded reason before retrying."),
}


def route(entry):
    stage = entry["stage"].lower().removeprefix("registration - ")
    if entry["phase"] == "study":
        if "relay" in stage:
            return "relay"
        if "enclos" in entry["reason"].lower():
            return "housing"
        return "geometry" if "geometry" in stage else "manual"
    if stage.startswith("regional"):
        return "region"
    if stage.startswith("primary") or stage == "relay primary":
        return "access"
    if stage in {"exposed board required", "physical identity", "concealed controller"}:
        return "housing"
    if stage in {"component without breakout", "bare sensing element", "wrong sensor"}:
        return "product"
    if stage in {"radio identity", "magnetometer verification", "conflicting gnss identity",
                 "ambiguous dds model", "contradictory sensor photos"}:
        return "carrier"
    return "variant" if entry["phase"] == "registration" else "manual"


def groups(rows, log):
    result = defaultdict(list)
    for row in rows:
        rank = row["rank"]
        entry = log.get(rank, {})
        if entry.get("status") == "blocked":
            result[route(entry)].append(rank)
    return result


def checked(entry, note):
    return bool(note and (note["url"], note["block"]) == (entry["url"], entry["updated"]))


def report(root, rows, log, notes, group=None):
    batches = groups(rows, log)
    outcomes = terra.outcomes(root, rows, log, terra.read_state(root, log))
    lines = ["# Recovery of earlier blocks", "",
             "[Terra status](terra_250.md) · [Queue](next_250_progress.md) · [Instructions](../kicad_agents/TERRA_250.md#recovering-earlier-blocks)",
             "", "Each blocked rank appears once. Live checks and reviews of saved evidence are counted separately. Both leave the original block intact.", "",
             "| Work | Blocked | Live check | Saved evidence only | To assess |", "|---|---:|---:|---:|---:|"]
    sections = []
    pending = []
    for key, (title, hint) in ROUTES.items():
        ranks = batches.get(key, [])
        if not ranks:
            continue
        todo = [k for k in ranks if not checked(log[k], notes.get(k))]
        saved = sum(k not in todo and notes[k].get("method") == "assess" for k in ranks)
        live = len(ranks) - len(todo) - saved
        lines.append(f"| {title} (`{key}`) | {len(ranks)} | {live} | {saved} | {len(todo)} |")
        sections.extend(["", "## " + title, "", hint, ""])
        for rank in ranks:
            e = log[rank]
            if rank in todo and group in (None, key):
                pending.append(rank)
            sections.append(f"- [{rank} · {e['board']}]({e['url']}) — {e['reason']}")
            if rank not in todo:
                note = notes[rank]
                method = "Saved evidence" if note.get("method") == "assess" else "Live check"
                sections.append(f"  - {method} · {note['checked'][:10]} · {note['evidence']}")
            sections.append("  - " + e["needed"])
    recovered = [k for k,e in log.items() if e["status"] != "blocked" and
                 any(h["status"] == "blocked" for h in e.get("history", []))]
    lines.extend(["", f"**{sum(map(len,batches.values()))} blocked** · "
                  f"{len(recovered)} cleared earlier blocks · "
                  f"{sum(outcomes[k] == 'ready' for k in recovered)} YAML ready.", ""])
    for k in sorted(recovered):
        e = log[k]
        path = terra.definition(root, e["id"]).relative_to(root).as_posix()
        lines.append(f"- [{k} · {e['board']}]({e['url']}) — {outcomes[k]} · [YAML](../{path})")
    queue.studies.save(root / REPORT, "\n".join(lines + sections) + "\n")
    if pending:
        rank = pending[0]
        e = log[rank]
        print(rank, route(e), e["board"], e["url"], e["needed"], sep="\n")
    else:
        print("No unassessed blocks in this selection. See the report for evidence still needed.")


def require_review(part, field, option, entry):
    review = part.get(field)
    require(isinstance(review, dict), f"Supply a fresh {field}")
    queue.intake.text_fields(review, option, "checked")
    require(review[option] == part["variant"], "Recheck original option")
    checked_on = date.fromisoformat(review["checked"])
    require(datetime.fromisoformat(entry["updated"]).date() <= checked_on <= datetime.now(timezone.utc).date(),
            "Recheck the primary after the block")


def process(root, rows, log, state, notes, args):
    k = args.rank
    e = log.get(k, {})
    require(e.get("status") == "blocked" and k not in state, "Only an earlier block can be recovered")
    row = next(r for r in rows if r["rank"] == k)
    require(e["url"] == row["ali_url"], "Original URL must match")
    require(not getattr(args, "group", None) or args.group == route(e), "Block belongs to a different group")
    if args.command in {"assess", "hold"}:
        old = notes.get(k)
        require(not checked(e, old) or (old.get("method") == "assess" and args.command == "hold"),
                "Already checked this block")
        require(args.evidence.strip(), "Record the new finding")
        notes[k] = dict(url=e["url"], block=e["updated"], checked=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                        method=args.command, evidence=args.evidence.strip())
        if old:
            notes[k]["history"] = old.get("history", []) + [{f: v for f,v in old.items() if f != "history"}]
        queue.studies.save(root / NOTES, json.dumps(notes, ensure_ascii=False, indent=2) + "\n")
        return
    require(terra.first(terra.outcomes(root, rows, log, state)) is None, "Finish pending Terra drafts first")
    if args.command == "restore":
        require(e["phase"] == "study" and e.get("id"), "Expected a previously registered study")
        part = queue.source(root, row, e["id"])
        require_review(part, "study_review", "option", e)
        terra.prepare(root, row, e["id"])
        queue.checkpoint(root, row, log, "registered", id=e["id"], evidence=part["identity_evidence"],
                         **({"relay": True} if "relay_count" in part else {}))
    else:
        require(e["phase"] == "registration" and args.command in {"define","register","duplicate"},
                "Expected a registration block")
        if args.command == "register":
            identity = queue.current_source(root, row)
            require(identity, "Define the original variant first")
            part = queue.source(root, row, identity)
            require_review(part, "listing_review", "selected_variant", e)
        queue.process(root, row, "registration", log, args)
    queue.report(root, rows, log)
    terra.report(root, rows, log, state)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for cmd in ("next", "assess", "hold", "define", "register", "duplicate", "restore"):
        sub = commands.add_parser(cmd)
        if cmd != "next":
            sub.add_argument("rank")
        sub.add_argument("--group", choices=ROUTES)
        if cmd == "define":
            sub.add_argument("--input", type=Path, required=True)
        if cmd == "duplicate":
            sub.add_argument("--id", required=True)
        if cmd in ("assess", "hold", "duplicate"):
            sub.add_argument("--evidence", required=True)
    args = parser.parse_args()
    root = queue.ROOT
    require(Path.cwd().resolve() == root.resolve(), "Run in the AliExpress checkout")
    rows = queue.targets(root)
    log = queue.read_log(root, rows)
    require(len(log) == len(rows), "Account for all original ranks first")
    state = terra.read_state(root, log)
    notes = json.loads((root / NOTES).read_bytes()) if (root / NOTES).exists() else {}
    if args.command != "next":
        process(root, rows, log, state, notes, args)
    report(root, rows, log, notes, args.group)


if __name__ == "__main__":
    main()
