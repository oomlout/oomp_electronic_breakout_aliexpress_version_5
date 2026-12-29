from pathlib import Path
from kicad_agents.oomp_library import parts_path
from tempfile import TemporaryDirectory
import unittest
import yaml
from xml.etree import ElementTree as ET

from breakout_interface import connector_rows, build
from breakout_mixed import bank_footprint, pad_positions
from breakout_pinout import inventory, svg
from action_generate_breakout import study_gaps

ROOT = Path(__file__).resolve().parents[1]
PART = 'electronic_breakout_output_relay_2_channel_black_pcb_aliexpress'

class MixedConnectorTests(unittest.TestCase):
    def test_uneven_contact_tiers_protect_neighbouring_labels(self):
        from breakout_mixed import contact_tiers
        sizes = [10,8,8,6,3,3,2,2,3,3,2,2,2,2,1,2,2]
        ys = contact_tiers(sizes)
        self.assertEqual(len(ys), 5)
        centres = [round(y/2.54) for y in ys]
        radii = [(max(sizes[i:i+4])+3)/2 for i in range(0,len(sizes),4)]
        for i,y in enumerate(ys):
            self.assertAlmostEqual(y, centres[i]*2.54)
            if i:
                self.assertGreaterEqual(centres[i]-centres[i-1]-radii[i]-radii[i-1],1)
        self.assertLess(ys[-1]+radii[-1]*2.54,168)
        self.assertEqual(contact_tiers([1]*13),[55.88,86.36,116.84,147.32])
        with self.assertRaisesRegex(ValueError,"Too many"):
            contact_tiers([10]*21)

    def setUp(self):
        self.board = yaml.safe_load((ROOT/'config/part_details'/PART/'working.yaml').read_bytes())
        self.board['id'] = PART

    def test_accepted_contacts_and_pad_order_flow_to_guide(self):
        rows = connector_rows(self.board['interface'])
        self.assertEqual([[p.signal for p in row] for row in rows[:2]], self.board['contact_map']['order_left_to_right'])
        self.assertEqual([[p.pad for p in row] for row in rows[:2]], [[3,2,1],[3,2,1]])
        pins = inventory(self.board)
        self.assertEqual([p[0] for p in pins], list(range(1,14)))
        doc = ET.fromstring(svg(self.board))
        texts = [x.text for x in doc.findall('.//{*}text')]
        for contact, description in self.board['contact_map']['descriptions'].items():
            self.assertGreaterEqual(texts.count(contact),2)
            self.assertIn(description,texts)
        self.assertEqual(study_gaps(self.board), [])

    def test_six_bores_reach_the_mixed_pcb_in_source_order(self):
        land = dict(ref="J1", family="solder_land", id="study_solder_land",
                    pitch_mm=1.5, size_mm=[1, 1], angle=0, direction=1,
                    pad1_mm=[10, 8], pads=[1], signals=["P1"])
        centres = [[-12, 6], [0, 6], [12, 6], [-12, -6], [1, -6], [12, -6]]
        board = dict(id="electronic_breakout_test", title="Test", breakout_pcb_width=30,
                     breakout_pcb_height=18, thickness_mm=1.6, corner_radius_mm=0,
                     mounting_holes=centres, hole_diameter_mm=2,
                     interface=dict(kind="mixed", connectors=[land]),
                     components=[dict(item="Solder lands", status="unmatched")])
        self.assertEqual(study_gaps(board), [])
        with TemporaryDirectory() as tmp:
            target = Path(tmp)
            build(board, target, ROOT, ROOT)
            pcb = (target/"working.kicad_pcb").read_text(encoding="utf-8")
            bores = [line for line in pcb.splitlines() if "(gr_circle" in line and "Edge.Cuts" in line]
            self.assertEqual(len(bores), 6)
            for line, (x, y) in zip(bores, centres):
                self.assertIn(f"(center {115.0+x} {89.0-y})", line)
        self.assertTrue(study_gaps(dict(board, mounting_holes=centres*3)))
        self.assertTrue(study_gaps(dict(board, hole_diameter_mm=None)))

    def test_rejects_duplicate_pads(self):
        self.board['interface']['connectors'][0]['pads']=[1,1,3]
        with self.assertRaisesRegex(ValueError, 'permutation'):
            connector_rows(self.board['interface'])

    def test_axis_and_physical_order_for_rotated_rows(self):
        for family, angles in (("terminal_block", [0, 270, 180, 90]), ("header", [90, 0, 270, 180])):
            for index, angle in enumerate(angles):
                reverse = index >= 2
                vertical = index % 2
                point = (4, 8) if vertical else (8, 4)
                row = dict(ref="J1", family=family, pitch_mm=4, angle=angle,
                           pads=[2,1] if reverse else [1,2], direction=-1 if reverse else 1,
                           pad1_mm=point if reverse else (4,4))
                self.assertEqual(pad_positions(row), [(4,4), point])
                with self.assertRaisesRegex(ValueError, "direction"):
                    pad_positions(dict(row, direction=-row["direction"]))

    def test_vertical_guide_has_a_pad_and_signal_for_each_row_position(self):
        row = self.board['interface']['connectors'][2]
        row.update(ref='J1', angle=0, pad1_mm=[2,10])
        self.board['interface']['connectors'] = [row]
        guide = ET.fromstring(svg(self.board))
        dots = guide.findall('.//{*}circle')
        self.assertEqual(len(dots), len(row['signals']))
        self.assertEqual(len({dot.get('cx') for dot in dots}), 1)
        self.assertEqual(len({dot.get('cy') for dot in dots}), len(row['signals']))

    def test_single_contact_reference_can_be_placed_to_the_left(self):
        self.board['interface']['connectors'] = [dict(
            ref='J1', family='solder_land', id='study_solder_land', pitch_mm=2,
            size_mm=[1, 1], location_only=True, outline='rect', angle=0,
            direction=1, pad1_mm=[5, 5], pads=[1], signals=['TEST'], ref_side='left')]
        self.board['interface']['pin_descriptions'] = {'TEST': 'Test contact.'}
        self.board['mounting_holes'] = []
        guide = ET.fromstring(svg(self.board))
        reference = next(x for x in guide.findall('.//{*}text') if x.text == 'J1')
        contact = guide.find('.//{*}circle')
        self.assertLess(float(reference.get('x')), float(contact.get('cx')))

    def test_vertical_single_locations_have_independent_side_leaders(self):
        self.board['mounting_holes'] = []
        self.board['interface']['connectors'] = [dict(
            ref=f'J{i}', family='solder_land', id='study_solder_land', pitch_mm=1,
            size_mm=[0.8, 0.8], location_only=True, outline='circle', angle=0,
            direction=1, pad1_mm=[25, 5+i*1.27], pads=[1], signals=[f'AUX{i}'],
            label_edge='right') for i in range(1, 5)]
        self.board['interface']['pin_descriptions'] = {f'AUX{i}': 'Unknown.' for i in range(1, 5)}
        guide = ET.fromstring(svg(self.board))
        leaders = [n.get('points').split() for n in guide.findall('.//{*}polyline')]
        leaders = [p for p in leaders if len(p) == 2 and p[0] != p[1]]
        circles = guide.findall('.//{*}circle')
        centres = {(c.get('cx'), c.get('cy')) for c in circles}
        horizontal = [p for p in leaders if tuple(p[0].split(',')) in centres
                      and p[0].split(',')[1] == p[1].split(',')[1]]
        self.assertEqual(len(horizontal), 4)
        self.assertEqual(len({p[0].split(',')[1] for p in horizontal}), 4)
        from kicad_agents.check_breakout_study import check_guide
        check_guide(ET.ElementTree(guide), inventory(self.board))

    def test_bank_preserves_pads_and_outer_margins(self):
        row = dict(id="Header", family="header", pitch_mm=2.54, pads=[1,2])
        mod = '(footprint\n  "Header"\n(fp_rect (start -1.77 -1.77) (end 1.77 4.32) (layer "F.CrtYd"))\n(pad "2" thru_hole rect (at 0 2.54)))'
        self.assertEqual(bank_footprint(row, mod), ("Header", mod))
        for face, rect in (("left", "-1.27 -1.77) (end 1.77 4.32"),
                           ("right", "-1.77 -1.77) (end 1.27 4.32"),
                           ("ends", "-1.77 -1.27) (end 1.77 3.81")):
            name, local = bank_footprint(dict(row, bank_faces=face), mod)
            self.assertIn(f'"{name}"', local)
            self.assertIn(rect, local)
            self.assertEqual(local.split("(pad")[1], mod.split("(pad")[1])
        with self.assertRaises(ValueError):
            bank_footprint(dict(row, bank_faces="left", pitch_mm=5), mod)

    def test_split_pair_labels_use_opposite_edges(self):
        row = self.board['interface']['connectors'][2]
        row.update(ref="J1", angle=0, pad1_mm=[20,10], pads=[1,2],
                   signals=row["signals"][:2], label_edge="split")
        self.board["interface"]["connectors"] = [row]
        guide = ET.fromstring(svg(self.board))
        # A straight escape has no corners. Offset labels have two short
        # bevels and a separate white clearance path underneath.
        leaders = [node.get("points").split() for node in guide.findall(".//{*}polyline")
                   if node.get("stroke") == "#00B1B7"
                   and len({p.split(",")[1] for p in node.get("points").split()}) > 1]
        self.assertEqual(len(leaders), 2)
        for index, path in enumerate(leaders):
            self.assertEqual(float(path[0].split(",")[1]) > float(path[-1].split(",")[1]), index==0)

    def test_single_pad_row_omits_upright_body_and_shows_bores(self):
        row = self.board['interface']['connectors'][2]
        row.update(ref='J1', pads_only=True)
        self.board['interface']['connectors'] = [row]
        self.board['mounting_holes'] = [[-12, 12], [12, -12]]
        self.board.pop('study_geometry', None)
        guide = ET.fromstring(svg(self.board))
        self.assertEqual(len(guide.findall('.//{*}circle')), 2 + len(row['signals']))
        with TemporaryDirectory() as tmp:
            target = Path(tmp)
            build(self.board, target, parts_path(ROOT), Path('C:/Program Files/KiCad/10.99/share/kicad'))
            pcb = (target/'working.kicad_pcb').read_text(encoding='utf-8')
            self.assertNotIn('(model ', pcb)
            self.assertEqual(pcb.count('(pad "'), len(row['signals']))

    def test_missing_native_model_allowed_only_for_pads_only(self):
        row = self.board['interface']['connectors'][2]
        row.update(ref='J1', pads_only=True)
        self.board['interface']['connectors'] = [row]
        self.board.pop('study_geometry', None)
        catalog = parts_path(ROOT)
        with TemporaryDirectory() as tmp:
            target = Path(tmp)/'pads'
            build(self.board, target, catalog, Path(tmp)/'empty-share')
            pcb = (target/'working.kicad_pcb').read_text(encoding='utf-8')
            self.assertNotIn('(model ', pcb)
            self.assertEqual(pcb.count('(pad "'), len(row['signals']))
            row['pads_only'] = False
            with self.assertRaises(FileNotFoundError):
                build(self.board, Path(tmp)/'body', catalog, Path(tmp)/'empty-share')

    def test_sixteen_contact_symbols_stay_above_a4_title_block(self):
        self.board['interface']['connectors'] = [dict(
            ref=f'J{i}', family='solder_land', id='study_solder_land', pitch_mm=2,
            size_mm=[1, 1], location_only=True, outline='circle', angle=0,
            direction=1, pad1_mm=[5+(i%4)*2, 5+(i//4)*2], pads=[1],
            signals=[f'S{i}']) for i in range(1, 17)]
        self.board['interface']['land_location_note'] = 'Locations only.'
        self.board['components'].append(dict(item='Solder lands', status='unmatched'))
        self.board['study_geometry'] = {'contact_relief_mm': 0.05}
        from unittest.mock import patch
        with TemporaryDirectory() as tmp, patch('breakout_envelopes.write_step'):
            target = Path(tmp)
            build(self.board, target, parts_path(ROOT), Path(tmp))
            schematic = (target/'working.kicad_sch').read_text(encoding='utf-8')
            self.assertRegex(schematic, r'\(at 190\.5 147\.32\d* 0\)')
            self.assertNotIn('(at 190.5 194.31 0)', schematic)

    def test_kicad_maps_physical_contacts_to_local_pads(self):
        with TemporaryDirectory() as tmp:
            target = Path(tmp)
            build(self.board, target, parts_path(ROOT), Path('C:/Program Files/KiCad/10.99/share/kicad'))
            pcb=(target/'working.kicad_pcb').read_text(encoding='utf-8')
            sch=(target/'working.kicad_sch').read_text(encoding='utf-8')
            self.assertRegex(pcb, r'\(pad "3"[^\n]*\(net "/NC1"\)')
            self.assertRegex(pcb, r'\(pad "1"[^\n]*\(net "/NO1"\)')
            for pin in ('NC1','COM1','NO1','NC2','COM2','NO2'):
                self.assertIn(f'(label "{pin}"',sch)

    def test_unmatched_solder_land_is_not_a_header(self):
        self.board['interface']['connectors'] = [dict(
            ref='J1', family='solder_land', id='study_solder_land', pitch_mm=2,
            size_mm=[1.5, 1.8], angle=0, direction=1, pad1_mm=[5, 5],
            pads=[1], signals=['IN_POS'])]
        self.board['components'] = [dict(item='Solder lands', status='unmatched')]
        self.board['interface']['pin_descriptions'] = {'IN_POS': 'Input positive contact.'}
        self.board['mounting_holes'] = []
        self.board.pop('study_geometry', None)
        with TemporaryDirectory() as tmp:
            target = Path(tmp)
            build(self.board, target, parts_path(ROOT), Path('C:/Program Files/KiCad/10.99/share/kicad'))
            pcb = (target/'working.kicad_pcb').read_text(encoding='utf-8')
            sch = (target/'working.kicad_sch').read_text(encoding='utf-8')
            self.assertIn('(pad "1" smd rect', pcb)
            self.assertIn('(size 1.5 1.8)', pcb)
            self.assertIn('(net "/IN_POS")', pcb)
            self.assertNotIn('(model ', pcb)
            self.assertIn('(label "IN_POS"', sch)
            self.assertIn('generated land pattern', (target/'matches.json').read_text(encoding='utf-8'))
            self.assertIn('IN_POS', (target/'libraries/OOMP.kicad_sym').read_text(encoding='utf-8') + sch)
            guide = ET.fromstring(svg(self.board))
            self.assertIn('IN_POS', [n.text for n in guide.findall('.//{*}text')])

    def test_location_only_contacts_preserve_centres_labels_and_separate_real_copper(self):
        import json
        from unittest.mock import patch
        from kicad_agents.check_breakout_study import (
            check_layout, check_matches, check_pad_map, location_contacts)
        lands = [dict(ref=f'J{i}', family='solder_land', id='study_solder_land',
                      pitch_mm=1.5, size_mm=[1.5, 1.5], angle=0, direction=1,
                      pad1_mm=[x, 2], pads=[1], signals=[f'P{i}'])
                 for i, x in enumerate((1, 5, 10), 1)]
        lands[0].update(location_only=True, outline='circle')
        lands[1].update(location_only=True, outline='rect')
        spec = dict(kind='mixed', connectors=lands, land_location_note='Drills unknown')
        self.board.update(interface=spec, components=[dict(item='Solder lands', status='unmatched')],
                          mounting_holes=[], study_geometry=dict(contact_relief_mm=0.04))
        with TemporaryDirectory() as tmp, patch('breakout_envelopes.write_step') as write_step:
            target = Path(tmp)
            build(self.board, target, ROOT, ROOT)
            geometry = write_step.call_args.args[0]
            self.assertEqual(geometry['cylinders'][0][2:], [1, 2, 0, .75, .04])
            self.assertEqual(geometry['boxes'][0][2:], [5, 2, 0, 1.5, 1.5, .04])
            self.assertEqual(self.board['study_geometry'], {'contact_relief_mm': .04})
            pcb = (target/'working.kicad_pcb').read_text(encoding='utf-8')
            sch = (target/'working.kicad_sch').read_text(encoding='utf-8')
            matches = json.loads((target/'matches.json').read_bytes())
            self.assertEqual(pcb.count('(pad "1" smd rect'), 1)
            self.assertIn('(net "/P3")', pcb)
            pins = inventory(self.board)
            locs = location_contacts(spec, sch)
            self.assertEqual(locs, {'J1','J2'})
            check_layout(self.board, pcb)
            check_pad_map(pcb, pins, locs)
            check_matches(spec, pins, matches)
            with self.assertRaisesRegex(ValueError, 'schematic contact'):
                location_contacts(spec, sch.replace('(label "P1"', '(label "P2"'))
            with self.assertRaisesRegex(ValueError, 'assignments'):
                check_pad_map(pcb.replace('"Contact 1" "P1"', '"Contact 1" "P2"'), pins, locs)
            with self.assertRaisesRegex(ValueError, 'drawing centre'):
                check_layout(self.board, pcb.replace('(at 101 82 0)', '(at 102 82 0)'))
            with self.assertRaisesRegex(ValueError, 'outline'):
                check_layout(self.board, pcb.replace('(end 0.75 0)', '(end 0.25 0)'))
            lands[0]['pad1_mm'] = [.1, 2]
            with self.assertRaisesRegex(ValueError, 'extends outside'):
                build(self.board, target, ROOT, ROOT)

if __name__ == '__main__': unittest.main()
