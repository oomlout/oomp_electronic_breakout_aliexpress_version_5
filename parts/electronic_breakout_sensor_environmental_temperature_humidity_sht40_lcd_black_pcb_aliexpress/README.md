<!-- oomp:readme:start -->
# SHT40 LCD temperature and humidity module

AI-generated CAD images and instructions. Errors possible.

## Summary

SHT40 Module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/sht40/lcd/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012865543976.html)

## Details

[oom.lt/7c7b23](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress) · BIP39 **ladder suit toddler bitter** · MD5-6 `7C7B23`

PCB outline · 75 × 31 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: temperature_humidity
taxonomy_6: sht40
taxonomy_7: lcd
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N208
webpage_aliexpress: https://www.aliexpress.com/item/1005012865543976.html
part_number_aliexpress: '1005012865543976'
sources:
  listing: https://www.aliexpress.com/item/1005012865543976.html
title: SHT40 LCD temperature and humidity module
description: Standalone black temperature and humidity display board with a coin-cell clip and an exposed sensor
  island.
variant: SHT40 Module
identity_evidence: Changed Color from Acrylic accessories to SHT40 Module and read back. G2 and G8 explicitly
  caption SHT40. G3 and G7 specify SHT45. The display, coin-cell clip and 136 legend distinguish it from the
  smaller SHT31 carrier.
listing_review:
  checked: '2026-12-29'
  item: '1005012865543976'
  store: YUXINJIE Store
  selected_variant: SHT40 Module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G2 front shows four corner holes, a four-pad group below sensor and two pads above the LCD at right. Square
    pad at right of both groups.
  - D4 specifies CR2032. D5 locates sensor, LCD and battery. G4 through G6 include acrylic parts outside the
    chosen option.
  conflicts:
  - Both sensor choices reuse the board photograph. Choice verified by SKU and caption only. D5 calls the part
    SHT4X. No labelled host interface or verified I2C access.
open_questions:
- Confirm actual sensor grade, purpose of the pad groups, rear geometry, battery clearance and mounting pattern.
breakout_pcb_width: 75
breakout_pcb_height: 31
geometry_evidence: 'D4 LCD upright, battery to right. Arrows across the board. Seller warns of 1–2 cm manual
  error. Nominal only, check with a sample. G2 nominal calibration: cell spans about 175 px, 20.25 mm vs nominal
  20. Component-side only. Estimate 27 px bores. Corner bevels and battery-side recess approximated. Around
  sensor at (9.95,5) outer air gap radius 4.4 and tongue end radius 1.85, neck 2.1. Thin top web roughly 0.6.
  Assumed 1.6 laminate.'
observed_interface:
  reference: G2 LCD readable
  lower_left: Four unlabelled pads
  upper_right: Two unlabelled pads
study_review:
  checked: '2026-12-31'
  option: SHT40 Module
  evidence:
  - YUXINJIE Store. Changed Acrylic accessories to SHT40 Module, selected S84495f20d98. G2 and G8 same. All
    five description images match. D4 S56ed4dcee46 75 by 31, CR2032, four second refresh. D5 S9458fd69599 sensor
    at left, LCD centre, no switch.
  - G2 enlarged. Four lower and two upper unlabelled positions, rightmost square in each bank. LCD has ten
    folded leads at each edge. Bottom leads have small adjacent dots, relationship unverified. Separate clip
    joints and hidden battery contact. SHT40 per selection only. No rear photo.
components:
- item: Test sites
  marking: Unidentified 4P and 2P
  quantity: 2
  status: unmatched
- item: LCD
  marking: Segmented display, ten tabs per edge
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Top and lower battery clip joints
  quantity: 2
  status: unmatched
- item: Battery clip
  marking: CR2032
  quantity: 1
  status: unmatched
- item: Sensor
  marking: SHT4x on isolated tongue
  quantity: 1
  status: unmatched
- item: Passive
  marking: Small chip below tongue
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -34.55
  - 12.8
- - 34.55
  - 12.8
- - -34.55
  - -12.7
- - 34.1
  - -12.8
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.2
electronics:
  function: Standalone black temperature and humidity display board with a coin-cell clip and an exposed sensor
    island.
  placement_assumption: LCD readable. Sensor left, coin cell right. Keep upper left cutout clear.
  matching_notes: No bus identified. Unverified lead and pad style. Hidden return under cell excluded.
  unknowns: Check rear, sensor grade, pad roles and clip polarity.
