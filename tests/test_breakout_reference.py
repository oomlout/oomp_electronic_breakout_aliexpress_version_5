import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from action_generate_breakout import normalized
from breakout_interface import header_rows


class ReferenceTests(unittest.TestCase):
    def test_ccw_preserves_signals_at_physical_positions(self):
        top, bottom = header_rows({"J1":["A","B","C"], "J2":["D","E","F"]})
        self.assertEqual([p.signal for p in top+bottom], list("CBADEF"))
        self.assertEqual([p.number for p in top+bottom], list(range(1,7)))
        self.assertEqual([p.pad for p in top+bottom], [1,2,3,1,2,3])
        self.assertEqual(top[0].connector, "J1")
        self.assertEqual(bottom[0].connector, "J2")

    def test_worksheet_without_cad(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp)/"source"
            source.mkdir()
            for photo in (False, True):
                if photo:
                    (source/"reference").mkdir()
                    Image.new("RGB",(90,40),"green").save(source/"reference/top.png")
                stage = Path(tmp)/str(photo)
                stage.mkdir()
                normalized({"title":"Example","id":"board","interface":{"orientation":"Top"}},stage,source)
                pdf = (stage/"presentation/board_reference.pdf").read_bytes()
                self.assertEqual(len(re.findall(rb"/Type\s*/Page\b",pdf)), 1)
                self.assertTrue((stage/"presentation/contact_sheet.png").is_file())
                self.assertFalse((stage/"oomp/working.kicad_pcb").exists())
