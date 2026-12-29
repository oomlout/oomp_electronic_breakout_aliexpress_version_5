from itertools import combinations, pairwise
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
from breakout_leaders import route_bank


def check_path(path):
    for a,b in pairwise(path):
        x,y = abs(a[0]-b[0]), abs(a[1]-b[1])
        assert x+y > 0
        if x and y:
            assert x == pytest.approx(y)
            assert x <= 10.00001


@pytest.mark.parametrize("sign", [-1,1])
@pytest.mark.parametrize("xs", [[60,75,90,105,120,135], [12,20,28,36,44,52],
                                [160,172,184,196,208,220]])
def test_fanout_is_ordered_and_separates_overlapping_runs(sign,xs):
    pads = [(x, -sign*25) for x in xs]
    targets = [0,40,80,120,160,200]
    paths = route_bank(pads, targets, 0, sign)
    for p,pt,end in zip(paths,pads,targets):
        assert p[0] == pt and p[-1] == (end, sign*82)
        check_path(p)
    def side(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    for p,q in combinations(paths,2):
        for a,b in pairwise(p):
            for c,d in pairwise(q):
                assert not (side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0)


def test_aligned_and_short_shifts():
    straight, small = route_bank([(1,20),(7,20)],[1,9],10,-1)
    assert straight == [(1,20),(1,-72)]
    check_path(small)
    assert len(small) == 5
    with pytest.raises(ValueError):
        route_bank([(2,0),(5,0)],[9,7],10,1)


def test_catalogue_guides_preserve_labels_and_only_use_short_bevels():
    import yaml
    from breakout_pinout import inventory, svg, TEAL
    from kicad_agents.check_breakout_study import check_guide
    root = Path(__file__).resolve().parents[1]
    count = 0
    for source in sorted((root/"config/part_details").glob("*/working.yaml")):
        if b"interface:" not in source.read_bytes():
            continue
        board = dict(yaml.safe_load(source.read_bytes()), id=source.parent.name)
        if not board.get("interface", {}).get("pin_descriptions"):
            continue
        tree = ET.ElementTree(ET.fromstring(svg(board)))
        check_guide(tree, inventory(board))
        for node in tree.findall(".//{*}polyline"):
            if node.get("stroke") == TEAL:
                check_path([tuple(map(float,pt.split(","))) for pt in node.get("points").split()])
        count += 1
    assert count >= 5


@pytest.mark.parametrize("side", ["left","right"])
def test_long_row_reference_clears_vertical_outline(side):
    from breakout_pinout import svg
    signals = [f"S{i}" for i in range(7)]
    group = dict(ref="J1",family="contact_row",id="study_contact_row_7",
                 location_only=True, inventory_item="Header",location_basis="Test",
                 angle=90,direction=1,pads=list(range(1,8)),signals=signals,
                 pad1_mm=[1.5,2],pitch_mm=2.5,marker_mm=.7,ref_side=side)
    board = dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=18,
                 breakout_pcb_height=45,mounting_holes=[],interface=dict(
                     kind="mixed",orientation="Top",connectors=[group],
                     pin_descriptions={s:"Unverified" for s in signals}))
    root = ET.fromstring(svg(board))
    outline = root.find('.//{*}rect[@stroke-width="3"]')
    ref = next(t for t in root.findall(".//{*}text") if t.text=="J1")
    left = float(outline.get("x"))
    right = left+float(outline.get("width"))
    x = float(ref.get("x"))
    assert (x < left and ref.get("text-anchor")=="end") if side=="left" else (
        x > right and ref.get("text-anchor")=="start")


