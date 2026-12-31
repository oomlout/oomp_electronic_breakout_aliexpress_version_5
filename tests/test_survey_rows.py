"""Surveyed rows are location drawings. No real part definitions are needed."""
import json
import re
from pathlib import Path
import subprocess
from xml.etree import ElementTree as ET

import pytest

import action_generate_breakout as make
from breakout_mixed import build
from breakout_pinout import inventory, svg
from kicad_agents.check_breakout_study import (
    check_guide, check_label_spacing, check_layout, check_matches, check_pad_map, location_contacts,
)


def sample():
    groups = []
    descriptions = {}
    for n, (x, y, angle) in enumerate([(3, 3, 90), (3, 5.5, 90), (17, 4, 0)], 1):
        signals = [f"R{n}_{p}" for p in range(1, 5)]
        descriptions.update({s: f"Row {n} position {i}, function unknown."
                             for i, s in enumerate(signals, 1)})
        groups.append(dict(ref=f"J{n}", family="contact_row", id="study_contact_row_4",
                           pitch_mm=2.5, pad1_mm=[x, y], angle=angle, direction=1,
                           pads=[1, 2, 3, 4], signals=signals, location_only=True,
                           marker_mm=1, inventory_item="Sockets",
                           location_basis="Visible centres only. Copper and drills unknown."))
    groups[0]["label_edge"] = "top"
    groups[1]["label_edge"] = "bottom"
    return dict(id="electronic_breakout_synthetic_aliexpress", title="Synthetic row test",
                breakout_pcb_width=20, breakout_pcb_height=15, mounting_holes=[], thickness_mm=1.6,
                components=[dict(item="Sockets", status="unmatched")],
                interface=dict(kind="mixed", connectors=groups, pin_descriptions=descriptions),
                study_geometry=dict(contact_relief_mm=.04))


@pytest.mark.parametrize("relief", [None, .05, 0])
def test_display_relief_default_and_override(tmp_path, monkeypatch, relief):
    board = sample()
    if relief is None:
        del board["study_geometry"]
    else:
        board["study_geometry"]["contact_relief_mm"] = relief
    markers = []
    monkeypatch.setattr("breakout_envelopes.write_step", lambda spec, path: markers.extend(spec["cylinders"]))
    if relief == 0:
        with pytest.raises(ValueError, match="contact_relief_mm"):
            build(board, tmp_path, tmp_path, tmp_path)
        return
    build(board, tmp_path, tmp_path, tmp_path)
    assert {m[-1] for m in markers} == {relief if relief is not None else .04}
    assert "cylinders" not in board.get("study_geometry", {})


@pytest.mark.parametrize("face",["front","rear"])
def test_tab_text_follows_drawing_face(tmp_path,monkeypatch,face):
    board=sample()
    board["components"].append(dict(item="Solder lands",status="unmatched"))
    spec=board["interface"]
    spec["land_location_note"]="Illustrative rectangle"
    spec["pin_descriptions"]["TAB"]="Shield tab"
    spec["connectors"].append(dict(ref="J4", family="solder_land",id="study_solder_land",
        face=face, location_only=True,outline="rect", size_mm=[3,2], pitch_mm=2,
        pad1_mm=[5,12], angle=0,direction=1,pads=[1],signals=["TAB"]))
    monkeypatch.setattr("breakout_envelopes.write_step",lambda *args:None)
    build(board,tmp_path,tmp_path,tmp_path)
    pcb=(tmp_path/"working.kicad_pcb").read_text()
    check_layout(board,pcb)
    field=pcb.split('(property "Contact 1" "TAB"',1)[1].split("(attr board_only",1)[0]
    assert ("(justify mirror)" in field)==(face=="rear")


def test_long_rows_in_separate_schematic_tiers(tmp_path, monkeypatch):
    board = sample()
    board.update(breakout_pcb_width=80, breakout_pcb_height=60)
    spec = board["interface"]
    template = spec["connectors"][0]
    spec.update(connectors=[], pin_descriptions={})
    for n, count in enumerate([22, 2, 8, 2, 22, 2, 8, 2], 1):
        signals = [f"B{n}_{i}" for i in range(1, count+1)]
        spec["connectors"].append(dict(template, ref=f"J{n}", id=f"study_contact_row_{count}",
                                       pad1_mm=[3, 6*n], pads=list(range(1, count+1)), signals=signals))
        spec["pin_descriptions"].update({s: f"Position {s}, function unknown." for s in signals})
    monkeypatch.setattr("breakout_envelopes.write_step", lambda *args: None)
    build(board, tmp_path, tmp_path, tmp_path)
    sch = (tmp_path/"working.kicad_sch").read_text()
    positions = re.findall(r'\(label "[^"]+" \(at ([-.\d]+) ([-.\d]+)', sch)
    assert len(positions) == len(set(positions)) == 68
    check_label_spacing(sch)
    x, y = positions[0]
    with pytest.raises(ValueError, match="Overlapping schematic labels"):
        check_label_spacing(sch + f'(label "COLLISION" (at {float(x)} {float(y)} 180))')


