"""Synthetic geometry fixtures. No catalogue part is rebuilt."""
from math import pi
from xml.etree import ElementTree as ET

import pytest

from breakout_outline import Outline, for_board
from kicad_agents.oomp_library import parts_path
from breakout_mixed import build
from breakout_pinout import inventory, svg
from helper.dimension.breakout_board.working import action
from kicad_agents.check_breakout_study import check_guide, check_layout


def fixture():
    outline = dict(outer=[
        [6,0], [28,0], [31,3], [31,9], {"via":[34,12],"to":[31,15]},
        [31,24], [3,24], [3,15], {"via":[0,12],"to":[3,9]}, [3,3]],
        cutouts=[[[12,8],[13,8],[13,15],[21,15],[21,8],[22,8],[22,16],[12,16]],
                 {"center":[17,11],"diameter":4}])
    groups = []
    desc = {}
    for i, y in enumerate([3, 21], 1):
        signals = [f"R{i}_{j}" for j in range(1, 5)]
        desc.update({s:f"Row {i} position {j}. Function unknown." for j,s in enumerate(signals,1)})
        groups.append(dict(ref=f"J{i}", family="contact_row", id="study_contact_row_4",
                           pitch_mm=3, pad1_mm=[12.5,y], angle=90, direction=1,
                           pads=[1,2,3,4], signals=signals, location_only=True,
                           marker_mm=1, inventory_item="Rows", location_basis="Synthetic centres"))
    return dict(id="electronic_breakout_test_profile_aliexpress", title="Routed board test",
                breakout_pcb_width=34, breakout_pcb_height=24, thickness_mm=1.6, corner_radius_mm=0,
                mounting_holes=[[-14,0],[14,0]], hole_diameter_mm=3, breakout_outline=outline,
                study_geometry={"contact_relief_mm":.04}, components=[dict(item="Rows",status="unmatched")],
                interface=dict(kind="mixed", connectors=groups, pin_descriptions=desc,
                               pinout_note="Synthetic geometry. No electrical connections."))


@pytest.mark.parametrize("paper", ["a4", "standalone"])
def test_staggered_pair_uses_source_order_and_rejects_clashes(paper):
    def draw(holes):
        return action("test", 30, 22, 1.6, 0, 2, holes, paper)
    diagram=draw([[28,11.2],[2,11.1]])
    assert "H1  X 28  Y 11.2" in diagram and "H2  X 2  Y 11.1" in diagram
    with pytest.raises(ValueError,match="edge"):
        draw([[29,11.2],[2,11.1]])
    with pytest.raises(ValueError,match="Overlapping"):
        draw([[3,11.2],[2,11.1]])


@pytest.mark.parametrize("paper", ["a4", "standalone"])
def test_profile_label_clears_coordinate_schedule(paper):
    holes = [[3,3],[57,3],[57,23],[3,23]]
    profile = dict(outer=[[0,0],[60,0],[60,26],[0,26]])
    doc = ET.fromstring(action("test",60,26,1.6,0,3,holes,paper,outline=profile))
    labels = doc.findall(".//{*}text")
    h3 = next(label for label in labels if label.text == "H3")
    row = next(label for label in labels if (label.text or "").startswith("H2  X"))
    assert abs(float(h3.get("y"))-float(row.get("y"))) < 1
    assert float(h3.get("x"))+3 < float(row.get("x"))


def test_shared_outline(tmp_path, monkeypatch):
    b = fixture()
    profile = for_board(b)
    monkeypatch.setattr("breakout_envelopes.write_step", lambda *a: None)
    build(b, tmp_path, tmp_path, tmp_path)
    pcb = (tmp_path/"working.kicad_pcb").read_text()
    assert pcb.count("(gr_arc ") == 2 and pcb.count("(gr_circle ") == 3
    check_layout(b, pcb)
    with pytest.raises(ValueError, match="contour"):
        check_layout(b, pcb.replace("(mid 134 92)", "(mid 135 92)"))
    doc = ET.ElementTree(ET.fromstring(svg(b)))
    check_guide(doc, inventory(b))
    assert doc.find('.//{*}path[@class="pcb-outline"]').get("d") == profile.path
    paper = action(b["id"],34,24,1.6,0,3,[[3,12],[31,12]],"a4",outline=b["breakout_outline"])
    paths = ET.fromstring(paper).findall('.//{*}path[@class="pcb-outline"]')
    assert [p.get("d") for p in paths] == [profile.path]*3