interface:
  kind: mixed
  mask: Black
  orientation: LCD readable. Sensor left, coin cell right. Keep upper left cutout clear.
  numbering: Local positions in physical order.
  row_order: Pads and LCD leads left to right, then both clip joints.
  placement: LCD readable. Sensor left, coin cell right. Keep upper left cutout clear.
  mounting_note: Four corner holes, check webs and case spacing.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check rear, sensor grade, pad roles and clip polarity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Test sites
    location_only: true
    location_basis: G2 lower left
    face: front
    pad1_mm:
    - 6.8
    - 29.2
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - L1
    - L2
    - L3
    - L4
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Test sites
    location_only: true
    location_basis: G2 upper right
    face: front
    pad1_mm:
    - 54.55
    - 1.6
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - U1
    - U2
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_10
    inventory_item: LCD
    location_only: true
    location_basis: G2 metal tabs across LCD. Positions only.
    face: front
    pad1_mm:
    - 24.55
    - 1.82
    pitch_mm: 2.57
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    - 9
    - 10
    signals:
    - T1
    - T2
    - T3
    - T4
    - T5
    - T6
    - T7
    - T8
    - T9
    - T10
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_10
    inventory_item: LCD
    location_only: true
    location_basis: G2 metal tabs across LCD. Positions only.
    face: front
    pad1_mm:
    - 24.55
    - 28.08
    pitch_mm: 2.57
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    - 9
    - 10
    signals:
    - B1
    - B2
    - B3
    - B4
    - B5
    - B6
    - B7
    - B8
    - B9
    - B10
    label_edge: bottom
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 5.7
    size_mm:
    - 5.7
    - 1.45
    angle: 0
    direction: 1
    pad1_mm:
    - 65.16
    - 3.87
    pads:
    - 1
    signals:
    - BT
    label_edge: top
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 5.7
    size_mm:
    - 5.7
    - 2.1
    angle: 0
    direction: 1
    pad1_mm:
    - 64.83
    - 27.16
    pads:
    - 1
    signals:
    - BB
    label_edge: bottom
  pin_descriptions:
    L1: Lower first, unknown
    L2: Lower second, unknown
    L3: Lower third, unknown
    L4: Lower square, unknown
    U1: Upper round, unknown
    U2: Upper square, unknown
    BT: Clip top, verify
    BB: Clip bottom, verify
    T1: LCD top 1, unknown
    T2: LCD top 2, unknown
    T3: LCD top 3, unknown
    T4: LCD top 4, unknown
    T5: LCD top 5, unknown
    T6: LCD top 6, unknown
    T7: LCD top 7, unknown
    T8: LCD top 8, unknown
    T9: LCD top 9, unknown
    T10: LCD top 10, unknown
    B1: LCD bottom 1, unknown
    B2: LCD bottom 2, unknown
    B3: LCD bottom 3, unknown
    B4: LCD bottom 4, unknown
    B5: LCD bottom 5, unknown
    B6: LCD bottom 6, unknown
    B7: LCD bottom 7, unknown
    B8: LCD bottom 8, unknown
    B9: LCD bottom 9, unknown
    B10: LCD bottom 10, unknown
  survey:
  - - Device
    - SHT40 selected
  - - Battery
    - CR2032
  - - Update
    - 4 s per seller
  - - Bus
    - Unknown
  guide_layout: indexed_rows
  single_table: true
  key_columns: 1
  key_wrap: 12
  land_location_note: Visible clip solder areas only. Actual land and pivot shapes uncertain.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Sensor
    - charcoal
    - 9.95
    - 5
    - 0
    - 1.5
    - 1.5
    - 0.6
  - - Passive
    - amber
    - 9.95
    - 11.1
    - 0
    - 2
    - 1
    - 0.65
  - - LCD
    - silver
    - 36.2
    - 15
    - 0
    - 30.8
    - 23
    - 5.5
  - - Clip
    - silver
    - 64.2
    - 15.5
    - 3.2
    - 15.8
    - 20.8
    - 0.45
  cylinders:
  - - Cell
    - silver
    - 63.18
    - 15.5
    - 0
    - 10
    - 3.2
breakout_outline:
  outer:
  - - 1.2
    - 0
  - - 73.75
    - 0
  - - 75
    - 1.2
  - - 75
    - 8.4
  - - 73.2
    - 10.1
  - - 73.2
    - 21.25
  - - 75
    - 22.9
  - - 75
    - 29.5
  - - 73.6
    - 31
  - - 1.4
    - 31
  - - 0
    - 29.55
  - - 0
    - 1.3
  cutouts:
  - - - 8.9
      - 9.25
    - via:
      - 9.95
      - 0.6
      to:
      - 11
      - 9.25
    - - 11
      - 6.5
    - via:
      - 9.95
      - 3.15
      to:
      - 8.9
      - 6.5
photo_metrology:
  views:
  - image: G2 native 800
    source: D4 dimension photo same carrier. LCD folded tabs, centres estimated at front.
    option: SHT40 Module
    face: front
    straight_on: true
    bounds_px:
    - 77
    - 256
    - 725
    - 521
    error_px: 3
    points_px:
      H1:
      - 103
      - 279
      H2:
      - 700
      - 279
      H3:
      - 103
      - 497
      H4:
      - 697
      - 499
      J1.1:
      - 136
      - 506
      J1.2:
      - 158
      - 506
      J1.3:
      - 179
      - 506
      J1.4:
      - 201
      - 506
      J2.1:
      - 549
      - 270
      J2.2:
      - 571
      - 270
      J3.1:
      - 289
      - 271
      J3.2:
      - 311
      - 271
      J3.3:
      - 333
      - 271
      J3.4:
      - 355
      - 271
      J3.5:
      - 378
      - 271
      J3.6:
      - 400
      - 271
      J3.7:
      - 422
      - 271
      J3.8:
      - 445
      - 271
      J3.9:
      - 467
      - 271
      J3.10:
      - 489
      - 271
      J4.1:
      - 289
      - 496
      J4.2:
      - 311
      - 496
      J4.3:
      - 333
      - 496
      J4.4:
      - 355
      - 496
      J4.5:
      - 378
      - 496
      J4.6:
      - 400
      - 496
      J4.7:
      - 422
      - 496
      J4.8:
      - 445
      - 496
      J4.9:
      - 467
      - 496
      J4.10:
      - 489
      - 496
      J5.1:
      - 640
      - 289
      J6.1:
      - 638
      - 489
    size_mm:
    - 75
    - 31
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
| Test sites · Unidentified 4P and 2P | unmatched |
| LCD · Segmented display, ten tabs per edge | unmatched |
| Solder lands · Top and lower battery clip joints | unmatched |
| Battery clip · CR2032 | unmatched |
| Sensor · SHT4x on isolated tongue | unmatched |
| Passive · Small chip below tongue | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
