Use KiCad top-view axes in millimetres. Subtract the board's minimum X and minimum Y from each centre. X increases right and Y increases down from the upper left. Pass identical centres in source order to both formats. Five or six equal bores use individual coordinates, including staggered rows. Inspect each identifier against its row and check the printed scale. See helper/A4_GUIDE.md.

Synthetic tests compare the standalone and A4 plans, check coordinate order and reject a sixth bore touching the edge or overlapping another. The rendered six-hole A4 example was checked for readable rows and labels. Verify the board revision, dimensions and tolerances on a sample before drilling.

For seven to sixteen bores use a rectangular board with two well separated horizontal rows. Inspect the leader lines and the full-height coordinate table. A synthetic sixteen-hole sheet was rendered to check both rows. Always measure each bore individually.
