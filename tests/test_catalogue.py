"""Catalogue checks for the featured boards and isolated synthetic records."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from action_generate_navigation import generate, OUTPUTS, ROOT
from tools.catalogue_layout import LAYOUT


class FeaturedBoardsTests(unittest.TestCase):
    def test_each_gallery_slot_matches_one_definition_including_unbuilt_boards(self):
        sources = ROOT / "config" / "part_details"
        for pattern, *_, title in LAYOUT:
            with self.subTest(board=title):
                matches = [p.name for p in sources.glob(pattern) if (p / "working.yaml").is_file()]
                self.assertEqual(len(matches), 1, matches)


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.key = "electronic_breakout_output_relay"
        self.src = self.root/"config/part_details"/self.key/"working.yaml"
        self.src.parent.mkdir(parents=True)
        self.src.write_text("taxonomy_1: electronic\ntaxonomy_2: breakout\ntaxonomy_3: output\ntaxonomy_4: relay\n")
        self.nav = self.root/"navigation"
        self.leaf = self.nav/"electronic/breakout/output/relay"

    def test_listing_and_retired_leaf(self):
        row, = generate(self.root)
        self.assertEqual(row.status, "Listing only")
        self.assertEqual((self.leaf/"oomp_id.txt").read_text().strip(), self.key)
        self.assertTrue((self.leaf/row.link(self.leaf)).samefile(self.src))
        notes = self.leaf/"notes.md"
        notes.write_text("Keep")
        self.src.unlink()
        generate(self.root)
        self.assertEqual(list(self.leaf.iterdir()), [notes])

    def test_scale_is_distinct_from_build_status(self):
        self.src.write_text(self.src.read_text() +
            "breakout_pcb_width: 20\nbreakout_pcb_height: 10\n"
            "photo_metrology:\n  provisional: {pitch_mm: 2.54, basis: visible strip}\n")
        row, = generate(self.root)
        entry, = json.loads((self.nav/"catalogue.json").read_bytes())
        self.assertEqual(entry["status"], "Listing only")
        self.assertEqual(entry["geometry_status"], "provisional")
        self.assertEqual(entry["scale_assumption"]["pitch_mm"], 2.54)
        self.assertIn("2.54 mm pitch assumed", row.size)
        self.assertIn("Provisional scale", (self.leaf/"README.md").read_text(encoding="utf-8"))

    def test_complete_sheet_below_board_and_stale_assets_hidden(self):
        folder = self.root/"parts"/self.key
        for asset in OUTPUTS.values():
            path = folder/asset
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"test")
        previews = folder/"oomp_normalized/presentation/previews"
        previews.mkdir()
        for file in ("pcb_isometric.webp", "dimensions_a4.webp"):
            (previews/file).write_bytes(b"test")
        marker = folder/"oomp_normalized/definition.sha256"
        marker.write_text(sha256(self.src.read_bytes()).hexdigest())
        row, = generate(self.root)
        html = row.thumbnail(self.nav)
        self.assertLess(html.index("pcb_isometric.webp"), html.index("dimensions_a4.webp"))
        self.assertIn("dimensions_a4.pdf", html)
        self.src.write_text(self.src.read_text()+"title: Changed\n")
        row, = generate(self.root)
        self.assertEqual(row.status, "Rebuild needed")
        self.assertFalse(row.thumbnail(self.nav))
        self.assertEqual(json.loads((self.nav/"catalogue.json").read_bytes())[0]["assets"], {})

    def test_published_files_do_not_hide_fatal_kicad_errors(self):
        folder = self.root/"parts"/self.key
        for asset in OUTPUTS.values():
            path = folder/asset
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"test")
        cad = folder/"oomp_normalized/oomp"
        drc = cad/"working.kicad.drc"
        opened = "[unconnected_items]: intentionally open\n    Rule: unconnected; error\n"
        drc.write_text(opened)
        self.assertEqual(generate(self.root)[0].status, "Interface study")
        drc.write_text(opened + "[copper_edge_clearance]: too close\n    Rule: edge; error\n")
        self.assertEqual(generate(self.root)[0].status, "Rebuild needed")
        self.assertEqual(json.loads((self.nav/"catalogue.json").read_bytes())[0]["assets"], {})
        drc.write_text("")
        (cad/"working.kicad.erc").write_text("ERC messages: 1 Errors 1 Warnings 0")
        self.assertEqual(generate(self.root)[0].status, "Rebuild needed")
