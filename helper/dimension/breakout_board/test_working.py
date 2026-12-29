import unittest
from xml.etree import ElementTree as ET

from helper._framework.discovery import registry
from helper._framework.validation import read
from helper.catalogue import lookup


class TestBreakout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.helper = registry().require("dimension/breakout_board")
        cls.samples = [read(p) for p in cls.helper.examples]

    def check_geometry(self, container, data, scale):
        outline = container.find("{*}rect[@rx]")
        self.assertAlmostEqual(float(outline.get("width")), data["width"]*scale)
        self.assertAlmostEqual(float(outline.get("height")), data["height"]*scale)
        self.assertAlmostEqual(float(outline.get("rx")), data["corner_radius"]*scale)
        x = float(outline.get("x"))
        top = float(outline.get("y"))
        holes = container.findall("{*}circle")
        self.assertEqual(len(holes), len(data["holes"]))
        for circle, (u, v) in zip(holes, data["holes"]):
            self.assertAlmostEqual((float(circle.get("cx"))-x)/scale, u)
            self.assertAlmostEqual((float(circle.get("cy"))-top)/scale, v)
            self.assertAlmostEqual(2*float(circle.get("r"))/scale, data["hole_diameter"])

    def test_large_profile_fits_above_title_block(self):
        # The board generator calls action directly, including for sizes beyond the example UI.
        from helper.dimension.breakout_board.working import action
        data = dict(self.samples[1], width=138, height=56, holes=[])
        sheet = ET.fromstring(action(**data))
        outline = sheet.find("{*}rect[@rx]")
        for axis, size, lo, hi in (("x","width",221,286), ("y","height",134,166)):
            start = float(outline.get(axis))
            self.assertGreaterEqual(start, lo)
            self.assertLessEqual(start + float(outline.get(size)), hi)
        self.assertIn("SCALED PROFILE", set(sheet.itertext()))

    def test_same_plan_and_physical_check(self):
        self.assertEqual(len(self.samples), 4)
        for i, k in ((0, 5), (2, 4)):
            data, companion = self.samples[i:i+2]
            self.assertEqual(dict(data, paper="a4"), companion)
            part = lookup(data["part_id"])
            self.assertEqual(registry().select("dimension", part)[0].key, self.helper.key)
            focused = ET.fromstring(self.helper.run(**data))
            sheet = ET.fromstring(self.helper.run(**companion))
            self.assertEqual((sheet.get("width"), sheet.get("height")), ("297mm", "210mm"))
            group = "{*}g[@id='mounting-plan']"
            self.assertEqual(ET.tostring(focused.find(group)), ET.tostring(sheet.find(group)))
            self.assertIsNone(focused.find("{*}g[@id='board-profile']"))
            profile = sheet.find("{*}g[@id='board-profile']")
            bores = profile.findall("{*}clipPath/{*}circle")
            self.assertEqual([[float(c.get("cx")), float(c.get("cy"))] for c in bores], data["holes"])
            self.check_geometry(focused.find(group), data, k)
            origin = focused.find(".//{*}g[@id='coordinate-origin']/{*}circle")
            board = focused.find(group).find("{*}rect")
            self.assertAlmostEqual(float(origin.get("cx")), float(board.get("x")))
            self.assertAlmostEqual(float(origin.get("cy")), float(board.get("y")))
            self.check_geometry(sheet, data, 1)
            ids = [node.get("id") for node in sheet.iter() if node.get("id")]
            self.assertEqual(len(ids), len(set(ids)))
            texts = {node.text for node in sheet.findall(".//{*}text")}
            self.assertTrue({"1:1", f"{k}:1", "MD5-6", "BIP39", "NTS", "(0,0)",
                             "ABSOLUTE HOLE COORDINATES", "(0,0) upper left  ·  +X right  ·  +Y down"} <= texts)
            rows = [n.text for n in sheet.findall("{*}text") if 92 < float(n.get("y")) < 122]
            for j, (u, v) in enumerate(data["holes"]):
                self.assertEqual(rows[4*j:4*j+4],
                                 [f"H{j+1}", f"{u:.2f}", f"{v:.2f}", f"{data['hole_diameter']:.2f}"])
            expected = ({"24", "14", "4 × Ø3.2 THRU", "DF0479"} if i == 0 else
                        {"29.21", "16.51", "3.81", "2 × Ø2.7 THRU", "95A7DD"})
            self.assertTrue(expected <= texts)

    def test_table_uses_input_order_and_kicad_top_origin(self):
        data = self.samples[3]
        svg = ET.fromstring(self.helper.run(**data))
        self.check_geometry(svg.find("{*}g[@id='mounting-plan']"), data, 4)
        cells = [n.text for n in svg.findall("{*}text") if 92 < float(n.get("y")) < 122]
        self.assertEqual(cells, ["H1", "3.81", "20.32", "2.70", "H2", "33.02", "3.81", "2.70"])

    def test_staggered_four_holes_have_coordinates_not_grid_pitch(self):
        from helper.dimension.breakout_board.working import action
        data = dict(part_id="electronic_breakout_test", width=40, height=60,
                    thickness=1.6, corner_radius=0, hole_diameter=3,
                    holes=[[3.1, 15.8], [36.9, 15.8], [7, 52.9], [33.2, 52.9]])
        for paper in ("standalone", "a4"):
            svg = ET.fromstring(action(**data, paper=paper))
            texts = set(svg.itertext())
            for label in ("H1  X 3.1  Y 15.8", "H2  X 36.9  Y 15.8",
                          "H3  X 7  Y 52.9", "H4  X 33.2  Y 52.9"):
                self.assertIn(label, texts)
            self.assertNotIn("33.8", texts)  # no misleading grid pitch

    def test_small_board_pair_uses_coordinate_schedule(self):
        from helper.dimension.breakout_board.working import action
        svg = ET.fromstring(action("electronic_breakout_test", 15, 15, 1.6, 0, 2.8,
                                   [[1.8, 7.15], [13.2, 7.15]], paper="a4"))
        texts = set(svg.itertext())
        self.assertIn("H1  X 1.8  Y 7.15", texts)
        self.assertIn("H2  X 13.2  Y 7.15", texts)
        self.assertIn("2 × Ø2.8 THRU", texts)

    def test_narrow_four_hole_grid_uses_coordinate_schedule(self):
        from helper.dimension.breakout_board.working import action
        holes = [[2, 2], [22.2, 2], [2, 40], [22.2, 40]]
        for paper in ("standalone", "a4"):
            svg = ET.fromstring(action("electronic_breakout_test", 24.2, 42, 1.6, 0, 2.2, holes, paper=paper))
            texts = set(svg.itertext())
            for index, (x, y) in enumerate(holes, 1):
                self.assertIn(f"H{index}  X {x}  Y {y}", texts)
            self.assertIn("4 × Ø2.2 THRU", texts)

    def test_single_hole_shows_position_in_both_outputs(self):
        from helper.dimension.breakout_board.working import action
        for paper in ("standalone", "a4"):
            svg = ET.fromstring(action("electronic_breakout_test", 13, 33, 1.6, 0, 3.3, [[6.5, 10.5]], paper=paper))
            texts = set(svg.itertext())
            self.assertIn("H1  X 6.5  Y 10.5", texts)
            self.assertIn("1 × Ø3.3 THRU", texts)

    def test_ear_labels_clear_both_ends_of_a_stepped_outline(self):
        from helper.dimension.breakout_board.working import action
        outline = dict(outer=[[3.5,0],[23.5,0],dict(via=[27,3.5],to=[23.5,7]),
                              [20,7],[20,13],[7,13],[7,7],[3.5,7],dict(via=[0,3.5],to=[3.5,0])])
        for paper in ("standalone", "a4"):
            svg = ET.fromstring(action("electronic_breakout_test", 27, 13, 1.6, 0, 3.3,
                                       [[3.5,3.5],[23.5,3.5]], paper=paper, outline=outline))
            plan = svg.find("{*}g[@id='mounting-plan']")
            centers = [float(c.get("cx")) for c in plan.findall("{*}circle")]
            tags = {t.text:float(t.get("x")) for t in plan.findall("{*}text") if t.text in ("H1","H2")}
            self.assertGreater(tags["H1"], centers[0]+10)
            self.assertLess(tags["H2"], centers[1]-10)

    def test_bore_labels_clear_inward_recesses(self):
        from helper.dimension.breakout_board.working import action
        profile = dict(outer=[[0,0],[20,0],[20,16],[15.4,16],[15.4,13],
                              [14,13],[14,16],[6,16],[6,13],[4.6,13],[4.6,16],[0,16],[0,0]])
        svg = ET.fromstring(action("electronic_breakout_test",20,16,1.6,0,2.9,
                                   [[2.35,13.65],[17.65,13.65]],outline=profile))
        labels = {t.text:float(t.get("x")) for t in svg.findall(".//{*}text") if t.text in ("H1","H2")}
        self.assertEqual(labels, {"H1":56, "H2":166})

    def test_vertical_hole_pair_uses_coordinate_schedule(self):
        from helper.dimension.breakout_board.working import action
        for paper in ("standalone", "a4"):
            svg = ET.fromstring(action("electronic_breakout_test", 18.4, 21, 1.6, 0, 2.7,
                                       [[2.6, 3.1], [2.6, 16.8]], paper=paper))
            texts = set(svg.itertext())
            self.assertIn("H1  X 2.6  Y 3.1", texts)
            self.assertIn("H2  X 2.6  Y 16.8", texts)

    def test_three_hole_pattern_uses_coordinates_in_both_views(self):
        from helper.dimension.breakout_board.working import action
        holes = [[4, 2], [34, 2], [34, 20]]
        for paper in ("standalone", "a4"):
            svg = ET.fromstring(action("electronic_breakout_test", 38, 22, 1.6, 0, 2.5, holes, paper=paper))
            texts = set(svg.itertext())
            for index, (x, y) in enumerate(holes, 1):
                self.assertIn(f"H{index}  X {x}  Y {y}", texts)
            self.assertIn("3 × Ø2.5 THRU", texts)
            self.assertEqual(len(svg.find("{*}g[@id='mounting-plan']").findall("{*}circle")), 3)

    def test_five_and_six_bores_preserve_order_and_fit_both_schedules(self):
        # Deliberately stagger the two groups. The drawing must not snap a grid.
        points = [[2, 2], [16, 2], [34, 2], [2, 16], [17, 16], [34, 15.5]]
        for count in (5, 6):
            data = dict(self.samples[0], width=36, height=18, hole_diameter=2,
                        corner_radius=0, holes=points[:count])
            focused, sheet = [ET.fromstring(self.helper.run(**dict(data, paper=mode)))
                              for mode in ("standalone", "a4")]
            plan = "{*}g[@id='mounting-plan']"
            self.assertEqual(ET.tostring(focused.find(plan)), ET.tostring(sheet.find(plan)))
            self.assertEqual(len(focused.find(plan).findall("{*}circle")), count)
            self.assertIn(f"{count} × Ø2 THRU", set(sheet.itertext()))
            self.check_geometry(sheet, data, 1)
            rows = [n.text for n in sheet.findall("{*}text") if 92 < float(n.get("y")) < 122]
            for i, (x, y) in enumerate(points[:count]):
                self.assertIn(f"H{i+1}  X {x}  Y {y}", set(focused.itertext()))
                self.assertEqual(rows[4*i:4*i+4], [f"H{i+1}", f"{x:.2f}", f"{y:.2f}", "2.00"])

    def test_array_order_and_coordinate_schedule(self):
        holes = [[x, y] for y in (5, 27) for x in (3, 29, 35, 61, 67, 93, 99, 125)]
        holes.reverse()
        data = dict(self.samples[0], width=128, height=32, hole_diameter=3,
                    corner_radius=0, holes=holes)
        plans = []
        for mode in ("standalone", "a4"):
            svg = ET.fromstring(self.helper.run(**dict(data, paper=mode)))
            plan = svg.find("{*}g[@id='mounting-plan']")
            plans.append(ET.tostring(plan))
            self.assertEqual(len(plan.findall("{*}circle")), 16)
            labels = [n.text for n in svg.findall("{*}text")]
            for i,(x,y) in enumerate(holes, 1):
                start = labels.index(f"H{i}")
                self.assertEqual(labels[start:start+4], [f"H{i}",f"{x:.2f}",f"{y:.2f}","3.00"])
        self.assertEqual(*plans)

    def test_sixth_hole_checked_and_oversized_array_rejected(self):
        from helper.dimension.breakout_board.working import action
        holes = [[3, 3], [15, 3], [27, 3], [3, 15], [15, 15]]
        for tail, reason in (([[15, 16]], "Overlapping"), ([[29, 14]], "edge"),
                             ([[27, 15], [15, 9]], "overlapping array columns"),
                             ([[27, 15]]*12, "up to 16")):
            with self.assertRaisesRegex(ValueError, reason):
                action("electronic_breakout_test", 30, 18, 1.6, 0, 2, holes+tail)

    def test_diagonal_pair_uses_its_measured_coordinates(self):
        svg = ET.fromstring(self.helper.run(**dict(self.samples[0], holes=[[10, 9], [20, 11]])))
        self.assertIn("H1  X 10  Y 9", set(svg.itertext()))
        self.assertIn("H2  X 20  Y 11", set(svg.itertext()))

    def test_offset_diagonal_pair_reserves_space_for_centre_dimensions(self):
        from .working import action
        for paper in ("standalone", "a4"):
            svg = ET.fromstring(action("electronic_breakout_test", 62, 36, 1.6, 0,
                                       3, [[23,14],[49,31.5]], paper))
            self.assertIn("H1  X 23  Y 14", set(svg.itertext()))
            self.assertIn("H2  X 49  Y 31.5", set(svg.itertext()))

    def test_invalid_or_unsafe_geometry(self):
        for changes in (
            {"holes": [[1.65, 1.65], [27, 17]]},  # clears straight edges but clips the corner
            {"holes": [[3, 3], [3, 3]]},
            {"holes": [[3, 3], [4, 4]]},
            {"holes": [[3, 3], [27, 17], [3, 3]]},
            {"holes": [[3, 3], [float("nan"), 17]]},
            {"holes": [[3, 3], [True, 17]]},
            {"holes": [[3, 3], [27]]},
            {"height": 12, "corner_radius": 6},
            {"hole_diameter": 0},
            {"paper": "letter"},
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.helper.run(**dict(self.samples[0], **changes))
