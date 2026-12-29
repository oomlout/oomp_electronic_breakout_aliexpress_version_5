from copy import deepcopy
import pytest
from kicad_agents.photo_measure import check_board, check_shared_via, contact_warnings, measure, mounting_warnings, view_coverage


def front():
    return dict(image="Front", option="Blue", source="Synthetic pitch drawing", error_px=.5,
                face="front", straight_on=True, axis="x", pitch_mm=2.5,
                reference_px=[[20,30],[45,30],[70,30],[95,30]],
                bounds_px=[10,20,210,170], points_px={"J1.1":[30,50],"H1":[190,150]})


def test_rear_adapter_uses_only_translation_after_reflection():
    names = [f"J1.{i}" for i in range(1, 5)]
    rows = dict(J1=dict(axis="x", points=names))
    a = dict(front(), points_px=dict(zip(names, [[60,50],[85,50],[110,50],[135,50]])), rows=rows)
    b = dict(image="Adapter", option="Blue", source="Adapter dimensions", error_px=.5,
             face="rear", straight_on=True, size_mm=[10,6], bounds_px=[0,0,100,60],
             points_px=dict(zip(names+["J2.1"], [[90,10],[65,10],[40,10],[15,10],[80,35]])),
             rows=rows, daughterboard=dict(shared_row="J1", max_error_mm=.4))
    result = measure(dict(views=[a,b]))[1]
    assert result["size_mm"] == [20,15]
    assert result["calibration"]["translation_mm"] == pytest.approx([4,2])
    assert result["calibration"]["anchors"] == ["J1.2","J1.3"]
    assert result["points_mm"]["J2.1"] == pytest.approx([6,5.5])
    for change in (dict(face="front"), dict(rows={}), dict(straight_on=False),
                   dict(daughterboard=dict(shared_row="J1", max_error_mm=1.3)),
                   dict(points_px={**b["points_px"],"J1.4":[21,10]}),
                   dict(points_px=dict(zip(names, [[15,10],[40,10],[65,10],[90,10]])))):
        with pytest.raises(ValueError):
            measure(dict(views=[a,dict(b,**change)]))


def test_pitch_span_and_reverse():
    a=front()
    b=dict(a,image="Reverse",face="rear",span_mm=5,reference_px=[[30,90],[80,90]],
           points_px={"J1.1":[190,50],"H1":[30,150]})
    del b["pitch_mm"]
    first,last=measure(dict(views=[a,b]))
    assert first["points_mm"]==last["points_mm"]=={"J1.1":(2,3),"H1":(18,13)}
    assert first["mounting_offsets_mm"]["H1"]==[8,-5.5]
    assert first["size_mm"]==[20,15]
    for change in (dict(span_mm=6),dict(option="Red"),dict(face="front")):
        with pytest.raises(ValueError):
            measure(dict(views=[a,dict(b,**change)]))


def test_shared_points_and_uncompared_features_are_explicit():
    a = front()
    b = dict(a, image="Back", face="rear", points_px={"J1.1":[190,50], "extra":[40,50]})
    connector = dict(ref="J1", family="header", id="test", pads=[1,2],
                     signals=["A","B"], pitch_mm=2.5, pad1_mm=[2,3], angle=90, direction=1)
    board = dict(interface=dict(kind="mixed", connectors=[connector]),
                 mounting_holes=[(8, -5.5), (-8, -5.5)])
    lines = list(view_coverage(board, measure(dict(views=[a,b]))))
    assert "1 shared point(s) after orientation: J1.1" in lines[0]
    assert lines[1].startswith("2/4 ")
    assert lines[2].endswith("H2, J1.2")
    assert lines[3].endswith("extra")
    del b["points_px"]["J1.1"]
    warning, = view_coverage({}, measure(dict(views=[a,b])))
    assert "no shared names" in warning


def test_reports_largest_shared_distance_after_rear_reflection():
    a = front()
    b = dict(a, image="Back", face="rear",
             points_px={"J1.1":[190,50], "H1":[29.4,150.8], "other":[100,40]})
    line, = view_coverage({}, measure(dict(views=[a,b])))
    assert "Largest separation 0.100 mm at H1." in line


