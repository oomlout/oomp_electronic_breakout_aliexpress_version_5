import unittest

from action_generate_breakout import study_gaps
from breakout_interface import connector_rows
from helper.dimension.breakout_board.working import action
from oomp_labels import board_labels
from relay_study import expand


def sample(count):
    width = count * 16 + 4
    return dict(
        relay_count=count, listing_selection=dict(size=f"{count} Way", current_range="12V"),
        listing_review=dict(selected_variant=f"{count} Way, 12V"),
        title="example", breakout_pcb_width=width, breakout_pcb_height=45,
        thickness_mm=1.6, corner_radius_mm=0, mounting_holes=[],
        components=[dict(item="Block", oomp="block", status="candidate"),
                    dict(item="Pins", oomp="pins", status="candidate")],
        interface=dict(kind="relay_bank", mask="Black", terminal_id="block",
                       orientation="outputs at top", model_note="fit study",
                       mounting_note="Bores omitted", survey=[["a", "b"]] * 4,
                       channel_spacing_mm=16, pad_inset_mm=4,
                       headers=[dict(id="pins", labels=["A","B","C"], pad1_mm=[5,42])]),
        study_geometry=dict(channel_boxes=[["Relay","blue",0,18,0,15,18,15]]))


class RelayStudyTests(unittest.TestCase):
    def test_counts_and_positions(self):
        for n in (1,2,4,6,8):
            with self.subTest(count=n):
                b = sample(n)
                self.assertFalse(study_gaps(b))
                result = expand(b)
                self.assertNotIn("rows", b["interface"])
                self.assertEqual(len(result["study_geometry"]["boxes"]), n)
                rows = connector_rows(result["interface"])
                self.assertEqual(len(rows), n+1)
                self.assertEqual([p.pad for p in rows[0]], [3,2,1])
                self.assertEqual([p.signal for p in rows[0]], ["K1_T1","K1_T2","K1_T3"])
                self.assertEqual([p.pad for p in rows[-1]], [1,2,3])
                self.assertEqual([p.number for row in rows for p in row],list(range(1,3*n+4)))

    def test_wrong_selection_and_bad_dimensions(self):
        b = sample(2)
        b["listing_review"]["selected_variant"] = "4 Way, 12V"
        with self.assertRaisesRegex(ValueError,"both AliExpress"):
            expand(b)
        b = sample(4)
        b["breakout_pcb_width"] = 39
        with self.assertRaisesRegex(ValueError,"three-way"):
            expand(b)
        b = sample(1)
        b["interface"]["headers"][0]["pad1_mm"] = [19, 44]
        with self.assertRaisesRegex(ValueError,"beyond"):
            expand(b)

    def test_omitted_holes_require_an_explanation(self):
        b = sample(1)
        del b["interface"]["mounting_note"]
        self.assertTrue(study_gaps(b))
        svg = action("synthetic",17,43,1.6,0,0,[],"a4")
        self.assertIn("Bores omitted",svg)
        self.assertNotIn("THRU",svg)

    def test_short_codes(self):
        labels = board_labels({"id":"electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress"})
        self.assertEqual(labels["bip39"], "smile knee join gloom")
        self.assertEqual(labels["md5_6"], "CCAF71")
        self.assertEqual(labels["short_url"], "oom.lt/ccaf71")
