"""Stage research drafts and register individually reviewed AliExpress breakouts."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote
from urllib.request import urlopen

import yaml


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report/hobby_breakouts.md"
DRAFTS = ROOT / "report/hobby_breakouts"
CACHE = ROOT / "build/hobby_breakouts"
LINK = re.compile(r"\[([^]]+)\]\(([^)]+)\)")
COMPARISON = re.compile(
    r"https://github\.com/oomlout/oomp_electronic_project_version_5/"
    r"blob/[0-9a-f]{40}/parts/oomp_[\w-]+/(?:README\.md|working\.yaml)"
)
CAD_TYPES = {".kicad_pcb": "pcb_candidate", ".brd": "pcb_candidate",
             ".kicad_mod": "footprint_only", ".mod": "footprint_only"}


def shortlist(report: Path = REPORT) -> list[dict]:
    """Read only the numbered table rows. Validate the entire queue before writing."""
    rows = []
    for line in report.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        rank, target, sales, amazon, reason, compare, evidence = (
            cell.strip() for cell in line.strip("|").split("|")
        )
        title = re.fullmatch(
            r"\*\*(.+)\*\*<br>(.+?) · (.+)", target
        )
        listing = re.fullmatch(
            r"\[([\dK+]+)\]\((https://www\.aliexpress\.com/item/\d+\.html)\)(?: (mixed|kit))?",
            sales,
        )
        uk = re.fullmatch(r"\[UK\]\((https://www\.amazon\.co\.uk/dp/[A-Z0-9]{10})\)", amazon)
        if not (title and listing and uk):
            raise ValueError(f"Invalid board description or marketplace link for rank {rank}")
        name, category, interface = title.groups()
        count, ali_url, flag = listing.groups()
        row = {
            "rank": int(rank),
            "board_name": name,
            "category": category,
            "interface": interface,
            "description": reason,
            "marketplace": {
                "aliexpress": ali_url,
                "sold_as_displayed": count,
                "amazon_uk": uk[1],
            },
        }
        if flag:
            row["marketplace"]["listing_type"] = flag
        if compare != "—":
            project = LINK.fullmatch(compare)
            if not project or not COMPARISON.fullmatch(project[2]):
                raise ValueError(f"Unexpected OOMP comparison for {rank}")
            row["compare_with"] = project[2]
        if evidence != "—":
            row["references"] = dict(LINK.findall(evidence))
        row["status"] = "needs_ingestion"
        rows.append(row)

    if [r["rank"] for r in rows] != list(range(1, 101)):
        raise ValueError("Expected all 100 report ranks in order")
    for key in ("aliexpress", "amazon_uk"):
        if len({r["marketplace"][key] for r in rows}) != len(rows):
            raise ValueError(f"Duplicate {key} listing in report")
    return rows


def read_drafts(rows: list[dict], directory: Path) -> dict[int, dict]:
    """Index drafts by rank without overwriting later edits or accepting swapped listings."""
    expected = {row["rank"]: row for row in rows}
    drafts = {}
    for path in directory.glob("*.yaml"):
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(record, dict) or type(record.get("rank")) is not int:
            raise ValueError(f"Missing or invalid rank in {path}")
        rank = record["rank"]
        row = expected.get(rank)
        market = record.get("marketplace")
        if not row or rank in drafts or not isinstance(market, dict) or any(
            market.get(k) != row["marketplace"][k]
            for k in ("aliexpress", "amazon_uk")
        ):
            raise ValueError(f"Duplicate or changed shortlist identity in {path}")
        drafts[rank] = record
    return drafts


def pending(rows: list[dict], directory: Path) -> list[dict]:
    drafts = read_drafts(rows, directory)
    return [row for row in rows if row["rank"] not in drafts]


def reference_path(url: str) -> tuple[str, str]:
    match = re.fullmatch(
        r"https://github\.com/([\w.-]+/[\w.-]+)/blob/([0-9a-f]{40})/([^?#]+)", url
    )
    if not match:
        raise ValueError("Use a GitHub blob link pinned to a full commit SHA")
    repo, commit, path = match.groups()
    path = unquote(path)
    if any(part in ("", ".", "..") for part in (repo + "/" + path).split("/")):
        raise ValueError("Invalid GitHub path")
    suffix = Path(path).suffix.lower()
    if suffix not in CAD_TYPES:
        raise ValueError("Expected a KiCad or Eagle board or a KiCad footprint")
    return f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(path)}", suffix


def pull_reference(url: str, note: str, cache: Path = CACHE) -> dict:
    """Cache one commit-pinned public CAD file without running any upstream code."""
    raw, suffix = reference_path(url)
    limit = 10 * 1024 * 1024
    with urlopen(raw, timeout=20) as response:
        data = response.read(limit + 1)
    headers = {".kicad_pcb": (b"(kicad_pcb",), ".brd": (b"<?xml", b"<eagle"),
               ".kicad_mod": (b"(footprint", b"(module"), ".mod": (b"PCBNEW-LibModule",)}
    if len(data) > limit or not data.lstrip().startswith(headers[suffix]):
        raise ValueError("Unexpected CAD header or file larger than 10 MiB")
    digest = hashlib.sha256(data).hexdigest()
    cache.mkdir(parents=True, exist_ok=True)
    (cache / (digest + suffix)).write_bytes(data)
    return {"kind": CAD_TYPES[suffix], "url": url, "sha256": digest, "note": note}


def has_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def check_draft(row: dict, draft: dict, cache: Path, *, require_notes: bool) -> str:
    """Review saved evidence offline. A comparison never counts as a source lead."""
    for key in ("rank", "board_name", "category", "interface", "marketplace", "references"):
        if draft.get(key) != row.get(key):
            raise ValueError(f"{key} differs from the shortlist")
    if draft.get("listing_evidence", "shortlist_only") != "shortlist_only":
        raise ValueError("A research draft cannot establish live listing evidence")
    if not has_text(draft.get("description")) or draft.get("status") != "needs_ingestion":
        raise ValueError("Expected a description and status needs_ingestion")
    questions = draft.get("open_questions", [])
    if not isinstance(questions, list) or not all(map(has_text, questions)):
        raise ValueError("open_questions must be a list of non-empty strings")
    if require_notes and not questions:
        raise ValueError("Add a specific question for the next agent")

    comparison = draft.get("compare_with")
    if row.get("compare_with") and row["compare_with"] != comparison:
        raise ValueError("Lost or changed the shortlist comparison")
    if comparison and (not has_text(comparison) or not COMPARISON.fullmatch(comparison)):
        raise ValueError("Expected a pinned OOMP comparison")
    needs_comparison_note = comparison and (require_notes or not row.get("compare_with"))
    if needs_comparison_note and not has_text(draft.get("comparison_note")):
        raise ValueError("Explain what differs or remains unknown about the comparison")
    if not comparison and "comparison_note" in draft:
        raise ValueError("A comparison note needs a comparison link")

    evidence = ["question recorded" if questions else "description only"]
    if comparison:
        evidence.append("report comparison" if row.get("compare_with") else "extra comparison only")
    if row["marketplace"].get("listing_type"):
        evidence.append(row["marketplace"]["listing_type"] + " listing")
    if "source_search" in draft and ("source_lead" in draft or not has_text(draft["source_search"])):
        raise ValueError("Use source_search only for a documented unresolved search")
    if "source_lead" in draft:
        lead = draft["source_lead"]
        if not isinstance(lead, dict) or not all(has_text(lead.get(k)) for k in ("url", "sha256", "note")):
            raise ValueError("Incomplete source lead")
        _, suffix = reference_path(lead["url"])
        if lead.get("kind") != CAD_TYPES[suffix]:
            raise ValueError("Source kind does not match the CAD file type")
        digest = lead["sha256"]
        if not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError("Invalid source digest")
        path = cache / (digest + suffix)
        if path.is_file():
            if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError("Cached CAD checksum mismatch")
            evidence.append(lead["kind"] + " (checksum verified)")
        else:
            evidence.append(lead["kind"] + " (cache unavailable, checksum unchecked)")
    elif has_text(draft.get("source_search")):
        evidence.append("search unresolved")
    else:
        evidence.append("no CAD search recorded")
    return " | ".join(evidence)


def dump(row: dict) -> str:
    return yaml.safe_dump(row, allow_unicode=True, sort_keys=False, width=100)


def stage(row: dict, directory: Path) -> Path:
    slug = re.sub("[^a-z0-9]+", "_", row["board_name"].lower()).strip("_")
    path = directory / f'{row["rank"]:03}_{slug}.yaml'
    directory.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(dump({**row, "listing_evidence": "shortlist_only"}))
    return path


def run_batch(args: argparse.Namespace, todo: list[dict]) -> list[dict]:
    if args.limit < 1:
        raise ValueError("--limit must be positive")
    if args.rank is not None and (not todo or args.rank != todo[0]["rank"]):
        raise ValueError("Rank differs from next pending board. No draft written.")
    if args.source or args.note is not None:
        if not (args.source and has_text(args.note) and not args.all and args.limit == 1):
            raise ValueError("Use --source and --note together with a single-board run")
        if not todo or args.source[0].lstrip("0") != str(todo[0]["rank"]):
            raise ValueError("Source rank differs from next pending board. Run next to check.")
    if args.question or args.comparison_note is not None or args.source_search is not None:
        if args.rank is None:
            raise ValueError("Use --rank with handoff notes")
    batch = todo if args.all else todo[:args.limit]
    for row in batch:
        draft = row.copy()
        if args.rank is not None:
            draft["open_questions"] = args.question or []
            if args.comparison_note is not None:
                draft["comparison_note"] = args.comparison_note
            if args.source_search is not None:
                draft["source_search"] = args.source_search
            check_draft(row, draft, CACHE, require_notes=True)
        if args.source:
            draft["source_lead"] = pull_reference(args.source[1], args.note, CACHE)
        print(stage(draft, DRAFTS).relative_to(ROOT))
    return todo[len(batch):]


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("next", help="Preview the next shortlist entry")
    commands.add_parser("status", help="Count research drafts only, independent of Make All")
    catalogue = commands.add_parser("catalogue", help="Check actual OOMP definitions and population")
    catalogue.add_argument("--through", required=True, type=int, help="Last rank inclusive, starting at 1")
    required = catalogue.add_mutually_exclusive_group()
    required.add_argument("--require-populated", action="store_true")
    required.add_argument("--require-accounted", action="store_true",
                          help="Require current population or a documented existing board skip")
    next_target = commands.add_parser("next-target", help="Show the first unfinished registration, skipping existing boards")
    next_target.add_argument("--through", required=True, type=int, help="Last rank inclusive")
    for name, help_text in (
        ("target", "Show one exact listing and any existing source definition"),
        ("define", "Create one new OOMP definition from reviewed listing evidence"),
        ("populate", "Populate and verify one registered OOMP definition"),
    ):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("--rank", required=True, type=int)
        if name == "define":
            command.add_argument("--input", required=True, type=Path, help="Reviewed YAML for this rank")
    check = commands.add_parser("check", help="Audit stored drafts and cached references offline")
    check.add_argument("--ranks", type=int, nargs="+", help="Require handoff notes for these ranks")
    run = commands.add_parser("run", help="Stage pending research drafts")
    group = run.add_mutually_exclusive_group()
    group.add_argument("--limit", type=int, default=1, help="Stage this many pending rows")
    group.add_argument("--all", action="store_true", help="Stage every remaining description")
    group.add_argument("--rank", type=int, help="Stage one annotated draft at the expected rank")
    run.add_argument("--question", action="append", help="Open question for detailed ingestion")
    run.add_argument("--comparison-note", help="How the report comparison differs or needs checking")
    source = run.add_mutually_exclusive_group()
    source.add_argument("--source-search", help="Outcome of an unsuccessful, requested CAD search")
    source.add_argument("--source", nargs=2, metavar=("RANK", "URL"), help="Pin a GitHub CAD blob")
    run.add_argument("--note", help="Explain what this source establishes and what is missing")
    args = parser.parse_args()
    try:
        rows = shortlist()
        drafts = read_drafts(rows, DRAFTS)
        if args.command in {"catalogue", "next-target", "target", "define", "populate"}:
            from kicad_agents.hobby_catalogue import execute
            execute(ROOT, rows, drafts, args)
            return
        todo = [row for row in rows if row["rank"] not in drafts]
        if args.command == "check":
            expected = {row["rank"]: row for row in rows}
            for rank in args.ranks or sorted(drafts):
                if rank not in drafts:
                    raise ValueError(f"{rank:03} has no staged draft")
                try:
                    result = check_draft(expected[rank], drafts[rank], CACHE, require_notes=bool(args.ranks))
                except ValueError as exc:
                    raise ValueError(f"{rank:03} {exc}") from exc
                print(f"{rank:03} {expected[rank]['board_name']} | {result}")
        if args.command == "run":
            todo = run_batch(args, todo)
    except (ValueError, yaml.YAMLError, OSError) as exc:
        parser.error(str(exc))
    print(f"Staged {len(rows)-len(todo)}/{len(rows)}. Remaining {len(todo)}.")
    if args.command == "status":
        print("Research drafts only. Use catalogue --through N to check Make All inputs.")
    if todo:
        if args.command == "next":
            print(dump(todo[0]))
        else:
            print(f'Next {todo[0]["rank"]:02} - {todo[0]["board_name"]}')


if __name__ == "__main__":
    main()