def test_dimensioned_rear_row_and_conflicts():
    view = front()
    for k in ("reference_px", "pitch_mm", "axis"):
        del view[k]
    view.update(face="rear", size_mm=[20,15],
                points_px={"J1.1":[190,50], "J1.2":[165,51], "J1.3":[141,50]},
                rows={"J1":{"axis":"x","points":["J1.1","J1.2","J1.3"]}})
    result, = measure(dict(views=[view]))
    assert result["points_mm"]["J1.1"] == (2,3)
    assert result["rows"]["J1"]["gaps_mm"] == pytest.approx([2.5,2.4])
    assert result["rows"]["J1"]["cross_axis_spread_mm"] == pytest.approx(.1)
    for change in (dict(size_mm=[18,15]),dict(straight_on=False),dict(face="front"),
                   dict(pitch_mm=2.5),dict(plane={}),dict(size_mm=[True,15])):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,**change)]))


def test_dimensioned_in_plane_rotation_cannot_rectify_skew():
    view = dict(image="turned", option="Blue", source="synthetic bare edges",
                error_px=1, straight_on=True, face="front", size_mm=[20,15],
                corners_px=[[100,0],[260,120],[170,240],[10,120]],
                points_px={"J1.1":[98,36]})
    result, = measure(dict(views=[view]))
    assert result["points_mm"]["J1.1"] == pytest.approx([2,3])
    for change in (dict(corners_px=[[100,0],[260,120],[170,249],[10,120]]),
                   dict(corners_px=view["corners_px"][::-1]), dict(bounds_px=[0,0,20,15])):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,**change)]))


def test_quarter_turn_precedes_rear_mirror():
    view = dict(image="front panel", option="Blue", source="Synthetic callouts",
                straight_on=True, face="front", size_mm=[15,20], error_px=1,
                bounds_px=[10,20,210,170], points_px={"P":[30,140]}, rotate_cw=90)
    rear = dict(view, image="rear panel", face="rear", points_px={"P":[190,140]}, rotate_cw=270)
    half = dict(view, image="half turn", bounds_px=[0,0,150,200],
                points_px={"P":[120,180]}, rotate_cw=180)
    for report in measure(dict(views=[view,rear,half])):
        assert report["points_mm"]["P"] == pytest.approx((3,2))
    for change in (dict(rotate_cw=45),dict(rotate_cw=True),dict(corners_px=[]),
                   dict(bounds_px=[210,20,10,170])):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,**change)]))


def test_circular_cutout_observations_use_top_left_frame():
    view = front()
    view["points_px"]["C2"] = [80, 60]
    board = dict(photo_metrology=dict(views=[view]), study_review=dict(option="Blue"),
                 breakout_pcb_width=20, breakout_pcb_height=15, mounting_holes=[[8,-5.5]],
                 interface=dict(kind="mixed",connectors=[]),
                 breakout_outline=dict(cutouts=[[[1,1],[2,1],[2,2],[1,1]],
                                                dict(center=[7,4], diameter=1)]))
    reports = check_board(board)
    assert "2/2 modelled centres" in next(view_coverage(board, reports))
    board["breakout_outline"]["cutouts"][1]["center"] = [7,11]
    with pytest.raises(ValueError, match="C2"):
        check_board(board)


def test_study_validation():
    board=dict(photo_metrology=dict(views=[front()]),study_review=dict(option="Blue"),
               breakout_pcb_width=20,breakout_pcb_height=15,mounting_holes=[[8,-5.5]],
               interface=dict(kind="mixed",connectors=[]))
    check_board(board)
    reports = measure(board["photo_metrology"])
    assert not list(mounting_warnings(dict(board,hole_diameter_mm=2),reports))
    warnings = list(mounting_warnings(dict(board,hole_diameter_mm=3.9),reports))
    assert len(warnings)==2 and "H1 X web" in warnings[0] and "H1 Y web" in warnings[1]
    for change in (dict(breakout_pcb_height=10),dict(mounting_holes=[[-8,-5.5]]),
                   dict(study_review=dict(option="Green"))):
        with pytest.raises(ValueError):
            check_board(dict(board,**change))


