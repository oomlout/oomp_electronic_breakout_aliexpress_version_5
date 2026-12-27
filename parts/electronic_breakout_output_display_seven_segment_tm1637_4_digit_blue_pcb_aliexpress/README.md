<!-- oomp:readme:start -->
# TM1637 four-digit red display module

AI-generated CAD images and instructions. Errors possible.

## Summary

Single 0.36-inch red colon display module on blue PCB

Photo-scaled display clearance study. The segment windows are illustrative. Verify the outline and holes before making a holder.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/seven_segment/tm1637/4_digit/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007038100614.html)

## Details

[oom.lt/fbcdbe](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress) · BIP39 **wink hospital match plunge** · MD5-6 `FBCDBE`

PCB outline · 40 × 23 mm<br>
[Part folder](./) · `electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: seven_segment
taxonomy_6: tm1637
taxonomy_7: 4_digit
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 4
webpage_aliexpress: https://www.aliexpress.com/item/1005007038100614.html
part_number_aliexpress: '1005007038100614'
sources:
  listing: https://www.aliexpress.com/item/1005007038100614.html
title: TM1637 four-digit red display module
description: Four-digit red seven-segment display with a central colon and TM1637
  clock and data interface.
variant: Single 0.36-inch red colon display module on blue PCB
identity_evidence: Listing gallery shows four digits with a colon, blue carrier with
  four mounting holes and a four-pin header; title identifies TM1637 and 0.36 inch.
hole_diameter_mm: 2.2
geometry_evidence:
  note: Seller description claims four M2 mounting holes of 2.2 mm diameter; verify
    on the actual module. PCB dimensions and digit window remain unmeasured.
  estimate: >-
    Gallery 4 near-normal reverse, rotated in plane. The four header centres span about 52 px.
    Assume 3 × 2.54 mm over that span, giving 0.147 mm/px. An approximately 270 × 155 px board
    suggests 40 × 23 mm rounded. Roughly 15 px bores are consistent with the seller's 2.2 mm.
    Centre spacings about 248 and 131 px scale separately by 40/270 and 23/155 to about 36.7 and 19.4 mm.
    Model a symmetric 36.6 × 19.4 mm grid. Header inset about 13 px, rounded to 2 mm.
  limits: Square corners, 1.6 mm thickness, bent tails and display package are provisional. Display height uses 0.36 inch × 25.4, independent of the PCB estimate. Materials, tolerances and actual clearances unknown.
listing_review:
  checked: '2026-12-22'
  item: '1005007038100614'
  store: HONGWEIWEI Factory Store
  selected_variant: Single product listing, 0.36-inch red four-digit display; no option
    selector shown.
  source: Exact AliExpress item in visible in-app browser, gallery, specifications
    and expanded seller description.
  observations:
  - Gallery shows four digits with a centre colon, blue PCB, four corner holes and
    a four-pin header.
  - Reverse gallery photograph labels the header CLK DIO VCC GND and board HW-069.
  - Seller describes a TM1637 driver, 0.36-inch red display and four 2.2 mm mounting
    holes.
  conflicts: []
open_questions:
- Measure the PCB outline, hole centres and digit window, and confirm the supplied
  display and pin order.
- Verify the controller marking and safe operating voltage on the physical board.
study_review:
  checked: '2026-12-22'
  option: Single red colon display
  evidence:
    - Gallery 1 shows 4-Digit Display below the digits with J1 on the right. The same top edge is up on the reverse, with J1 on the left. Top to bottom CLK DIO VCC GND. Square pad on GND.
    - Gallery 2 and 3 show U1, a white housing with dark face and a bent four-way row. The 0.36 inch label describes the digits.
    - Gallery 4 reverse shows U2, two rows of six display joints, R1 R2 C3 C4 and a capacitor near U2. The driver marking is faint.
    - Gallery 5 shows HW-069 and the colon. Specifications name TM1637 and the description lists four 2.2 mm holes, bidirectional DIO and CLK.
  uncertainty: The description lists contacts starting with GND. That is local pad order from the bottom. Confirm connector orientation on receipt.
breakout_pcb_width: 40
breakout_pcb_height: 23
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-18.3, 9.7], [18.3, 9.7], [-18.3, -9.7], [18.3, -9.7]]
coordinate_system: Display facing viewer with text below digits and connector at right. Holes from centre with +Y up, connector and solids from top left with +Y down, mm.
electronics:
  function: Four red digits and colon using clock and bidirectional data.
  placement_assumption: Read the rear labels top to bottom and mirror horizontally to the display face.
  matching_notes: The 1x04 straight header is a pitch candidate only. The fitted bent row is shown as an envelope. No exact local TM1637 match. A DIP BCD decoder differs in interface and package.
  unknowns: Confirm the corner grid, display package, header bend, supply and signalling limits and U2 code.
components:
  - {item: J1 four-pin row, quantity: 1, marking: Square pad at GND, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
  - {item: Four-digit LED, quantity: 1, marking: U1 colon display with 12 rear joints, status: unmatched}
  - {item: Driver, quantity: 1, marking: U2 TM1637 per listing, status: unmatched}
  - {item: Chip resistors, quantity: 2, marking: R1 R2 values unverified, status: unmatched}
  - {item: Chip capacitors, marking: C3 C4 and device near U2, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Display facing you, header at right, text below digits.
  numbering: Board positions top to bottom. Pad 1 is the bottom square GND pad.
  row_order: CLK DIO VCC GND from top to bottom.
  placement: Pitch assumed 2.54 mm, row centred vertically at the right edge.
  model_note: Photo-scaled display clearance study. The segment windows are illustrative. Verify the outline and holes before making a holder.
  pinout_note: Board pin 1 is CLK. The square footprint pad is GND at the opposite end. Check the rear legends.
  connectors:
    - {ref: J1, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin, pitch_mm: 2.54, angle: 180, direction: -1, pad1_mm: [38, 15.31], pads: [4, 3, 2, 1], signals: [CLK, DIO, VCC, GND], pads_only: true}
  pin_descriptions:
    CLK: Serial clock input from the host.
    DIO: Bidirectional command and data line.
    VCC: Display and driver supply input.
    GND: Ground return. Square pad at bottom.
  survey:
    - [Order, Top to bottom with the display facing you]
    - [Square pad, Bottom contact is GND]
    - [Mounting, Four 2.2 mm bores per seller]
    - [Outline, Estimate from header pitch. Check on sample.]
study_geometry:
  basis: Display and rear IC envelopes from gallery proportions. Segment pattern illustrates the window positions only.
  boxes:
    - [Housing, ivory, 19, 10.7, 0, 31, 14, 7]
    - [Lens, charcoal, 19, 10.7, 7, 30.8, 13.8, 0.3]
    - [Driver, charcoal, 6, 11.5, -3.5, 5.5, 13, 1.9]
    - [Header, charcoal, 38, 11.5, 0, 2.54, 10.16, 2.54]
    - [Clock, silver, 42.5, 7.69, 1, 6.5, 0.64, 0.64]
    - [Data, silver, 42.5, 10.23, 1, 6.5, 0.64, 0.64]
    - [Supply, silver, 42.5, 12.77, 1, 6.5, 0.64, 0.64]
    - [Ground, silver, 42.5, 15.31, 1, 6.5, 0.64, 0.64]
  segment_windows:
    - {name: Digit, colour: red, centres: [8.5, 15, 23, 29.5], y: 10.7, z: 7.3, height: 9.14, width: 5, stroke: 0.72, relief: 0.05}
  cylinders:
    - [ColonTop, red, 19, 8.7, 7.3, 0.52, 0.05]
    - [ColonBase, red, 19, 12.7, 7.3, 0.52, 0.05]
board_revision: null
measurements: null
component_review: null
connections: null
continuity_review: null
pinout_review: null
schematic_review: null
verification: null
```
</details>

