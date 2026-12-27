from xml.etree import ElementTree as ET
import pytest

from kicad_agents.check_breakout_study import check_guide, check_layout, check_matches, check_pad_map


def test_guide_rejects_swapped_pin_descriptions_and_leaders():
    pins = [(1, "J1", 2, "V", "3.3V", "Supply"), (2, "J1", 1, "SDA", "SDA", "Data")]
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg")
    for number, ref, pad, _, name, description in pins:
        ET.SubElement(svg, "circle", fill="#FEC601" if number == 1 else "white")
        for label in (str(number), name):
            ET.SubElement(svg, "text", x="100", y="200").text = label
        for x, label in zip((780,850,963,1112), (str(number), f"{ref}.{pad}", name, description)):
            ET.SubElement(svg, "text", x=str(x), y=str(200+number*20)).text = label
    guide = ET.ElementTree(ET.fromstring(ET.tostring(svg)))
    check_guide(guide, pins)
    for x in (1112, 100):
        column = guide.findall(f".//{{*}}text[@x='{x}']")
        a, b = column[1::2] if x == 100 else column
        a.text, b.text = b.text, a.text
        with pytest.raises(ValueError):
            check_guide(guide, pins)
        a.text, b.text = b.text, a.text


def test_reversed_row_and_off_centre_hole():
    group = dict(ref="J1", family="header", angle=270, pitch_mm=2.54, direction=-1,
                 pads=[2, 1], pad1_mm=[12, 2], pads_only=True)
    board = dict(interface=dict(kind="mixed", connectors=[group]), breakout_pcb_width=20,
                 breakout_pcb_height=30, mounting_holes=[[-7, 5]], hole_diameter_mm=2)
    pcb = '''(gr_rect (start 100 80) (end 120 110))
    (gr_circle (center 103 90) (end 104 90))
    (footprint "Header" (at 112 82 270) (property "Reference" "J1")
     (pad "1" thru_hole rect (at 0 0 270)) (pad "2" thru_hole circle (at 0 2.54 270)))'''
    check_layout(board, pcb)
    for bad in (pcb.replace("270", "90"), pcb.replace("103 90", "103 95"),
                pcb.replace("120 110", "120 115"), pcb + '(model "header.step")'):
        with pytest.raises(ValueError):
            check_layout(board, bad)


def test_candidates_stay_on_their_own_connectors():
    spec = {"connectors": [{"ref": "J1", "id": "header"}, {"ref": "J2", "id": "block"}]}
    pins = [(1, "J1", 2), (2, "J1", 1), (3, "J2", 1)]
    first = dict(reference="J1", board_pins=[1, 2], proposed_oomp_id="header", accepted=False)
    last = dict(reference="J2", board_pins=[3], proposed_oomp_id="block", accepted=False)
    check_matches(spec, pins, [last, first, {"scope": "inventory only"}])
    for bad in (dict(first, accepted=True), dict(first, proposed_oomp_id="block"),
                dict(first, board_pins=[2, 1]), last):
        with pytest.raises(ValueError):
            check_matches(spec, pins, [bad, last])
    with pytest.raises(ValueError):
        check_matches(spec, pins, [first])


def test_pad_numbers_are_local_and_follow_physical_order():
    board = """(footprint "Header" (property "Reference" "J1")
        (pad "1" thru_hole circle (net "/VCC"))
        (pad "2" thru_hole circle (net "/GND")))
    (footprint "Block" (property "Reference" "J2")
        (pad "1" thru_hole circle (net "/B"))
        (pad "2" thru_hole circle (net "/A")))"""
    pins = [(1, "J1", 1, "VCC"), (2, "J1", 2, "GND"),
            (3, "J2", 2, "A"), (4, "J2", 1, "B")]
    check_pad_map(board, pins)
    with pytest.raises(ValueError, match="assignments"):
        check_pad_map(board, pins[:2] + [(3, "J2", 1, "A"), (4, "J2", 2, "B")])
    with pytest.raises(ValueError, match="Repeated"):
        check_pad_map(board + board, pins)
