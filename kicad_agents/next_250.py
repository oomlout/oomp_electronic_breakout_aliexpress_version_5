"""Two-pass intake for report/next_250.csv. No network or automatic evidence."""
import argparse
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess

import yaml

from kicad_agents import hobby_catalogue as intake, study_queue as studies
from kicad_agents.check_breakout_study import require
from part_details import SOURCE, definition_id

ROOT = Path(__file__).resolve().parents[1]
QUEUE = "report/next_250.csv"
STATE = "report/next_250_state.json"
REPORT = "report/next_250_progress.md"


def targets(root):
    with (root / QUEUE).open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require([r["queue_id"] for r in rows] == [f"N{i:03}" for i in range(1, 251)],
            "Expected N001 through N250 in order")
    require(len({r["ali_url"] for r in rows}) == len(rows), "Duplicate AliExpress item")
    for r in rows:
        require(re.fullmatch(r"https://www\.aliexpress\.com/item/\d+\.html", r["ali_url"]),
                f"Invalid URL at {r['queue_id']}")
        require(r["branch"] in intake.BRANCHES and r["board"].strip(), "Invalid board or branch")
        name = r["board"]
        if r["family"] == "relay" or "relay connector study" in r["why"]:
            name += " relay"
        r.update(rank=r["queue_id"], board_name=name, marketplace={"aliexpress": r["ali_url"]},
                 webpage_aliexpress=r["ali_url"])
    return rows


def read_log(root, rows):
    path = root / STATE
    log = json.loads(path.read_bytes()) if path.exists() else {}
    require(set(log) <= {r["rank"] for r in rows}, "Unexpected checkpoint ID")
    for r in rows:
        entry = log.get(r["rank"])
        if entry is None:
            continue
        require(entry["url"] == r["ali_url"] and entry["board"] == r["board"],
                f"Changed CSV target {r['rank']}")
        require(entry["status"] in {"registered", "duplicate", "blocked", "reviewed"},
                "Unknown outcome")
        if entry["status"] == "blocked":
            intake.text_fields(entry, "phase", "stage", "reason", "evidence", "needed")
        elif entry["status"] == "duplicate":
            intake.text_fields(entry, "evidence", "id")
        elif entry["status"] == "reviewed":
            intake.text_fields(entry, "review", "id")
        if entry.get("id"):
            require(re.fullmatch(r"electronic_breakout_[a-z0-9_]+", entry["id"]), "Invalid ID")
    return log


def status(root, entry):
    if not entry:
        return "pending"
    if entry["status"] == "reviewed":
        if not entry.get("stamp") or entry["stamp"] != studies.stamp(root, entry["id"]):
            return "registered"
    return entry["status"]


def pending(root, rows, log):
    for row in rows:
        if row["rank"] not in log:
            return "registration", row
        entry = log[row["rank"]]
        if entry.get("relay") and status(root, entry) == "registered":
            return "study", row
    for row in rows:
        if status(root, log[row["rank"]]) == "registered":
            return "study", row
    return "finished", None


def current_source(root, row):
    """Find a saved definition even if interrupted between define and populate."""
    marker = re.compile(r"""^intake_queue_id:\s*['"]?""" + row["rank"] + r"\b", re.M)
    paths = [p for p in (root / SOURCE).glob("*/working.yaml")
             if marker.search(p.read_text(encoding="utf-8-sig"))]
    require(len(paths) <= 1, "Multiple sources for this queue ID")
    return paths[0].parent.name if paths else None


def source(root, row, identity):
    record = studies.source(root, dict(row, id=identity))
    require(intake.validate(row, record.data) == identity, "Check identity")
    return record.data


def recovery_summary(rows, log):
    """Group blocked IDs for triage without changing their individual instructions."""
    primary = {"Registration - " + s for s in (
        "primary listing", "primary listing unavailable", "primary relay listing", "relay primary",
        "regional availability", "regional unavailability")}
    groups = {}
    for row in rows:
        key = row["rank"]
        entry = log.get(key, {})
        if entry.get("status") != "blocked":
            continue
        if entry["phase"] == "registration":
            task = ("Check access to the original item and option" if entry["stage"] in primary
                    else "Resolve registration evidence for the requested board")
        elif "geometry" in entry["stage"].casefold():
            task = "Obtain the missing board views or dimensions"
        else:
            task = "Resolve the recorded study failure"
        groups.setdefault(task, []).append(key)
    if not groups:
        return []
    lines = ["", "## Recovery priorities", "",
             "Each blocked board appears once. The board table gives the exact evidence needed.", "",
             "| Recovery work | Count | Queue IDs |", "| --- | ---: | --- |"]
    for task, keys in sorted(groups.items(), key=lambda pair: -len(pair[1])):
        lines.append(f"| {task} | {len(keys)} | {', '.join(keys)} |")
    return lines


