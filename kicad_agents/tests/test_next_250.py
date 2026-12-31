from argparse import Namespace

import pytest
import yaml

from kicad_agents import next_250 as queue
from kicad_agents.tests.test_hobby_catalogue import sample


@pytest.fixture
def rows(tmp_path):
    (tmp_path / "report").mkdir()
    return queue.targets(queue.ROOT)


def run(root, rows, command, rank, **values):
    log = queue.read_log(root, rows)
    phase, row = queue.pending(root, rows, log)
    queue.process(root, row, phase, log, Namespace(rank=rank, command=command, **values))
    return queue.read_log(root, rows)


def test_snapshot_links(tmp_path, rows):
    report = tmp_path / queue.REPORT
    pdf = report.with_name("next_250_N001_N006.pdf")
    pdf.touch()
    report.with_name("next_250_Nnotes.pdf").touch()
    queue.report(tmp_path, rows, {})
    text = report.read_text(encoding="utf-8")
    assert pdf.name not in text and "Nnotes" not in text and "preview]" not in text
    pdf.with_suffix(".png").touch()
    queue.report(tmp_path, rows, {})
    assert "[N001 / N006 preview](next_250_N001_N006.png)" in report.read_text(encoding="utf-8")


def test_recovery_summary(rows):
    assert not queue.recovery_summary(rows, {})
    log = {
        "N005": dict(status="blocked", phase="study", stage="DRC"),
        "N004": dict(status="blocked", phase="registration", stage="Registration - regional availability"),
        "N003": dict(status="registered"),
        "N002": dict(status="blocked", phase="registration", stage="Registration - variant"),
        "N001": dict(status="blocked", phase="registration", stage="Registration - primary listing"),
        "N006": dict(status="blocked", phase="study", stage="Relay geometry"),
    }
    text = "\n".join(queue.recovery_summary(rows, log))
    assert "| 2 | N001, N004 |" in text
    assert "N003" not in text and text.count("| 1 |") == 3
    assert "study failure | 1 | N005" in text and "dimensions | 1 | N006" in text


def test_csv_guard(tmp_path, rows):
    assert rows[0]["rank"] == "N001" and rows[-1]["rank"] == "N250"
    text = (queue.ROOT / queue.QUEUE).read_text(encoding="utf-8-sig")
    for bad in (text.replace("N002,", "N001,", 1),
                text.replace(rows[1]["ali_url"], rows[0]["ali_url"]),
                text.replace("www.aliexpress.com", "example.org")):
        (tmp_path / queue.QUEUE).write_text(bad, encoding="utf-8")
        with pytest.raises(ValueError):
            queue.targets(tmp_path)


def test_single_product_relay(tmp_path, rows):
    row = rows[199]
    values = sample(row)
    values.update(taxonomy=["output", "relay", "1_channel"], relay_count=1,
                  selector_evidence="No controls", coil_evidence="case marking")
    with pytest.raises(ValueError):
        queue.intake.define(tmp_path, row, dict(values, listing_selection=dict(single="Fixture")))
    values["variant"] = values["listing_review"]["selected_variant"] = "Single pictured module"
    values["listing_selection"] = dict(single=values["variant"])
    assert queue.intake.define(tmp_path, row, values).is_file()


def test_voltage_model(tmp_path, rows):
    row = rows[181]
    values = sample(row)
    values.update(taxonomy=["output", "relay", "16_channel"], relay_count=16,
                  selector_evidence="Model Number only", coil_evidence="case marking")
    for voltage in ("12v", "5v"):
        values.update(variant=voltage, listing_selection=dict(model_number=voltage))
        values["listing_review"]["selected_variant"] = voltage
        if voltage == "12v":
            with pytest.raises(ValueError, match="voltage"):
                queue.intake.define(tmp_path, row, values)
        else:
            assert queue.intake.define(tmp_path, row, values).is_file()


def test_color_relay_resume(tmp_path, rows, monkeypatch):
    rows = rows[169:171]
    values = sample(rows[0])
    values.update(taxonomy=["output", "relay", "1_channel"], relay_count=1,
                  selector_evidence="Color only", coil_evidence="case marking")
    for selection in ({"color": ""}, {"color": "Other"}, {"size": "Fixture"},
                      {"color": "Fixture", "current_range": "5V"}):
        with pytest.raises(ValueError):
            queue.intake.define(tmp_path, rows[0], dict(values, listing_selection=selection))
    values["listing_selection"] = {"color": "Fixture"}
    queue.intake.define(tmp_path, rows[0], values)
    monkeypatch.setattr(queue.subprocess, "run", lambda *a, **kw: None)
    monkeypatch.setattr(queue.intake, "populate", lambda *a: None)
    log = run(tmp_path, rows, "register", "N170")
    assert queue.pending(tmp_path, rows, log) == ("study", rows[0])
    log = run(tmp_path, rows, "block", "N170", stage="geometry", reason="revision",
              evidence="front only", needed="back")
    assert log["N170"]["registered_at"] and log["N170"]["phase"] == "study"
    assert queue.pending(tmp_path, rows, log) == ("registration", rows[1])
    queue.report(tmp_path, rows, log)
    report = (tmp_path / queue.REPORT).read_text(encoding="utf-8")
    assert "Blocked during study | 1/2" in report and "Blocked at registration | 0/2" in report


