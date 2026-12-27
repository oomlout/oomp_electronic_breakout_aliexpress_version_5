"""Preview or apply one explicitly requested re-registration of a blocked study."""
import argparse
from contextlib import ExitStack
import csv
from datetime import date
import io
import json
import re
import yaml

from kicad_agents import study_queue as queue
from kicad_agents.hobby_catalogue import EvidenceLoader, item_number, text_fields, validate
from part_details import SOURCE, definition_id, load_definitions


def replace_file(path, data):
    staging = path.with_name(path.name + ".recover")
    with staging.open("xb") as stream:
        stream.write(data)
    staging.replace(path)


def recover(root, request, apply=False):
    request = dict(request)
    if type(request.get("checked")) is date:
        request["checked"] = request["checked"].isoformat()
    text_fields(request, "old_id", "original", "reason", "url", "option", "seller",
                "checked", "comparison", "evidence")
    date.fromisoformat(request["checked"])
    if not isinstance(request.get("conflicts"), list) or any(
            not isinstance(c, str) or not c.strip() for c in request["conflicts"]):
        raise ValueError("List the conflicts, or use [] if none")
    old = request["old_id"]
    url = request["url"]
    if not re.fullmatch(r"https://www\.aliexpress\.com/item/[0-9]+\.html", url):
        raise ValueError("Use a canonical AliExpress item URL")
    rows = queue.targets(root)
    row, = [r for r in rows if r["id"] == old]
    original = row["webpage_aliexpress"]
    log = json.loads((root / queue.LOG).read_bytes())
    entry = log[old]
    if (original != request["original"] or entry["status"] != "blocked" or
            entry["url"] != original or entry["rank"] != row["rank"]):
        raise ValueError("Expected the current block and exact original URL")
    b = queue.source(root, row).data
    if any(k in b for k in ("interface", "breakout_pcb_width", "breakout_pcb_height",
                            "oobb_details", "listing_selection", "photo_metrology", "study_geometry")):
        raise ValueError("Reconcile existing geometry or selectors manually before re-registration")
    if (root/"parts"/old/"oomp_normalized").exists():
        raise ValueError("Published studies cannot be migrated by this helper")
    revision = request.get("revision")
    if revision:
        if original != url or entry["stage"] != "variant":
            raise ValueError("Use the existing item for a revision correction")
        key = revision["field"]
        if (not re.fullmatch(r"taxonomy_([5-9]|1[0-3])", key)
                or b.get(key) != revision["before"] or revision["after"] == revision["before"]):
            raise ValueError("Check the old and corrected revision token")
        text_fields(request, "title", "description")
    elif original == url or entry["stage"] != "listing":
        raise ValueError("A replacement needs an inaccessible listing and a different item")
    for part in load_definitions(root):
        if definition_id(part) != old and item_number(part.get("webpage_aliexpress")) == item_number(url):
            raise ValueError("Item already in catalogue")
    previous = {k:b[k] for k in ("title","description","variant","identity_evidence",
                "listing_review","sources","webpage_aliexpress","part_number_aliexpress") if k in b}
    if "study_review" in b:
        previous["study_review"] = b.pop("study_review")
    b.setdefault("registration_history", []).append(dict(previous, id=old,
        changed=request["checked"], reason=request["reason"], comparison=request["comparison"]))
    if revision:
        b[key] = revision["after"]
        b.update(title=request["title"], description=request["description"])
    item = item_number(url)
    b.update(webpage_aliexpress=url, part_number_aliexpress=item, variant=request["option"],
             sources=dict(b.get("sources",{}), listing=url), identity_evidence=request["comparison"],
             listing_review=dict(checked=request["checked"], item=item, store=request["seller"],
                  selected_variant=request["option"], source="Visible AliExpress item and selected option.",
                  observations=[request["evidence"]], conflicts=request["conflicts"]))
    new = validate(dict(rank=b.get("shortlist_rank"), board_name=b["title"],
                        marketplace=dict(aliexpress=url)), b)
    changes = []
    for folder in (SOURCE, "parts_source", "parts"):
        parent = (root / folder).resolve()
        src, dst = parent/old, parent/new
        if src.resolve().parent != parent or dst.resolve().parent != parent:
            raise ValueError("Unsafe part path")
        if old != new:
            if dst.exists():
                raise ValueError(f"Existing destination {dst}")
            if src.exists():
                changes.append((src,dst))
    row.update(id=new, webpage_aliexpress=url)
    log.pop(old)
    log[new] = dict(status="pending",retry_action="Verify current registration before building",
        history=entry.get("history",[]) + [{k:v for k,v in entry.items() if k!="history"}])
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=rows[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    files = [(root/SOURCE/new/"working.yaml", yaml.safe_dump(b,sort_keys=False,allow_unicode=True,width=95)),
             (root/queue.SCOPE,out.getvalue()), (root/queue.LOG,json.dumps(log,indent=2,ensure_ascii=False)+"\n")]
    if apply:
        if queue.remaining(root,queue.targets(root),json.loads((root/queue.LOG).read_bytes())):
            raise ValueError("Process the pending queue first")
        with ExitStack() as rollback:
            for src,dst in changes:
                src.rename(dst)
                rollback.callback(dst.rename,src)
            for path,content in files:
                before = path.read_bytes()
                replace_file(path,content.encode("utf-8"))
                rollback.callback(replace_file,path,before)
            queue.source(root, row)
            rollback.pop_all()
    return new


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=argparse.FileType("r", encoding="utf-8-sig"))
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    print("Pending" if args.apply else "Preview", recover(queue.ROOT,
        yaml.load(args.request, Loader=EvidenceLoader),args.apply))
