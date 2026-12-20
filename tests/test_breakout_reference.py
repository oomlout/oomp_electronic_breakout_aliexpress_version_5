from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import re
from unittest.mock import patch
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from action_generate_breakout import main, normalized, publish, study_gaps
from breakout_interface import header_rows, connector_rows


class ReferenceTests(unittest.TestCase):
    def test_ccw_preserves_signals_at_physical_positions(self):
        top, bottom = header_rows({"J1":["A","B","C"], "J2":["D","E","F"]})
        self.assertEqual([p.signal for p in top+bottom], list("CBADEF"))
        self.assertEqual([p.number for p in top+bottom], list(range(1,7)))
        self.assertEqual([p.pad for p in top+bottom], [1,2,3,1,2,3])
        self.assertEqual(top[0].connector, "J1")
        self.assertEqual(bottom[0].connector, "J2")

    def test_terminal_order_and_geometry(self):
        from helper.dimension.breakout_board.working import action
        spec = dict(kind="screw_terminal", terminal_id="example", J1=["A-", "A+", "B+", "B-"],
                    pitch_mm=5, pad_inset_mm=3)
        row, = connector_rows(spec)
        self.assertEqual([p.signal for p in row], spec["J1"])
        self.assertEqual([p.number for p in row], [1, 2, 3, 4])
        self.assertTrue(all(p.pad == p.number and p.connector == "J1" for p in row))
        with self.assertRaises(ValueError):
            connector_rows(dict(spec, J2=["E"]))
        with self.assertRaises(ValueError):
            connector_rows(dict(spec, legend=["A"]))
        b = dict(interface=spec, title="Test", breakout_pcb_width=32, breakout_pcb_height=26,
                 thickness_mm=1.6, corner_radius_mm=0, hole_diameter_mm=2.5,
                 mounting_holes=[[-13, -10], [13, -10]], components=[dict(item="Terminal")])
        self.assertEqual(study_gaps(b), [])
        self.assertIn("interface.pad_inset_mm", study_gaps(dict(b, interface=dict(spec, pad_inset_mm=None))))
        self.assertTrue(study_gaps(dict(b, components=[])))
        svg = action("example", 32, 26, 1.6, 0, 2.5, [[3, 23], [29, 23]])
        self.assertEqual(svg.count("<circle"), 2)
        self.assertIn("H2", svg)

    def test_plan_and_check_do_not_rebuild(self):
        part = "electronic_breakout_test_aliexpress"
        url = "https://www.aliexpress.com/item/123.html"
        definition = (f"taxonomy_1: electronic\ntaxonomy_2: breakout\ntaxonomy_3: test\n"
                      f"taxonomy_14: aliexpress\nwebpage_aliexpress: {url}\n").encode()
        with TemporaryDirectory() as tmp, patch("action_generate_breakout.ROOT", Path(tmp)), \
                patch("action_generate_breakout.os.chdir"), redirect_stdout(StringIO()) as output:
            root = Path(tmp)
            source = root/"config/part_details"/part
            source.mkdir(parents=True)
            (source/"working.yaml").write_bytes(definition)
            main(part, plan=True)
            self.assertIn(url, output.getvalue())
            self.assertIn("stop and ask", output.getvalue())
            self.assertFalse((root/"parts").exists())
            with self.assertRaises(ValueError):
                main("../"+part, plan=True)
            for folder in ("parts_source", "parts"):
                target = root/folder/part
                target.mkdir(parents=True)
                (target/"working.yaml").write_bytes(definition)
            for readme in ("README.md", "README_AI.md"):
                (target/readme).write_text("reference")
            stage = root/"stage"
            stage.mkdir()
            normalized(dict(id=part), stage, source)
            (stage/"definition.sha256").write_text(sha256(definition).hexdigest())
            norm = target/"oomp_normalized"
            publish(stage, norm)
            main(part, check=True)
            self.assertIn("measurement worksheet only", output.getvalue())
            edited = norm/"presentation/contact_sheet.png"
            edited.write_bytes(b"preserve")
            with self.assertRaisesRegex(ValueError, "edited generated"):
                main(part, check=True)
            with self.assertRaisesRegex(ValueError, "Preserve your edits"):
                publish(stage, norm)
            self.assertEqual(edited.read_bytes(), b"preserve")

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