def test_surveyed_contact_edge_warning_uses_observed_and_modelled_centres():
    connector = dict(ref="J1", family="contact_row", direction=1, angle=90,
                     pad1_mm=[.4,3], pitch_mm=2.5, pads=[1,2,3], location_only=True)
    board = dict(breakout_pcb_width=20, breakout_pcb_height=15,
                 interface=dict(kind="mixed", connectors=[connector]))
    report = dict(image="Back", reading_error_mm=[.5,.25],
                  points_mm={"J1.1":(.6,3), "J1.2":(2.9,.2), "J1.3":(5.4,.3)})
    x, y = contact_warnings(board, [report])
    assert "J1.1 X centre to bounding edge 0.40" in x
    assert "J1.2 Y centre to bounding edge 0.20" in y
    connector["location_only"] = False
    assert not list(contact_warnings(board, [report]))


def test_measured_row_must_match_complete_pad_order_and_calibration_size():
    view = dict(image="Front", option="Blue", source="Synthetic dimensions",
                face="front", straight_on=True, error_px=1, size_mm=[20,15],
                bounds_px=[10,20,210,170], points_px={"J1.1":[30,50],"J1.2":[55,50]},
                rows={"J1":dict(axis="x", points=["J1.1","J1.2"])})
    connector = dict(ref="J1",family="contact_row",direction=1,angle=90,
                     pad1_mm=[2,3],pitch_mm=2.5,pads=[1,2])
    board = dict(photo_metrology=dict(views=[view]),study_review=dict(option="Blue"),
                 breakout_pcb_width=20,breakout_pcb_height=15,
                 interface=dict(kind="mixed",connectors=[connector]))
    check_board(board)
    with pytest.raises(ValueError, match="breakout_pcb_width"):
        check_board(dict(board,breakout_pcb_width=20.1))
    connector["pads"].append(3)
    with pytest.raises(ValueError, match="physical pad order"):
        check_board(board)


@pytest.mark.parametrize("changes", [dict(straight_on=False),dict(source=""),dict(error_px=0),
    dict(reference_px=[[20,30],[45,30],[99,30]]),dict(reference_px=[[20,30],[45,50]]),
    dict(reference_px=[[20,30],[20,30]]),dict(span_mm=5),dict(pitch_mm=None)])
def test_invalid_references(changes):
    with pytest.raises(ValueError):
        measure(dict(views=[dict(front(), **changes)]))


def test_rounded_corners_use_straight_sides_and_an_independent_check():
    def project(x, y):
        return [(20+12*x+2*y)/(1+.01*x), (40+10*y)/(1+.01*x)]
    edges = {
        "top":[project(x,0) for x in (2,10,18)],
        "bottom":[project(x,10) for x in (2,10,18)],
        "left":[project(0,y) for y in (1,5,9)],
        "right":[project(20,y) for y in (1,5,9)]}
    plane = dict(edge_samples_px=edges,mm=[[0,0],[20,0],[20,10],[0,10]],
                 check_span_px=[project(4,3),project(4,7)],check_span_mm=4,max_error_mm=.1)
    view = dict(image="Test",option="Blue",face="rear",source="Stated dimensions",
                error_px=.5,plane=plane,points_px={"J1.1":project(15,5)})
    row, = measure(dict(views=[view]))
    assert row["points_mm"]["J1.1"] == pytest.approx([5,5])
    assert row["size_mm"] == pytest.approx([20,10])
    assert row["calibration"]["virtual_corners_px"][0] == pytest.approx(project(0,0))
    for change in (dict(check_span_mm=5),dict(px=[]),
                   dict(check_span_px=[project(0,1),project(0,5)]),
                   dict(edge_samples_px=dict(edges,left=[])),
                   dict(edge_samples_px=dict(edges,left=[project(0,y) for y in (3,5,6)])),
                   dict(edge_samples_px=dict(edges,top=[project(1,0),project(10,1),project(19,0)]))):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,plane=dict(plane,**change))]))


