"""Prepare registered N-series studies for later builds. Never build or sign off a study."""
import argparse
from collections import Counter
from datetime import date, datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import yaml

from kicad_agents import next_250 as queue
from kicad_agents.check_breakout_study import require
from kicad_agents.hobby_catalogue import populate, populated, text_fields
from kicad_agents.study_queue import save
from part_details import SOURCE

STATE = "report/terra_250.json"
REPORT = "report/terra_250.md"


def definition(root, identity):
    return root / SOURCE / identity / "working.yaml"


def digest(path):
    return sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def read_state(root, log):
    path = root / STATE
    state = json.loads(path.read_bytes()) if path.exists() else {}
    for key, entry in state.items():
        require(key in log and entry["status"] in ("ready", "astra"), f"Invalid draft {key}")
        if entry["status"] == "astra":
            text_fields(entry, "reason", "evidence", "needed")
        else:
            text_fields(entry, "sha256")
    return state


def outcomes(root, rows, log, state):
    result = {}
    for row in rows:
        key = row["rank"]
        original = log.get(key, {})
        status = queue.status(root, original)
        if original.get("status") == "reviewed" and status == "registered":
            status = "repeat review"
        if status == "registered":
            status = "draft pending"
            entry = state.get(key)
            if entry and entry["id"] == original["id"] and entry["url"] == row["ali_url"]:
                if entry["status"] == "astra":
                    status = "astra"
                elif digest(definition(root, original["id"])) == entry["sha256"]:
                    status = "ready"
        result[key] = status
    return result


def first(result):
    return next((key for key, status in result.items() if status == "draft pending"), None)


def check_inputs(part, identity):
    from action_generate_breakout import study_gaps
    from breakout_envelopes import check_colours
    from breakout_pinout import inventory
    from kicad_agents.photo_measure import check_board

    gaps = study_gaps(part)
    require(not gaps, "Worksheet only. Missing " + ", ".join(gaps))
    review = part.get("study_review") or {}
    text_fields(review, "checked", "option")
    date.fromisoformat(review["checked"])
    evidence = review.get("evidence")
    require(isinstance(evidence, (str, list)) and evidence
            and all(isinstance(s, str) and s.strip() for s in
                    (evidence if isinstance(evidence, list) else [evidence])),
            "Record the live primary evidence in study_review")
    require(review["option"] == part["variant"], "Keep the registered variant in study_review.option")
    require(part.get("geometry_evidence"), "Record the basis for the outline and contact positions")
    require(isinstance(part["components"], list) and part["components"], "Supply component inventory")
    check_colours(part.get("study_geometry") or {})
    board = dict(part, id=identity)
    check_board(board)
    pins = inventory(board)
    require(pins and all(pin[-1].strip() and pin[-1] != "Function unverified" for pin in pins),
            "Describe every pin, including physical positions with unknown functions")
    return len(pins)


def prepare(root, row, identity):
    path = definition(root, identity)
    stamp = digest(path)
    part = queue.source(root, row, identity)
    count = check_inputs(part, identity)
    subprocess.run([str(root / "make.bat"), identity, "--plan"], cwd=root, check=True)
    populate(root, row, part)
    require(stamp and stamp == digest(path), "Source changed during checks. Repeat ready.")
    return dict(status="ready", sha256=stamp, contacts=count)


