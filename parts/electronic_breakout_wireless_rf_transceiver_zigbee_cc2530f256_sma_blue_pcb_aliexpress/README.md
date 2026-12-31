<!-- oomp:readme:start -->
# CC2530F256 Zigbee core board

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/rf_transceiver/zigbee/cc2530f256/sma/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009299352892.html)

## Details

[oom.lt/c92c5a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_zigbee_cc2530f256_sma_blue_pcb_aliexpress) · BIP39 **since glare pear penalty** · MD5-6 `C92C5A`

PCB outline · 26.09 × 26.15 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_wireless_rf_transceiver_zigbee_cc2530f256_sma_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: rf_transceiver
taxonomy_5: zigbee
taxonomy_6: cc2530f256
taxonomy_7: sma
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N216
webpage_aliexpress: https://www.aliexpress.com/item/1005009299352892.html
part_number_aliexpress: '1005009299352892'
sources:
  listing: https://www.aliexpress.com/item/1005009299352892.html
title: CC2530F256 Zigbee core board
description: Square blue Zigbee module with two underside header banks and a threaded antenna connector.
variant: Single pictured module
identity_evidence: Single pictured module. G2 resolves CC2530 F256 and zigbee silk. G3 and G5 show two 2 by
  6 headers. Distinct from the CC1101 and SX1278 radio boards.
listing_review:
  checked: '2026-12-29'
  item: '1005009299352892'
  store: TENSTAR ROBOT Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 through G6 show front, rear and separate hinged antenna. G7 is a brand panel. Antenna connector projects
    beyond the board.
  - G3 shows power, reset and port names alongside both banks. No dedicated mounting bores visible.
  conflicts:
  - Seller temperature ranges differ. Supply, clock and RF claims unverified.
open_questions:
- Check row pitch, underside pin orientation, connector gender, dimensions, clearances and firmware configuration.
observed_interface:
  reference: G3 rear with antenna up. Row pairs from top down as printed, left to right. Reflect before mapping
    to front.
  left:
  - - VCC
    - GND
  - - VCC
    - RST
  - - P01
    - P00
  - - P03
    - P02
  - - P05
    - P04
  - - P07
    - P06
  right:
  - - P22
    - GND
  - - P20
    - P21
  - - P16
    - P17
  - - P14
    - P15
  - - P12
    - P13
  - - P10
    - P11
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - TENSTAR ROBOT Store. CC2530F256 single picture. G2 S592f222eb29 top reads CC2530 F256. G3 S845e5af7b3c
    mirrored rear labelled rows. G4 shows complete solder array including lower right partly covered in G2.
    D1 same ID as G6. Supply 3.3 V specification, other limits not verified.
  - G2 three SMA joints, G3 two rear shell legs. Board has tiny via fields and no separate bore. Front first
    bank corresponds to rear right. Align top corner vias and lone via at bottom. Antenna not included in board
    outline.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005009299352892.html
  option: Single pictured module
  question: Scale and geometry
  sources:
  - url: https://www.waveshare.com/core2530-b.htm
    status: conflict
    match: Same chip family but XBee compatible geometry not established on TENSTAR.
    finding: XBee compatible header option.
    use: No transfer. Use primary photograph and provisional pitch.
  next_check: Measure pitch and SMA post overhang.
components:
- item: Header
  marking: Two 2 by 6 rear strips
  quantity: 2
  status: unmatched
- item: Solder lands
  marking: SMA centre and four shell legs
  quantity: 5
  status: unmatched
- item: RF connector
  marking: SMA style edge mount
  quantity: 1
  status: unmatched
- item: Radio
  marking: CC2530 F256
  quantity: 1
  status: unmatched
- item: Crystals
  marking: Two metal cans
  quantity: 2
  status: unmatched
- item: Antenna
  marking: Separate hinged whip
  quantity: 1
  status: unmatched
- item: Passives
  marking: RF matching chips and decoupling
  quantity: 1
  status: unmatched
