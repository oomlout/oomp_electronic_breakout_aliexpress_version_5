from math import pi
import pytest

from kicad_agents.check_marker_step import check, check_bores


def test_edge_reliefs_follow_the_profile_and_rear_frame():
    from kicad_agents.check_marker_step import edge_reliefs
    outer = [[0,0], [4,0], dict(via=[4.5,.5], to=[5,0]),
             [9,0], dict(via=[9.707,.293], to=[10,1]),
             [10,2], dict(via=[9.5,2.5], to=[10,3]),
             [10,8], [7,8], dict(via=[6.5,7.5], to=[6,8]),
             [0,8], [0,5], dict(via=[.5,4.5], to=[0,4])]
    board = dict(breakout_pcb_width=10, breakout_pcb_height=8,
                 breakout_outline=dict(outer=outer))
    assert list(edge_reliefs(board)) == [(4.5,0,1),(10,2.5,1),(6.5,8,1),(0,4.5,1)]
    bounds = (100,-88,0,110,-80,1.51)
    walls = [(104.5,-80,1,0,1.51),(110,-82.5,1,0,1.51),
             (106.5,-88,1,0,1.51),(100,-84.5,1,0,1.51)]
    check_bores(board,bounds,walls)
    for offset in range(5):
        altered = list(walls[2])
        altered[offset] += .05
        with pytest.raises(ValueError,match="edge relief 3"):
            check_bores(board,bounds,walls[:2]+[tuple(altered),walls[-1]])


def test_transverse_tab_opening_needs_correct_centre_and_full_depth():
    from kicad_agents.check_marker_step import check_tab_bores
    geometry = dict(boxes=[["Tab","silver",6,5,3,8,1,6]],tab_bores=[["Tab",3,2.5]])
    bounds = (100,-88,0,115,-80,1.51)
    box = (102,-85.5,4.55,110,-84.5,10.55)
    wall = (106,8.05,3,-85.5,-84.5)
    check_tab_bores(geometry,bounds,{"y":[(box,[wall])]})
    side = dict(boxes=[["Tab","silver",6,5,3,1,8,6]],tab_bores=[["Tab",3,2.5,"x"]])
    check_tab_bores(side,bounds,{"x":[((105.5,-89,4.55,106.5,-81,10.55),
                                      [(-85,8.05,3,105.5,106.5)])]})
    for j in range(5):
        changed = list(wall)
        changed[j] += .15
        with pytest.raises(ValueError,match="transverse"):
            check_tab_bores(geometry,bounds,{"y":[(box,[changed])]})
    for row in (["Tab",3,1.5],["Tab",3,5],["Other",3,3],["Tab",0,2]):
        with pytest.raises(ValueError):
            check_tab_bores(dict(geometry,tab_bores=[row]),bounds,{"y":[(box,[wall])]})


def test_cutout_walls_are_separate_from_mounting_bores():
    board = dict(mounting_holes=[[0, 0]], hole_diameter_mm=2,
                 breakout_outline=dict(cutouts=[dict(center=[2, 3], diameter=1),
                                                dict(center=[8, 5], diameter=1)]))
    bounds = (100,-88,0,110,-80,1.51)
    bore = (105,-84,2,0,1.51)
    left = (102,-83,1,0,1.51)
    right = (108,-85,1,0,1.51)
    check_bores(board, bounds, [bore,right,left])
    for wrong in [left, (108,-83,1,0,1.51), (108,-85,1,0,1.49), (108,-85,1.1,0,1.51)]:
        with pytest.raises(ValueError, match="C2"):
            check_bores(board, bounds, [bore,left,wrong])


def test_bores_with_equal_volume_must_match_positions_on_each_axis():
    board = dict(mounting_holes=[[-3,2],[3,2]], hole_diameter_mm=2)
    bounds = (100,-88,0,110,-80,1.51)
    left = (102,-82,2,0,1.51)
    right = (108,-82,2,0,1.51)
    check_bores(board, bounds, [right,left])
    for wrong in [left, (108,-86,2,0,1.51), (108,-82,2,0,1.49), (108,-82,2.2,0,1.51)]:
        with pytest.raises(ValueError, match="H2"):
            check_bores(board, bounds, [left,wrong])