def test_tall_board_keeps_rotated_top_labels_below_orientation():
    from breakout_pinout import svg
    signals = [f"S{i}" for i in range(8)]
    group = dict(ref="J1",family="contact_row",id="study_contact_row_8",
                 location_only=True, inventory_item="Header",location_basis="Test",
                 angle=90,direction=1,pads=list(range(1,9)),signals=signals,
                 pad1_mm=[4,2],pitch_mm=2.5,marker_mm=.7,label_edge="top")
    board = dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=26,
                 breakout_pcb_height=45,mounting_holes=[],interface=dict(
                     kind="mixed",orientation="Test orientation",connectors=[group],
                     pin_descriptions={s:"Unverified" for s in signals}))
    root = ET.fromstring(svg(board))
    labels = root.findall(".//{*}text")
    caption = next(t for t in labels if t.text == "Test orientation")
    rotated = [t for t in labels if t.get("transform", "").startswith("rotate(-90")]
    assert len(rotated) == 8
    assert min(float(t.get("y")) for t in rotated) - 104 >= float(caption.get("y")) + 20
    frame = root.find('.//{*}rect[@stroke-width="3"]')
    assert float(frame.get("y")) + float(frame.get("height")) < 1040


def test_inline_reference_clears_bore_and_neighbour_names():
    from breakout_pinout import svg
    groups=[]
    descriptions={}
    for i,(x,y) in enumerate([(5,11),(11.5,19)],1):
        names=[f"A{i}",f"B{i}"]
        descriptions.update(dict.fromkeys(names,"Unknown"))
        groups.append(dict(ref=f"J{i}",family="contact_row",id="study_contact_row_2",
                     location_only=True,inventory_item="Test",location_basis="Test",angle=90,
                     direction=1,pads=[1,2],signals=names,pad1_mm=[x,y],pitch_mm=2.5,
                     marker_mm=.7,label_edge="inline"))
    board = dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=44,
                 breakout_pcb_height=24,mounting_holes=[[-20.5,0]],hole_diameter_mm=2,
                 interface=dict(kind="mixed",orientation="Top",connectors=groups,
                                pin_descriptions=descriptions))
    root=ET.fromstring(svg(board))
    refs={t.text:(float(t.get("x")),float(t.get("y"))) for t in root.findall(".//{*}text")
          if t.text in ("J1","J2")}
    assert refs["J1"][1] < 570
    assert refs["J2"][0] > 406+(14-22)*608/44


def test_indexed_key_shares_space_with_fine_pitch_tails_and_tabs():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups=[dict(ref="J1",family="contact_row",id="study_contact_row_4",
                 pad1_mm=[22,9],pitch_mm=1,angle=0,direction=1,face="rear",
                 location_only=True,inventory_item="Test",location_basis="Test",marker_mm=.6,
                 signals=["T1","T2","T3","T4"],pads=[1,2,3,4]),
            dict(ref="J2",family="solder_land",id="study_solder_land",pad1_mm=[3,3],
                 pitch_mm=2,angle=0,direction=1,face="rear",location_only=True,
                 size_mm=[3,2],outline="rect",signals=["SH"],pads=[1])]
    board=dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=25,
               breakout_pcb_height=23,interface=dict(kind="mixed",guide_layout="indexed_rows",
               orientation="Top",connectors=groups))
    tree=ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,inventory(board),board)
    circles=tree.findall(".//{*}circle")
    assert len(circles)==5
    assert float(circles[1].get("cy"))-float(circles[0].get("cy")) > 2*float(circles[0].get("r"))
    groups[-1]["location_only"]=False
    with pytest.raises(ValueError,match="surveyed rows"):
        svg(board)


