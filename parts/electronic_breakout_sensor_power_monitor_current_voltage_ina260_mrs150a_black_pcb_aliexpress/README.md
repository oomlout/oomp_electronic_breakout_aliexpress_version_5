<!-- oomp:readme:start -->
# INA260 MRS150A power monitor

AI-generated CAD images and instructions. Errors possible.

## Summary

Single INA260 Power Sensor with loose eight-pin header

Drawing only. Copper, drills and strip fit unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina260/mrs150a/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009749471993.html)

## Details

[oom.lt/cf92e3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress) · BIP39 **sort novel timber torch** · MD5-6 `CF92E3`

PCB outline · 23 × 23 mm<br>
[Part folder](./) · `electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: power_monitor
taxonomy_5: current_voltage
taxonomy_6: ina260
taxonomy_7: mrs150a
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N161
webpage_aliexpress: https://www.aliexpress.com/item/1005009749471993.html
part_number_aliexpress: '1005009749471993'
sources:
  listing: https://www.aliexpress.com/item/1005009749471993.html
title: INA260 MRS150A power monitor
description: Square I2C current and bus voltage monitor with address links, alert output and two unfitted current
  terminals.
variant: Single INA260 Power Sensor with loose eight-pin header
identity_evidence: Sole board. Gallery 2 rear reads INA260 and MRS150A, gallery 3 front shows 16 leads and no
  external shunt. Distinct from red INA219 and CJMCU-226.
listing_review:
  checked: '2026-12-29'
  item: '1005009749471993'
  store: Shenzhen icstation Co. Ltd.
  selected_variant: Single INA260 Power Sensor with loose eight-pin header
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 3 shows two mounting holes flanking Vin+ and Vin-, solder links A0, A1 and VB, and separate eight-pin
    strip. Rear specifies 0 to 36 V bus and 15 A max, unverified connector and trace capability.
  conflicts:
  - Rear reads 3 to 5 V logic, seller specifies 3.3 to 5 V. Product height 2 mm is not established PCB thickness.
breakout_pcb_width: 23
breakout_pcb_height: 23
geometry_evidence: Seller product size 23 x 23 x 2 mm. Square outline consistent with gallery 3, loose header
  excluded. No tolerance specified. G3 443 x 434 and G2 444 x 456, about 3 px uncertainty from edges, slight rotation
  and glare. Rotate G2 270 clockwise then reflect X. Top openings near 52 px or 2.7 mm clear, outer ring excluded.
  Corners about 45 px. Header spans 344 px across seven gaps. Top pair spans 98 px. Thickness 1.6 mm and corner
  radius 2.3 mm are study assumptions. Verify on sample.
observed_interface:
  reference: Gallery 3 component side left to right
  top:
  - Vin+
  - Vin-
  bottom:
  - Vcc
  - GND
  - SCL
  - SDA
  - Alert
  - VBus
  - Vin+
  - Vin-
open_questions:
- Check IC marking, VB connection, address defaults, current routing and ratings, pitch, thickness, corner radii,
  mounting geometry and terminal footprint.
study_review:
  checked: '2026-12-31'
  option: Single INA260 Power Sensor with loose eight-pin header
  evidence:
  - Shenzhen icstation Co. Ltd., sole INA260 item. Expanded seller description states 23.00 x 23.00 x 2.00 mm
    and repeats all five gallery IDs. G3 front has 16 leads, A1, A0, VB links, loose eight-way strip and vacant
    two-way terminal pattern. G2 MRS150A rear confirms bus and logic legends.
  - G2 two unlabelled discs on back, G3 two small isolated silver dots in halos. Link continuity unknown including
    possible trace under VB. No power or current rating verified.
thickness_mm: 1.6
corner_radius_mm: 2.3
mounting_holes:
- - -8.99
  - 9.22
- - 8.99
  - 9.22
coordinate_system: Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.
electronics:
  function: Current, voltage and power monitor with I2C.
  placement_assumption: IC facing up, large terminal pads at top. Both connectors unpopulated.
  matching_notes: OOMP straight 8-way 2.54 mm header and 2-way 5.08 mm terminal candidates fit spacing approximately.
    Header has round first pad and terminal lands are elongated. Copper and drill dimensions unknown.
  unknowns: Verify current path, link states and both supply limits.
components:
- item: Power monitor
  marking: INA260 board, 16 leads, device marking faint
  status: unmatched
  quantity: 1
- item: Current input
  marking: Vin+ and Vin- elongated lands
  status: unmatched
  quantity: 1
- item: Header
  marking: Loose eight-pin strip
  status: unmatched
  quantity: 1
- item: Solder lands
  marking: Six link halves, two silver dots, two rear discs
  status: unmatched
  quantity: 10
- item: Resistor
  marking: '103'
  status: unmatched
  quantity: 4
- item: Capacitor
  marking: No visible code
  status: unmatched
  quantity: 1
interface:
  kind: mixed
  mask: Black
  orientation: IC facing up, large terminal pads at top. Both connectors unpopulated.
  numbering: Local positions in physical order.
  row_order: Top then bottom rows left to right, A1 and A0 pairs, VB, dots and rear discs.
  placement: IC facing up, large terminal pads at top. Both connectors unpopulated.
  mounting_note: Two upper bores. Verify mounting web.
  model_note: Drawing only. Copper, drills and strip fit unverified.
  pinout_note: Verify current path, link states and both supply limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Current input
    location_only: true
    location_basis: G3 upper pair, no terminal fitted. G2 reverse agrees.
    face: front
    pad1_mm:
    - 8.92
    - 3.7
    pitch_mm: 5.08
    marker_mm: 1.65
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - IN_P
    - IN_N
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_8
    inventory_item: Header
    location_only: true
    location_basis: G2 and G3 row centres. Header separate.
    face: front
    pad1_mm:
    - 2.56
    - 20.57
    pitch_mm: 2.55
    marker_mm: 1.1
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
    signals:
    - VCC
    - GND
    - SCL
    - SDA
    - ALERT
    - VBUS
    - HDR_P
    - HDR_N
    label_edge: bottom
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.32
    size_mm:
    - 1.32
    - 1.57
    angle: 0
    direction: 1
    pad1_mm:
    - 2.8
    - 12.43
    pads:
    - 1
    signals:
    - A11
    label_edge: left
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.32
    size_mm:
    - 1.32
    - 1.57
    angle: 0
    direction: 1
    pad1_mm:
    - 4.33
    - 12.43
    pads:
    - 1
    signals:
    - A12
    label_edge: left
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.32
    size_mm:
    - 1.32
    - 1.57
    angle: 0
    direction: 1
    pad1_mm:
    - 2.8
    - 17.4
    pads:
    - 1
    signals:
    - A01
    label_edge: left
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.32
    size_mm:
    - 1.32
    - 1.57
    angle: 0
    direction: 1
    pad1_mm:
    - 4.33
    - 17.4
    pads:
    - 1
    signals:
    - A02
    label_edge: left
  - ref: J7
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.24
    size_mm:
    - 1.55
    - 1.24
    angle: 0
    direction: 1
    pad1_mm:
    - 17.6
    - 13.85
    pads:
    - 1
    signals:
    - VB1
    label_edge: right
  - ref: J8
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.24
    size_mm:
    - 1.55
    - 1.24
    angle: 0
    direction: 1
    pad1_mm:
    - 17.6
    - 15.42
    pads:
    - 1
    signals:
    - VB2
    label_edge: right
  - ref: J9
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.95
    size_mm:
    - 0.95
    - 0.95
    angle: 0
    direction: 1
    pad1_mm:
    - 1.09
    - 5.47
    pads:
    - 1
    signals:
    - F1
    label_edge: left
  - ref: J10
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.95
    size_mm:
    - 0.95
    - 0.95
    angle: 0
    direction: 1
    pad1_mm:
    - 20.36
    - 17.59
    pads:
    - 1
    signals:
    - F2
    label_edge: right
  - ref: J11
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 3.46
    - 13.21
    pads:
    - 1
    signals:
    - TP1
    label_edge: left
    face: rear
  - ref: J12
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 3.46
    - 17.3
    pads:
    - 1
    signals:
    - TP2
    label_edge: left
    face: rear
  pin_descriptions:
    IN_P: Positive current terminal
    IN_N: Negative current terminal
    VCC: Logic supply
    GND: Ground return
    SCL: I2C clock
    SDA: I2C data
    ALERT: Alert output
    VBUS: Bus sense
    HDR_P: Vin+ header, verify routing
    HDR_N: Vin- header, verify routing
    A11: A1 link left
    A12: A1 link right
    A01: A0 link left
    A02: A0 link right
    VB1: VB link upper
    VB2: VB link lower
    F1: Front disc, unknown
    F2: Front disc, unknown
    TP1: Rear disc, unknown
    TP2: Rear disc, unknown
  survey:
  - - Bus
    - I2C with alert
  - - Links
    - A1, A0 and VB
  - - Rear
    - Two unlabelled discs
  - - Scope
    - Positions only
  pin_names:
    IN_P: Vin+
    IN_N: Vin-
    VCC: Vcc
    ALERT: Alert
    VBUS: VBus
    HDR_P: Vin+
    HDR_N: Vin-
  land_location_note: Visible land extents are photo estimates. Copper dimensions, plating and drill details unverified.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component envelopes from front image. Heights illustrative. Marker sizes and relief for display
    only.
  boxes:
  - - Monitor
    - charcoal
    - 11.45
    - 12.8
    - 0
    - 4.7
    - 5.25
    - 1.4
  - - R0
    - graphite
    - 3.52
    - 14.17
    - 0
    - 2.7
    - 1
    - 0.6
  - - R1
    - graphite
    - 3.52
    - 15.73
    - 0
    - 2.7
    - 1
    - 0.6
  - - R2
    - graphite
    - 8.3
    - 17.0
    - 0
    - 2.7
    - 1
    - 0.6
  - - R3
    - graphite
    - 13.5
    - 16.6
    - 0
    - 2.7
    - 1
    - 0.6
  - - C1
    - ivory
    - 15.88
    - 16.32
    - 0
    - 1
    - 2.7
    - 1
hole_diameter_mm: 2.7
photo_metrology:
  views:
  - image: G3 Sc17ba3771 800 square
    source: Seller 23 mm square, component side
    face: front
    option: Single INA260 Power Sensor with loose eight-pin header
    straight_on: true
    bounds_px:
    - 304
    - 178
    - 747
    - 612
    error_px: 3
    points_px:
      J1.1:
      - 474
      - 249
      J1.2:
      - 572
      - 248
      J2.1:
      - 353
      - 570
      J2.2:
      - 403
      - 569
      J2.3:
      - 452
      - 569
      J2.4:
      - 501
      - 568
      J2.5:
      - 550
      - 568
      J2.6:
      - 600
      - 568
      J2.7:
      - 649
      - 567
      J2.8:
      - 698
      - 567
      J3.1:
      - 357
      - 413
      J4.1:
      - 387
      - 413
      J5.1:
      - 358
      - 507
      J6.1:
      - 387
      - 507
      J7.1:
      - 643
      - 439
      J8.1:
      - 643
      - 469
      J9.1:
      - 325
      - 282
      J10.1:
      - 696
      - 510
      H1:
      - 350
      - 225
      H2:
      - 695
      - 222
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
      J2:
        axis: x
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
        - J2.5
        - J2.6
        - J2.7
        - J2.8
    size_mm:
    - 23
    - 23
  - image: G2 S185995960 800 square
    source: Seller 23 mm square, MRS150A reverse
    face: rear
    option: Single INA260 Power Sensor with loose eight-pin header
    straight_on: true
    bounds_px:
    - 301
    - 152
    - 745
    - 608
    size_mm:
    - 23
    - 23
    rotate_cw: 270
    error_px: 3
    points_px:
      J1.1:
      - 674
      - 430
      J1.2:
      - 674
      - 330
      J11.1:
      - 490
      - 539
      J12.1:
      - 411
      - 539
      H1:
      - 701
      - 557
      H2:
      - 697
      - 203
      J2.1:
      - 348
      - 560
      J2.2:
      - 347
      - 509
      J2.3:
      - 347
      - 458
      J2.4:
      - 346
      - 408
      J2.5:
      - 346
      - 358
      J2.6:
      - 345
      - 307
      J2.7:
      - 345
      - 257
      J2.8:
      - 345
      - 206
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
| Power monitor · INA260 board, 16 leads, device marking faint | unmatched |
| Current input · Vin+ and Vin- elongated lands | unmatched |
| Header · Loose eight-pin strip | unmatched |
| Solder lands · Six link halves, two silver dots, two rear discs | unmatched |
| Resistor · 103 | unmatched |
| Capacitor · No visible code | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