def process(root, rows, log, state, args):
    result = outcomes(root, rows, log, state)
    key = args.rank
    if args.command == "resolve":
        require(result.get(key) == "astra", "Resolve only an open Terra handoff")
    else:
        require(key == first(result), "Use the next pending draft")
    row = next(r for r in rows if r["rank"] == key)
    identity = log[key]["id"]
    if args.command == "ask":
        fields = {k: getattr(args, k).strip() for k in ("stage", "reason", "evidence", "needed")}
        text_fields(fields, *fields)
        entry = dict(status="astra", **fields)
        # Keep useful partial discoveries in sync. A damaged definition must
        # still be possible to hand over, with its validation diagnostic.
        try:
            part = queue.source(root, row, identity)
            if not populated(root, part):
                populate(root, row, part)
        except (ValueError, KeyError, TypeError, AttributeError, OSError, yaml.YAMLError) as exc:
            entry["diagnostic"] = str(exc)
            print("Check partial metadata:", exc)
    else:
        entry = prepare(root, row, identity)
    previous = state.get(key)
    if previous:
        entry["history"] = previous.get("history", []) + [
            {k: v for k, v in previous.items() if k != "history"}]
    state[key] = dict(entry, id=identity, url=row["ali_url"],
                      updated=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    save(root / STATE, json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def report(root, rows, log, state):
    result = outcomes(root, rows, log, state)
    counts = Counter(result.values())
    key = first(result)
    summary = (f"{counts['draft pending']} pending · {counts['ready']} YAML ready · "
               f"{counts['astra']} with Astra · {counts['reviewed']} reviewed · "
               f"{counts['blocked']} previously blocked")
    lines = ["# Terra drafts and Astra handoff", "", summary, "",
             "[Run instructions](../kicad_agents/TERRA_250.md) · "
             "[Full intake and earlier evidence](next_250_progress.md)", "",
             f"Next draft **{key}**" if key else "No pending drafts.", "",
             "YAML readiness covers planning and population only. Builds and visual reviews follow separately."]
    if (root / "report/recovery_250.md").exists():
        lines.extend(["", "[Earlier blocks by recovery group](recovery_250.md)"])
    if result:
        lines.extend(["", "| Status | Boards | Share |", "|---|---:|---:|"])
        for label, count in sorted(counts.items()):
            lines.append(f"| {label.capitalize()} | {count} | {count/len(result):.1%} |")
    for title, status, phase in (("Questions for Astra", "astra", None),
                                 ("Ready for individual builds", "ready", None),
                                 ("Changed studies to review again", "repeat review", None),
                                 ("Earlier study blocks", "blocked", "study"),
                                 ("Earlier registration blocks", "blocked", "registration"),
                                 ("Pending drafts in rank order", "draft pending", None)):
        lines.extend(["", "## " + title, ""])
        group = []
        for row in rows:
            rank = row["rank"]
            if result[rank] != status or (phase and log[rank]["phase"] != phase):
                continue
            entry = state[rank] if status in ("ready", "astra") else log[rank]
            item = f"- [{rank} · {row['board']}]({row['ali_url']})"
            if entry.get("id"):
                path = definition(root, entry["id"]).relative_to(root).as_posix()
                item += f" · [YAML](../{path})"
            if status == "ready":
                item += f" · {entry['contacts']} contacts · `{entry['id']}`"
            if status in ("astra", "blocked"):
                for name in ("stage", "reason", "evidence", "needed", "diagnostic"):
                    if entry.get(name):
                        item += f"\n  - **{name.capitalize()}** " + " ".join(entry[name].split())
            group.append(item)
        lines.extend(group or ["None."])
    save(root / REPORT, "\n".join(lines) + "\n")
    print(summary)
    if key:
        row = next(r for r in rows if r["rank"] == key)
        print(key, row["board"], row["ali_url"], definition(root, log[key]["id"]), sep="\n")
    else:
        print("No pending drafts.")
    print(REPORT)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("next")
    for command in ("ready", "ask", "resolve"):
        sub = commands.add_parser(command)
        sub.add_argument("rank")
        if command == "ask":
            sub.add_argument("--stage", default="YAML study")
            for name in ("reason", "evidence", "needed"):
                sub.add_argument("--" + name, required=True)
    args = parser.parse_args()
    root = queue.ROOT
    require(Path.cwd().resolve() == root.resolve(), "Run from the AliExpress repository root")
    rows = queue.targets(root)
    log = queue.read_log(root, rows)
    require(len(log) == len(rows), "Finish registration first")
    state = read_state(root, log)
    if args.command not in (None, "next"):
        process(root, rows, log, state, args)
    report(root, rows, log, state)


if __name__ == "__main__":
    main()