@pytest.mark.parametrize("counts",[(8,4),(4,8),(8,5),(7,6)])
def test_indexed_key_uses_shallow_column_for_spare_width(counts):
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups=[dict(ref=f"J{i+1}", family="contact_row", id=f"study_contact_row_{n}",
                 pad1_mm=[2,3+6*i], pitch_mm=2, angle=90, direction=1, location_only=True,
                 inventory_item="Test", location_basis="Test", marker_mm=.7,
                 signals=[f"T{i}{j}" for j in range(n)], pads=list(range(1,n+1)))
            for i,n in enumerate(counts)]
    board=dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=20,
               breakout_pcb_height=13,interface=dict(kind="mixed",guide_layout="indexed_rows",
               orientation="Top",connectors=groups))
    if sum(counts)>12:
        with pytest.raises(ValueError, match="across both key columns"):
            svg(board)
        board["interface"]["key_columns"]=1
        tree=ET.ElementTree(ET.fromstring(svg(board)))
        check_guide(tree,inventory(board),board)
        keys=tree.findall('.//{*}g[@class="index-label"]')
        assert float(keys[0][0].get("y")) < float(keys[-1][0].get("y"))
        assert max(float(key[1].get("x")) for key in keys)<732
        return
    tree=ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,inventory(board),board)
    keys=tree.findall('.//{*}g[@class="index-label"]')
    xs=[float(key[1].get("x")) for key in keys]
    assert 125 < xs[0] and xs[-1] < 732
    assert min(b-a for a,b in zip(xs,xs[1:]))>=45


def test_compact_key_limits_and_projection():
    from breakout_pinout import indexed_frame
    scale,cy,extra=indexed_frame(68.58,53.34,8,key_columns=1,wide_outline=True,compact_key=True)
    assert scale*53.34==pytest.approx(520)
    assert cy-260==186 and extra==254
    for opts in [dict(key_columns=2),dict(split_faces=True),dict(single_table=True),dict(row_count=9)]:
        with pytest.raises(ValueError, match="Compact key"):
            indexed_frame(68.58,53.34,**(dict(row_count=8,key_columns=1,compact_key=True)|opts))


@pytest.mark.parametrize("compact", [False, True])
def test_wrapped_index_keeps_long_physical_rows_and_order(compact):
    from breakout_pinout import inventory, svg, wrapped_key
    from kicad_agents.check_breakout_study import check_guide
    groups=[dict(ref=f"J{i+1}", family="contact_row", id=f"study_contact_row_{n}",
                 pad1_mm=[2,2+i*5], pitch_mm=2.54, angle=90, direction=1, location_only=True,
                 inventory_item="Test", location_basis="Test", marker_mm=.7,
                 signals=[f"T{i}{j}" for j in range(n)], pads=list(range(1,n+1)))
            for i,n in enumerate((20,20,3,2,2))]
    board=dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=52,
               breakout_pcb_height=24,interface=dict(kind="mixed",guide_layout="indexed_rows",
               orientation="Top",connectors=groups,key_columns=1,key_wrap=10,compact_key=compact))
    pins=inventory(board)
    tree=ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,pins,board)
    keys=tree.findall('.//{*}g[@class="index-label"]')
    assert len(keys)==47 and keys[10].get("data-ref")=="J1.11"
    assert float(keys[9][0].get("y")) < float(keys[10][0].get("y"))
    assert keys[-1][0].get("y")==keys[-7][0].get("y")
    assert inventory(board)==pins
    with pytest.raises(ValueError,match="nine lines"):
        wrapped_key([list(range(20))]*5,10)
    with pytest.raises(ValueError,match="wrap width"):
        wrapped_key([[1,2]],13)


def test_indexed_faces_keep_coincident_contacts_on_separate_outlines():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups=[dict(ref=f"J{i}",family="contact_row",id="study_contact_row_2",
                 face=face,pad1_mm=[2,3],pitch_mm=2.54,angle=90,direction=1,
                 location_only=True,inventory_item="Test",location_basis="Test",marker_mm=.7,
                 signals=[f"T{i}1",f"T{i}2"],pads=[1,2])
            for i,face in enumerate(("front","rear"),1)]
    board=dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=15,
               breakout_pcb_height=28,interface=dict(kind="mixed",guide_layout="indexed_rows",
               orientation="Top",connectors=groups,split_faces=True))
    tree=ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,inventory(board),board)
    circles=tree.findall('.//{*}circle')
    assert float(circles[2].get("cx"))-float(circles[0].get("cx"))==pytest.approx(334)
    circles[2].set("cx",circles[0].get("cx"))
    with pytest.raises(ValueError,match="outline position"):
        check_guide(tree,inventory(board),board)
    groups[1]["face"]="front"
    with pytest.raises(ValueError,match="both front and rear"):
        svg(board)