@pytest.mark.parametrize("indexed", [False, True])
def test_radius_shared_across_kicad_guide_and_mounting_sheets(tmp_path, monkeypatch, indexed):
    from kicad_agents.check_breakout_study import check_rounded_drawings
    b = fixture()
    del b["breakout_outline"]
    b["corner_radius_mm"] = 2.4
    if indexed:
        b["interface"]["guide_layout"] = "indexed_rows"
    profile = for_board(b)
    assert profile.region.area == pytest.approx(34*24-(4-pi)*2.4**2, abs=.01)
    monkeypatch.setattr("breakout_envelopes.write_step", lambda *a: None)
    build(b, tmp_path, tmp_path, tmp_path)
    pcb = (tmp_path/"working.kicad_pcb").read_text()
    assert pcb.count("(gr_arc ") == pcb.count("(gr_line ") == 4
    assert "(gr_rect " not in pcb
    check_layout(b, pcb)
    with pytest.raises(ValueError, match="contour"):
        check_layout(b, pcb.replace("(gr_arc ", "(gr_line ", 1))
    guide = ET.ElementTree(ET.fromstring(svg(b)))
    for name, paper in [("dimensions", "standalone"), ("dimensions_a4", "a4")]:
        diagram = action(b["id"],34,24,1.6,2.4,3,[[3,12],[31,12]],paper)
        (tmp_path/(name+".svg")).write_text(diagram, encoding="utf-8")
    check_rounded_drawings(b, guide, tmp_path)
    path = tmp_path/"dimensions_a4.svg"
    doc = ET.parse(path)
    doc.find('.//{*}g[@id="mounting-plan"]/{*}rect[@rx]').set("rx","0")
    doc.write(path)
    with pytest.raises(ValueError, match="scaled corner"):
        check_rounded_drawings(b, guide, tmp_path)
    b["interface"]["connectors"][0]["pad1_mm"] = [.55,.55]
    with pytest.raises(ValueError, match="perimeter"):
        for_board(b)


def test_ring():
    ring = Outline(dict(outer=dict(center=[10,10],diameter=20),
                        cutouts=[dict(center=[10,10],diameter=8)]),20,20)
    assert ring.region.area == pytest.approx(84*pi, abs=.04)
    assert len(list(ring.kicad())) == 2
    ring.check([3,10], 1)
    for p in [[10,10], [1,1], [15,10]]:
        with pytest.raises(ValueError, match="cutout"):
            ring.check(p, 1.1)


@pytest.mark.parametrize("shape", [
    dict(outer=[[0,0],[10,10],[10,0],[0,10]]),
    dict(outer=[[0,0],[10,0],[10,9],[0,9]]),
    dict(outer=[[0,0],{"via":[1,1],"to":[2,2]},[0,10]]),
    dict(outer=[[0,0],[10,0],[10,10],[0,10]],cutouts=[dict(center=[9,8],diameter=2)]),
    dict(outer=[[0,0],[10,0],[10,10],[0,10]],cutouts=[[[2,2],[4,4],[12,6]]]),
])
def test_invalid(shape):
    with pytest.raises(ValueError):
        Outline(shape,10,10)


def test_cutout_rejects_contact_or_bore():
    b = fixture()
    b["mounting_holes"] = [[0,1]]
    with pytest.raises(ValueError, match="Mounting hole"):
        for_board(b)
    b["mounting_holes"] = []
    b["interface"]["connectors"][0]["pad1_mm"] = [12.5,9]
    with pytest.raises(ValueError, match="cutout"):
        for_board(b)


@pytest.mark.parametrize("angle,order", [(0,[1,3,5,2,4,6]), (90,[2,4,6,1,3,5]),
                                          (180,[6,4,2,5,3,1]), (270,[5,3,1,6,4,2])])
def test_dual_physical_order(angle, order):
    from breakout_mixed import rows, pad_positions
    group=dict(ref="J1",family="header",pads=order,pad1_mm=[10,10],signals=list("abcdef"),
               row_spacing_mm=2.54,pitch_mm=2.54,angle=angle,direction=1 if angle<180 else -1)
    spec=dict(connectors=[group])
    assert [p.pad for p in rows(spec)[0]]==order
    points=pad_positions(group)
    assert len(set(points))==6
    assert points==sorted(points,key=lambda p:p if angle%180==0 else p[::-1])
    group["pads"]=list(range(1,7))
    with pytest.raises(ValueError,match="order"):
        rows(spec)


def test_local_dual_and_rear(tmp_path):
    from action_generate_breakout import BASE, ROOT
    from kicad_agents.component_candidates import candidates
    from kicad_agents.check_breakout_study import check_pad_map
    b=fixture()
    b["study_geometry"]={}
    part="electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin"
    rear="electronic_connector_header_2_54_mm_pitch_through_hole_4_pin"
    catalog=parts_path(ROOT)
    share=BASE/"share/kicad"
    if not (catalog/part).is_dir() or not (share/"3dmodels").is_dir():
        pytest.skip("Needs the local OOMP header catalogue and KiCad")
    info=dict(candidates(catalog,share,[part],6,2.54,2))[part]
    assert info["symbol"] and info["model"] and info["grid"]==(2,3)
    b["components"]=[dict(item="header",status="candidate",oomp=i) for i in (part,rear)]
    b["interface"]["connectors"]=[
        dict(ref="J1",family="header",id=part,pitch_mm=2.54,row_spacing_mm=2.54,angle=90,
             pad1_mm=[14.46,5.54],direction=1,pads=[2,4,6,1,3,5],signals=list("ABCDEF"),label_edge="top"),
        dict(ref="J2",family="header",id=rear,pitch_mm=2.54,angle=90,direction=1,face="rear",
             pad1_mm=[13.19,21],pads=[1,2,3,4],signals=["R2_1","R2_2","R2_3","R2_4"])]
    b["interface"]["pin_descriptions"].update({s:"Position "+s for s in "ABCDEF"})
    build(b,tmp_path,catalog,share)
    pcb=(tmp_path/"working.kicad_pcb").read_text()
    check_guide(ET.ElementTree(ET.fromstring(svg(b))),inventory(b))
    check_pad_map(pcb,inventory(b))
    check_layout(b,pcb)
    with pytest.raises(ValueError,match="rear header"):
        check_layout(b,pcb.replace('(layer "B.Cu")','(layer "F.Cu")'))
