from io import BytesIO
import sys

import pytest
import yaml

from kicad_agents import hobby_breakout_agent as agent


def test_report_preserves_evidence():
    rows = agent.shortlist()
    assert len(rows) == 100
    assert rows[2]["board_name"] == "SSD1306 · 0.96″ OLED"
    assert rows[2]["interface"] == "I²C"
    assert rows[12]["marketplace"]["listing_type"] == "kit"
    assert rows[13]["marketplace"]["listing_type"] == "mixed"
    assert rows[1]["compare_with"].startswith(
        "https://github.com/oomlout/oomp_electronic_project_version_5/blob/"
    )
    assert rows[0]["marketplace"]["sold_as_displayed"] == "10K+"
    assert all(r["status"] == "needs_ingestion" for r in rows)


def test_resume_preserves_downstream_edits_and_detects_conflict(tmp_path):
    rows = agent.shortlist()
    path = agent.stage(rows[0], tmp_path)
    agent.stage(rows[1], tmp_path)
    with path.open("a", encoding="utf-8") as stream:
        stream.write("review: keep\n")
    assert agent.pending(rows, tmp_path) == rows[2:]
    with pytest.raises(FileExistsError):
        agent.stage(rows[0], tmp_path)
    assert yaml.safe_load(path.read_text(encoding="utf-8"))["review"] == "keep"
    rows[0]["marketplace"]["amazon_uk"] = "changed"
    with pytest.raises(ValueError, match="identity"):
        agent.pending(rows, tmp_path)


def test_all_and_limit_with_temporary_queue(tmp_path, monkeypatch):
    # Use a synthetic queue so tests never stage live candidates.
    rows = [
        {"rank": n, "board_name": f"Example {n}", "marketplace": {
            "aliexpress": f"one/{n}", "amazon_uk": f"two/{n}"
        }} for n in range(1, 5)
    ]
    monkeypatch.setattr(agent, "shortlist", lambda: rows)
    monkeypatch.setattr(agent, "ROOT", tmp_path)
    monkeypatch.setattr(agent, "DRAFTS", tmp_path)
    for flags, remaining in [(["--limit", "2"], 2), (["--all"], 0), (["--all"], 0)]:
        monkeypatch.setattr(sys, "argv", ["agent", "run", *flags])
        agent.main()
        assert len(agent.pending(rows, tmp_path)) == remaining


def test_source_must_match_next_rank(tmp_path, monkeypatch):
    monkeypatch.setattr(agent, "DRAFTS", tmp_path)
    monkeypatch.setattr(sys, "argv", ["agent", "run", "--source", "2", "url", "--note", "test"])
    with pytest.raises(SystemExit):
        agent.main()
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize("ext,data,kind", [
    ("mod", b"PCBNEW-LibModule-V1", "footprint_only"),
    ("kicad_pcb", b"(kicad_pcb (version 20241229))", "pcb_candidate"),
])
def test_pin_and_cache_reference(tmp_path, monkeypatch, ext, data, kind):
    url = f"https://github.com/example/board/blob/{'a' * 40}/board.{ext}"
    monkeypatch.setattr(agent, "urlopen", lambda url, timeout: BytesIO(data))
    lead = agent.pull_reference(url, "check layout", tmp_path)
    assert lead["kind"] == kind
    assert (tmp_path / f"{lead['sha256']}.{ext}").read_bytes() == data
    with pytest.raises(ValueError, match="pinned"):
        agent.pull_reference(url.replace("a" * 40, "main"), "test", tmp_path)
    monkeypatch.setattr(agent, "urlopen", lambda url, timeout: BytesIO(b"<html>"))
    with pytest.raises(ValueError, match="header"):
        agent.pull_reference(url, "test", tmp_path)


def test_ranked_handoff_is_bounded_and_resume_safe(tmp_path, monkeypatch, capsys):
    rows = agent.shortlist()[2:5]
    monkeypatch.setattr(agent, "shortlist", lambda: rows)
    monkeypatch.setattr(agent, "DRAFTS", tmp_path)
    monkeypatch.setattr(agent, "ROOT", tmp_path)
    monkeypatch.setattr(agent, "urlopen", lambda *a, **kw: pytest.fail("Unexpected network request"))

    def command(*args):
        monkeypatch.setattr(sys, "argv", ["agent", *args])
        agent.main()

    first = ["run", "--rank", "003", "--question", "What is the VCC/GND order?"]
    with pytest.raises(SystemExit):
        command(*first)  # Missing the report comparison note.
    assert not list(tmp_path.iterdir())
    first.extend(["--comparison-note", "Compare the header with the STEMMA QT layout."])
    command(*first)
    with pytest.raises(SystemExit):
        command(*first)  # Replaying 003 must never write 004.
    with pytest.raises(SystemExit):
        command("run", "--rank", "004", "--question", " ")
    assert len(list(tmp_path.glob("*.yaml"))) == 1
    command("run", "--rank", "004", "--question", "Which version has the colon?",
            "--source-search", "Only host projects found.")
    command("check", "--ranks", "003", "004")
    out = capsys.readouterr().out
    assert "no CAD search recorded" in out and "search unresolved" in out
    assert "Next 05" in out
    with pytest.raises(SystemExit):
        command("check", "--ranks", "005")
    drafts = agent.read_drafts(rows, tmp_path)
    assert set(drafts) == {3, 4}
    assert drafts[3]["listing_evidence"] == "shortlist_only"
    assert drafts[4]["open_questions"] == ["Which version has the colon?"]


def test_check_distinguishes_footprints_and_missing_cache(tmp_path, monkeypatch):
    row = agent.shortlist()[2]
    data = b'(footprint "128x64OLED")'
    monkeypatch.setattr(agent, "urlopen", lambda url, timeout: BytesIO(data))
    url = f"https://github.com/example/board/blob/{'a'*40}/OLED.kicad_mod"
    lead = agent.pull_reference(url, "Header only", tmp_path)
    draft = dict(row, source_lead=lead, open_questions=["Pin order?"],
                 comparison_note="Header arrangement differs.")
    assert "checksum verified" in agent.check_draft(row, draft, tmp_path, require_notes=True)
    assert "unchecked" in agent.check_draft(row, draft, tmp_path / "absent", require_notes=True)
    (tmp_path / (lead["sha256"] + ".kicad_mod")).write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="checksum"):
        agent.check_draft(row, draft, tmp_path, require_notes=True)
    lead["kind"] = "pcb_candidate"
    with pytest.raises(ValueError, match="kind"):
        agent.check_draft(row, draft, tmp_path, require_notes=True)


def test_comparison_never_counts_as_source(tmp_path):
    row = agent.shortlist()[3]
    draft = dict(row, compare_with=agent.shortlist()[2]["compare_with"],
                 open_questions=["Which controller is fitted?"])
    with pytest.raises(ValueError, match="comparison"):
        agent.check_draft(row, draft, tmp_path, require_notes=True)
    draft["comparison_note"] = "A different display controller."
    result = agent.check_draft(row, draft, tmp_path, require_notes=True)
    assert "extra comparison only" in result and "no CAD search recorded" in result


@pytest.mark.parametrize("index", [12, 13])
def test_dropped_kit_or_mixed_flag_fails_review(tmp_path, index):
    row = agent.shortlist()[index]
    draft = dict(row, marketplace=row["marketplace"].copy())
    del draft["marketplace"]["listing_type"]
    with pytest.raises(ValueError, match="marketplace"):
        agent.check_draft(row, draft, tmp_path, require_notes=False)
