from argparse import Namespace
import json
import pytest
import yaml

from kicad_agents import recovery_250 as recovery
from kicad_agents.tests.test_hobby_catalogue import sample


@pytest.fixture
def blocked(tmp_path):
    (tmp_path / "report").mkdir()
    rows = recovery.queue.targets(recovery.queue.ROOT)[:2]
    log = {}
    for row in rows:
        recovery.queue.checkpoint(tmp_path, row, log, "blocked", id=None, phase="registration",
                                  stage="Registration - primary listing", evidence="old", reason="missing", needed="live")
    return tmp_path, rows, log, {}, {}


def test_group_once_and_resume(blocked, capsys):
    root, rows, log, state, notes = blocked
    log["N001"]["stage"] = "Registration - radio identity"
    assert recovery.groups(rows, log) == {"access":["N002"], "carrier":["N001"]}
    before = (root / recovery.queue.STATE).read_bytes()
    hold = Namespace(command="hold", rank="N001", evidence="still unclear")
    recovery.process(*blocked, hold)
    assert before == (root / recovery.queue.STATE).read_bytes()
    saved = json.loads((root / recovery.NOTES).read_bytes())
    recovery.report(root, rows, log, saved)
    assert capsys.readouterr().out.startswith("N002")
    with pytest.raises(ValueError, match="Already checked"):
        recovery.process(*blocked, hold)
    assert not recovery.checked(dict(log["N001"], updated="changed"), saved["N001"])


def test_recovery_guards(blocked):
    root, rows, log, state, notes = blocked
    for status in ("registered", "reviewed", "duplicate"):
        log["N001"]["status"] = status
        with pytest.raises(ValueError, match="earlier block"):
            recovery.process(*blocked, Namespace(command="register", rank="N001"))
    with pytest.raises(ValueError, match="registered study"):
        recovery.process(*blocked, Namespace(command="restore", rank="N002"))
    state["N002"] = {"status":"astra"}
    with pytest.raises(ValueError, match="earlier block"):
        recovery.process(*blocked, Namespace(command="register", rank="N002"))


def test_register_after_interrupted_define(blocked, monkeypatch):
    root, rows, log, state, notes = blocked
    data = sample(rows[1])
    data["listing_review"]["checked"] = log["N002"]["updated"][:10]
    path = root / "input.yaml"
    path.write_text(yaml.safe_dump(data), encoding="utf8")
    recovery.process(*blocked, Namespace(command="define", rank="N002", input=path))
    assert log["N002"]["status"] == "blocked"
    calls = []
    monkeypatch.setattr(recovery.queue.subprocess, "run", lambda cmd, **kw: calls.append(cmd[-1]))
    monkeypatch.setattr(recovery.queue.intake, "populate", lambda *a: calls.append("populate"))
    recovery.process(*blocked, Namespace(command="register", rank="N002"))
    assert calls == ["--plan", "populate"]
    assert log["N002"]["history"][0]["evidence"] == "old"
    assert log["N001"]["status"] == "blocked"
    assert recovery.terra.first(recovery.terra.outcomes(root, rows, log, state)) == "N002"
    with pytest.raises(ValueError, match="pending Terra drafts"):
        recovery.process(*blocked, Namespace(command="define", rank="N001", input=path))


def test_saved_evidence_is_distinct_from_live_check(blocked):
    root, rows, log, state, notes = blocked
    args = Namespace(command="assess", rank="N001", evidence="Case only", group="relay")
    with pytest.raises(ValueError, match="different group"):
        recovery.process(*blocked, args)
    args.group = "access"
    recovery.process(*blocked, args)
    recovery.report(root, rows, log, notes)
    assert "Saved evidence ·" in (root / recovery.REPORT).read_text(encoding="utf8")
    recovery.process(*blocked, Namespace(command="hold", rank="N001", evidence="Page still missing"))
    assert notes["N001"]["history"][0]["method"] == "assess"
    assert notes["N001"]["method"] == "hold"
    assert log["N001"]["status"] == "blocked"


def test_restore_needs_review_and_successful_preparation(blocked, monkeypatch):
    root, rows, log, state, notes = blocked
    args = Namespace(command="restore", rank="N001")
    entry = log["N001"]
    entry.update(phase="study", id="electronic_breakout_test", stage="Relay geometry")
    part = dict(variant="5v", identity_evidence="visible", relay_count=1)
    monkeypatch.setattr(recovery.queue, "source", lambda *a: part)
    with pytest.raises(ValueError, match="study_review"):
        recovery.process(*blocked, args)
    part["study_review"] = dict(option="5v", checked="2000-01-01")
    with pytest.raises(ValueError, match="after the block"):
        recovery.process(*blocked, args)
    part["study_review"]["checked"] = entry["updated"][:10]

    def reject(*args):
        raise ValueError("Missing geometry")

    monkeypatch.setattr(recovery.terra, "prepare", reject)
    with pytest.raises(ValueError, match="Missing geometry"):
        recovery.process(*blocked, args)
    assert log["N001"]["status"] == "blocked"
    monkeypatch.setattr(recovery.terra, "prepare", lambda *a: {})
    recovery.process(*blocked, args)
    assert log["N001"]["relay"] and log["N001"]["history"][0]["phase"] == "study"
    assert recovery.terra.first(recovery.terra.outcomes(root, rows, log, state)) == "N001"