def test_wide_indexed_outline_preserves_fine_pitch_and_table_clearance():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups = [dict(ref=f"J{i+1}", family="contact_row", id="study_contact_row_2",
                   location_only=True, inventory_item="Test", location_basis="Test",
                   pad1_mm=[2+1.8*i, 3], pitch_mm=.5, angle=0, direction=1,
                   marker_mm=.3, signals=[f"T{i}A", f"T{i}B"], pads=[1,2])
              for i in range(11)]
    board = dict(id="electronic_breakout_test", title="Test", breakout_pcb_width=23,
                 breakout_pcb_height=11.5, interface=dict(kind="mixed", guide_layout="indexed_rows",
                 orientation="Top", connectors=groups))
    with pytest.raises(ValueError, match="needs more print clearance"):
        svg(board)
    board["interface"]["wide_outline"] = True
    tree = ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree, inventory(board), board)
    outline = tree.findall(".//{*}rect")[1]
    assert float(outline.get("x"))+float(outline.get("width")) < 760
    assert all(float(c.get("r")) >= 6.3 for c in tree.findall(".//{*}circle"))


def test_indexed_rows_match_geometry_names_and_both_columns():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups,descriptions=[],{}
    for i in range(16):
        signals=[f"S{i}_{j}" for j in range(4)]
        groups.append(dict(ref=f"J{i+1}",family="contact_row",id="study_contact_row_4",
                     pad1_mm=[4+13*(i%4),4+4*(i//4)],pitch_mm=2.5,angle=90,direction=1,
                     location_only=True,inventory_item="Test",location_basis="Test",marker_mm=.6,
                     signals=signals,pads=[1,2,3,4]))
        descriptions.update({s:"Channel "+s for s in signals})
    board=dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=54,
               breakout_pcb_height=20,interface=dict(kind="mixed",guide_layout="indexed_rows",
               orientation="Top",connectors=groups,pin_descriptions=descriptions))
    pins=inventory(board)
    tree=ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,pins,board)
    key=tree.findall('.//{*}g[@class="index-label"]')[-1]
    for cell in [key[1],tree.findall('.//{*}text[@x="1377"]')[-1]]:
        saved=cell.text
        cell.text="wrong"
        with pytest.raises(ValueError):
            check_guide(tree,pins,board)
        cell.text=saved
    tree.find('.//{*}circle').set("cx","300")
    with pytest.raises(ValueError, match="outline position"):
        check_guide(tree,pins,board)
    groups[-1]["pad1_mm"]=groups[0]["pad1_mm"]
    with pytest.raises(ValueError,match="clearance"):
        svg(board)


def test_verified_reprint_permits_only_moved_bore_identifiers(tmp_path,monkeypatch):
    import action_generate_breakout as make
    before='<svg xmlns="http://www.w3.org/2000/svg"><circle cx="4" cy="1" r="1"/><text x="3" y="2" transform="rotate(0 3 2)">H1</text><text x="2">H1 X 4 Y 1</text></svg>'
    after=before.replace('x="3"','x="7"').replace('rotate(0 3 2)','rotate(0 7 2)')
    (tmp_path/"dimensions.svg").write_text(before)
    exports=[]
    monkeypatch.setattr(make,"drawings",lambda b,p,changes:exports.extend(changes))
    monkeypatch.setattr(make,"dimension_diagrams",lambda b:[("standalone","dimensions",b)])
    make.reprint_moved_labels(after,tmp_path)
    assert exports==[("standalone","dimensions",after)]
    for bad in (after.replace('r="1"','r="2"'),after.replace('cx="4"','cx="5"'),
                after.replace('H1 X 4','H1 X 5'),after.replace('>H1<','>H2<'),
                after.replace('rotate(0','rotate(5')):
        with pytest.raises(ValueError,match="full single-board"):
            make.reprint_moved_labels(bad,tmp_path)
    assert len(exports)==1