def test_backpack_offset_is_only_for_rear_markers(tmp_path, monkeypatch):
    board = sample()
    solid = {}
    monkeypatch.setattr("breakout_envelopes.write_step", lambda geometry, path: solid.update(geometry))
    row = board["interface"]["connectors"][0]
    row.update(face="rear", rear_offset_mm=4)
    build(board, tmp_path, tmp_path, tmp_path)
    assert solid["cylinders"][0][4] == pytest.approx(-5.64)
    assert solid["cylinders"][4][4] == 0
    for face, offset in [("front",4), ("rear",0), ("rear",-2), ("rear",float("nan"))]:
        row.update(face=face, rear_offset_mm=offset)
        with pytest.raises(ValueError, match="rear_offset_mm"):
            build(board, tmp_path, tmp_path, tmp_path)


def test_contact_rows(tmp_path, monkeypatch):
    board = sample()
    spec = board["interface"]
    solids = {}
    monkeypatch.setattr("breakout_envelopes.write_step", lambda geometry, path: solids.update(geometry))
    build(board, tmp_path, tmp_path, tmp_path)
    pcb = (tmp_path/"working.kicad_pcb").read_text()
    sch = (tmp_path/"working.kicad_sch").read_text()
    pins = inventory(board)
    assert len(pins) == len(solids["cylinders"]) == 12
    assert solids["cylinders"][3][2:4] == [10.5, 3]
    assert solids["cylinders"][-1][2:4] == [17, 11.5]
    assert "(pad " not in pcb and "(drill " not in pcb
    locs = location_contacts(spec, sch)
    assert locs == {"J1", "J2", "J3"}
    check_layout(board, pcb)
    check_matches(spec, pins, json.loads((tmp_path/"matches.json").read_bytes()))
    check_pad_map(pcb, pins, locs)
    check_guide(ET.ElementTree(ET.fromstring(svg(board))), pins)
    with pytest.raises(ValueError, match="row drawing"):
        check_layout(board, pcb.replace("(center 0 2.5)", "(center 0 2.4)", 1))
    with pytest.raises(ValueError, match="assignments"):
        check_pad_map(pcb.replace('"Contact 2" "R1_2"', '"Contact 2" "R1_3"'), pins, locs)
    with pytest.raises(ValueError, match="drawing-only row"):
        check_layout(board, pcb.replace("(fp_circle", "(pad 1) (fp_circle", 1))
    with pytest.raises(ValueError, match="schematic contact"):
        location_contacts(spec, sch.replace('"R1_3"', '"R1_2"'))


@pytest.mark.parametrize("bad", [dict(location_only=False), dict(id="other"), dict(pads_only=True),
                                 dict(location_basis=""), dict(inventory_item="Wrong"),
                                 dict(marker_mm=3), dict(pad1_mm=[19, 2]), dict(pitch_mm=0),
                                 dict(signals=["DO", "DO", "A", "B"])])
def test_invalid_rows(tmp_path, bad):
    board = sample()
    board["interface"]["connectors"][0].update(bad)
    with pytest.raises(ValueError):
        build(board, tmp_path, tmp_path, tmp_path)


@pytest.mark.parametrize("option,value,limit", [("--quality","high",360), ("--quality","basic",180),
                                                ("--width","3200",360), ("--width","1600",180)])
def test_render_has_one_bounded_attempt(monkeypatch, option, value, limit):
    calls = []
    def timeout_render(cmd, capture_output, timeout):
        calls.append(timeout)
        raise subprocess.TimeoutExpired(cmd, timeout)
    monkeypatch.setattr(make.subprocess, "run", timeout_render)
    with pytest.raises(subprocess.TimeoutExpired):
        make.run(make.CLI, "pcb", "render", option, value, "-o", "test.png")
    assert calls == [limit]


