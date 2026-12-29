from copy import deepcopy
from xml.etree import ElementTree
import pytest

from action_generate_breakout import dimension_diagrams
from breakout_checks import provisional_label
from breakout_pinout import svg
from kicad_agents.photo_measure import check_board


def footprint(root, name, pitch, count):
    folder = root / name / "data/kicad/machine_solder"
    folder.mkdir(parents=True)
    pads = [f'(pad "{i+1}" thru_hole circle (at 0 {pitch*i}))' for i in range(count)]
    (folder / (name + ".kicad_mod")).write_text("(footprint " + " ".join(pads) + ")")
    return dict(oomp=name, pitch_mm=pitch)


@pytest.fixture
def board(tmp_path, monkeypatch):
    monkeypatch.setenv("OOMP_ELECTRONIC_PARTS", str(tmp_path))
    candidate = footprint(tmp_path, "electronic_connector_header_synthetic", 2.54, 3)
    terminal = footprint(tmp_path, "electronic_connector_terminal_block_synthetic", 3.5, 2)
    names = ["J1.1", "J2.1", "J3.1", "J4.1", "J5.1"]
    candidate.update(basis="Photos of a three-pin strip", limits="Pitch unmeasured",
                     cross_check=dict(terminal, points=names[3:]))
    pixels = [[100,500],[227,500],[354,500],[150,100],[325,100]]
    front = dict(face="front", image="A", source="Selected photo", option="Red",
                 straight_on=True, axis="x", pitch_points=names[:3], error_px=2,
                 corners_px=[[0,0],[500,0],[500,600],[0,600]],
                 points_px=dict(zip(names,pixels)))
    rear = dict(front, face="rear", image="B",
                points_px={n:[500-x,y] for n,(x,y) in zip(names,pixels)})
    connectors = [dict(ref=f"J{i}",family="solder_land",id="study_solder_land",
                       angle=0,direction=1,pads=[1],pitch_mm=1.5,location_only=True,
                       outline="circle",size_mm=[1,1],signals=[f"P{i}"],pad1_mm=[x/50,y/50])
                  for i,(x,y) in enumerate(pixels,1)]
    return dict(id="electronic_breakout_synthetic_aliexpress", title="Sample board",
                photo_metrology=dict(provisional=candidate, views=[front,rear]),
                study_review=dict(option="Red"), breakout_pcb_width=10, breakout_pcb_height=12,
                mounting_holes=[], thickness_mm=1.6, corner_radius_mm=0,
                interface=dict(kind="mixed", connectors=connectors,
                               pin_descriptions={f"P{i}":"Unverified position" for i in range(1,6)}))


def test_dip4_reference_validates_package_and_all_other_centres(board,tmp_path):
    name = "electronic_ic_test_dip_4_synthetic"
    path = tmp_path/name/"data/kicad/machine_solder"
    path.mkdir(parents=True)
    shape = [(0,0),(0,2.54),(7.62,2.54),(7.62,0)]
    pads = ' '.join(f'(pad "{i}" thru_hole oval (at {x} {y}))'
                    for i,(x,y) in enumerate(shape,1))
    (path/(name+'.kicad_mod')).write_text(f"(footprint {pads})")
    reference = dict(oomp=name,pitch_mm=2.54,dip4_span_mm=7.62,basis="Package",limits="Unknown")
    front = board["photo_metrology"]["views"][0]
    data = dict(views=[front],provisional=reference)
    for field in ("pitch_points","axis","corners_px"):
        del front[field]
    front.update(bounds_px=[0,0,500,600],dip4_groups=[])
    for j,top in enumerate((50,310)):
        names = [f"U{j}.{i}" for i in range(1,5)]
        front["dip4_groups"].append(names)
        for key,(x,y) in zip(names,shape):
            front["points_px"][key]=[50+50*x,top+50*y]
    board["photo_metrology"] = data
    result, = check_board(board)
    assert result["size_mm"] == pytest.approx([10,12])
    assert "7.62 mm DIP span assumed" in provisional_label(board)
    for invalid in (dict(dip4_groups=front["dip4_groups"][:1]),
                    dict(points_px=dict(front["points_px"],**{"U1.4":[400,310]})),
                    dict(points_px={k:v for k,v in front["points_px"].items() if k!="J1.1"}),
                    dict(points_px=dict(front["points_px"],**{"J2.1":[50,310]})),
                    dict(face="rear"),dict(plane={}),dict(size_mm=[10,12])):
        data["views"]=[dict(front,**invalid)]
        with pytest.raises(ValueError):
            check_board(board)
    data["views"]=[front]
    reference["dip4_span_mm"]=10.16
    with pytest.raises(ValueError,match="footprint"):
        check_board(board)