def test_reprint_rejects_worksheet_and_changed_cad(tmp_path, monkeypatch):
    import json
    import action_generate_breakout as make
    monkeypatch.setattr(make, "ROOT", tmp_path)
    part = "electronic_breakout_test"
    source = tmp_path/"working.yaml"
    source.write_bytes(b"title: Test\n")
    with pytest.raises(ValueError, match="complete interface"):
        make.refresh_presentation(part, {}, source)
    folder = tmp_path/"parts"/part/"oomp_normalized"
    folder.mkdir(parents=True)
    (folder/"generated.json").write_text(json.dumps({"files":{"board.step":"old"}}))
    (folder/"board.step").write_bytes(b"changed")
    (folder.parent/"working.yaml").write_bytes(source.read_bytes())
    monkeypatch.setattr(make, "study_gaps", lambda _: [])
    monkeypatch.setattr(make, "verify", lambda *args: None)
    with pytest.raises(ValueError, match="changed file"):
        make.refresh_presentation(part, {"title":"Test"}, source)
    assert (folder/"board.step").read_bytes() == b"changed"


def test_indexed_array_with_single_table():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups = []
    names = {}
    for i,x in enumerate([1.2,30,33,62,65,94,97,126.5], 1):
        signals = [f"P{i}_{j}" for j in range(5)]
        groups.append(dict(ref=f"J{i}",family="contact_row",id="study_contact_row_5",
            pad1_mm=[x,11],pitch_mm=2.54,angle=0,direction=1,location_only=True,
            inventory_item="Test",location_basis="Test",marker_mm=1,
            signals=signals,pads=[1,2,3,4,5]))
        names.update({s:"Contact "+s for s in signals})
    board = dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=128,
                 breakout_pcb_height=32,interface=dict(kind="mixed",guide_layout="indexed_rows",
                 single_table=True,orientation="Top",connectors=groups,pin_descriptions=names))
    tree = ET.ElementTree(ET.fromstring(svg(board)))
    pins = inventory(board)
    check_guide(tree,pins,board)
    assert len(pins)==40
    tree.findall('.//{*}text[@x="1330"]')[-1].text = "wrong"
    with pytest.raises(ValueError):
        check_guide(tree,pins,board)


def test_detail_keeps_physical_positions_and_checks_both_print_scales():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups = []
    desc = {}
    for ref,x,y,n,angle,pitch in [
            ("J1",1.1,1.1,19,0,2.54), ("J2",26.5,1.1,19,0,2.54),
            ("J3",11,40,2,90,.8), ("J4",12.5,40,8,90,.5), ("J5",16.7,40,2,90,.8)]:
        signals = [f"{ref}_{i}" for i in range(n)]
        groups.append(dict(ref=ref,family="contact_row",id=f"study_contact_row_{n}",
            pad1_mm=[x,y],pitch_mm=pitch,angle=angle,direction=1,location_only=True,
            inventory_item="Contact",location_basis="Test",marker_mm=.25,
            signals=signals,pads=list(range(1,n+1))))
        desc.update({s:"Test contact" for s in signals})
    spec = dict(kind="mixed",guide_layout="indexed_rows",orientation="Top",connectors=groups,
                key_columns=1,key_wrap=12,detail_title="Tail positions",detail_refs=["J3","J4","J5"],
                pin_descriptions=desc)
    board = dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=27.6,
                 breakout_pcb_height=48,interface=spec)
    pins = inventory(board)
    data = svg(board)
    tree = ET.ElementTree(ET.fromstring(data))
    check_guide(tree,pins,board)
    assert len(tree.findall('.//{*}circle[@class="detail-point"]')) == 12
    for pattern,attr in [('.//{*}circle[@class="detail-point"]','cx'),
                         ('.//{*}circle[@fill="white"]','cy')]:
        tree = ET.ElementTree(ET.fromstring(data))
        tree.findall(pattern)[-1].set(attr,'0')
        with pytest.raises(ValueError,match='position'):
            check_guide(tree,pins,board)
    tree = ET.ElementTree(ET.fromstring(data))
    tree.findall('.//{*}g[@class="index-label"]')[-1][1].text = 'wrong'
    with pytest.raises(ValueError,match="key"):
        check_guide(tree,pins,board)
    spec["detail_refs"].reverse()
    with pytest.raises(ValueError,match="in order"):
        svg(board)


