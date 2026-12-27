# Breakout board mounting drawing

![Breakout board mounting drawing](examples/01_typical/preview.svg)
![Breakout board mounting drawing](examples/02_four_hole_a4/preview.svg)
![Breakout board mounting drawing](examples/03_offset/preview.svg)
![Breakout board mounting drawing](examples/04_offset_a4/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/breakout_board

Show a rectangular PCB with up to sixteen equal-diameter mounting holes. For seven to sixteen use two separated rows on a wide board.

Avoid when mixed bore diameters, more than sixteen holes or an unverified mounting pattern.

## Source files relative to the project root

- [`helper/dimension/breakout_board/working.py`](working.py)
- [`helper/dimension/breakout_board/build.py`](build.py)
- [`helper/dimension/breakout_board/projection.py`](projection.py)
- [`helper/dimension/breakout_board/views.py`](views.py)

## Run from the repository root

```sh
python action_helper.py example dimension/breakout_board
python action_helper.py test dimension/breakout_board
python action_helper.py docs dimension/breakout_board
```

## Example input

```yaml
part_id: example_breakout_30x20
width: 30
height: 20
thickness: 1.6
corner_radius: 3
hole_diameter: 3.2
holes: [[3, 17], [27, 17], [27, 3], [3, 3]]
```

## Expected result

A focused dimensioned SVG or an A4 drawing with a hole table. Longer schedules replace the extra scaled view.

## Parameters

- part_id (string, required) Stable board identity for the MD5 prefix and BIP39 words.
- width (number, mm, required, min 10, max 160) Overall X dimension.
- height (number, mm, required, min 8, max 32) Overall Y dimension.
- thickness (number, mm, required, min 0.2, max 3.2) Bare PCB thickness.
- corner_radius (number, mm, required, min 0, max 8) Radius at all four corners.
- hole_diameter (number, mm, required, min 0.5, max 8) Finished diameter of each mounting hole.
- holes (array, required) Ordered pairs [X, Y] in mm from the upper left of the board, with KiCad axes (+X right, +Y down). Input order sets H1 through H16.
- paper (string, default standalone, choices ['standalone', 'a4']) Choose the standalone detail or the full drawing sheet.

## Selection

```json
{"fields": {"shape": ["breakout_board"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Use KiCad top-view axes in millimetres. Subtract the board's minimum X and minimum Y from each centre. X increases right and Y increases down from the upper left. Pass identical centres in source order to both formats. Five or six equal bores use individual coordinates, including staggered rows. Inspect each identifier against its row and check the printed scale. See helper/A4_GUIDE.md.

Synthetic tests compare the standalone and A4 plans, check coordinate order and reject a sixth bore touching the edge or overlapping another. The rendered six-hole A4 example was checked for readable rows and labels. Verify the board revision, dimensions and tolerances on a sample before drilling.

For seven to sixteen bores use a rectangular board with two well separated horizontal rows. Inspect the leader lines and the full-height coordinate table. A synthetic sixteen-hole sheet was rendered to check both rows. Always measure each bore individually.

## Local dependencies

- [`helper/dimension/a4_examples/build.py`](../../../helper/dimension/a4_examples/build.py)
- [`helper/dimension/a4.py`](../../../helper/dimension/a4.py)
- [`helper/dimension/oomlout-LOGO-unshaded-vector.svg`](../../../helper/dimension/oomlout-LOGO-unshaded-vector.svg)
- [`oomp_labels.py`](../../../oomp_labels.py)
- [`bip_39_wordlist.txt`](../../../bip_39_wordlist.txt)