@pytest.mark.parametrize("axis,expected", [("x",[15,3]), ("y",[5,7])])
def test_shared_via_registered_from_second_face(axis, expected):
    mm = [[0,0],[20,0],[20,10],[0,10]]
    front = dict(image="front", corners_mm=mm, corners_px=[[10,0],[210,0],[210,100],[10,100]],
                 via_px=[60,30], via_mm=[5,3])
    plane = dict(px=[[0,0],[200,0],[200,100],[0,100]], mm=mm, check_mm=expected,
                 check_px=[10*v for v in expected], max_error_mm=.2)
    rear = dict(face="rear", image="reverse", plane=plane, error_px=1)
    board = dict(geometry_evidence=dict(front_reference=front), photo_metrology=dict(views=[rear]),
                 breakout_pcb_width=20, breakout_pcb_height=10)
    assert check_shared_via(board, axis) == pytest.approx(0)
    with pytest.raises(ValueError, match="reflection"):
        check_shared_via(board, "y" if axis=="x" else "x")
    for change in (dict(via_px=[11,1]), dict(via_mm=[5,4]), dict(image="reverse"),
                   dict(corners_px=plane["px"]), dict(via_px=[280,30])):
        with pytest.raises(ValueError):
            check_shared_via(dict(board,geometry_evidence=dict(front_reference=dict(front,**change))),axis)
    plane["check_px"][1] += 3
    with pytest.raises(ValueError, match="shared via check failed"):
        check_shared_via(board, axis)


def test_transfer_one_via_and_check_another():
    front=dict(image="front",option="blue",error_px=1,reflect="x",replaced_corner=0,
               controls_px=[[40,30],[200,0],[200,100],[0,100]],check_px=[110,45])
    plane=dict(px=[[0,0],[400,0],[400,200],[0,200]], mm=[[0,0],[20,0],[20,10],[0,10]],
               transfer_px=[320,60],check_px=[180,90],paired_front=front,max_error_mm=.25)
    view=dict(image="back",option="blue",face="rear",source="synthetic board",error_px=1,
              plane=plane,points_px={"J1.1":[25,30]},bounds_px=plane["px"])
    row,=measure(dict(views=[view]))
    assert row["calibration"]["paired_prediction_mm"]==pytest.approx([9,4.5])
    assert row["calibration"]["check_residual_mm"]==pytest.approx(0)
    assert row["points_mm"]["J1.1"]==pytest.approx([18.75,1.5])
    contacts=dict(front,points_px={"J2.1":[10,80],"J2.2":[38,80]},
                  rows={"J2":dict(axis="x",points=["J2.1","J2.2"])})
    def paired(**changes):
        return measure(dict(views=[dict(view,plane=dict(plane,paired_front=dict(contacts,**changes)))]))
    rear,other=paired()
    assert other["size_mm"]==pytest.approx([20,10])
    assert other["points_mm"]["J2.1"]==pytest.approx([1,8])
    assert other["rows"]["J2"]["gaps_mm"]==pytest.approx([2.8])
    assert "J2.1" not in rear["points_mm"]
    with pytest.raises(ValueError):
        paired(points_px={"J2.1":[-20,80],"J2.2":[38,80]})
    with pytest.raises(ValueError,match="Conflicting position"):
        paired(points_px=dict(contacts["points_px"],**{"J1.1":[100,50]}))
    for change in (dict(check_px=[40,30]),dict(check_px=[125,50]),dict(option="black"),
                   dict(image="back"),dict(replaced_corner=4),dict(reflect="z")):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,plane=dict(plane,paired_front=dict(front,**change)))]))
    for change in (dict(transfer_px=plane["check_px"]),dict(transfer_px=[400,0]),
                   dict(check_mm=[9,4.5]),dict(check_span_mm=2)):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,plane=dict(plane,**change))]))


