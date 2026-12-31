<!-- oomp:readme:start -->
# GY-BNO08X BNO085 orientation module

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

BNO085 Sensor

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/orientation/bno085/gy_bno08x/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009898088463.html)

## Details

[oom.lt/930dea](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress) · BIP39 **narrow hungry predict oval** · MD5-6 `930DEA`

PCB outline · 25.04 × 15.05 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: orientation
taxonomy_6: bno085
taxonomy_7: gy_bno08x
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N215
webpage_aliexpress: https://www.aliexpress.com/item/1005009898088463.html
part_number_aliexpress: '1005009898088463'
sources:
  listing: https://www.aliexpress.com/item/1005009898088463.html
title: GY-BNO08X BNO085 orientation module
description: Purple nine-axis sensor carrier with ten interface positions, two corner holes and a pair of protocol
  selection bridges.
variant: BNO085 Sensor
identity_evidence: BNO085 Sensor read back. G7 selected image and G5 show GY-BNO08X above the IC, one ten-hole
  row and a separate small contact. N086 BNO055 has four holes and unequal rows.
listing_review:
  checked: '2026-12-29'
  item: '1005009898088463'
  store: TENSTAR 02 Store
  selected_variant: BNO085 Sensor
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 to G4 show the loose ten-pin strip. G5 has 472 resistors and an additional round pad beside an arrow.
    G6 shows axes and two unbridged PS1 and PS0 pairs.
  - G6 rear labels VCC_3V3, SCL/SCK/RX, SDA/MISO/TX and ADO/MOSI. Description claims 3.3 V, a 32 kHz crystal
    and I2C, SPI and UART support.
  conflicts:
  - BNO085 is the option and listing designation. GY-BNO08X silk identifies a family. The package code alone
    does not establish the exact device.
open_questions:
- Check chip ID and separate arrow pad function, confirm physical scale, header pitch, mounting holes and mode
  selection.
observed_interface:
  reference: G5 front GY-BNO08X upright. Read bottom edge left to right. Check O versus zero in ADO.
  row:
  - VCC
  - GND
  - SCL
  - SDA
  - ADO
  - CS
  - INT
  - RST
  - PS1
  - PS0
study_review:
  checked: '2026-12-31'
  option: BNO085 Sensor
  evidence:
  - TENSTAR 02 Store. BNO085 Sensor selected G7 S5e4c99ddb20. G5 S99edf52ee88 and G6 Sf610bd6841d ten-pin loose
    strip and two mounting holes. Text 32 kHz, SPI UART I2C and 3.3 V. No dimensional drawing.
  - G5 enlarged legend beside round hole looks like BOOT with clipped last letter. ADO front corresponds to
    ADDR/MOSI on G6. G6 shows VCC_3V3 and two open PS pairs. Reflect G6 vertically for front. R markings 472.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005009898088463.html
  option: BNO085 Sensor
  question: Arrow site and alternate bus roles
  sources:
  - url: https://s3.amazonaws.com/snapeda/datasheet/BNO085_CEVA_Technologies-_Inc.pdf
    status: candidate
    match: BNO08X family pin descriptions and protocol section. No carrier outline.
    finding: BOOTN low selects bootloader, PS0 and PS1 select protocol.
    use: BOOT likely at arrow, routing unverified. No mechanical transfer.
  next_check: Trace arrow hole and both PS bridges to chip.
components:
- item: Header
  marking: Straight loose strip 10P
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Pierced BOOT candidate
  quantity: 1
  status: unmatched
- item: Solder bridges
  marking: PS1 and PS0 each split
  quantity: 2
  status: unmatched
- item: Motion sensor
  marking: GY-BNO08X, BNO085 per option
  quantity: 1
  status: unmatched
- item: Crystal
  marking: Likely 32 kHz per seller
  quantity: 1
  status: unmatched
- item: Resistors
  marking: '472'
  quantity: 7
  status: unmatched
- item: Capacitors
  marking: Ceramic
  quantity: 5
  status: unmatched
breakout_pcb_width: 25.04
breakout_pcb_height: 15.05
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -10.1
  - 5.12
- - 10.15
  - 5.12
geometry_evidence: G6 505.38 px over nine likely 2.54 mm intervals. Bare span 553.5 by 333.5 px. G5 compatible
  aspect and similar bore diameters, clear diameter about 70 px in G6. Square corners and assumed 1.6 thickness.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.18
electronics:
  function: Purple nine-axis sensor carrier with ten interface positions, two corner holes and a pair of protocol
    selection bridges.
  placement_assumption: GY-BNO08X upright, two holes above and strip below. Reverse bridges projected.
  matching_notes: Straight 10P candidate only. Bridge connection and pull direction unknown.
  unknowns: Check chip, arrow, bridge functions and pitch.
