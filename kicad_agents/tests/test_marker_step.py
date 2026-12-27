from math import pi
import pytest

from kicad_agents.check_marker_step import check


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
