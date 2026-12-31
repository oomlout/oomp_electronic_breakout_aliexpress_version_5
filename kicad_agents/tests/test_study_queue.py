import json

import pytest
import yaml

from kicad_agents import study_queue as queue
from action_generate_navigation import OUTPUTS


def setup_queue(root):
    (root / "report").mkdir()
    (root / "kicad_agents").mkdir()
    lines = ["rank,id,webpage_aliexpress"]
    for rank, name in ((6, "ranked"), ("", "legacy")):
        identity = f"electronic_breakout_{name}_aliexpress"
        url = f"https://www.aliexpress.com/item/1234{rank}.html"
        lines.append(f"{rank},{identity},{url}")
        data = dict(taxonomy_1="electronic", taxonomy_2="breakout", taxonomy_3=name,
                    taxonomy_14="aliexpress", webpage_aliexpress=url)
        if rank:
            data["shortlist_rank"] = rank
        source = root / queue.SOURCE / identity / "working.yaml"
        source.parent.mkdir(parents=True)
        source.write_text(yaml.safe_dump(data))
    (root / queue.SCOPE).write_text("\n".join(lines))
    return queue.targets(root)


def test_queue_preserves_order_and_rejects_missing_work(tmp_path):
    rows = setup_queue(tmp_path)
    first, last = rows
    assert queue.remaining(tmp_path, rows, {}) == rows
    with pytest.raises(ValueError, match="Only record"):
        queue.record_review(tmp_path, rows, {}, last["id"], "Skip ahead")
    with pytest.raises(ValueError, match="Listing only"):
        queue.record_review(tmp_path, rows, {}, first["id"], "No package yet")
    with pytest.raises(ValueError, match="Configured item"):
        queue.source(tmp_path, dict(last, webpage_aliexpress=first["webpage_aliexpress"]))
    assert not (tmp_path / queue.LOG).exists()


def test_resume_and_invalidate_review(tmp_path, monkeypatch):
    rows = setup_queue(tmp_path)
    first = rows[0]
    record = queue.source(tmp_path, first)
    for file in OUTPUTS.values():
        output = record.folder / file
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(b"file")
    manifest = record.folder / "oomp_normalized/generated.json"
    manifest.write_text("{}")
    monkeypatch.setattr(queue, "verify_one", lambda root, row: dict(contacts=4, erc={}, drc={}))
    queue.record_review(tmp_path, rows, {}, first["id"], "Checked | verify fit")
    log = json.loads((tmp_path / queue.LOG).read_bytes())
    assert queue.remaining(tmp_path, rows, log) == rows[1:]
    queue.report(tmp_path, rows, log)
    report = (tmp_path / queue.REPORT).read_text(encoding="utf-8")
    assert "Checked &#124; verify fit" in report and "survey.png" in report
    manifest.write_text('{"changed":true}')
    assert queue.remaining(tmp_path, rows, log) == rows
    manifest.write_text("{}")
    record.source.write_text(record.source.read_text() + "\n# new evidence\n")
    assert queue.remaining(tmp_path, rows, log) == rows


def test_block_advances_on_resume_and_retry_preserves_history(tmp_path):
    rows = setup_queue(tmp_path)
    first, last = rows
    log = {}
    with pytest.raises(ValueError, match="next outstanding"):
        queue.block(tmp_path, rows, log, last["id"], "DRC", "errors", "measure")
    with pytest.raises(ValueError, match="reason"):
        queue.block(tmp_path, rows, log, first["id"], "DRC", "  ", "measure")
    queue.block(tmp_path, rows, log, first["id"], "DRC", "6 errors | clearance", "measure pads")
    log = json.loads((tmp_path / queue.LOG).read_bytes())
    assert queue.remaining(tmp_path, rows, log) == [last]
    assert log[first["id"]]["url"] == first["webpage_aliexpress"]
    queue.report(tmp_path, rows, log)
    text = (tmp_path / queue.REPORT).read_text(encoding="utf-8")
    assert "0 reviewed · 1 blocked · 1 pending" in text and "measure pads" in text
    assert "survey.png" not in text
    with pytest.raises(ValueError, match="Only retry"):
        queue.retry(tmp_path, log, last["id"])
    queue.retry(tmp_path, log, first["id"])
    assert queue.remaining(tmp_path, rows, log) == rows
    assert log[first["id"]]["history"][0]["reason"] == "6 errors | clearance"
    queue.report(tmp_path,rows,log)
    text = (tmp_path / queue.REPORT).read_text(encoding="utf-8")
    assert "0 reviewed · 0 blocked · 2 pending" in text
    assert "DRC (1)" in text and "6 errors &#124; clearance" in text and "measure pads" in text
    log[first["id"]]["retry_action"] = "Try a different view"
    queue.report(tmp_path,rows,log)
    text = (tmp_path / queue.REPORT).read_text(encoding="utf-8")
    assert "Try a different view" in text and "measure pads" not in text


