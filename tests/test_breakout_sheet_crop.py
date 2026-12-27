from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image, ImageDraw
from unittest.mock import patch
from breakout_sheet import Page, mixed_overview


class SchematicCropTests(unittest.TestCase):
    def test_survey_labels_contact_markers_without_claiming_component_fit(self):
        board = dict(title="Test", breakout_pcb_width=20, breakout_pcb_height=10,
                     interface=dict(kind="mixed", pin_descriptions={"A":"End contact"},
                                    connectors=[dict(ref="J1", family="contact_row", angle=0,
                                                     location_only=True, direction=1, signals=["A"], pads=[1])]))
        with patch("breakout_sheet.Page") as page:
            mixed_overview(board, None)
            self.assertIn("Estimated contact positions", page.call_args.args[2])
            labels = [c.args[2] for c in page.return_value.text.call_args_list]
            self.assertIn("Markers show estimated centres. Copper and drills are unknown.", labels)

    def test_survey_uses_guide_aliases_but_preserves_signal_descriptions(self):
        board = dict(title="Test",breakout_pcb_width=20,breakout_pcb_height=10,
                     interface=dict(kind="mixed",pin_names={"HOST_GND":"GND","PWR_GND":"GND"},
                                    pin_descriptions={"HOST_GND":"Host return","PWR_GND":"Power return"},
                                    connectors=[dict(ref="J1",family="contact_row",angle=0,direction=1,
                                                     signals=["HOST_GND","PWR_GND"],pads=[1,2])]))
        with patch("breakout_sheet.Page") as page:
            mixed_overview(board, None)
            labels = [c.args[2] for c in page.return_value.text.call_args_list]
        self.assertEqual(labels.count("GND"),4)
        self.assertIn("Power return",labels)
        self.assertIn("Host return",labels)
        self.assertNotIn("HOST_GND",labels)

    def test_wide_schematic_retains_third_row(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            source = Image.new('RGBA', (1000, 1000), 'white')
            draw = ImageDraw.Draw(source)
            draw.rectangle((490, 245, 510, 265), fill='black')
            draw.rectangle((490, 765, 510, 785), fill='black')
            source.save(path / 'schematic.png')
            page = Page.__new__(Page)
            page.images = path
            page.paper = Image.new('RGB', (300, 300), 'white')
            page.figure('schematic', 0, 0, 300, 300, wide=9)
            rows = [y for y in range(300) if any(page.paper.getpixel((x, y))[0] < 100 for x in range(300))]
            self.assertGreater(max(rows) - min(rows), 200)