@pytest.mark.parametrize("reverse",[False,True])
def test_strip_drills_match_centres_and_plating_on_both_faces(tmp_path, reverse):
    g = dict(family="header",ref="J1",angle=90,direction=1,pitch_mm=2.54,pad1_mm=[3,3],
             pads=[1,2],pads_only=True,id="electronic_connector_header_2_54_mm_pitch_through_hole_2_pin")
    if reverse:
        g.update(angle=270,direction=-1,pad1_mm=[5.54,3],pads=[2,1])
    board = dict(breakout_pcb_width=10,breakout_pcb_height=8,thickness_mm=1.6,mounting_holes=[],
                 study_geometry={},interface=dict(connectors=[g]))
    bounds = (100,-88,0,110,-80,1.51)
    walls = [(103,-83,1,0,1.51),(105.54,-83,1,0,1.51)]
    check_bores(board,bounds,walls)
    with pytest.raises(ValueError,match="J1.1" if reverse else "J1.2"):
        check_bores(board,bounds,[walls[0],(105.55,-83,1,0,1.51)])
    core = (bounds,(80-pi*.5)*1.51)
    assembly = [core]
    for x,volume in [(105.54,.08725),(103,.06244)] if reverse else [(103,.08725),(105.54,.06244)]:
        for z in [-.04,1.51]:
            assembly.append(((x-.85,-83.85,z,x+.85,-82.15,z+.04),volume))
        assembly.append(((x-.5,-83.5,-.04,x+.5,-82.5,1.55),.12176))
    assert check(board,[core],assembly,library=tmp_path) == (0,1.51)
    with pytest.raises(ValueError,match="copper"):
        check(board,[core],[core,(assembly[1][0],assembly[4][1]),*assembly[2:]],library=tmp_path)
    with pytest.raises(ValueError,match="copper"):
        check(board,[core],assembly[:-1],library=tmp_path)
    with pytest.raises(ValueError,match="Unexpected solids"):
        check(board,[core],assembly+[core],library=tmp_path)
    board["study_geometry"]["boxes"]=[["Slot","charcoal",7,6,-2.7,1,1,1.45]]
    with pytest.raises(ValueError,match="enters the PCB"):
        check(board,[core],assembly,library=tmp_path)


def test_solid_matching_is_order_independent_and_checks_faces():
    board = dict(breakout_pcb_width=10,breakout_pcb_height=8,thickness_mm=1.6,
                 study_geometry=dict(contact_relief_mm=.05),
                 interface=dict(connectors=[
                     dict(family="contact_row", ref="J1", angle=90, direction=1, marker_mm=1,
                          pitch_mm=2, pad1_mm=[2,3], pads=[1,2], location_only=True),
                     dict(family="solder_land", ref="J2", angle=0, direction=1, size_mm=[2,1],
                          pitch_mm=2, pad1_mm=[3,6], pads=[1], location_only=True, face="rear")]))
    core = ((100,-88,0,110,-80,1.51),120.8)
    rear = ((102,-86.5,-.09,104,-85.5,-.04),.1)
    a = ((101.5,-83.5,1.595,102.5,-82.5,1.645),pi*.05/4)
    b = ((103.5,-83.5,1.595,104.5,-82.5,1.645),pi*.05/4)
    assert check(board,[core],[b,core,rear,a]) == (3,1.51)
    for changed in ([], [b], [rear,a], [(rear[0],.3)],
                    [((102,-86.5,1.55,104,-85.5,1.60),.1)],
                    [((102,-86.5,-3,104,-85.5,-2.95),.1)]):
        with pytest.raises(ValueError):
            check(board,[core],[a,b,core,*changed])