def test_finish_excludes_blocks_but_requires_every_pending_id(tmp_path, monkeypatch, capsys):
    import sys
    rows = setup_queue(tmp_path)
    first, last = rows
    log = {}
    # Exercise the live CLI with a fixed-size fixture and one unavailable source.
    (tmp_path / queue.SOURCE / first["id"] / "working.yaml").unlink()
    monkeypatch.setattr(queue, "ROOT", tmp_path)
    monkeypatch.setattr(queue, "targets", lambda root: rows)
    monkeypatch.setattr(queue, "SCOPE_SIZE", len(rows))
    monkeypatch.setattr(sys, "argv", ["study_queue", "finish"])
    with pytest.raises(ValueError, match="outstanding"):
        queue.main()
    queue.block(tmp_path, rows, log, first["id"], "source", "missing", "restore")
    monkeypatch.setattr(queue, "verify_one", lambda root, row: dict(contacts=4, erc={}, drc={}))
    monkeypatch.setattr(queue, "stamp", lambda root, identity: ["a", "b"])
    monkeypatch.setattr(queue, "display_status", lambda root, row: "Interface study")
    queue.record_review(tmp_path, [last], log, last["id"], "Verified")
    checked = []
    monkeypatch.setattr(queue, "finish", lambda root, reviewed: checked.extend(reviewed))
    queue.main()
    assert checked == [last]
    assert "1 blocked and unverified" in capsys.readouterr().out


def test_finish_checks_individual_sheet_without_compiled_book(tmp_path, monkeypatch):
    from PyPDF2 import PdfWriter
    rows = setup_queue(tmp_path)
    row = rows[0]
    identity = row['id']
    (tmp_path / 'navigation').mkdir()
    (tmp_path / 'navigation/catalogue.json').write_text(json.dumps([{'id': identity, 'status': 'Interface study'}]))
    (tmp_path / 'presentation').mkdir()
    (tmp_path / 'presentation/README.md').write_text(f'../parts/{identity}/')
    sheet = tmp_path / 'parts' / identity / 'oomp_normalized/presentation/images/dimensions_a4.pdf'
    sheet.parent.mkdir(parents=True)
    writer = PdfWriter()
    writer.add_blank_page(width=842, height=595)
    with sheet.open('wb') as stream:
        writer.write(stream)
    monkeypatch.setattr(queue, 'verify_one', lambda root, row: None)
    queue.finish(tmp_path, [row])
    assert not (tmp_path / 'presentation/dimensions.pdf').exists()
    writer = PdfWriter()
    writer.add_blank_page(width=595, height=842)
    with sheet.open('wb') as stream:
        writer.write(stream)
    with pytest.raises(ValueError, match='landscape A4'):
        queue.finish(tmp_path, [row])


def test_targeted_retry_is_atomic_and_cannot_loop(tmp_path):
    rows = setup_queue(tmp_path)
    first, last = [r["id"] for r in rows]
    log = {}
    queue.block(tmp_path, rows, log, first, "DRC", "candidate", "review evidence")
    queue.block(tmp_path, rows[1:], log, last, "evidence", "unscaled", "measure")
    path = tmp_path / queue.RETRIES
    original = (tmp_path / queue.LOG).read_bytes()
    plan = f'rank,item,logged_at,action\n6,12346,{log[first]["logged_at"]},Inspect row\n'
    path.write_text(plan + "98,12300,old,invalid\n")
    with pytest.raises(ValueError, match="Unknown rank"):
        queue.retry_plan(tmp_path, rows, log, apply=True)
    path.write_text(plan.replace("12346", "54321"))
    with pytest.raises(ValueError, match="Check retry plan"):
        queue.retry_plan(tmp_path, rows, log, apply=True)
    path.write_text(plan)
    assert list(queue.retry_plan(tmp_path, rows, log)) == [first]
    assert (tmp_path / queue.LOG).read_bytes() == original
    assert queue.remaining(tmp_path, rows, log) == []
    queue.retry_plan(tmp_path, rows, log, apply=True)
    log = json.loads((tmp_path / queue.LOG).read_bytes())
    assert queue.remaining(tmp_path, rows, log) == rows[:1]
    assert log[first]["history"][-1]["reason"] == "candidate"
    assert log[first]["retry_action"] == "Inspect row"
    assert queue.retry_plan(tmp_path, rows, log, apply=True) == {}
    queue.block(tmp_path, rows, log, first, "Geometry", "obscured", "measure")
    log[first]["logged_at"] = "later"
    assert queue.retry_plan(tmp_path, rows, log, apply=True) == {}
    assert log[last] == json.loads(original)[last]
    assert queue.remaining(tmp_path, rows, log) == []
    log[first] = dict(status="reviewed", review="checked")
    assert queue.retry_plan(tmp_path, rows, log, apply=True) == {}


