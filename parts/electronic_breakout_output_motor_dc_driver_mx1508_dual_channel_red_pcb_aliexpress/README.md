<!-- oomp:readme:start -->
# MX1508 dual motor driver

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/driver/mx1508/dual_channel/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005005881688848.html)

## Details

[oom.lt/8fd0d0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress) · BIP39 **more make actor any** · MD5-6 `8FD0D0`

PCB outline · 24.7 × 21 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: driver
taxonomy_7: mx1508
taxonomy_8: dual_channel
taxonomy_9: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N207
webpage_aliexpress: https://www.aliexpress.com/item/1005005881688848.html
part_number_aliexpress: '1005005881688848'
sources:
  listing: https://www.aliexpress.com/item/1005005881688848.html
title: MX1508 dual motor driver
description: Red dual H-bridge module with four input pads, two motor pairs and two electrolytic capacitors.
variant: Single pictured module
identity_evidence: Single pictured module. G3 and D3 show a 16-lead package marked 1508S and two 100 16V cans.
  Distinct from the large L298N carrier, two-chip L9110S and TB6612FNG header layout.
listing_review:
  checked: '2026-12-29'
  item: '1005005881688848'
  store: BAIHUIWEIYE IC Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G3 with capacitors at top shows supply pair above a larger opening, INT1 through INT4 and MOTOR-A above
    MOTOR-B. D1 and R1 by right capacitor.
  - G4 reverse confirms ten connection holes and one larger opening. D3 rotated 90 degrees counterclockwise
    reads 1508S.
  conflicts:
  - Seller title includes L298N. Description compares to L298N and photos show a 1508S marking. Exact manufacturer,
    suffix equivalence and current limits remain unconfirmed.
open_questions:
- Establish board scale and purpose of the opening. Check supply polarity, input mapping, motor order and driver
  specifications.
observed_interface:
  reference: G3 component side, capacitors above IC, groups top to bottom
  inputs:
  - INT1
  - INT2
  - INT3
  - INT4
  outputs:
  - MOTOR-A pair
  - MOTOR-B pair
  supply: Upper left pair. Plus above a short vertical stroke.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S83095c3c564342ee9b7e65d5a0c58573H.pdf
  status: Generic component instructions. No model-specific evidence used.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - BAIHUIWEIYE IC Store single pictured module. G3 S1b4bddf4023 and G4 Sa32c49c1300 reappear in description.
    Text compares L298N and describes two DC motors or a bipolar stepper. Carrier has 1508S package and two
    100 16V cans. No verified ratings.
  - G3 INT labels retained. G4 rear mirrored, single larger opening below supply. Both control and motor rows
    have a wider gap between pairs.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005005881688848.html
  option: Single pictured module
  question: Carrier size and polarity
  sources:
  - url: https://thinkrobotics.com/products/mx1508-l298n-dc-motor-driver-module?_pos=228&_sid=3d0b0f601&_ss=r
    status: matched
    match: ThinkRobotics red board first and third photos. Four paired IN labels vs INT, same MOTOR A and B
      order, plus at upper left, one hole by supply, two cans, D1 R1 and 16 leads.
    finding: 24.7 x 21 mm plan, stated 2 mm opening. G3 SO16 span agrees, G4 clear opening about 2.7 mm.
    use: Use planar size and polarity. Use photo bore estimate and disregard 5 mm assembly height pending check.
  next_check: Confirm actual opening, pair pitch, current and polarity.
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005005881688848.html
  option: Single pictured module
  question: Alternative layout
  sources:
  - url: https://einstronic.com/product/mx1508-motor-driver-module/
    status: conflict
    match: A1 A2 B1 B2 labels, additional top corner opening and different pad shapes.
    finding: Different drill pattern.
    use: Excluded.
  next_check: Compare actual PCB.
components:
- item: Power
  marking: Supply pair
  quantity: 1
  status: unmatched
- item: Inputs
  marking: INT1 through INT4 paired
  quantity: 2
  status: unmatched
- item: Motor
  marking: MOTOR-A and MOTOR-B pairs
  quantity: 2
  status: unmatched
- item: Driver
  marking: 1508S 16 leads
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: 100 16V electrolytic
  quantity: 2
  status: unmatched
- item: Indicator
  marking: D1 likely LED
  quantity: 1
  status: unmatched
- item: Resistor
  marking: R1 marking unclear
  quantity: 1
  status: unmatched
breakout_pcb_width: 24.7
breakout_pcb_height: 21
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -10.36
  - 2.31
geometry_evidence: ThinkRobotics planar estimate. G3 corrected SO16 seven lead intervals about 8.93 vs nominal
  8.89 mm. G4 rear bore about 30 px over 284 px board width, closer to 2.65 than 2. G3 paired pitches measured
  independently. Square corners and 1.6 mm laminate assumed.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.65
