<!-- oomp:readme:start -->
# TM1637 four-digit red display module · AI notes

Part ID `electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/fbcdbe](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress) · BIP39 **wink hospital match plunge** · MD5-6 `FBCDBE`

[Exact item](https://www.aliexpress.com/item/1005007038100614.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 40 × 23 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/seven_segment/tm1637/4_digit/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress`.

## Evidence and checks

Listing gallery shows four digits with a colon, blue carrier with four mounting holes and a four-pin header; title identifies TM1637 and 0.36 inch.

**Note** · Seller description claims four M2 mounting holes of 2.2 mm diameter; verify on the actual module. PCB dimensions and digit window remain unmeasured.

**Estimate** · Gallery 4 near-normal reverse, rotated in plane. The four header centres span about 52 px. Assume 3 × 2.54 mm over that span, giving 0.147 mm/px. An approximately 270 × 155 px board suggests 40 × 23 mm rounded. Roughly 15 px bores are consistent with the seller&#x27;s 2.2 mm. Centre spacings about 248 and 131 px scale separately by 40/270 and 23/155 to about 36.7 and 19.4 mm. Model a symmetric 36.6 × 19.4 mm grid. Header inset about 13 px, rounded to 2 mm.

**Limits** · Square corners, 1.6 mm thickness, bent tails and display package are provisional. Display height uses 0.36 inch × 25.4, independent of the PCB estimate. Materials, tolerances and actual clearances unknown.

Display facing viewer with text below digits and connector at right. Holes from centre with +Y up, connector and solids from top left with +Y down, mm.

### Connector study · 2026-12-22 · Single red colon display

- Gallery 1 shows 4-Digit Display below the digits with J1 on the right. The same top edge is up on the reverse, with J1 on the left. Top to bottom CLK DIO VCC GND. Square pad on GND.
- Gallery 2 and 3 show U1, a white housing with dark face and a bent four-way row. The 0.36 inch label describes the digits.
- Gallery 4 reverse shows U2, two rows of six display joints, R1 R2 C3 C4 and a capacitor near U2. The driver marking is faint.
- Gallery 5 shows HW-069 and the colon. Specifications name TM1637 and the description lists four 2.2 mm holes, bidirectional DIO and CLK.

The description lists contacts starting with GND. That is local pad order from the bottom. Confirm connector orientation on receipt.

### Physical checks

- Measure the PCB outline, hole centres and digit window, and confirm the supplied display and pin order.
- Verify the controller marking and safe operating voltage on the physical board.

Board positions top to bottom. Pad 1 is the bottom square GND pad. Display facing you, header at right, text below digits. CLK DIO VCC GND from top to bottom. Pitch assumed 2.54 mm, row centred vertically at the right edge.

Read the rear labels top to bottom and mirror horizontally to the display face. The 1x04 straight header is a pitch candidate only. The fitted bent row is shown as an envelope. No exact local TM1637 match. A DIP BCD decoder differs in interface and package. Confirm the corner grid, display package, header bend, supply and signalling limits and U2 code.

### Seller gallery

- Gallery shows four digits with a centre colon, blue PCB, four corner holes and a four-pin header.
- Reverse gallery photograph labels the header CLK DIO VCC GND and board HW-069.
- Seller describes a TM1637 driver, 0.36-inch red display and four 2.2 mm mounting holes.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
