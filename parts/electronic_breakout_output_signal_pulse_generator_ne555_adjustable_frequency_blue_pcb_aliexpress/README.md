<!-- oomp:readme:start -->
# NE555 adjustable square-wave generator

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/signal/pulse_generator/ne555/adjustable_frequency/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/2043481368.html)

## Details

[oom.lt/8e0a0b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_signal_pulse_generator_ne555_adjustable_frequency_blue_pcb_aliexpress) · BIP39 **mix expect toe early** · MD5-6 `8E0A0B`

PCB outline · 25 × 13 mm<br>
[Part folder](./) · `electronic_breakout_output_signal_pulse_generator_ne555_adjustable_frequency_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: signal
taxonomy_5: pulse_generator
taxonomy_6: ne555
taxonomy_7: adjustable_frequency
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N166
webpage_aliexpress: https://www.aliexpress.com/item/2043481368.html
part_number_aliexpress: '2043481368'
sources:
  listing: https://www.aliexpress.com/item/2043481368.html
title: NE555 adjustable square-wave generator
description: Single-channel test pulse source with one frequency trimmer and a three-pin output and power header.
variant: Blue
identity_evidence: Blue selected. Gallery 8 reads NE555 on U1, shows one trimmer, disc capacitor and three
  pins. Distinct from the red two-trimmer, range-jumper model. No matching pulse board found.
listing_review:
  checked: '2026-12-29'
  item: '2043481368'
  store: Sincere Company Store
  selected_variant: Blue
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Blue description specifies 5 to 12 V and approximately 50% duty cycle. R1 reads 102. Two round mounting
    holes sit either side of the disc capacitor.
  conflicts:
  - Seller describes 31 x 22 mm and four frequency ranges under Red only. Neither the red dimensions nor its
    frequency and duty controls are confirmed on Blue.
open_questions:
- Verify outline, board thickness, hole and header positions, trimmer and capacitor values, indicator and frequency
  range.
observed_interface:
  reference: Gallery 8, component side with header below trimmer
  left_to_right:
  - GND
  - OUT
  - VCC
study_review:
  checked: '2026-12-31'
  option: Blue
  evidence:
  - Sincere Company Store, Blue selected. G8 Hb317e18 and G7 He953e7e show one upright trimmer, disc between
    openings and the GND OUT VCC row. Only the red board has a rear gallery photo.
  - Expanded Blue text gives 5 to 12 V, roughly 50 percent duty and frequency adjustment. Indicator claimed
    but not identified. Red dimensions and ranges excluded.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/2043481368.html
  option: Blue
  question: Blue PCB dimensions and header joints
  sources:
  - url: https://5.imimg.com/data5/SELLER/Doc/2023/12/372555895/LU/QC/OO/562456/ne555-frequency-adjustable-pulse-generator-module.pdf
    status: matched
    match: OKY3199-0 p1. Blue NE555, disc flanked by two bores, R1 below U1 and C2 above, identical three labels
      and trimmer location. Trimmer code may differ.
    finding: 25 x 13 mm arrows at bare edges, reverse MH NE555. Square joint aligns with VCC.
    use: Outline and approximate front and rear centres only. Do not transfer component values.
  next_check: Measure thin bore webs, pitch and check actual rear silk.
components:
- item: Header
  marking: Three straight posts
  quantity: 1
  status: unmatched
- item: Timer
  marking: U1 NE555, eight leads
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: R2, top screw, code uncertain
  quantity: 1
  status: unmatched
- item: Disc capacitor
  marking: C1 candidate, orange
  quantity: 1
  status: unmatched
- item: Chip capacitor
  marking: C2 tan
  quantity: 1
  status: unmatched
- item: Resistor
  marking: R1 102
  quantity: 1
  status: unmatched
breakout_pcb_width: 25
breakout_pcb_height: 13
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -4.97
  - 5.08
- - -4.97
  - -4.84
geometry_evidence: OKY3199-0 arrows. Front bore diameters about 27 px over a 320 px width. Rear 30 px over
  357 corroborates. Rear 72 px over two pitches gives 2.57 mm per gap, supports nominal 2.54. G8 projects the
  same bore pair at about 30 percent of board length. Square edges and 1.6 mm thickness assumed.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.1
electronics:
  function: Single-channel test pulse source with one frequency trimmer and a three-pin output and power header.
  placement_assumption: Trimmer left, J1 right, C2 above timer.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin candidate. Actual lands unknown.
  unknowns: Verify output levels, frequency limits and power indicator.
interface:
  kind: mixed
  mask: Blue
  orientation: Trimmer left, J1 right, C2 above timer.
  numbering: Local positions in physical order.
  row_order: J1 top to bottom. Rotate clockwise for registered GND to VCC view.
  placement: Trimmer left, J1 right, C2 above timer.
  mounting_note: Two openings, purpose unknown. Edge web roughly 0.4 mm at upper hole. Do not assume screw
    clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify output levels, frequency limits and power indicator.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header
    location_only: true
    location_basis: G8 silk and matched rear joints. Posts rise from front.
    face: front
    pad1_mm:
    - 20.85
    - 3.78
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - VCC
    - OUT
    - GND
    label_edge: right
  pin_descriptions:
    VCC: Positive supply input
    OUT: Adjustable square wave output
    GND: Supply and signal return
  survey:
  - - Timer
    - NE555
  - - Duty
    - About 50 percent
  - - Supply
    - Seller 5 to 12 V
  - - Control
    - Frequency trim
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U1
    - charcoal
    - 14.4
    - 6.2
    - 0
    - 3.9
    - 5
    - 1.5
  - - R2
    - charcoal
    - 2.85
    - 6.3
    - 0
    - 4.6
    - 9.6
    - 10
  - - C1
    - amber
    - 7.25
    - 6.1
    - 0
    - 1.4
    - 4.3
    - 5
  - - C2
    - amber
    - 14.45
    - 1.85
    - 0
    - 2.4
    - 1.05
    - 0.7
  - - R1
    - charcoal
    - 14.45
    - 10.1
    - 0
    - 2.4
    - 1.05
    - 0.6
photo_metrology:
  views:
  - image: OKY3199-0 front 671 square
    source: p1 dimensioned photo, use bores only
    option: Blue
    face: front
    straight_on: true
    bounds_px:
    - 171
    - 256
    - 491
    - 420
    error_px: 3
    points_px:
      H1:
      - 267
      - 274
      H2:
      - 268
      - 399
    size_mm:
    - 25
    - 13
  - image: OKY3199-0 rear 738 square
    source: p1 reverse with MH upright
    option: Blue
    face: rear
    straight_on: true
    bounds_px:
    - 186
    - 267
    - 543
    - 449
    error_px: 3
    points_px:
      H1:
      - 435
      - 285
      H2:
      - 435
      - 427
      J1.1:
      - 245
      - 319
      J1.2:
      - 245
      - 356
      J1.3:
      - 245
      - 391
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
    size_mm:
    - 25
    - 13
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
| Header · Three straight posts | unmatched |
| Timer · U1 NE555, eight leads | unmatched |
| Trimmer · R2, top screw, code uncertain | unmatched |
| Disc capacitor · C1 candidate, orange | unmatched |
| Chip capacitor · C2 tan | unmatched |
| Resistor · R1 102 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