electronics:
  function: Red dual H-bridge module with four input pads, two motor pairs and two electrolytic capacitors.
  placement_assumption: Capacitors above IC, power left, MOTOR-A above MOTOR-B.
  matching_notes: Bare pads measured as pairs. Do not assume standard header pitch.
  unknowns: Confirm polarity, input groups, motor direction and limits.
interface:
  kind: mixed
  mask: Red
  orientation: Capacitors above IC, power left, MOTOR-A above MOTOR-B.
  numbering: Local positions in physical order.
  row_order: Supply then two input pairs then two motor pairs, downward.
  placement: Capacitors above IC, power left, MOTOR-A above MOTOR-B.
  mounting_note: Single opening by supply. Use unknown, avoid metal hardware until verified.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Confirm polarity, input groups, motor direction and limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Power
    location_only: true
    location_basis: G3 plated holes. No hardware fitted.
    face: front
    pad1_mm:
    - 1.72
    - 1.88
    pitch_mm: 3.22
    marker_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - V+
    - GND
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Inputs
    location_only: true
    location_basis: G3 plated holes. No hardware fitted.
    face: front
    pad1_mm:
    - 5.3
    - 10.34
    pitch_mm: 2.8
    marker_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - INT1
    - INT2
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Inputs
    location_only: true
    location_basis: G3 plated holes. No hardware fitted.
    face: front
    pad1_mm:
    - 5.3
    - 16.61
    pitch_mm: 2.83
    marker_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - INT3
    - INT4
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Motor
    location_only: true
    location_basis: G3 plated holes. No hardware fitted.
    face: front
    pad1_mm:
    - 19.84
    - 10.31
    pitch_mm: 2.9
    marker_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - A1
    - A2
    label_edge: right
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Motor
    location_only: true
    location_basis: G3 plated holes. No hardware fitted.
    face: front
    pad1_mm:
    - 19.81
    - 16.62
    pitch_mm: 2.84
    marker_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - B1
    - B2
    label_edge: right
  pin_descriptions:
    V+: Positive supply
    GND: Supply return, verify
    INT1: Control 1 likely A
    INT2: Control 2 likely A
    INT3: Control 3 likely B
    INT4: Control 4 likely B
    A1: Motor A upper
    A2: Motor A lower
    B1: Motor B upper
    B2: Motor B lower
  survey:
  - - Driver
    - 1508S
  - - Channels
    - Two
  - - Control
    - PWM per seller
  - - Connections
    - Unfitted
  guide_layout: indexed_rows
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Driver
    - charcoal
    - 12.99
    - 14.95
    - 0
    - 3.95
    - 10
    - 1.7
  - - D1
    - amber
    - 20.53
    - 3.9
    - 0
    - 1.55
    - 3.2
    - 1.1
  - - R1
    - charcoal
    - 23.25
    - 4.2
    - 0
    - 1.25
    - 2
    - 0.7
  cylinders:
  - - C1
    - silver
    - 8.34
    - 4
    - 0
    - 3.3
    - 6
  - - C2
    - silver
    - 15.73
    - 4.2
    - 0
    - 3.3
    - 6
photo_metrology:
  views:
  - image: G3 native 960
    source: ThinkRobotics size. Check on seven SO16 intervals, conditional 1.27 mm lead pitch.
    face: front
    option: Single pictured module
    error_px: 3
    bounds_px: &id001
    - - 350
      - 333
    - - 616
      - 343
    - - 619
      - 574
    - - 345
      - 566
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 24.7
        - 0
      - - 24.7
        - 21
      - - 0
        - 21
      check_span_px:
      - - 453
        - 451
      - - 453
        - 551
      check_span_mm: 8.89
      max_error_mm: 0.55
    points_px:
      H1:
      - 370
      - 423
      J1.1:
      - 368
      - 354
      J1.2:
      - 368
      - 389
      J2.1:
      - 406
      - 448
      J2.2:
      - 405
      - 479
      J3.1:
      - 405
      - 518
      J3.2:
      - 405
      - 550
      J4.1:
      - 565
      - 453
      J4.2:
      - 565
      - 485
      J5.1:
      - 565
      - 523
      J5.2:
      - 565
      - 555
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
| Power · Supply pair | unmatched |
| Inputs · INT1 through INT4 paired | unmatched |
| Motor · MOTOR-A and MOTOR-B pairs | unmatched |
| Driver · 1508S 16 leads | unmatched |
| Capacitors · 100 16V electrolytic | unmatched |
| Indicator · D1 likely LED | unmatched |
| Resistor · R1 marking unclear | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