def test_matching_faces_and_secondary_connector(board):
    original = deepcopy(board)
    a,b = check_board(board)
    assert a["points_mm"] == b["points_mm"]
    assert a["size_mm"] == [10,12]
    assert b["calibration"]["check_span_mm"] == 3.5
    assert a["calibration"]["provisional"] and board == original


@pytest.mark.parametrize("case", ["bad_pitch","wrong_count","skew","wrong_face","wrong_option",
                                  "wrong_spacing","unknown_reference","missing_bore","copper",
                                  "gap","two_only","unmarked","missing_basis","overlap","moved"])
def test_unreliable_estimate_is_rejected(board, case):
    data = board["photo_metrology"]
    ref = data["provisional"]
    view, rear = data["views"]
    if case == "bad_pitch":
        ref["pitch_mm"] = 2
    if case == "wrong_count":
        view["pitch_points"] = list(view["points_px"])
    if case == "skew":
        view["points_px"]["J2.1"][1] += 8
    if case == "wrong_face":
        rear["face"] = "front"
    if case == "wrong_option":
        board["study_review"]["option"] = "Blue"
    if case == "wrong_spacing":
        view["points_px"]["J5.1"][0] += 40
    if case == "unknown_reference":
        ref["oomp"] = "electronic_connector_missing"
    if case == "missing_bore":
        board["mounting_holes"] = [[-3,2]]
    if case == "copper":
        board["interface"]["connectors"][0]["location_only"] = False
    if case == "gap":
        view["points_px"]["J2.1"][0] += 8
    if case == "two_only":
        ref.update(ref.pop("cross_check"))
        view["pitch_points"] = ref["points"]
    if case == "unmarked":
        del data["provisional"]
    if case == "missing_basis":
        ref["basis"] = " "
    if case == "overlap":
        ref["cross_check"]["points"] = ["J1.1","J5.1"]
    if case == "moved":
        board["interface"]["connectors"][0]["pad1_mm"] = [4,4]
    with pytest.raises(ValueError):
        check_board(board)


def test_warning_is_printed_on_all_diagrams(board):
    warning = provisional_label(board)
    drawings = [svg(board)] + [s for _,_,s in dimension_diagrams(board)]
    assert len(drawings) == 3
    for drawing in drawings:
        labels = ElementTree.fromstring(drawing).findall(".//{*}text")
        assert any(warning in (t.text or "") for t in labels)
    assert not provisional_label({})


def test_other_sources_compare_without_refitting(board):
    data = board["photo_metrology"]
    before = check_board(board)
    other = dict(source="Supplied drawing", independent=True, option="Red",
                 span=["J1.1","J3.1"], mm=5.1, error_mm=.1)
    data["corroboration"] = [other, dict(other, span="height", mm=12.1, independent=False)]
    for report, original in zip(check_board(board),before):
        checks = report.pop("corroboration")
        assert report == original
        assert checks[0]["difference_mm"] == pytest.approx(-.02)
        assert not checks[1]["independent"]
    for change in (dict(mm=6),dict(option="Other"),dict(source=""),dict(independent=None),
                   dict(span=["H1","H2"]),dict(span=["J1.1","J1.1"])):
        data["corroboration"] = [dict(other,**change)]
        with pytest.raises(ValueError):
            check_board(board)


def test_vertical_reference_moves_without_changing_contacts(board):
    group = dict(ref="J1", family="contact_row", id="study_contact_row_3",
                 angle=0, direction=1, pads=[1,2,3], pitch_mm=2.54,
                 signals=["P1","P2","P3"], label_edge="left", location_only=True,
                 marker_mm=1.2, face="front", pad1_mm=[2,2])
    board["interface"]["connectors"] = [group]

    def drawing():
        root = ElementTree.fromstring(svg(board))
        label, = [e for e in root.findall(".//{*}text") if e.text == "J1"]
        return float(label.attrib.pop("y")), ElementTree.tostring(root)

    middle, original = drawing()
    group["ref_pin"] = 1
    top, moved = drawing()
    assert top < middle and moved == original
    for invalid in (True, 0, 4, 1.5):
        group["ref_pin"] = invalid
        with pytest.raises(ValueError, match="ref_pin"):
            svg(board)


def test_provisional_row_on_vertical_edge(board):
    data = board["photo_metrology"]
    view = data["views"][0]
    view["points_px"] = {key:[y,x] for key,(x,y) in view["points_px"].items()}
    view.update(axis="y",bounds_px=[0,0,600,500])
    view.pop("corners_px")
    data["views"] = [view]
    from kicad_agents.photo_measure import measure
    report, = measure(data)
    assert report["size_mm"] == [12,10]
    assert report["points_mm"]["J3.1"] == (10,7.08)