@pytest.mark.parametrize("recover", [True, False])
def test_missing_render_retries_once_and_checks_fresh_file(monkeypatch, tmp_path, capsys, recover):
    from PIL import Image
    calls = []
    def render(cmd, **kw):
        dest = cmd[cmd.index("-o")+1]
        calls.append(dest)
        if recover and len(calls)==2:
            im = Image.new("RGBA", (32,32))
            im.putpixel((15,15), (0,0,0,255))
            im.save(dest)
        return subprocess.CompletedProcess(cmd, 0, b"", b"test diagnostic")
    monkeypatch.setattr(make.subprocess, "run", render)
    out = tmp_path/"front.png"
    args = (tmp_path/"test.kicad_pcb",out,"32","32","top","0,0,0",[])
    if recover:
        make.render(*args)
        assert out.is_file()
    else:
        with pytest.raises(RuntimeError, match="Missing KiCad render"):
            make.render(*args)
        assert not out.exists()
    assert len(set(calls))==len(calls)==2
    assert "test diagnostic" in capsys.readouterr().out


def test_timing_groups_views_and_resets_on_reprint(monkeypatch, capsys):
    clock = iter([0, 1, 3, 3, 6, 6, 10, 10, 16, 18, 20, 21, 23, 24])
    monkeypatch.setattr(make, "monotonic", lambda: next(clock))
    monkeypatch.setattr(make.subprocess, "run", lambda cmd, **kw: subprocess.CompletedProcess(cmd, 0))
    with make.build_timing("sample", "build"):
        for _ in range(3):
            make.run(make.CLI, "pcb", "render")
        make.run(make.CLI, "pcb", "drc", "--schematic-parity")
    with make.build_timing("sample", "presentation"):
        make.run("inkscape", "test.svg")
    lines = [s for s in capsys.readouterr().out.splitlines() if s.startswith("Timing ")]
    assert lines == [
        "Timing sample build finished total=18.0s pcb_render=9.0s pcb_drc=6.0s other=3.0s",
        "Timing sample presentation finished total=4.0s inkscape=2.0s other=2.0s",
    ]


def test_timeout_retry_only_for_parity(tmp_path, monkeypatch, capsys):
    report = tmp_path/"test.drc"
    args = (make.CLI, "pcb", "drc", "--schematic-parity", "-o", report, Path("test.kicad_pcb"))
    calls = []
    def fake(cmd, capture_output, timeout):
        calls.append(timeout)
        if len(calls) == 1 or cmd[0] == "inkscape":
            report.write_text("partial")
            raise subprocess.TimeoutExpired(cmd, timeout)
        assert cmd == args and not report.exists()
        return subprocess.CompletedProcess(cmd, 1, b"failure", b"")
    monkeypatch.setattr(make.subprocess, "run", fake)
    clock = iter([0, 1, 190, 192, 193, 194])
    monkeypatch.setattr(make, "monotonic", lambda: next(clock))
    with pytest.raises(RuntimeError, match="failure"), make.build_timing("sample", "build"):
        make.run(*args)
    assert "build interrupted total=192.0s pcb_drc=189.0s other=3.0s" in capsys.readouterr().out
    assert make._tool_times.get() is None
    assert calls == [360, 360]
    with pytest.raises(subprocess.TimeoutExpired):
        make.run("inkscape", "test.svg")
    assert calls == [360, 360, 180]


def test_repeated_rear_bank(tmp_path,monkeypatch):
    from breakout_mixed import connector_groups
    board=sample()
    spec=board["interface"]
    a,b,c=spec["connectors"]
    a.update(face="rear",repeat_offset_mm=[0,2.5],repeat=[
        dict(ref="J2",signals=b["signals"],label_edge="inline"),
        dict(ref="J3",signals=c["signals"],label_edge="bottom")])
    spec["connectors"]=[a]
    solids={}
    monkeypatch.setattr("breakout_envelopes.write_step", lambda geometry, path: solids.update(geometry))
    build(board,tmp_path,tmp_path,tmp_path)
    pcb=(tmp_path/"working.kicad_pcb").read_text()
    sch=(tmp_path/"working.kicad_sch").read_text()
    check_layout(board,pcb)
    check_pad_map(pcb, inventory(board), location_contacts(spec,sch))
    check_guide(ET.ElementTree(ET.fromstring(svg(board))),inventory(board))
    assert solids["cylinders"][-1][2:5]==pytest.approx([10.5,8,-1.64])
    assert len(connector_groups(spec))==3
    a["repeat_offset_mm"]=[2.5,0]
    with pytest.raises(ValueError,match="shares"):
        connector_groups(spec)