breakout_pcb_width: 26.09
breakout_pcb_height: 26.15
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: G2 straight, 380 by 381 px divided by 185 px over five intervals. G4 corroborates spacing.
  G3 bare outline 378 x 381, reflective via matches. Approximated square corners, 1.6 mm thickness. Connector
  nose extends about 9 mm beyond top.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Square blue Zigbee module with two underside header banks and a threaded antenna connector.
  placement_assumption: CC2530 side. Antenna above, headers on reverse.
  matching_notes: One 6P OOMP row for provisional pitch, not an asserted dual footprint. electronic_connector_sma_edge_mount
    lacks confirmed footprint.
  unknowns: Verify SMA, supply, clocks and pin pitch.
interface:
  kind: mixed
  mask: Blue
  orientation: CC2530 side. Antenna above, headers on reverse.
  numbering: Local positions in physical order.
  row_order: Header columns from left down. SMA front then rear projected.
  placement: CC2530 side. Antenna above, headers on reverse.
  mounting_note: No dedicated bores. Do not use via arrays for mounting.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify SMA, supply, clocks and pin pitch.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G2 solder side and G3 printed bank.
    face: rear
    pad1_mm:
    - 1.54
    - 11.15
    pitch_mm: 2.54
    marker_mm: 1.45
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - G1
    - P21
    - P17
    - P15
    - P13
    - P11
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G2 solder side and G3 printed bank.
    face: rear
    pad1_mm:
    - 4.07
    - 11.15
    pitch_mm: 2.54
    marker_mm: 1.45
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - P22
    - P20
    - P16
    - P14
    - P12
    - P10
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G2 solder side and G3 printed bank.
    face: rear
    pad1_mm:
    - 21.94
    - 11.15
    pitch_mm: 2.54
    marker_mm: 1.45
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - G2
    - RST
    - P00
    - P02
    - P04
    - P06
    label_edge: right
  - ref: J4
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G2 solder side and G3 printed bank.
    face: rear
    pad1_mm:
    - 24.48
    - 11.15
    pitch_mm: 2.54
    marker_mm: 1.45
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - V1
    - V2
    - P01
    - P03
    - P05
    - P07
    label_edge: right
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 3.3
    angle: 0
    direction: 1
    pad1_mm:
    - 10.37
    - 3.11
    pads:
    - 1
    signals:
    - FL
    label_edge: top
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 3.3
    angle: 0
    direction: 1
    pad1_mm:
    - 12.98
    - 3.11
    pads:
    - 1
    signals:
    - RF
    label_edge: top
  - ref: J7
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 3.3
    angle: 0
    direction: 1
    pad1_mm:
    - 15.52
    - 3.11
    pads:
    - 1
    signals:
    - FR
    label_edge: top
  - ref: J8
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 3.3
    angle: 0
    direction: 1
    pad1_mm:
    - 10.67
    - 3.11
    pads:
    - 1
    signals:
    - RL
    label_edge: top
    face: rear
  - ref: J9
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 3.3
    angle: 0
    direction: 1
    pad1_mm:
    - 15.49
    - 3.11
    pads:
    - 1
    signals:
    - RR
    label_edge: top
    face: rear
  pin_descriptions:
    G1: Ground, first bank
    G2: Ground, second bank
    V1: Upper VCC supply
    V2: Lower VCC supply
    RST: Reset input
    P21: Port 2 bit 1
    P17: Port 1 bit 7
    P15: Port 1 bit 5
    P13: Port 1 bit 3
    P11: Port 1 bit 1
    P22: Port 2 bit 2
    P20: Port 2 bit 0
    P16: Port 1 bit 6
    P14: Port 1 bit 4
    P12: Port 1 bit 2
    P10: Port 1 bit 0
    P00: Port 0 bit 0
    P02: Port 0 bit 2
    P04: Port 0 bit 4
    P06: Port 0 bit 6
    P01: Port 0 bit 1
    P03: Port 0 bit 3
    P05: Port 0 bit 5
    P07: Port 0 bit 7
    FL: Front left shell
    RF: RF centre conductor
    FR: Front right shell
    RL: Rear left projected
    RR: Rear right projected
  survey:
  - - Radio
    - CC2530 F256
  - - Host
    - Two 2 by 6
  - - Antenna
    - Edge mount
  - - Pitch
    - Assumed 2.54
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  split_faces: true
  land_location_note: Three front and two rear solder tails. Project G2 rear-independent front x using (x-290)/380,
    y using (y-531)/381. G3 rear (669-x)/379, (y-532)/381. Front and rear tabs overlap in projection. Apparent
    differences below reading accuracy. Approximate extents. Confirm metal body and drill details.
  pin_names:
    G1: GND
    G2: GND
    V1: VCC
    V2: VCC
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Radio
    - charcoal
    - 12.95
    - 19.0
    - 0
    - 6.2
    - 6.2
    - 1
  - - Y1
    - silver
    - 7.87
    - 10.6
    - 0
    - 3.5
    - 1.4
    - 0.9
  - - Y2
    - silver
    - 18
    - 11.5
    - 0
    - 2.7
    - 3.2
    - 1
  - - SMA
    - silver
    - 12.96
    - -4.5
    - -3.65
    - 6.25
    - 9
    - 6.3