def test_oblique_disk_with_rear_reflection(board):
    from math import cos, sin, radians
    from kicad_agents.photo_measure import measure
    data = board["photo_metrology"]
    del data["provisional"]["cross_check"]
    data["views"] = []
    for sign in (1,-1):
        def image(x,y):
            y *= sign
            return [300+(30*x+3*y)/(1+.018*y), 250+(3*x+23*y)/(1+.018*y)]
        rim = [image(7*cos(radians(i)),7*sin(radians(i))) for i in range(10,360,20)]
        names = [f"J{i}.1" for i in range(1,7)]
        pts = dict(zip(names,[image(x,y) for y in (-4,4) for x in (-2.54,0,2.54)]))
        pts.update(l=image(-6.8,0),r=image(6.8,0),t=image(1,-6.9),b=image(1,6.9),dot=image(3,2))
        disk = dict(rows=[names[:3], names[3:]], rim_px=rim, extrema=list("ltrb"))
        if sign < 0:
            disk.update(reflect="y", extrema=list("lbrt"))
        data["views"].append(dict(image=str(sign),option="Red",source="synthetic",
                                  face="front" if sign>0 else "rear",disk=disk,
                                  points_px=pts,error_px=1))
    for report in measure(data):
        assert report["size_mm"] == pytest.approx([13.6,13.8])
        assert report["calibration"]["row_span_mm"] == pytest.approx(8)
        assert report["points_mm"]["dot"] == pytest.approx([9.8,8.9])
    rear = data["views"][1]
    for bad in [dict(disk=dict(disk, reflect="x")),dict(disk=dict(disk,rim_px=rim[:12])),
                dict(disk=dict(disk,rim_px=rim+[image(0,0)])),dict(straight_on=True),
                dict(points_px=dict(pts, **{"J5.1":image(.5,4)}))]:
        with pytest.raises(ValueError):
            measure(dict(data,views=[data["views"][0],dict(rear,**bad)]))


def test_land_inventory_for_plan_and_build(board):
    from breakout_mixed import check_land_inventory
    groups = board["interface"]["connectors"]
    board["components"] = [dict(item="Contact rings",status="unmatched")]
    with pytest.raises(ValueError, match="Solder lands"):
        check_land_inventory(board,groups)
    board["components"][0]["item"] = "Solder lands"
    with pytest.raises(ValueError, match="land_location_note"):
        check_land_inventory(board,groups)
    board["interface"]["land_location_note"] = "Drawing locations only"
    check_land_inventory(board,groups)


def test_transfer_between_matching_bare_bounds(board):
    data = board["photo_metrology"]
    del data["provisional"]["cross_check"]
    front,rear = data["views"]
    # The pitch can be read only on the rear, the top pair only on the front.
    for k in ["J4.1","J5.1"]:
        del rear["points_px"][k]
    for k in ["pitch_points","axis","corners_px"]:
        del front[k]
    front["points_px"] = {"J4.1":[300,200],"J5.1":[650,200]}
    for name,x,y in (("tab",100,110),("step",425,525),("turn",75,525)):
        rear["points_px"][name] = [500-x,y]
        front["points_px"][name] = [x*2,y*2]
    pairing = dict(image="B",checks=["tab","step","turn"],max_error_mm=.1)
    front.update(bounds_px=[0,0,1000,1200],paired_bounds=pairing)
    data["views"] = [rear,front]
    a,b = check_board(board)
    assert b["size_mm"] == a["size_mm"] == [10,12]
    assert b["points_mm"]["J4.1"] == pytest.approx([3,2])
    assert b["calibration"]["transferred_from"] == "B"
    for bad in (dict(paired_bounds=dict(pairing,image="unknown")),dict(face="rear"),
                dict(bounds_px=[0,0,1000,1100]),dict(pitch_points=["tab","step","turn"]),
                dict(paired_bounds=dict(pairing,checks=["step","turn"])),
                dict(points_px=dict(front["points_px"],tab=[250,220]))):
        data["views"] = [rear,dict(front,**bad)]
        with pytest.raises(ValueError):
            check_board(board)