def test_adjacent_link_and_port_details_leave_top_outline_clear():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups=[]
    for i,(x,y,n,angle,pitch) in enumerate([(1.5,3.5,12,0,2.54),(16.5,3.5,12,0,2.54),
                                           (1,1,2,90,.85),(7,4.6,8,90,.4)],1):
        groups.append(dict(ref=f"J{i}",family="contact_row",id=f"study_contact_row_{n}",
                           signals=[f"T{i}{j}" for j in range(n)],pads=list(range(1,n+1)),
                           location_only=True,location_basis="Test",inventory_item="Port",marker_mm=.23,
                           pitch_mm=pitch,direction=1,pad1_mm=[x,y],angle=angle))
    spec=dict(kind="mixed",guide_layout="indexed_rows",orientation="Top",connectors=groups,
              key_columns=1,key_wrap=12,detail_title="Link and USB",detail_refs=["J3"],
              second_detail_refs=["J4"],adjacent_details=True)
    board=dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=18,
               breakout_pcb_height=33,interface=spec)
    tree=ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,inventory(board),board)
    assert len(tree.findall('.//{*}circle[@class="detail-point"]'))==10
    assert min(float(t.get("y")) for t in tree.findall(".//{*}text") if t.text=="A")<188
    spec["adjacent_details"]=False
    with pytest.raises(ValueError,match="own bank"):
        svg(board)
    spec.update(adjacent_details=True,detail_refs=["J2"])
    with pytest.raises(ValueError,match="intervening"):
        svg(board)


def test_two_usb_details_keep_independent_rows_and_candidate_headers():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups = []
    descriptions = {}
    for j,origin in enumerate([5.2,16.2]):
        for index,(x,count) in enumerate([(1.27+25.4*j,22),(origin,2),(origin+1.6,8),(origin+5.8,2)]):
            ref = "J"+str(1+j if not index else 2+index+3*j)
            signals = [f"{ref}_{i}" for i in range(count)]
            group = dict(ref=ref,pad1_mm=[x,50 if index else 1.905],angle=90 if index else 0,
                         signals=signals,pads=list(range(1,count+1)),direction=1)
            if index:
                group.update(family="contact_row",id=f"study_contact_row_{count}",location_only=True,
                             pitch_mm=.5 if count==8 else .8,marker_mm=.25,inventory_item="Socket",
                             location_basis="Test")
            else:
                group.update(family="header",id="test_header",pads_only=True,pitch_mm=2.54)
            groups.append(group)
            descriptions.update({signal:"Test contact" for signal in signals})
    spec = dict(kind="mixed",guide_layout="indexed_rows",orientation="Top",connectors=groups,
                key_columns=1,key_wrap=12,detail_title="Tails",detail_refs=["J3","J4","J5"],
                second_detail_refs=["J6","J7","J8"],pin_descriptions=descriptions)
    board = dict(id="electronic_breakout_test",title="Test",breakout_pcb_width=27.94,
                 breakout_pcb_height=57.15,interface=spec)
    pins = inventory(board)
    tree = ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,pins,board)
    assert len(pins)==68
    assert len(tree.findall('.//{*}circle[@class="detail-point"]'))==24
    groups[-1]["pad1_mm"][1] += .1
    with pytest.raises(ValueError,match="horizontal"):
        svg(board)
    groups[-1]["pad1_mm"][1] -= .1
    groups[0]["pads_only"] = False
    with pytest.raises(ValueError,match="Indexed"):
        svg(board)