def report(root, rows, log):
    outcomes = [status(root, log.get(r["rank"])) for r in rows]
    total = len(rows)
    registered = sum(bool(e.get("registered_at")) for e in log.values())
    blocked = [e for e in log.values() if e["status"] == "blocked"]
    lines = ["# Next 250 intake progress", "", "[Ranked targets](next_250.md) · "
             "[Resume instructions](../kicad_agents/NEXT_250.md) · [Checkpoints](next_250_state.json)",
             "", "## Coverage", "", "| Milestone | Boards | Share |", "| --- | ---: | ---: |"]
    for label, count in [("Registration outcomes", len(log)), ("Verified registrations", registered),
                         ("Fully ingested", outcomes.count("reviewed")),
                         ("Duplicate", outcomes.count("duplicate")), ("Blocked", outcomes.count("blocked")),
                         ("Blocked at registration", sum(e["phase"] == "registration" for e in blocked)),
                         ("Blocked during study", sum(e["phase"] == "study" for e in blocked)),
                         ("Pending registration", outcomes.count("pending")),
                         ("Pending study", outcomes.count("registered")),
                         ("Final outcomes", total-outcomes.count("registered")-outcomes.count("pending"))]:
        lines.append(f"| {label} | {count}/{total} | {count/total:.1%} |")
    phase, row = pending(root, rows, log)
    if registered:
        done = outcomes.count("reviewed")
        held = sum(e["phase"] == "study" for e in blocked)
        lines.extend(["", f"Of {registered} registered boards, {done} ({done/registered:.1%}) "
                      f"have reviewed studies, {held} are blocked during study and "
                      f"{outcomes.count('registered')} await review."])
    lines.extend(["", "Registration totals include later reviews and study blocks. "
                  "Final outcomes include explicit blocks and duplicates.", "",
                  f"Next **{row['rank']}** · {phase}" if row else "Run the final catalogue audit."])
    lines.extend(recovery_summary(rows, log))
    snapshots = []
    for pdf in sorted((root / REPORT).parent.glob("next_250_N*.pdf")):
        if re.fullmatch(r"next_250_N[0-9]{3}_N[0-9]{3}\.pdf", pdf.name) and pdf.is_file():
            links = f"- [{pdf.stem.removeprefix('next_250_').replace('_', ' / ')} PDF]({pdf.name})"
            if pdf.with_suffix(".png").is_file():
                links += f" · [Preview]({pdf.stem}.png)"
            snapshots.append(links)
    if snapshots:
        lines.extend(["", "## Contact sheets", "", "These snapshots show provisional drawings. "
                      "Use the board links below for current files.", "", *snapshots])
    lines.extend(["", "## Boards", "", "| Target | Status | Definition | Findings and next steps |",
                  "| --- | --- | --- | --- |"])
    for r, state in zip(rows, outcomes):
        key = r["rank"]
        entry = log.get(key, {})
        identity = entry.get("id")
        link = f"[{identity}](../{SOURCE.as_posix()}/{identity}/working.yaml)" if identity else "—"
        if state == "reviewed":
            base = f"../parts/{identity}/oomp_normalized/presentation"
            link += (f" · [README](../parts/{identity}/README.md)"
                     f" · [Survey]({base}/survey.png) · [Pinout]({base}/images/pinout.pdf)"
                     f" · [Dimensions]({base}/images/dimensions_a4.pdf)")
        note = " · ".join(entry[k] for k in ("phase", "stage", "reason", "evidence", "needed", "review")
                          if entry.get(k))
        if state == "registered" and entry["status"] == "reviewed":
            note = "Source or manifest changed. Repeat review."
        note = " ".join(note.split()).replace("|", r"\|")
        lines.append(f"| [{key} · {r['board']}]({r['ali_url']}) | {state} | {link} | {note} |")
    studies.save(root / REPORT, "\n".join(lines) + "\n")


def checkpoint(root, row, log, outcome, **fields):
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    previous = log.get(row["rank"], {})
    entry = dict(url=row["ali_url"], board=row["board"], status=outcome, updated=stamp, **fields)
    if outcome in ("registered", "reviewed") or previous.get("registered_at"):
        entry["registered_at"] = previous.get("registered_at", stamp)
    if previous:
        entry["history"] = previous.get("history", []) + [
            {k: v for k, v in previous.items() if k != "history"}]
    log[row["rank"]] = entry
    studies.save(root / STATE, json.dumps(log, ensure_ascii=False, indent=2) + "\n")