@pytest.mark.parametrize("reflection",["x","y"])
def test_rear_pitch_with_front_aspect_and_reserved_bores(board,reflection):
    data = board["photo_metrology"]
    del data["provisional"]["cross_check"]
    front,rear = data["views"]
    front["points_px"].update(H1=[80,50],H2=[430,65],H3=[430,550],H4=[70,550])
    def project(x,y):
        return [(x+.12*y)/(1+y/4000),y/(1+y/4000)]
    for key in ["corners_px","straight_on"]:
        del rear[key]
    rear["points_px"] = {k:project(500-x,y) if reflection=="x" else project(x,600-y)
                         for k,(x,y) in front["points_px"].items()}
    bores = {k:[x-18,y-18,x+18,y+18] for k,(x,y) in front["points_px"].items() if k.startswith("H")}
    aspect = dict(image="A",option="Red",straight_on=True,error_px=2,
                  bounds_px=[0,0,500,600],bores_px=bores)
    fit = dict(front=aspect,reflect=reflection,max_error_mm=.2,
               corners_px=[project(x,y) for x,y in front["corners_px"]])
    data["views"] = [dict(rear,aspect_pair=fit)]
    result, = check_board(board)
    assert result["size_mm"]==pytest.approx([10,12])
    assert result["points_mm"]["J1.1"]==pytest.approx([2,10])
    assert result["calibration"]["inner_spans_mm"]["H1"]==pytest.approx([.72,.72])
    for bad in (dict(reflect="y" if reflection=="x" else "x"),
                dict(front=dict(aspect,option="Other")),
                dict(front=dict(aspect,bores_px=dict(bores,H1=[60,30,110,55]))),
                dict(front=dict(aspect,bores_px=dict(bores,H1=[88,32,124,68]))),
                dict(front=dict(aspect,bores_px={k:v for k,v in bores.items() if k!="H2"}))):
        data["views"]=[dict(rear,aspect_pair=dict(fit,**bad))]
        with pytest.raises(ValueError):
            check_board(board)


def test_two_bore_aspect_requires_distinct_distributed_through_joints(board):
    data = board["photo_metrology"]
    del data["provisional"]["cross_check"]
    _, rear = data["views"]
    corners = rear.pop("corners_px")
    del rear["straight_on"]
    bores = dict(H1=[30,30,70,70], H2=[430,30,470,70])
    joints = {f"S{x}_{y}":[x,y] for x in (40,460) for y in (150,200,400,450)}
    rear["points_px"].update(H1=[450,50],H2=[50,50])
    rear["points_px"].update({k:[500-x,y] for k,(x,y) in joints.items()})
    front = dict(image="A",option="Red",straight_on=True,error_px=2,
                 bounds_px=[0,0,500,600],bores_px=bores,through_joints_px=joints)
    fit = dict(front=front,reflect="x",max_error_mm=.2,corners_px=corners)
    data["views"] = [dict(rear,aspect_pair=fit)]
    result, = check_board(board)
    assert len(result["calibration"]["held_out_errors_mm"]) == 10
    for changed in ({},dict(list(joints.items())[1:]),dict(joints,S40_150=[40,200]),
                    dict(joints,S40_150=[40,179]),dict(joints,H2=[100,150]),
                    dict(joints,**{"J1.1":[100,500]}),dict(joints,S460_450=[501,450])):
        front["through_joints_px"] = changed
        with pytest.raises(ValueError):
            check_board(board)
    front["through_joints_px"] = joints
    rear["points_px"]["S40_150"] = rear["points_px"]["J1.1"]
    with pytest.raises(ValueError,match="reference row"):
        check_board(board)


def test_oblique_opposite_face_preserves_scale_and_tests_four_quadrants(board):
    data = board["photo_metrology"]
    del data["provisional"]["cross_check"]
    front,rear = data["views"]
    for key in ["pitch_points","axis","corners_px","straight_on"]:
        del rear[key]
    def project(x,y):
        return [(x+.12*y)/(1+y/4000),y/(1+y/4000)]
    rear["points_px"] = {k:project(x,y) for k,(x,y) in rear["points_px"].items()}
    rear["edge_samples_px"] = dict(
        top=[project(x,0) for x in (25,250,475)],bottom=[project(x,600) for x in (25,250,475)],
        left=[project(0,y) for y in (25,300,575)],right=[project(500,y) for y in (25,300,575)])
    keys=["J1.1","J3.1","J4.1","J5.1"]
    rear["paired_bounds"] = dict(image="A",checks=keys,max_error_mm=.25)
    a,b=check_board(board)
    assert b["points_mm"]["J1.1"]==pytest.approx([2,10])
    assert b["reading_error_mm"][0]>a["reading_error_mm"][0]
    for change in (dict(straight_on=True),dict(paired_bounds=dict(rear["paired_bounds"],checks=keys[:3])),
                   dict(edge_samples_px=dict(rear["edge_samples_px"],left=[[0,10],[0,40],[0,50]])),
                   dict(points_px=dict(rear["points_px"],**{"J4.1":project(300,100)}))):
        data["views"]=[front,dict(rear,**change)]
        with pytest.raises(ValueError):
            check_board(board)