interface:
  kind: mixed
  mask: Purple
  orientation: GY-BNO08X upright, two holes above and strip below. Reverse bridges projected.
  numbering: Local positions in physical order.
  row_order: Strip across. Arrow site then PS1 and PS0 downward.
  placement: GY-BNO08X upright, two holes above and strip below. Reverse bridges projected.
  mounting_note: Two holes, estimated 20.25 mm apart.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check chip, arrow, bridge functions and pitch.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_10
    inventory_item: Header
    location_only: true
    location_basis: G5 silk and G6 holes
    face: front
    pad1_mm:
    - 1.1
    - 13.82
    pitch_mm: 2.54
    marker_mm: 1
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
    - VCC
    - GND
    - SCL
    - SDA
    - ADO
    - CS
    - INT
    - RST
    - PS1
    - PS0
    label_edge: bottom
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.4
    size_mm:
    - 1.4
    - 1.4
    angle: 0
    direction: 1
    pad1_mm:
    - 19.97
    - 5.62
    pads:
    - 1
    signals:
    - BOOT
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solder bridges
    location_only: true
    location_basis: G6 reverse PS1 split seen through front
    face: rear
    pad1_mm:
    - 20.37
    - 7.48
    pitch_mm: 0.91
    marker_mm: 0.48
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - P1A
    - P1B
    label_edge: right
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solder bridges
    location_only: true
    location_basis: G6 reverse PS0 split seen through front
    face: rear
    pad1_mm:
    - 22.78
    - 7.48
    pitch_mm: 0.91
    marker_mm: 0.48
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - P0A
    - P0B
    label_edge: right
  pin_descriptions:
    VCC: Supply marked 3V3
    GND: Ground return
    SCL: Clock or UART RX
    SDA: Data, MISO or TX
    ADO: Address or MOSI
    CS: Chip select
    INT: Interrupt output
    RST: Reset input
    PS1: Protocol select 1
    PS0: Protocol select 0
    BOOT: Likely boot select
    P1A: PS1 upper, verify
    P1B: PS1 lower, verify
    P0A: PS0 upper, verify
    P0B: PS0 lower, verify
  survey:
  - - Sensor
    - BNO085 selected
  - - Clock
    - 32 kHz claim
  - - Supply
    - 3.3 V silk
  - - Links
    - PS1 and PS0
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  land_location_note: Round BOOT candidate measured on G6. No drill assignment.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - IMU
    - charcoal
    - 12.45
    - 4.05
    - 0
    - 5.3
    - 3.85
    - 1.1
  - - Crystal
    - silver
    - 12.5
    - 8.65
    - 0
    - 3.2
    - 1.55
    - 0.9
  - - '0'
    - charcoal
    - 7.28
    - 3.5
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '1'
    - charcoal
    - 3.58
    - 8.1
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '2'
    - charcoal
    - 5.36
    - 8.1
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '3'
    - charcoal
    - 7.14
    - 8.1
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '4'
    - charcoal
    - 19.92
    - 7.9
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '5'
    - charcoal
    - 21.7
    - 7.9
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '6'
    - charcoal
    - 23.48
    - 7.9
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '7'
    - amber
    - 1.78
    - 8.1
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '8'
    - amber
    - 8.92
    - 8.1
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '9'
    - amber
    - 16.3
    - 8.1
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '10'
    - amber
    - 18.08
    - 8.1
    - 0
    - 0.85
    - 1.6
    - 0.65
  - - '11'
    - amber
    - 17.4
    - 3.5
    - 0
    - 0.85
    - 1.6
    - 0.65
photo_metrology:
  views:
  - image: G6 rotated 180 degrees at native 1000
    source: Solder side reflected X after rotation
    option: BNO085 Sensor
    face: rear
    straight_on: true
    error_px: 2
    points_px:
      H1:
      - 719
      - 439
      H2:
      - 274
      - 482
      J1.1:
      - 772
      - 688
      J1.2:
      - 716
      - 693
      J1.3:
      - 660
      - 699
      J1.4:
      - 605
      - 704
      J1.5:
      - 549
      - 710
      J1.6:
      - 493
      - 715
      J1.7:
      - 437
      - 720
      J1.8:
      - 381
      - 726
      J1.9:
      - 325
      - 731
      J1.10:
      - 269
      - 737
      J2.1:
      - 340
      - 547
      J3.1:
      - 335
      - 589
      J3.2:
      - 337
      - 609
      J4.1:
      - 282
      - 594
      J4.2:
      - 284
      - 614
    corners_px:
    - - 217
      - 434
    - - 767
      - 381
    - - 799
      - 713
    - - 248
      - 766
    axis: x
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
    - J1.5
    - J1.6
    - J1.7
    - J1.8
    - J1.9
    - J1.10
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_10_pin
    pitch_mm: 2.54
    basis: Ten matched through sites, loose straight 10P and nine even intervals. 2 mm would give a 2.5 mm
      bore and proportionately smaller sensor. Confirm on sample.
    limits: Drawing only. Check pitch, edge offsets and outline on a sample. Lengths scale with actual pitch
      divided by assumed pitch.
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
| Header · Straight loose strip 10P | unmatched |
| Solder lands · Pierced BOOT candidate | unmatched |
| Solder bridges · PS1 and PS0 each split | unmatched |
| Motion sensor · GY-BNO08X, BNO085 per option | unmatched |
| Crystal · Likely 32 kHz per seller | unmatched |
| Resistors · 472 | unmatched |
| Capacitors · Ceramic | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