def test_front_registered_to_checked_rear_with_unfitted_checks():
    corners=[[0,0],[200,0],[200,120],[0,120]]
    rear=dict(image="panel R", option="blue", source="test", face="rear",error_px=1,
              plane=dict(px=corners,mm=[[0,0],[20,0],[20,12],[0,12]],check_span_px=[[70,20],[100,20]],
                         check_span_mm=3,max_error_mm=.3),bounds_px=corners,
              points_px=dict(A=[180,20],B=[20,20],C=[20,100],D=[180,100],P=[35,45],Q=[35,75]))
    fit=dict(rear="panel R",controls=list("ABCD"),checks=["P","Q"],max_error_mm=.3)
    face=dict(image="panel F",option="blue",source="shared holes",face="front",error_px=1,
              registration=fit,points_px=dict(A=[20,20],B=[180,20],C=[180,100],D=[20,100],
                                             P=[165,46],Q=[165,75],new=[110,30]))
    def run(**changes):
        return measure(dict(views=[rear,dict(face,**changes)]))
    a,b=run()
    assert b["points_mm"]["new"]==pytest.approx((11,3))
    assert b["calibration"]["held_out_errors_mm"]["P"]==pytest.approx(.1)
    assert b["reading_error_mm"][0]>a["reading_error_mm"][0]
    # A rear-only contact is reported in front coordinates, never rear X.
    front_ref = dict(rear,face="front",image="control face")
    other_fit = dict(front="control face",controls=list("ABCD"),checks=["P","Q"],max_error_mm=.3)
    other = dict(face,face="rear",registration=other_fit)
    _,back = measure(dict(views=[front_ref,other]))
    assert back["points_mm"]["new"]==pytest.approx((9,3))
    assert back["calibration"]["held_out_errors_mm"]["P"]==pytest.approx(.1)
    for change in (dict(front="another panel"),dict(rear="panel R"),
                   dict(controls=list("DCBA")),dict(max_error_mm=.05)):
        with pytest.raises(ValueError):
            measure(dict(views=[front_ref,dict(other,registration=dict(other_fit,**change))]))
    # Different check names cannot turn a single rear observation into two.
    aliased = dict(rear,points_px=dict(rear["points_px"],Q=[35,45]))
    close = dict(face,points_px=dict(face["points_px"],Q=[165,43]))
    with pytest.raises(ValueError,match="Separate rear"):
        measure(dict(views=[aliased,close]))
    for changes in (dict(option="other"),dict(face="rear"),dict(bounds_px=corners),
                    dict(registration=dict(fit,checks=["A","P"])),
                    dict(registration=dict(fit,checks=["Q","missing"])),
                    dict(registration=dict(fit,rear="unrelated")),
                    dict(points_px=dict(face["points_px"],P=[150,46])),
                    dict(points_px=dict(face["points_px"],new=[203,13]))):
        with pytest.raises(ValueError):
            run(**changes)


def test_affine_rear_has_independent_checks_and_limited_support():
    reference = dict(option="green", image="controller",error_px=1,
                     corners_px=[[0,0],[200,0],[200,120],[0,120]],
                     vias_px=dict(A=[30,60],B=[40,80]))
    fit = dict(size_mm=[20,12], front=reference, hidden_corner=0,
               visible_corners_px=[[220,40],[244,160],[44,140]],
               vias_px=dict(A=[202,97],B=[196,116]),transfer="A",checks=["B"],
               edge_checks_px=dict(left=[40,120],right=[232,100],top=[180,36],bottom=[144,150]),
               max_error_mm=.3)
    view = dict(image="jack",face="rear",option="green",source="test",error_px=1,
                affine_rear=fit,points_px={"J1.1":[159.2,128]})
    result,=measure(dict(views=[view]))
    assert result["points_mm"]["J1.1"]==pytest.approx([8,9.6])
    assert result["calibration"]["held_out_errors_mm"]["B"]==pytest.approx(0)
    # Reverse the observation roles. The three-corner front is already
    # in component coordinates and must not receive the rear reflection.
    front_fit = dict(fit)
    front_fit["rear"] = front_fit.pop("front")
    front_view = dict(view,face="front",affine_front=front_fit)
    del front_view["affine_rear"]
    front_result,=measure(dict(views=[front_view]))
    assert front_result["points_mm"]["J1.1"]==pytest.approx([12,9.6])
    assert front_result["calibration"]==result["calibration"]
    for change in (dict(face="rear"),dict(affine_rear=fit),dict(registration={}),
                   dict(affine_front=dict(front_fit,checks=[])),
                   dict(points_px={"J1.1":[32,35]})):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(front_view,**change)]))
    for change in (dict(checks=["A"]),dict(transfer="B"),dict(checks=[]),
                   dict(front=dict(reference,option="red")),dict(hidden_corner=4),
                   dict(visible_corners_px=list(reversed(fit["visible_corners_px"]))),
                   dict(vias_px=dict(A=[202,97],B=[181,116])),
                   dict(edge_checks_px=dict(fit["edge_checks_px"],right=[222,100])),
                   dict(edge_checks_px=dict(fit["edge_checks_px"],left=[44,140])),
                   dict(edge_checks_px={})):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,affine_rear=dict(fit,**change))]))
    for change in (dict(face="front"),dict(registration={}),dict(plane={}),
                   dict(points_px={"J1.1":[32,35]})):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,**change)]))