## Parts

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/contact_sheet.png"><img src="oomp_normalized/presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](oomp_normalized/presentation/contact_sheet.png) · [Print A4](oomp_normalized/presentation/board_reference.pdf) | <a href="oomp_normalized/presentation/contact_sheet.pdf"><img src="oomp_normalized/presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](oomp_normalized/presentation/contact_sheet.pdf) · [Full image](oomp_normalized/presentation/survey.png) | <a href="oomp_normalized/presentation/images/pinout.png"><img src="oomp_normalized/presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](oomp_normalized/presentation/images/pinout.png) · [PDF](oomp_normalized/presentation/images/pinout.pdf) · [SVG](oomp_normalized/presentation/images/pinout.svg) · [CSV](oomp_normalized/presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/pcb_isometric.png"><img src="oomp_normalized/presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](oomp_normalized/presentation/images/pcb_isometric.png) · [STEP](oomp_normalized/oomp/interface.step) | <a href="oomp_normalized/presentation/images/pcb_front.png"><img src="oomp_normalized/presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](oomp_normalized/presentation/images/pcb_front.png) · [PCB](oomp_normalized/oomp/working.kicad_pcb) | <a href="oomp_normalized/presentation/images/pcb_back.png"><img src="oomp_normalized/presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](oomp_normalized/presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/dimensions.png"><img src="oomp_normalized/presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](oomp_normalized/presentation/images/dimensions.png) · [SVG](oomp_normalized/presentation/images/dimensions.svg) · [Bare STEP](oomp_normalized/oomp/bare.step) | <a href="oomp_normalized/presentation/images/dimensions_a4.png"><img src="oomp_normalized/presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](oomp_normalized/presentation/images/dimensions_a4.png) · [SVG](oomp_normalized/presentation/images/dimensions_a4.svg) · [PDF](oomp_normalized/presentation/images/dimensions_a4.pdf) | <a href="oomp_normalized/presentation/images/schematic.png"><img src="oomp_normalized/presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](oomp_normalized/presentation/images/schematic.png) · [SVG](oomp_normalized/presentation/images/schematic.svg) · [KiCad](oomp_normalized/oomp/working.kicad_sch) |

[Component CSV](oomp_normalized/presentation/bom.csv) · [KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [DRC](oomp_normalized/oomp/working.kicad.drc) · [ERC](oomp_normalized/oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| [J1 four-pin row · Square pad at GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1) | Candidate — unverified |
| Four-digit LED · U1 colon display with 12 rear joints | unmatched |
| Driver · U2 TM1637 per listing | unmatched |
| Chip resistors · R1 R2 values unverified | unmatched |
| Chip capacitors · C3 C4 and device near U2 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