def test_vertical_detail_pair_on_board_with_rear_strip():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups = []
    desc = {}
    for num, (xy, count, step) in enumerate([([7, 78], 12, 2.54), ([17, 27], 7, 2.5),
                                             ([17, 44], 3, 1.25), ([24, 60], 2, 1.1)], 1):
        signals = [f"P{num}{i}" for i in range(count)]
        g = dict(ref=f"J{num}", pad1_mm=xy, signals=signals, direction=1, face="rear",
                 pads=list(range(1,count+1)), pitch_mm=step)
        if num == 1:
            g.update(family="header", id="electronic_connector_header_2_54_mm_pitch_through_hole_12_pin",
                     angle=90)
        else:
            g.update(family="contact_row", angle=0, location_only=True, id=f"study_contact_row_{count}",
                     inventory_item="Socket", location_basis="Test", marker_mm=.5)
        groups.append(g)
        desc.update({s:"Test contact" for s in signals})
    spec = dict(kind="mixed", guide_layout="indexed_rows", orientation="Top", connectors=groups,
                key_columns=1, key_wrap=10, detail_title="Tails", detail_refs=["J2","J3"],
                second_detail_refs=["J4"], vertical_details=True, pin_descriptions=desc)
    board = dict(id="electronic_breakout_test", title="Test", breakout_pcb_width=45,
                 breakout_pcb_height=80, interface=spec)
    tree = ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree,inventory(board),board)
    dots = tree.findall('.//{*}circle[@class="detail-point"]')
    assert len(dots) == 12
    dots[-1].set("cy", "0")
    with pytest.raises(ValueError):
        check_guide(tree,inventory(board),board)
    groups[2]["pad1_mm"][0] += .2
    with pytest.raises(ValueError, match="one column"):
        svg(board)
    groups[2]["pad1_mm"][0] -= .2
    groups[0]["id"] += "_different"
    with pytest.raises(ValueError, match="Indexed"):
        svg(board)


def test_landscape_details_follow_card_then_usb_tails():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide
    groups, desc = [], {}
    for i, (xy, count, step, angle) in enumerate(
            [([53, 42], 4, 1.25, 90), ([28, 34], 9, 1.075, 90), ([6, 30], 5, .66, 0)], 1):
        signals = [f"P{i}{j}" for j in range(count)]
        groups.append(dict(ref=f"J{i}", pad1_mm=xy, signals=signals, direction=1, face="front",
                           pads=list(range(1, count+1)), pitch_mm=step, family="contact_row",
                           angle=angle, location_only=True, id=f"study_contact_row_{count}",
                           inventory_item="Socket", location_basis="Test", marker_mm=.35))
        desc.update({s: "Test contact" for s in signals})
    spec = dict(kind="mixed", guide_layout="indexed_rows", orientation="Top", connectors=groups,
                key_columns=1, key_wrap=11, detail_title="Tails", detail_refs=["J2"],
                second_detail_refs=["J3"], landscape_details=True, single_table=True,
                pin_descriptions=desc)
    board = dict(id="electronic_breakout_test", title="Test", breakout_pcb_width=80,
                 breakout_pcb_height=48, interface=spec)
    tree = ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree, inventory(board), board)
    dots = tree.findall('.//{*}circle[@class="detail-point"]')
    assert len(dots) == 14
    dots[9].set("cy", dots[10].get("cy"))
    with pytest.raises(ValueError):
        check_guide(tree, inventory(board), board)
    spec["detail_refs"] = ["J1"]
    with pytest.raises(ValueError, match="last two"):
        svg(board)
    spec["detail_refs"] = ["J2"]
    groups[2]["angle"] = 90
    with pytest.raises(ValueError, match="horizontal then one vertical"):
        svg(board)