def test_angled_repeat_requires_all_front_points_and_explicit_choice(board):
    data = board["photo_metrology"]
    del data["provisional"]["cross_check"]
    front = data["views"][0]
    def project(x, y):
        return [(x+.12*y)/(1+y/4000),y/(1+y/4000)]
    pts = {k:project(x,y) for k,(x,y) in front["points_px"].items()}
    edges = dict(top=[project(x,0) for x in (25,250,475)],bottom=[project(x,600) for x in (25,250,475)],
                 left=[project(0,y) for y in (25,300,575)],right=[project(500,y) for y in (25,300,575)])
    fit = dict(image="A",same_face=True,checks=list(pts),max_error_mm=.25)
    angled = dict(image="Angled",option="Red",source="Second photo",face="front",error_px=2,
                  edge_samples_px=edges,points_px=pts,paired_bounds=fit)
    data["views"] = [front,angled]
    a,b = check_board(board)
    for name,point in a["points_mm"].items():
        assert b["points_mm"][name] == pytest.approx(point)
    for change in (dict(face="rear"),dict(paired_bounds=dict(fit,same_face=False)),
                   dict(paired_bounds=dict(fit,checks=list(pts)[1:])),
                   dict(points_px=dict(pts,**{"J2.1":project(259,500)}))):
        data["views"] = [front,dict(angled,**change)]
        with pytest.raises(ValueError):
            check_board(board)


def test_large_scale_error_cannot_conceal_a_swapped_contact(board):
    data = board["photo_metrology"]
    view = data["views"][0]
    data["views"] = [view]
    del data["provisional"]["cross_check"]
    view["error_px"] = 4
    # Two independent auxiliary contacts well within the overall reading error.
    view["points_px"]["J5.1"] = [160,100]
    left,right = board["interface"]["connectors"][-2:]
    right["pad1_mm"] = [3.2,2]
    check_board(board)
    left["pad1_mm"],right["pad1_mm"] = right["pad1_mm"],left["pad1_mm"]
    with pytest.raises(ValueError,match="Ambiguous position"):
        check_board(board)


def test_opposite_oblique_faces_with_round_rims(board):
    from math import cos, sin, pi
    from kicad_agents.photo_measure import measure
    data = board["photo_metrology"]
    del data["provisional"]["cross_check"]
    for v in data["views"]:
        rear = v["face"]=="rear"

        def project(x,y):
            z = 1+y/3500
            return [(x+.25*y)/z+50+80*rear, (.78*y-.1*x)/z+90]

        del v["straight_on"], v["corners_px"]
        v["edge_samples_px"] = dict(
            top=[project(x,0) for x in (20,250,480)],bottom=[project(x,600) for x in (20,250,480)],
            left=[project(0,y) for y in (20,300,580)],right=[project(500,y) for y in (20,300,580)])
        rings = {}
        for name,x in (("H1",100),("H2",400)):
            u = 500-x if rear else x
            v["points_px"][name] = [u,150]
            rings[name] = [project(u+70*cos(i*pi/4),150+70*sin(i*pi/4)) for i in range(8)]
        v["points_px"]["via"] = [380 if rear else 120,350]
        v["points_px"] = {k:project(x,y) for k,(x,y) in v["points_px"].items()}
        v["ring_aspect"] = dict(fit="H1",check="H2",via="via",rims_px=rings)
    front,rear = measure(data)
    for result in (front,rear):
        assert result["size_mm"]==pytest.approx([10,12])
        assert result["points_mm"]["H2"]==pytest.approx([8,3])
        assert result["points_mm"]["J1.1"]==pytest.approx([2,10])
        assert result["calibration"]["rim_radii_mm"]["H1"]==pytest.approx(1.4)
    with pytest.raises(ValueError,match="opposite faces"):
        measure(dict(data,views=data["views"][:1]))
    for fault in ("via","order","ring","sample","axis","missing"):
        changed = deepcopy(data)
        v = changed["views"][1]
        if fault=="via":
            v["points_px"]["via"][1]+=35
        elif fault=="order":
            v["pitch_points"]=v["pitch_points"][::-1]
        elif fault=="ring":
            v["ring_aspect"]["rims_px"]["H2"][0][0]+=30
        elif fault=="sample":
            v["ring_aspect"]["rims_px"]["H1"].pop()
        elif fault=="axis":
            v["axis"]="y"
        else:
            del v["points_px"]["H2"]
        with pytest.raises(ValueError):
            measure(changed)