def test_perspective_reuses_exact_control_corners_without_clipping():
    corners = [[118,42],[324,90],[296,194],[62,132]]
    targets = [[0,0],[20,0],[20,10],[0,10]]
    from kicad_agents.photo_measure import plane_projector
    plane = dict(px=corners, mm=targets, max_error_mm=.1)
    inverse = plane_projector(dict(px=targets, mm=corners))
    plane.update(check_px=inverse([10,5]), check_mm=[10,5])
    view = dict(image="Synthetic", option="Red", face="front", source="Corner test",
                error_px=1, plane=plane, bounds_px=corners,
                points_px=dict(zip("ABCD", corners)))
    result, = measure(dict(views=[view]))
    assert list(map(list, result["points_mm"].values())) == targets
    view["points_px"]["E"] = inverse([10,-.001])
    with pytest.raises(ValueError, match="outside the PCB bounds"):
        measure(dict(views=[view]))


def test_perspective_with_check():
    def photo(x,y):
        return [(100+12*x+2*y)/(1+.01*x+.02*y),(50+y*8)/(1+.01*x+.02*y)]
    controls=[[2,1],[17,2],[18,13],[2,12]]
    plane=dict(mm=controls,px=[photo(*p) for p in controls],check_px=photo(5,6),
               check_mm=[5,6],max_error_mm=.1)
    view=dict(image="Oblique",option="Blue",face="front",source="Synthetic drawing",
              error_px=.1,plane=plane,points_px={"P":photo(12,10)},
              bounds_px=[photo(0,6),photo(4,0),photo(20,8),photo(6,15)])
    row,=measure(dict(views=[view]))
    assert row["size_mm"]==pytest.approx([20,15])
    assert row["points_mm"]["P"]==pytest.approx([12,10])
    span = dict(plane)
    del span["check_px"], span["check_mm"]
    span.update(check_span_px=[photo(4,5),photo(7,9)],check_span_mm=5)
    result, = measure(dict(views=[dict(view,plane=span)]))
    assert result["calibration"]["check_residual_mm"] == pytest.approx(0)
    for change in (dict(check_span_mm=4), dict(check_px=photo(5,6)),
                   dict(check_span_px=[photo(2,1),photo(5,5)]),
                   dict(check_span_px=[photo(4,5),photo(4,5)])):
        with pytest.raises(ValueError):
            measure(dict(views=[dict(view,plane=dict(span,**change))]))
    for change in (dict(check_mm=[4,7]),dict(check_px=photo(2,1)),
                   dict(mm=[[2,2],[4,4],[6,6],[8,8]])):
        invalid=deepcopy(view)
        invalid["plane"].update(change)
        with pytest.raises(ValueError):
            measure(dict(views=[invalid]))


def test_profile_web_uses_cutout_and_combined_reading_error():
    board = dict(breakout_pcb_width=20,breakout_pcb_height=12,hole_diameter_mm=2,
                 mounting_holes=[[-3,2],[7,-1]],breakout_outline=dict(
                     outer=[[0,0],[20,0],[20,12],[0,12],[0,0]],
                     cutouts=[dict(center=[9.4,4],diameter=2)]))
    reports = [dict(image='face',points_mm={'H1':[7,4],'H2':[17,7]},reading_error_mm=[.3,.3])]
    warnings = list(mounting_warnings(board,reports))
    assert len(warnings)==3
    assert "H1 nominal profile web 0.40" in warnings[0]
    assert "within 0.42" in warnings[1]
    assert "H2 nominal profile web 2.00" in warnings[2]