def test_rotated_body_has_projected_extents_but_original_volume():
    from breakout_envelopes import rotated_boxes
    row = ["Chip","charcoal",5,4,0,4,2,1,30]
    spec = dict(rotated_boxes=[row],contact_relief_mm=.04)
    board = dict(breakout_pcb_width=10,breakout_pcb_height=8,thickness_mm=1.6,
                 study_geometry=spec,interface=dict(connectors=[
                     dict(family="solder_land",ref="J1",angle=0,direction=1,size_mm=[2,1],
                          pitch_mm=2,pad1_mm=[2,2],pads=[1],location_only=True)]))
    core = ((100,-88,0,110,-80,1.51),120.8)
    marker = ((101,-82.5,1.55,103,-81.5,1.59),.08)
    dx,dy = 3**.5+.5, 1+3**.5/2
    box = (105-dx,-84-dy,1.55,105+dx,-84+dy,2.55)
    assert check(board,[core],[core,marker,(box,8)]) == (1,1.51)
    with pytest.raises(ValueError,match="Chip"):
        check(board,[core],[core,marker,(box,4*dx*dy)])
    row[-1] = float("nan")
    with pytest.raises(ValueError,match="rotated box"):
        list(rotated_boxes(spec))


def test_rear_marker_must_follow_adapter_height():
    board = dict(breakout_pcb_width=10,breakout_pcb_height=8,thickness_mm=1.6,
                 study_geometry=dict(contact_relief_mm=.05),
                 interface=dict(connectors=[
                     dict(family="contact_row", ref="J1", angle=90, direction=1, marker_mm=1,
                          pitch_mm=2, pad1_mm=[2,3], pads=[1,2], location_only=True,
                          face="rear", rear_offset_mm=4)]))
    core = ((100,-88,0,110,-80,1.51),120.8)
    def assembly(z):
        return [core]+[((x-.5,-83.5,z-.05,x+.5,-82.5,z),pi*.05/4) for x in [102,104]]
    assert check(board,[core],assembly(-4.04)) == (2,1.51)
    with pytest.raises(ValueError,match="J1.1"):
        check(board,[core],assembly(-.04))


def test_missing_acoustic_port_even_if_both_exports_agree():
    board = dict(breakout_pcb_width=10,breakout_pcb_height=8,thickness_mm=1.6,
                 study_geometry=dict(contact_relief_mm=.05), mounting_holes=[],
                 breakout_outline=dict(outer=[[0,0],[10,0],[10,8],[0,8]],
                                       cutouts=[dict(center=[5,4],diameter=1)]),
                 interface=dict(kind="mixed", connectors=[
                     dict(family="solder_land", ref="J1", angle=0, direction=1, size_mm=[2,1],
                          pitch_mm=2, pad1_mm=[3,6], pads=[1], location_only=True)]))
    bounds = (100,-88,0,110,-80,1.51)
    core = (bounds,(80-pi/4)*1.51)
    marker = ((102,-86.5,1.53,104,-85.5,1.58),.1)
    assert check(board,[core],[core,marker]) == (1,1.51)
    solid = (bounds,80*1.51)
    with pytest.raises(ValueError, match="core area"):
        check(board,[solid],[solid,marker])


def test_check_illustrative_bodies_and_lenses():
    core = ((100,-88,0,110,-80,1.51),120.8)
    board = dict(breakout_pcb_width=10,breakout_pcb_height=8,thickness_mm=1.6,
                 study_geometry=dict(contact_relief_mm=.05,
                     boxes=[["A","charcoal",5,4,0,4,4,1]],
                     matrix_windows=[dict(bodies=["A"],rows=1,columns=1,
                         pitch_mm=2, diameter_mm=1, relief_mm=.1, colour="ivory")]),
                 interface=dict(connectors=[
                     dict(family="contact_row", ref="J1", angle=90, direction=1, marker_mm=1,
                          pitch_mm=2, pad1_mm=[2,3], pads=[1], location_only=True)]))
    marker = ((101.5,-83.5,1.595,102.5,-82.5,1.645),pi*.05/4)
    body = ((103,-86,1.55,107,-82,2.55),16)
    lens = ((104.5,-84.5,2.55,105.5,-83.5,2.65),pi*.025)
    assert check(board,[core],[core,lens,marker,body]) == (1,1.51)
    with pytest.raises(ValueError, match="A_0_0"):
        check(board,[core],[core,marker,body])
