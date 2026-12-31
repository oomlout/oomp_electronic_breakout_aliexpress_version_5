<!-- oomp:readme:start -->
# VL53L5CX Qwiic depth array

AI-generated CAD images and instructions. Errors possible.

## Summary

Red

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/distance/time_of_flight/vl53l5cx/qwiic/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012700930131.html)

## Details

[oom.lt/3fcdbe](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_distance_time_of_flight_vl53l5cx_qwiic_red_pcb_aliexpress) · BIP39 **divert hospital obey second** · MD5-6 `3FCDBE`

PCB outline · 25.4 × 25.4 mm<br>
[Part folder](./) · `electronic_breakout_sensor_distance_time_of_flight_vl53l5cx_qwiic_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: distance
taxonomy_5: time_of_flight
taxonomy_6: vl53l5cx
taxonomy_7: qwiic
taxonomy_8: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N169
webpage_aliexpress: https://www.aliexpress.com/item/1005012700930131.html
part_number_aliexpress: '1005012700930131'
sources:
  listing: https://www.aliexpress.com/item/1005012700930131.html
title: VL53L5CX Qwiic depth array
description: Multi-zone time-of-flight carrier with two side connectors, a six-pad signal row and four corner
  holes.
variant: Red
identity_evidence: Red option. Gallery 3 reads VL53L5CX ToF Imager and Qwiic, matching the mirrored selected
  layout in gallery 1. SEN-18642 claimed by seller. Distinct from VL53L0X and VL53L1X V2 carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005012700930131'
  store: Consumer Electronics Wholesale Factory Store
  selected_variant: Red
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 3 shows a PWR indicator below the left connector, sensor centred between opposite side sockets
    and three further pads along the top. SparkFun branding visible, provenance unverified.
  conflicts:
  - Selected photo and gallery 7 are horizontally mirrored. Use gallery 3 or 5 for orientation. No matching
    rear view or useful measurement supplied.
open_questions:
- Confirm exact board revision with a matched drawing. Check upper pad names, connector orientation and pin
  one, optical keepout, board and hole geometry, sensor height and electrical requirements.
observed_interface:
  reference: Gallery 3 upright text, PWR on left and Qwiic on right, component side
  bottom_left_to_right:
  - GND
  - 3V3
  - SDA
  - SCL
  - INT
  - RST
  top: Three unlabelled through pads
study_review:
  checked: '2026-12-31'
  option: Red
  evidence:
  - Consumer Electronics Wholesale Factory Store, Red selected. SEN18642 and VL53L5CX named in specifications.
    G1 and G7 repeat mirrored artwork. G3 S37babc9a3fd and G5 show upright PWR left, Qwiic right, six bottom
    and three top pads. Expanded panels repeat these photos.
  - 31 drawing-only positions include four socket hold-downs and ten conditional rear jumper lands. Reverse
    not shown by seller. No claim of genuine manufacture.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012700930131.html
  option: Red
  question: Top pad nets, sockets, hidden jumpers and outline
  sources:
  - url: https://raw.githubusercontent.com/sparkfun/SparkFun_Qwiic_ToF_Imager_VL53L5CX/19e97f0da7e9000c6e4a611269aca6bcc13f093f/Hardware/SparkFun%20Qwiic%20ToF%20Imager%20-%20VL53L5CX.brd
    status: matched
    match: SparkFun Electronics SEN-18642 EAGLE board, fixed revision 19e97f0. Dimension layer, four bores,
      front silk, two opposed JSTs, indicator, optical package and both pad rows match G3.
    finding: 25.4 square, JP3/4/10/11 3.302 bores, nine 1.016 drill positions, J2 R270 and J4 R90. Upper J8
      J7 J1 read VDDA VDDIO !LP.
    use: Use layout and tentative nets for drawing. Hidden supports and rear links from reference only. No
      claim of jumper state, exact assembly or provenance.
  next_check: Compare rear image, rail isolation and actual footprint before connection.
components:
- item: Bottom pads
  marking: Six bare holes
  quantity: 1
  status: unmatched
- item: Top pads
  marking: Three bare holes
  quantity: 1
  status: unmatched
- item: Qwiic
  marking: JST04_1MM_RA candidate
  quantity: 2
  status: unmatched
- item: Rear links
  marking: JP9, I2C, JP7 and JP8 per reference
  quantity: 4
  status: unmatched
- item: Imager
  marking: U1 VL53L5CX
  quantity: 1
  status: unmatched
- item: Power LED
  marking: D1 PWR
  quantity: 1
  status: unmatched
- item: Resistors
  marking: R1 R2 R6 R7 47k, R4 R5 2.2k, R3 1k per reference
  quantity: 7
  status: unmatched
- item: Capacitors
  marking: C1 4.7u and C4 0.1u per reference
  quantity: 2
  status: unmatched
breakout_pcb_width: 25.4
breakout_pcb_height: 25.4
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -10.16
  - 10.16
- - 10.16
  - 10.16
- - -10.16
  - -10.16
- - 10.16
  - -10.16
geometry_evidence: SparkFun reference nominal mm, not measured on sample. G3 rectification with mounting centres
  and nine signal pads as independent checks. Bottom span about 12.7 mm. Reference 1.016 mm through drills.
  Two opposite corner dots match reference fiducials, not contacts. Thickness 1.6 assumed.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.302
electronics:
  function: Multi-zone time-of-flight carrier with two side connectors, a six-pad signal row and four corner
    holes.
  placement_assumption: PWR at lower left. Side sockets open outwards. Keep central optical path clear.
  matching_notes: electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb
    plausible. Tail shape and anchors under housings not confirmed. Local references group contact positions,
    not schematic reference numbers.
  unknowns: Verify rear links, supplies, socket order and optical clearance.
interface:
  kind: mixed
  mask: Red
  orientation: PWR at lower left. Side sockets open outwards. Keep central optical path clear.
  numbering: Local positions in physical order.
  row_order: Both pad rows left to right. Side contacts down, then anchors and projected rear links.
  placement: PWR at lower left. Side sockets open outwards. Keep central optical path clear.
  mounting_note: Four corner bores, nominal web 0.89 mm per reference. Check hardware.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify rear links, supplies, socket order and optical clearance.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Bottom pads
    location_only: true
    location_basis: G3 and reference J3 J5 J6
    face: front
    pad1_mm:
    - 6.35
    - 24.13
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
    signals:
    - GND
    - 3V3
    - SDA
    - SCL
    - INT
    - RST
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Top pads
    location_only: true
    location_basis: G3 and reference J8 J7 J1
    face: front
    pad1_mm:
    - 10.16
    - 1.27
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - VDDA
    - VDDIO
    - LP
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Qwiic
    location_only: true
    location_basis: Reference J2 pins 1 to 4
    face: front
    pad1_mm:
    - 5.08
    - 11.2
    pitch_mm: 1
    marker_mm: 0.55
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - LG
    - LV
    - LD
    - LC
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Qwiic
    location_only: true
    location_basis: Reference J4 pins 4 to 1
    face: front
    pad1_mm:
    - 20.32
    - 11.2
    pitch_mm: 1
    marker_mm: 0.55
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - RC
    - RD
    - RV
    - RG
    label_edge: right
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Qwiic
    location_only: true
    location_basis: Hold-downs at Y plus or minus 2.8 mm
    face: front
    pad1_mm:
    - 1.405
    - 9.9
    pitch_mm: 5.6
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - LA
    - LB
    label_edge: left
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: Qwiic
    location_only: true
    location_basis: Hold-downs at Y plus or minus 2.8 mm
    face: front
    pad1_mm:
    - 23.995
    - 9.9
    pitch_mm: 5.6
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - RA
    - RB
    label_edge: right
  - ref: J7
    family: contact_row
    id: study_contact_row_2
    inventory_item: Rear links
    location_only: true
    location_basis: Reference only, projected through front. State unknown.
    face: rear
    pad1_mm:
    - 2.0193
    - 7.62
    pitch_mm: 1.0414
    marker_mm: 0.55
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - I1
    - I2
    label_edge: top
  - ref: J8
    family: contact_row
    id: study_contact_row_3
    inventory_item: Rear links
    location_only: true
    location_basis: Reference only, projected through front. State unknown.
    face: rear
    pad1_mm:
    - 20.5486
    - 7.62
    pitch_mm: 1.0414
    marker_mm: 0.55
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - B1
    - B2
    - B3
    label_edge: top
  - ref: J9
    family: contact_row
    id: study_contact_row_2
    inventory_item: Rear links
    location_only: true
    location_basis: Reference only, projected through front. State unknown.
    face: rear
    pad1_mm:
    - 2.0193
    - 17.526
    pitch_mm: 1.0414
    marker_mm: 0.55
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - P1
    - P2
    label_edge: bottom
  - ref: J10
    family: contact_row
    id: study_contact_row_3
    inventory_item: Rear links
    location_only: true
    location_basis: Reference only, projected through front. State unknown.
    face: rear
    pad1_mm:
    - 11.6586
    - 16.51
    pitch_mm: 1.0414
    marker_mm: 0.55
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - S1
    - S2
    - S3
    label_edge: bottom
  pin_descriptions:
    GND: Ground return
    3V3: 3.3 V rail
    SDA: I2C data
    SCL: I2C clock
    INT: Interrupt
    RST: Reset line
    VDDA: Analog supply
    VDDIO: Logic supply
    LP: Active low power control
    LG: Ground return
    LV: 3.3 V rail
    LD: I2C data
    LC: I2C clock
    RC: I2C clock
    RD: I2C data
    RV: 3.3 V rail
    RG: Ground return
    LA: Upper mechanical tab
    LB: Lower mechanical tab
    RA: Upper mechanical tab
    RB: Lower mechanical tab
    I1: Interrupt pull link
    I2: Interrupt link VDDIO
    B1: Bus pull branch 1
    B2: Bus link VDDIO
    B3: Bus pull branch 2
    P1: LED resistor branch
    P2: LED link 3V3
    S1: Supply link VDDIO
    S2: Supply link 3V3
    S3: Supply link VDDA
  survey:
  - - Device
    - VL53L5CX
  - - Bus
    - Qwiic I2C
  - - Reference
    - SEN-18642
  - - Reverse
    - Conditional jumper map
  guide_layout: indexed_rows
  pin_names:
    LG: GND
    LV: 3V3
    LD: SDA
    LC: SCL
    RC: SCL
    RD: SDA
    RV: 3V3
    RG: GND
    LP: '!LP'
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U1
    - charcoal
    - 12.7
    - 12.7
    - 0
    - 6.4
    - 3
    - 1.5
  - - Socket L
    - charcoal
    - 2.2
    - 12.7
    - 0
    - 4.3
    - 6
    - 2.9
  - - Socket R
    - charcoal
    - 23.2
    - 12.7
    - 0
    - 4.3
    - 6
    - 2.9
  - - PWR
    - amber
    - 2.54
    - 18.796
    - 0
    - 1.6
    - 0.8
    - 0.8
  - - R1
    - charcoal
    - 7.62
    - 12.7
    - 0
    - 0.8
    - 1.6
    - 0.55
  - - R2
    - charcoal
    - 8.89
    - 16.51
    - 0
    - 1.6
    - 0.8
    - 0.55
  - - R3
    - charcoal
    - 2.54
    - 17.145
    - 0
    - 1.6
    - 0.8
    - 0.55
  - - R4
    - charcoal
    - 16.51
    - 8.89
    - 0
    - 1.6
    - 0.8
    - 0.55
  - - R5
    - charcoal
    - 8.89
    - 8.89
    - 0
    - 1.6
    - 0.8
    - 0.55
  - - R6
    - charcoal
    - 17.78
    - 12.7
    - 0
    - 0.8
    - 1.6
    - 0.55
  - - R7
    - charcoal
    - 12.7
    - 8.89
    - 0
    - 1.6
    - 0.8
    - 0.55
  - - C1
    - amber
    - 16.51
    - 16.51
    - 0
    - 1.6
    - 0.8
    - 0.55
  - - C4
    - amber
    - 12.7
    - 16.51
    - 0
    - 1.6
    - 0.8
    - 0.55
photo_metrology:
  views:
  - image: G3 800 square
    source: SparkFun EAGLE nominal outline. JP3 near rim centre check.
    face: front
    option: Red
    error_px: 4
    bounds_px: &id001
    - - 470
      - 114
    - - 684
      - 441
    - - 303
      - 681
    - - 107
      - 345
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 25.4
        - 0
      - - 25.4
        - 25.4
      - - 0
        - 25.4
      check_px: &id002
      - 456
      - 170
      check_mm:
      - 2.54
      - 2.54
      max_error_mm: 0.4
    points_px:
      H1: *id002
      H2:
      - 625
      - 433
      H3:
      - 165
      - 355
      H4:
      - 321
      - 624
      J1.1:
      - 174
      - 415
      J1.2:
      - 193
      - 447
      J1.3:
      - 212
      - 482
      J1.4:
      - 231
      - 517
      J1.5:
      - 252
      - 549
      J1.6:
      - 272
      - 583
      J2.1:
      - 536
      - 253
      J2.2:
      - 556
      - 285
      J2.3:
      - 577
      - 318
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
| Bottom pads · Six bare holes | unmatched |
| Top pads · Three bare holes | unmatched |
| Qwiic · JST04_1MM_RA candidate | unmatched |
| Rear links · JP9, I2C, JP7 and JP8 per reference | unmatched |
| Imager · U1 VL53L5CX | unmatched |
| Power LED · D1 PWR | unmatched |
| Resistors · R1 R2 R6 R7 47k, R4 R5 2.2k, R3 1k per reference | unmatched |
| Capacitors · C1 4.7u and C4 0.1u per reference | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