def test_geometry_plan_includes_exact_unranked_item(tmp_path):
    rows = setup_queue(tmp_path)
    log = {}
    for row in rows:
        queue.block(tmp_path, [row], log, row["id"], "scale", "unknown", "measure")
    for path,row in zip((queue.RETRIES,queue.GEOMETRY_RETRIES), rows):
        (tmp_path/path).write_text("rank,item,logged_at,action\n"
            f"{row['rank']},1234{row['rank']},{log[row['id']]['logged_at']},Recheck\n")
    assert len(queue.retry_plan(tmp_path,rows,log)) == 1
    assert len(queue.retry_plan(tmp_path,rows,log,geometry=True)) == 2
    (tmp_path/queue.METROLOGY_RETRIES).write_bytes((tmp_path/queue.GEOMETRY_RETRIES).read_bytes())
    assert list(queue.retry_plan(tmp_path,rows,log,metrology=True)) == [rows[1]["id"]]
    with pytest.raises(ValueError, match="single recovery"):
        queue.retry_plan(tmp_path,rows,log,geometry=True,metrology=True)
    queue.retry_plan(tmp_path,rows,log,apply=True,geometry=True)
    assert queue.remaining(tmp_path,rows,log)==rows
    assert queue.retry_plan(tmp_path,rows,log,apply=True,geometry=True)=={}
    assert queue.retry_plan(tmp_path,rows,log,apply=True,metrology=True)=={}


def test_full_pass_resumes_without_reopening_new_blocks(tmp_path):
    rows = setup_queue(tmp_path)
    log = {}
    plan = ["rank,item,logged_at,action"]
    for row in rows:
        queue.block(tmp_path, [row], log, row["id"], "geometry", "partial", "check span")
        log[row["id"]]["logged_at"] = "original"
        plan.append(f'{row["rank"]},1234{row["rank"]},original,Check rear')
    (tmp_path/queue.FULL_RETRIES).write_text("\n".join(plan))
    assert len(queue.retry_plan(tmp_path,rows,log,full=True)) == 2
    assert not queue.remaining(tmp_path,rows,log)
    queue.retry_plan(tmp_path,rows,log,full=True,apply=True)
    assert queue.remaining(tmp_path,rows,log) == rows
    for i, row in enumerate(rows):
        queue.block(tmp_path,rows[i:],log,row["id"],"geometry","still partial","measure")
        assert not queue.retry_plan(tmp_path,rows,log,full=True,apply=True)
        assert queue.remaining(tmp_path,rows,log) == rows[i+1:]
        assert log[row["id"]]["history"][0]["reason"] == "partial"


def test_provisional_retries_respect_new_blocks(tmp_path):
    rows = setup_queue(tmp_path)
    log = {}
    for row in rows:
        queue.block(tmp_path, [row], log, row["id"], "geometry", "partial", "measure")
    entry = log[rows[0]["id"]]
    (tmp_path/queue.PROVISIONAL_RETRIES).write_text(
        f'rank,item,logged_at,action\n6,12346,{entry["logged_at"]},Check candidate\n')
    assert len(queue.retry_plan(tmp_path, rows, log, provisional=True)) == 1
    assert not queue.remaining(tmp_path, rows, log)
    queue.retry_plan(tmp_path, rows, log, provisional=True, apply=True)
    assert queue.remaining(tmp_path, rows, log) == rows[:1]
    queue.block(tmp_path, rows, log, rows[0]["id"], "geometry", "wrong option", "verify")
    log[rows[0]["id"]]["logged_at"] = "later"
    assert not queue.retry_plan(tmp_path, rows, log, provisional=True, apply=True)
    assert not queue.remaining(tmp_path, rows, log)


def test_block_can_print_next_polarity_from_windows_pipe(tmp_path, monkeypatch):
    import io
    import sys
    rows = setup_queue(tmp_path)
    first, last = [r["id"] for r in rows]
    log = {last: dict(status="pending", history=[dict(reason="IN− and OUT−")],
                      retry_action="Verify polarity")}
    (tmp_path / queue.LOG).write_text(json.dumps(log), encoding="utf-8")
    monkeypatch.setattr(queue, "ROOT", tmp_path)
    monkeypatch.setattr(queue, "SCOPE_SIZE", 2)
    monkeypatch.setattr(sys, "argv", ["study_queue", "block", first, "--stage", "scale",
                                     "--reason", "unknown", "--needed", "dimensions"])
    out = io.BytesIO()
    with monkeypatch.context() as patch:
        patch.setattr(sys, "stdout", io.TextIOWrapper(out, encoding="cp1252"))
        patch.setattr(sys, "stderr", io.TextIOWrapper(io.BytesIO(), encoding="cp1252"))
        queue.cli()
        sys.stdout.flush()
        assert "IN− and OUT−" in out.getvalue().decode("utf-8")
    saved = json.loads((tmp_path / queue.LOG).read_bytes())
    assert saved[first]["status"] == "blocked"
    assert queue.remaining(tmp_path, rows, saved) == rows[1:]