def verify_duplicate(root, identity, row):
    require(re.fullmatch(r"electronic_breakout_[a-z0-9_]+", identity), "Invalid duplicate ID")
    path = root / SOURCE / identity / "working.yaml"
    board = yaml.load(path.read_bytes(), Loader=intake.EvidenceLoader)
    require(definition_id(board) == identity and board.get("intake_queue_id") != row["rank"],
            "Expected another existing source")


def process(root, row, phase, log, args):
    require(row and args.rank == row["rank"], "Only process the next pending N-number")
    cmd = args.command
    identity = (log[args.rank]["id"] if phase == "study" else current_source(root, row))
    if cmd == "block":
        fields = {k: getattr(args, k).strip() for k in ("stage", "reason", "evidence", "needed")}
        intake.text_fields(fields, *fields)
        checkpoint(root, row, log, "blocked", id=identity, phase=phase, **fields)
        return
    if cmd == "duplicate":
        require(phase == "registration" and not identity, "Cannot skip a created definition")
        verify_duplicate(root, args.id, row)
        require(args.evidence.strip(), "Describe physical agreement with the existing board")
        checkpoint(root, row, log, "duplicate", id=args.id, evidence=args.evidence.strip())
        return
    if cmd == "define":
        require(phase == "registration" and not identity, "Read the existing source and resume")
        values = yaml.load(args.input.read_bytes(), Loader=intake.EvidenceLoader)
        print(intake.define(root, row, values))
        return
    require(identity, "Define the reviewed board first")
    part = source(root, row, identity)
    if cmd == "register":
        require(phase == "registration", "Registration already verified")
        subprocess.run([str(root / "make.bat"), identity, "--plan"], cwd=root, check=True)
        intake.populate(root, row, part)
        relay = "relay_count" in part
        checkpoint(root, row, log, "registered", id=identity, evidence=part["identity_evidence"],
                   **({"relay": True} if relay else {}))
        if relay:
            print("Relay requires a reviewed full study before advancement")
        return
    require(cmd == "review" and phase == "study",
            "Complete registration before reviewing studies")
    require(args.review.strip(), "Describe the visual review and remaining uncertainty")
    require(intake.populated(root, part), "Stale metadata")
    findings = studies.verify_one(root, dict(row, id=identity))
    stamp = studies.stamp(root, identity)
    require(stamp, "Missing study manifest")
    checkpoint(root, row, log, "reviewed", id=identity, review=args.review.strip(),
               stamp=stamp, findings=findings, **({"relay": True} if "relay_count" in part else {}))


def finish(root, rows, log):
    require(pending(root, rows, log)[1] is None, "Unfinished queue")
    verified = []
    for r in rows:
        e = log[r["rank"]]
        if e["status"] == "duplicate":
            verify_duplicate(root, e["id"], r)
        if e["status"] == "reviewed":
            require(intake.populated(root, source(root, r, e["id"])), f"Stale output {r['rank']}")
            verified.append(dict(r, id=e["id"]))
    studies.finish(root, verified)
    print(f"Final audit passed for {len(verified)} reviewed boards")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for cmd in ("next", "finish", "define", "register", "duplicate", "block", "review"):
        sub = commands.add_parser(cmd)
        if cmd not in ("next", "finish"):
            sub.add_argument("rank")
        if cmd == "define":
            sub.add_argument("--input", required=True, type=Path)
        if cmd == "duplicate":
            sub.add_argument("--id", required=True)
        if cmd in ("block", "duplicate"):
            sub.add_argument("--evidence", required=True)
        if cmd == "block":
            for field in ("stage", "reason", "needed"):
                sub.add_argument("--" + field, required=True)
        if cmd == "review":
            sub.add_argument("--review", required=True)
    args = parser.parse_args()
    require(Path.cwd().resolve() == ROOT.resolve(), "Run from the repository root")
    rows = targets(ROOT)
    log = read_log(ROOT, rows)
    if not (ROOT / STATE).exists():
        studies.save(ROOT / STATE, "{}\n")
    if args.command == "finish":
        finish(ROOT, rows, log)
    elif args.command != "next":
        phase, row = pending(ROOT, rows, log)
        process(ROOT, row, phase, log, args)
    report(ROOT, rows, log)
    phase, row = pending(ROOT, rows, log)
    if row:
        print(phase, row["rank"], row["board"], row["ali_url"], row["why"], sep="\n")
        print("Source:", current_source(ROOT, row) or "not defined")
    else:
        print("All outcomes recorded. See", REPORT)


if __name__ == "__main__":
    main()
