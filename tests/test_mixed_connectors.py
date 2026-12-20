from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import yaml
from xml.etree import ElementTree as ET

from breakout_interface import connector_rows, build
from breakout_pinout import inventory, svg
from action_generate_breakout import study_gaps

ROOT = Path(__file__).resolve().parents[1]
PART = 'electronic_breakout_output_relay_2_channel_black_pcb_aliexpress'

class MixedConnectorTests(unittest.TestCase):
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

    def test_rejects_duplicate_pads(self):
        self.board['interface']['connectors'][0]['pads']=[1,1,3]
        with self.assertRaisesRegex(ValueError, 'permutation'):
            connector_rows(self.board['interface'])

    def test_kicad_maps_physical_contacts_to_local_pads(self):
        with TemporaryDirectory() as tmp:
            target = Path(tmp)
            build(self.board, target, ROOT.parent/'oomp_electronic_version_5/parts', Path('C:/Program Files/KiCad/10.99/share/kicad'))
            pcb=(target/'working.kicad_pcb').read_text(encoding='utf-8')
            sch=(target/'working.kicad_sch').read_text(encoding='utf-8')
            self.assertRegex(pcb, r'\(pad "3"[^\n]*\(net "/NC1"\)')
            self.assertRegex(pcb, r'\(pad "1"[^\n]*\(net "/NO1"\)')
            for pin in ('NC1','COM1','NO1','NC2','COM2','NO2'):
                self.assertIn(f'(label "{pin}"',sch)

if __name__ == '__main__': unittest.main()