def test_resume_and_study_gate(tmp_path, rows, monkeypatch):
    rows = rows[:2]
    draft = tmp_path / "draft.yaml"
    draft.write_text(yaml.safe_dump(sample(rows[0])), encoding="utf-8")
    log = run(tmp_path, rows, "define", "N001", input=draft)
    assert not log
    identity = queue.current_source(tmp_path, rows[0])
    part = queue.source(tmp_path, rows[0], identity)
    assert part["intake_queue_id"] == "N001" and "shortlist_rank" not in part
    with pytest.raises(ValueError):
        run(tmp_path, rows, "define", "N001", input=draft)
    with pytest.raises(ValueError):
        run(tmp_path, rows, "review", "N001", review="premature")
    monkeypatch.setattr(queue.subprocess, "run", lambda *a, **kw: None)
    monkeypatch.setattr(queue.intake, "populate", lambda *a: None)
    log = run(tmp_path, rows, "register", "N001")
    assert queue.pending(tmp_path, rows, log) == ("registration", rows[1])
    with pytest.raises(ValueError):
        run(tmp_path, rows, "duplicate", "N002", id=identity, evidence=" ")
    log = run(tmp_path, rows, "duplicate", "N002", id=identity, evidence="Fixture match")
    assert queue.pending(tmp_path, rows, log) == ("study", rows[0])
    with pytest.raises(ValueError, match="Stale"):
        run(tmp_path, rows, "review", "N001", review="missing outputs")
    log = run(tmp_path, rows, "block", "N001", stage="geometry", evidence="fixture",
              reason="no pitch", needed="measure row")
    assert queue.pending(tmp_path, rows, log) == ("finished", None)
    assert log["N001"]["history"][0]["status"] == "registered"
    queue.report(tmp_path, rows, log)
    assert "Final outcomes | 2/2" in (tmp_path / queue.REPORT).read_text(encoding="utf-8")
    queue.finish(tmp_path, rows, log)


def test_skip_only_current_and_log_reason(tmp_path, rows):
    details = dict(stage="item", reason="removed", evidence="unavailable", needed="restore")
    with pytest.raises(ValueError):
        run(tmp_path, rows, "block", "N002", **details)
    with pytest.raises(ValueError):
        run(tmp_path, rows, "block", "N001", **dict(details, evidence=" "))
    log = run(tmp_path, rows, "block", "N001", **details)
    assert queue.pending(tmp_path, rows, log) == ("registration", rows[1])
    with pytest.raises(ValueError):
        queue.finish(tmp_path, rows, log)
    rows[0]["ali_url"] = rows[1]["ali_url"]
    with pytest.raises(ValueError):
        queue.read_log(tmp_path, rows)


def test_review_stamp(tmp_path, rows):
    entry = dict(status="reviewed", id="test", review="fixture")
    assert queue.status(tmp_path, entry) == "registered"
    folder = tmp_path / "parts/test/oomp_normalized"
    folder.mkdir(parents=True)
    src = tmp_path / queue.SOURCE / "test/working.yaml"
    src.parent.mkdir(parents=True)
    src.write_text("test")
    (folder / "generated.json").write_text("{}")
    entry["stamp"] = queue.studies.stamp(tmp_path, "test")
    assert queue.status(tmp_path, entry) == "reviewed"
    entry.update(registered_at="fixture", phase="study")
    queue.report(tmp_path, rows[:2], {"N001":entry})
    report = (tmp_path/queue.REPORT).read_text(encoding="utf-8")
    assert "1 (100.0%) have reviewed studies" in report
    assert "images/pinout.pdf" in report and "images/dimensions_a4.pdf" in report
    src.write_text("changed")
    assert queue.status(tmp_path, entry) == "registered"
    queue.report(tmp_path, rows[:2], {"N001":entry})
    report = (tmp_path/queue.REPORT).read_text(encoding="utf-8")
    assert "0 (0.0%) have reviewed studies" in report and "images/pinout.pdf" not in report

