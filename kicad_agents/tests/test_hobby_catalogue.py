from argparse import Namespace

import pytest
import yaml

from kicad_agents import hobby_catalogue as catalogue
from kicad_agents.hobby_breakout_agent import shortlist
from part_details import load_definitions


def sample(row):
    return dict(
        taxonomy=["input", "part"],
        title="Fixture board", description="Local test only", variant="Fixture",
        identity_evidence="Test observation",
        listing_review=dict(
            item=catalogue.item_number(row["marketplace"]["aliexpress"]),
            checked="2026-12-22", store="Fixture", selected_variant="Fixture",
            source="Fixture", observations=["Test image"], conflicts=[],
        ),
    )


def test_catalogue_requires_current_output_and_allows_missing_draft(tmp_path, capsys):
    row = shortlist()[0]
    args = Namespace(command="catalogue", through=1, require_populated=True)
    with pytest.raises(ValueError, match="missing"):
        catalogue.execute(tmp_path, [row], {1: row}, args)
    source = catalogue.define(tmp_path, row, sample(row))
    with pytest.raises(ValueError, match="missing"):
        catalogue.execute(tmp_path, [row], {}, args)
    output = tmp_path / "parts_source" / source.parent.name / "working.yaml"
    output.parent.mkdir(parents=True)
    output.write_bytes(source.read_bytes())
    catalogue.execute(tmp_path, [row], {}, args)
    assert "1/1 populated" in capsys.readouterr().out
    part = load_definitions(tmp_path)[0]
    part["variant"] = "Changed"
    source.write_text(yaml.safe_dump(part), encoding="utf-8")
    with pytest.raises(ValueError, match="stale"):
        catalogue.execute(tmp_path, [row], {}, args)


def test_target_015_without_draft(tmp_path, capsys):
    catalogue.execute(tmp_path, shortlist(), {}, Namespace(command="target", rank=15))
    assert "015 KY-040" in capsys.readouterr().out


def test_skip_existing_different_listing_and_resume_in_range(tmp_path, capsys):
    rows = shortlist()
    source = catalogue.define(tmp_path, rows[2], sample(rows[2]))
    original = source.read_bytes()
    skips = tmp_path / "kicad_agents/hobby_existing.yaml"
    skips.parent.mkdir()
    item = catalogue.item_number(rows[0]["marketplace"]["aliexpress"])
    skips.write_text(yaml.safe_dump({item: source.parent.name}), encoding="utf-8")
    for command in ("target", "define", "populate"):
        catalogue.execute(tmp_path, rows, {}, Namespace(command=command, rank=1))
        assert "skipped existing" in capsys.readouterr().out
    assert source.read_bytes() == original
    assert not (tmp_path / "parts_source").exists()
    queue = Namespace(command="next-target", through=2)
    catalogue.execute(tmp_path, rows, {}, queue)
    output = capsys.readouterr().out
    assert "001 LM2596" in output and "skipped existing" in output
    assert "002 HC-SR04" in output and rows[0]["marketplace"]["aliexpress"] not in output
    check = Namespace(command="catalogue", through=2, require_populated=False, require_accounted=True)
    with pytest.raises(ValueError, match="missing"):
        catalogue.execute(tmp_path, rows, {}, check)
    second = catalogue.define(tmp_path, rows[1], dict(sample(rows[1]), taxonomy=["input", "other"]))
    with pytest.raises(ValueError, match="stale"):
        catalogue.execute(tmp_path, rows, {}, check)
    output = tmp_path / "parts_source" / second.parent.name / "working.yaml"
    output.parent.mkdir(parents=True)
    output.write_bytes(second.read_bytes())
    catalogue.execute(tmp_path, rows, {}, check)
    assert "1/2 populated. 1 skipped existing. 0 unresolved" in capsys.readouterr().out
    catalogue.execute(tmp_path, rows, {}, queue)
    result = capsys.readouterr().out
    assert "No pending" in result and "003" not in result
    check.require_populated = True
    with pytest.raises(ValueError, match="skipped"):
        catalogue.execute(tmp_path, rows, {}, check)
    source.unlink()
    catalogue.execute(tmp_path, rows, {}, queue)
    assert rows[0]["marketplace"]["aliexpress"] in capsys.readouterr().out


def test_exact_legacy_item_skips_but_mixed_variant_needs_review(tmp_path):
    rows = shortlist()
    for row, status in [(rows[1], "skipped existing"), (rows[13], "review")]:
        part = dict(taxonomy_1="electronic", taxonomy_2="breakout",
                    webpage_aliexpress=row["marketplace"]["aliexpress"])
        assert catalogue.assess(tmp_path, row, [part], {})[0] == status