def test_landscape_details_preserve_two_banks_of_split_pads():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide

    groups, desc = [], {}
    for i, (xy, count, pitch) in enumerate([
            ([10, 3], 16, 2.54), ([8.7, 52], 2, .88), ([8, 54], 2, .88),
            ([15, 16], 3, 2.4), ([15, 17.5], 3, 2.4)], 1):
        signals = [f"P{i}{j}" for j in range(count)]
        groups.append(dict(ref=f"J{i}", pad1_mm=xy, signals=signals, direction=1,
                           face="rear" if i > 1 else "front", angle=90,
                           pads=list(range(1, count+1)), pitch_mm=pitch, family="contact_row",
                           location_only=True, id=f"study_contact_row_{count}",
                           inventory_item="Link", location_basis="Test", marker_mm=.5))
        desc.update({s: "Test contact" for s in signals})
    spec = dict(kind="mixed", guide_layout="indexed_rows", orientation="Top", connectors=groups,
                key_columns=1, key_wrap=11, detail_title="Links", detail_refs=["J2","J3"],
                second_detail_refs=["J4","J5"], landscape_details=True, single_table=True,
                pin_descriptions=desc)
    board = dict(id="electronic_breakout_test", title="Test", breakout_pcb_width=98,
                 breakout_pcb_height=60, interface=spec)
    tree = ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree, inventory(board), board)
    dots = tree.findall('.//{*}circle[@class="detail-point"]')
    assert len(dots) == 10
    assert float(dots[2].get("cx")) < float(dots[0].get("cx"))
    groups[2]["pad1_mm"][1] = 49
    with pytest.raises(ValueError, match="top to bottom"):
        svg(board)
    groups[2]["pad1_mm"][1] = 54
    groups[4]["angle"] = 0
    with pytest.raises(ValueError, match="horizontal rows"):
        svg(board)


def test_side_detail_keeps_flex_order_beside_two_tables():
    from breakout_pinout import inventory, svg
    from kicad_agents.check_breakout_study import check_guide

    groups, desc = [], {}
    for i, (xy, count, pitch) in enumerate([
            ([8.65, 24.76], 20, 2.54), ([8.65, 27.3], 20, 2.54),
            ([25, 8], 8, 2), ([12, 4], 3, 1.69), ([2.45, 9.16], 24, .5)], 1):
        signals = [f"P{i}{j}" for j in range(count)]
        groups.append(dict(ref=f"J{i}", pad1_mm=xy, signals=signals, direction=1,
                           face="front", angle=0 if i == 5 else 90,
                           pads=list(range(1, count+1)), pitch_mm=pitch, family="contact_row",
                           location_only=True, id=f"study_contact_row_{count}",
                           inventory_item="Contact", location_basis="Test", marker_mm=.3))
        desc.update({s: "Test contact" for s in signals})
    spec = dict(kind="mixed", guide_layout="indexed_rows", orientation="Top", connectors=groups,
                key_columns=1, key_wrap=12, detail_title="Flex", detail_refs=["J5"],
                side_detail=True, pin_descriptions=desc)
    board = dict(id="electronic_breakout_test", title="Test", breakout_pcb_width=65,
                 breakout_pcb_height=30.2, interface=spec)
    tree = ET.ElementTree(ET.fromstring(svg(board)))
    check_guide(tree, inventory(board), board)
    dots = tree.findall('.//{*}circle[@class="detail-point"]')
    assert len(dots) == 24
    dots[-1].set("cy", dots[0].get("cy"))
    with pytest.raises(ValueError, match="locator"):
        check_guide(tree, inventory(board), board)
    groups[-1]["angle"] = 90
    with pytest.raises(ValueError, match="one column"):
        svg(board)
    spec["detail_refs"] = ["J4"]
    with pytest.raises(ValueError, match="final row"):
        svg(board)


def test_matrix_windows_fit_their_body():
    from breakout_envelopes import matrix_windows
    group = dict(rows=8, columns=8, pitch_mm=4, diameter_mm=3, relief_mm=.1,
                 bodies=["A"],colour="ivory")
    spec = dict(boxes=[["A","charcoal",16,16,3,32,32,8]],matrix_windows=[group])
    windows = list(matrix_windows(spec))
    assert len(windows)==64 and windows[0][2:5]==(2,2,11)
    assert windows[-1][2:5]==(30,30,11)
    group["columns"] = 9
    with pytest.raises(ValueError, match="outside"):
        list(matrix_windows(spec))