photo_metrology:
  views:
  - image: G2 native 1000
    source: 2 by 6 solder centres. Lower right partially occluded but centre visible.
    option: Single pictured module
    face: front
    straight_on: true
    bounds_px:
    - 290
    - 531
    - 670
    - 912
    error_px: 3
    points_px:
      J1.1:
      - 312
      - 695
      J1.2:
      - 312
      - 732
      J1.3:
      - 312
      - 769
      J1.4:
      - 311
      - 806
      J1.5:
      - 311
      - 843
      J1.6:
      - 311
      - 880
      J2.1:
      - 349
      - 695
      J2.2:
      - 349
      - 732
      J2.3:
      - 349
      - 769
      J2.4:
      - 349
      - 806
      J2.5:
      - 349
      - 843
      J2.6:
      - 349
      - 880
      J3.1:
      - 608
      - 694
      J3.2:
      - 608
      - 731
      J3.3:
      - 608
      - 768
      J3.4:
      - 608
      - 805
      J3.5:
      - 608
      - 842
      J3.6:
      - 609
      - 879
      J4.1:
      - 645
      - 694
      J4.2:
      - 645
      - 731
      J4.3:
      - 645
      - 768
      J4.4:
      - 645
      - 805
      J4.5:
      - 645
      - 842
      J4.6:
      - 645
      - 879
      J5.1:
      - 441
      - 577
      J6.1:
      - 479
      - 577
      J7.1:
      - 516
      - 577
      VL:
      - 317
      - 546
      VR:
      - 645
      - 546
      VB:
      - 550
      - 890
    axis: y
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
    - J1.5
    - J1.6
  - image: G3 native 1000
    source: Reflect X. Use via centres, not header tips.
    option: Single pictured module
    face: rear
    straight_on: true
    bounds_px:
    - 290
    - 532
    - 669
    - 913
    error_px: 3
    points_px:
      VL:
      - 640
      - 547
      VR:
      - 313
      - 547
      VB:
      - 409
      - 890
      J8.1:
      - 514
      - 579
      J9.1:
      - 444
      - 579
    paired_bounds:
      image: G2 native 1000
      checks:
      - VL
      - VR
      - VB
      max_error_mm: 0.45
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
    pitch_mm: 2.54
    basis: One column of rear straight strip. Cross pitch 37 px. At 2 mm the 90 px controller would be 4.86
      mm and threaded nose 4 mm. 2.54 fits package proportions better.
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
| Header · Two 2 by 6 rear strips | unmatched |
| Solder lands · SMA centre and four shell legs | unmatched |
| RF connector · SMA style edge mount | unmatched |
| Radio · CC2530 F256 | unmatched |
| Crystals · Two metal cans | unmatched |
| Antenna · Separate hinged whip | unmatched |
| Passives · RF matching chips and decoupling | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
