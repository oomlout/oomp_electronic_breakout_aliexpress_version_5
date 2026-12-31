from argparse import Namespace
import subprocess

import pytest

from kicad_agents import next_250 as queue, terra_250 as drafts
from kicad_agents.tests.test_hobby_catalogue import sample


def test_envelope_colours_without_cad():
    from breakout_envelopes import check_colours

    check_colours(dict(boxes=[["J1", "white", 5, 5, 0, 2, 3, 4]], matrix_windows=[dict(colour="red")]))
    with pytest.raises(ValueError, match="boxes item 1"):
        check_colours(dict(boxes=[["J1", "unknown", 5, 5, 0, 2, 3, 4]]))
    with pytest.raises(ValueError, match="segment_windows item 1"):
        check_colours(dict(segment_windows=[dict(colour="unknown")]))


@pytest.fixture
def work(tmp_path, monkeypatch):
    (tmp_path / "report").mkdir()
    rows = queue.targets(queue.ROOT)[:2]
    log = {}
    for row in rows:
        part = dict(sample(row), taxonomy=["input", row["rank"].lower()])
        path = queue.intake.define(tmp_path, row, part)
        queue.checkpoint(tmp_path, row, log, "registered", id=path.parent.name)
    monkeypatch.setattr(drafts, "populate", lambda *args: None)
    return tmp_path, rows, log


def run(work, command, rank="N001", **kwargs):
    root, rows, log = work
    state = drafts.read_state(root, log)
    args = Namespace(command=command, rank=rank, **kwargs)
    drafts.process(root, rows, log, state, args)
    return drafts.read_state(root, log)


question = dict(stage="geometry", reason="Case obscures board", evidence="Gallery 1 shows case",
                needed="Scaled rear PCB photo")


def test_handoff_and_resume(work):
    root, rows, log = work
    saved = (root / queue.STATE).read_bytes()
    with pytest.raises(ValueError, match="next pending"):
        run(work, "ask", "N002", **question)
    with pytest.raises(ValueError, match="needed"):
        run(work, "ask", **dict(question, needed=" "))
    with pytest.raises(ValueError, match="Worksheet only"):
        run(work, "ready")
    assert not (root / drafts.STATE).exists()
    state = run(work, "ask", **question)
    assert drafts.first(drafts.outcomes(*work, state)) == "N002"
    drafts.report(*work, state)
    report = (root / drafts.REPORT).read_text(encoding="utf-8")
    assert all(s in report for s in (*question.values(), "Next draft **N002**"))
    with pytest.raises(ValueError, match="next pending"):
        run(work, "ask", **question)
    assert (root / queue.STATE).read_bytes() == saved


def test_resolve_and_invalidate(work, monkeypatch):
    root, rows, log = work
    run(work, "ask", **question)
    source = drafts.definition(root, log["N001"]["id"])
    source.write_bytes(source.read_bytes() + b"\n# updated\n")
    assert drafts.first(drafts.outcomes(*work, drafts.read_state(root, log))) == "N002"
    monkeypatch.setattr(drafts, "check_inputs", lambda *args: 6)
    calls = []
    monkeypatch.setattr(drafts.subprocess, "run", lambda cmd, **kw: calls.append(cmd))
    monkeypatch.setattr(drafts, "populate", lambda root, row, part: calls.append(row["rank"]))
    state = run(work, "resolve")
    assert calls == [[str(root / "make.bat"), log["N001"]["id"], "--plan"], "N001"]
    assert state["N001"]["history"][0]["needed"] == question["needed"]
    assert drafts.outcomes(*work, state)["N001"] == "ready"
    with pytest.raises(ValueError, match="open Terra"):
        run(work, "resolve")
    source.write_bytes(source.read_bytes() + b"# changed\n")
    assert drafts.first(drafts.outcomes(*work, state)) == "N001"


def test_plan_failure_does_not_advance(work, monkeypatch):
    def fail(cmd, **kwargs):
        raise subprocess.CalledProcessError(1, cmd)
    monkeypatch.setattr(drafts, "check_inputs", lambda *args: 6)
    monkeypatch.setattr(drafts.subprocess, "run", fail)
    with pytest.raises(subprocess.CalledProcessError):
        run(work, "ready")
    assert drafts.first(drafts.outcomes(*work, {})) == "N001"
    state = run(work, "ask", **question)
    assert drafts.first(drafts.outcomes(*work, state)) == "N002"


def test_previous_outcomes_do_not_become_drafts(work):
    root, rows, log = work
    log["N001"].update(status="blocked", phase="study", **question)
    log["N002"].update(status="reviewed")
    assert drafts.outcomes(*work, {}) == {"N001": "blocked", "N002": "repeat review"}
    with pytest.raises(ValueError, match="open Terra"):
        run(work, "resolve")
    drafts.report(*work, {})
    assert "No pending drafts" in (root / drafts.REPORT).read_text(encoding="utf-8")


def test_broken_source_can_be_referred(work):
    root, rows, log = work
    drafts.definition(root, log["N001"]["id"]).unlink()
    state = run(work, "ask", **question)
    assert state["N001"]["diagnostic"]
    assert drafts.first(drafts.outcomes(*work, state)) == "N002"