def test_proposed_id_collision_returns_skip(tmp_path, capsys):
    rows = shortlist()
    source = catalogue.define(tmp_path, rows[0], sample(rows[0]))
    original = source.read_bytes()
    review = tmp_path / "review.yaml"
    review.write_text(yaml.safe_dump(sample(rows[1])), encoding="utf-8")
    catalogue.execute(tmp_path, rows, {}, Namespace(command="define", rank=2, input=review))
    assert "002 skipped existing" in capsys.readouterr().out
    assert source.read_bytes() == original


def test_no_duplicate_item_id_or_overwrite(tmp_path):
    first, second = shortlist()[:2]
    source = catalogue.define(tmp_path, first, sample(first))
    original = source.read_bytes()
    for row, tokens in [(first, ["input", "other"]), (second, ["input", "part"])]:
        with pytest.raises(ValueError, match="already exists"):
            catalogue.define(tmp_path, row, dict(sample(row), taxonomy=tokens))
    assert source.read_bytes() == original
    assert len(load_definitions(tmp_path)) == 1


@pytest.mark.parametrize("change", [
    {"item": "123"}, {"observations": []}, {"checked": "unknown"}, {"store": ""},
])
def test_reject_incomplete_or_mismatched_evidence(tmp_path, change):
    row = shortlist()[0]
    values = sample(row)
    values["listing_review"].update(change)
    with pytest.raises(ValueError):
        catalogue.define(tmp_path, row, values)
    assert not load_definitions(tmp_path)


@pytest.mark.parametrize("change", [
    {"interface": "SPI"}, {"taxonomy": ["input", "40x20mm"]}, {"taxonomy_3": "other"},
    {"webpage_aliexpress": "https://example.invalid"}, {"taxonomy": ["input", "part", ""]},
])
def test_reject_unusable_input(tmp_path, change):
    row = shortlist()[0]
    with pytest.raises(ValueError):
        catalogue.define(tmp_path, row, dict(sample(row), **change))
    assert not load_definitions(tmp_path)


def test_duplicate_yaml_key():
    with pytest.raises(ValueError, match="Duplicate"):
        yaml.load("listing_review:\n  item: a\n  item: b\n", Loader=catalogue.EvidenceLoader)


@pytest.mark.parametrize("path", [
    "display oled", "audio amplifier", "timekeeping rtc", "misc other",
    "input motion pir", "sensor environment pressure", "power dc_dc_converter buck",
    "power dc_to_dc boost", "input capacitive_touch", "output motor_dc_driver part",
    "output motor stepper_driver part", "output motor driver part",
    "output audio_amplifier part", "input red_pcb part",
])
def test_reject_noncanonical_taxonomy_before_creation(tmp_path, path):
    row = shortlist()[0]
    with pytest.raises(ValueError):
        catalogue.define(tmp_path, row, dict(sample(row), taxonomy=path.split()))
    assert not load_definitions(tmp_path)


@pytest.mark.parametrize("path", [
    "output display oled", "output audio amplifier", "interface timekeeping rtc",
    "input touch capacitive", "sensor environmental temperature_humidity",
    "power dc_to_dc step_down", "output motor dc driver", "output motor dc controller",
    "output motor stepper driver", "output motor servo controller",
    "wireless bluetooth", "microcontroller arduino",
])
def test_preserve_canonical_levels(tmp_path, path):
    row = shortlist()[0]
    tokens = path.split() + ["fixture", "red_pcb"]
    catalogue.define(tmp_path, row, dict(sample(row), taxonomy=tokens))
    part, = load_definitions(tmp_path)
    assert [part[f"taxonomy_{i}"] for i in range(3, 3 + len(tokens))] == tokens


def test_single_relay_selection(tmp_path):
    row = shortlist()[13]
    values = dict(sample(row), taxonomy=["output", "relay", "1_channel"], relay_count=1)
    with pytest.raises(ValueError, match="selectors"):
        catalogue.define(tmp_path, row, values)
    for size, voltage in [("2 Way", "5V"), ("1 Way", "12V")]:
        values["listing_selection"] = dict(size=size, current_range=voltage)
        with pytest.raises(ValueError, match="voltage"):
            catalogue.define(tmp_path, row, values)
    values["listing_selection"] = dict(size="1 Way", current_range="5V")
    assert catalogue.define(tmp_path, row, values).is_file()


def test_cad_override_must_propagate(tmp_path):
    row = shortlist()[0]
    source = catalogue.define(tmp_path, row, sample(row))
    part = load_definitions(tmp_path)[0]
    part.update(oobb_type="fixture", breakout_pcb_width=20, oobb_details={"breakout_pcb_width": 21})
    output = tmp_path / "parts_source" / source.parent.name / "working.yaml"
    output.parent.mkdir(parents=True)
    details = {key: value for key, value in part.items() if key != "oobb_details"}
    output.write_text(yaml.safe_dump(dict(part, oobb_details=details)), encoding="utf-8")
    assert not catalogue.populated(tmp_path, part)
    details.update(part["oobb_details"])
    output.write_text(yaml.safe_dump(dict(part, oobb_details=details)), encoding="utf-8")
    assert catalogue.populated(tmp_path, part)
