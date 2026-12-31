<!-- oomp:readme:start -->
# ESP32-C6-KITC-A V1.0 dual USB-C carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

N4

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/esp32/c6/kitc_a_v1_0/dual_usb_c/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009494694247.html)

## Details

[oom.lt/b16b27](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp32_c6_kitc_a_v1_0_dual_usb_c_black_pcb_aliexpress) · BIP39 **ramp float timber smile** · MD5-6 `B16B27`

PCB outline · 25.11 × 53.37 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_microcontroller_esp32_c6_kitc_a_v1_0_dual_usb_c_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: esp32
taxonomy_5: c6
taxonomy_6: kitc_a_v1_0
taxonomy_7: dual_usb_c
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N177
webpage_aliexpress: https://www.aliexpress.com/item/1005009494694247.html
part_number_aliexpress: '1005009494694247'
sources:
  listing: https://www.aliexpress.com/item/1005009494694247.html
title: ESP32-C6-KITC-A V1.0 dual USB-C carrier
description: Black ESP32-C6-KITC-A V1.0 with two 16-pin rows, two USB-C sockets, BOOT and RSET. N4 order option
  and N8 module photo disagree. No memory size assigned.
variant: N4
identity_evidence: AliSupplier Store sole N4 selection. G2 shows the carrier identifier and both sides of the
  pictured design. G1 and G2 have matching 32 pins, DOIT shield, RGB-IO8 and key order. Other ESP32 boards
  in this catalogue have different layouts. Carrier study of that pictured revision only.
listing_review:
  store: AliSupplier Store
  observations:
  - G1 S6c58f0bb3bdb front. G2 Sf429334c7289 rear ESP32-C6-KITC-A V1.0, yellow headers, eight USB shell tabs.
    Only selector Model Number N4.
  conflicts:
  - Title and DOIT ESPC6-32 can show N8. No confirmation of delivered flash density. Generic DevKitC-1 panel
    swaps keys and uses a different module. Exclude its geometry and port assignments.
  checked: '2026-12-31'
  item: '1005009494694247'
  selected_variant: N4
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Confirm delivered carrier revision, flash, USB roles and serial wiring. Do not order by memory size from
  this study.
study_review:
  checked: '2026-12-31'
  option: N4
  evidence:
  - AliSupplier Store N4 option. G1 DOIT ESPC6-32 N8, RGB-IO8, 1117 and CP2102. G2 rear KITC-A V1.0 confirms
    header legends and order. BOOT left and RSET right. Use actual gallery only. Neither generic description
    diagram nor searches for an N4 suffix establish which flash ships.
components:
- item: Header
  marking: 16 way yellow rear
  quantity: 2
  status: unmatched
- item: USB
  marking: Type C, twelve exposed tails each
  quantity: 2
  status: unmatched
- item: Radio
  marking: DOIT ESPC6-32 N8 pictured
  quantity: 1
  status: unmatched
- item: Regulator
  marking: '1117'
  quantity: 1
  status: unmatched
- item: USB bridge
  marking: CP2102
  quantity: 1
  status: unmatched
- item: Button
  marking: BOOT and RSET
  quantity: 2
  status: unmatched
- item: LED
  marking: RGB-IO8 and small indicator
  quantity: 2
  status: unmatched
- item: Link
  marking: Pair near GPIO10, check function
  quantity: 1
  status: unmatched
- item: Passives
  marking: Diodes, chip capacitors and resistors
  quantity: 1
  status: unmatched
shell_retention:
  source: G1 mechanical flanks, G2 shows eight attachment points. Numbering these as signal lands overlapped
    the locator in the guide. Keep mechanical positions separate as on the ESP32-S3 study. Verify slots and
    bonding.
  centres_mm:
  - - 0.74
    - 46.54
  - - 9.44
    - 46.54
  - - 15.47
    - 46.54
  - - 24.17
    - 46.54
  - - 0.74
    - 50.76
  - - 9.44
    - 50.76
  - - 15.47
    - 50.76
  - - 24.17
    - 50.76
breakout_pcb_width: 25.11
breakout_pcb_height: 53.37
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: G1 bare PCB measured excluding 6.6 mm projecting radio and USB lips. G2 rear paired check
  failed at 0.574 mm against 0.55 mm. Raised pin ends exaggerate span. Use G1 exposed solder flanks for tab
  markers. No data transferred from G2. Assume 1.6 thickness, square corners.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Black ESP32-C6-KITC-A V1.0 with two 16-pin rows, two USB-C sockets, BOOT and RSET. N4 order option
    and N8 module photo disagree. No memory size assigned.
  placement_assumption: Antenna above. BOOT left. USB A left and B right.
  matching_notes: Two-pin link at about 5.7,24, two rear joints. Check function, shell slots, bridge ID and
    antenna clearance.
  unknowns: Verify flash, USB roles and all tail assignments.
interface:
  kind: mixed
  mask: Black
  orientation: Antenna above. BOOT left. USB A left and B right.
  numbering: Local positions in physical order.
  row_order: Each side down, then USB tails across. Left first.
  placement: Antenna above. BOOT left. USB A left and B right.
  mounting_note: No separate mounts. Four possible socket locator holes G2 near x547,634,770,857 y840 remain
    uncalibrated.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify flash, USB roles and all tail assignments.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_16
    inventory_item: Header
    location_only: true
    location_basis: G1 joints and G2 header strips
    face: rear
    pad1_mm:
    - 0.96
    - 1.13
    pitch_mm: 2.54
    marker_mm: 1.22
    angle: 0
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
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    signals:
    - 3V3
    - EN
    - '4'
    - '5'
    - '6'
    - '7'
    - '0'
    - '1'
    - '8'
    - '10'
    - '11'
    - '2'
    - '3'
    - 5V
    - GL
    - NL
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB
    location_only: true
    location_basis: G1 twelve visible USB joints
    face: front
    pad1_mm:
    - 1.87
    - 45.85
    pitch_mm: 0.8
    marker_mm: 0.29
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - A1
    - A2
    label_edge: bottom
  - ref: J3
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB
    location_only: true
    location_basis: G1 twelve visible USB joints
    face: front
    pad1_mm:
    - 3.35
    - 45.85
    pitch_mm: 0.5
    marker_mm: 0.29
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
    - A3
    - A4
    - A5
    - A6
    - A7
    - A8
    - A9
    - A10
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB
    location_only: true
    location_basis: G1 twelve visible USB joints
    face: front
    pad1_mm:
    - 7.5
    - 45.85
    pitch_mm: 0.8
    marker_mm: 0.29
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - A11
    - A12
    label_edge: bottom
  - ref: J5
    family: contact_row
    id: study_contact_row_16
    inventory_item: Header
    location_only: true
    location_basis: G1 joints and G2 header strips
    face: rear
    pad1_mm:
    - 23.94
    - 1.13
    pitch_mm: 2.54
    marker_mm: 1.22
    angle: 0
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
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    signals:
    - GA
    - TX0
    - RX0
    - '15'
    - '23'
    - '22'
    - '21'
    - '20'
    - '19'
    - '18'
    - '9'
    - GB
    - '13'
    - '12'
    - GC
    - NR
    label_edge: right
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB
    location_only: true
    location_basis: G1 twelve visible USB joints
    face: front
    pad1_mm:
    - 16.61
    - 45.73
    pitch_mm: 0.8
    marker_mm: 0.29
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - B1
    - B2
    label_edge: bottom
  - ref: J7
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB
    location_only: true
    location_basis: G1 twelve visible USB joints
    face: front
    pad1_mm:
    - 18.08
    - 45.73
    pitch_mm: 0.5
    marker_mm: 0.29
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
    - B3
    - B4
    - B5
    - B6
    - B7
    - B8
    - B9
    - B10
    label_edge: bottom
  - ref: J8
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB
    location_only: true
    location_basis: G1 twelve visible USB joints
    face: front
    pad1_mm:
    - 22.23
    - 45.73
    pitch_mm: 0.8
    marker_mm: 0.29
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - B11
    - B12
    label_edge: bottom
  pin_descriptions:
    3V3: 3V3 rail
    5V: 5V rail
    GL: Left ground
    GA: Top ground
    GB: Middle ground
    GC: Bottom ground
    NL: Marked NC left
    NR: Marked NC right
    EN: Chip enable
    TX0: Serial transmit
    RX0: Serial receive
    '4': GPIO 4
    '5': GPIO 5
    '6': GPIO 6
    '7': GPIO 7
    '0': GPIO 0
    '1': GPIO 1
    '8': GPIO 8 RGB label
    '10': GPIO 10
    '11': GPIO 11
    '2': GPIO 2
    '3': GPIO 3
    '15': GPIO 15
    '23': GPIO 23
    '22': GPIO 22
    '21': GPIO 21
    '20': GPIO 20
    '19': GPIO 19
    '18': GPIO 18
    '9': GPIO 9
    '13': GPIO 13
    '12': GPIO 12
    A1: A tail 1 untraced
    A2: A tail 2 untraced
    A3: A tail 3 untraced
    A4: A tail 4 untraced
    A5: A tail 5 untraced
    A6: A tail 6 untraced
    A7: A tail 7 untraced
    A8: A tail 8 untraced
    A9: A tail 9 untraced
    A10: A tail 10 untraced
    A11: A tail 11 untraced
    A12: A tail 12 untraced
    B1: B tail 1 untraced
    B2: B tail 2 untraced
    B3: B tail 3 untraced
    B4: B tail 4 untraced
    B5: B tail 5 untraced
    B6: B tail 6 untraced
    B7: B tail 7 untraced
    B8: B tail 8 untraced
    B9: B tail 9 untraced
    B10: B tail 10 untraced
    B11: B tail 11 untraced
    B12: B tail 12 untraced
  survey:
  - - Carrier
    - KITC-A V1.0
  - - Radio
    - DOIT
  - - Flash
    - Unverified
  - - Bridge
    - CP2102
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  detail_refs:
  - J2
  - J3
  - J4
  second_detail_refs:
  - J6
  - J7
  - J8
  detail_title: USB solder tails
  pin_names:
    GL: G
    GA: G
    GB: G
    GC: G
    NL: NC
    NR: NC
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Module
    - charcoal
    - 12.37
    - 6.16
    - 0
    - 17.9
    - 25.4
    - 1
  - - Shield
    - silver
    - 12.4
    - 9.2
    - 1
    - 15.85
    - 17
    - 2
  - - Reg
    - charcoal
    - 16.1
    - 24
    - 0
    - 6.25
    - 6.6
    - 1.9
  - - Link
    - charcoal
    - 5.6
    - 25.8
    - 0
    - 4.85
    - 8.3
    - 6
  - - RGB
    - ivory
    - 5.48
    - 34.6
    - 0
    - 4.25
    - 4.3
    - 1.8
  - - Bridge
    - charcoal
    - 13.9
    - 34.55
    - 0
    - 5
    - 5
    - 1
  - - BOOT
    - silver
    - 7.38
    - 40.44
    - 0
    - 5.3
    - 3.4
    - 2.2
  - - RSET
    - silver
    - 17.5
    - 40.44
    - 0
    - 5.3
    - 3.4
    - 2.2
  - - USB A
    - silver
    - 5.06
    - 49.94
    - 0
    - 9.25
    - 7.8
    - 3.25
  - - USB B
    - silver
    - 19.87
    - 49.88
    - 0
    - 9.25
    - 7.8
    - 3.25
photo_metrology:
  views:
  - image: G1 960
    source: Bare carrier corners, solder joint centres.
    option: N4
    face: front
    straight_on: true
    bounds_px:
    - 294
    - 129
    - 669
    - 926
    error_px: 4
    points_px:
      J1.1:
      - 307
      - 145
      J1.2:
      - 307
      - 183
      J1.3:
      - 307
      - 221
      J1.4:
      - 307
      - 259
      J1.5:
      - 307
      - 296
      J1.6:
      - 307
      - 334
      J1.7:
      - 307
      - 373
      J1.8:
      - 307
      - 411
      J1.9:
      - 307
      - 448
      J1.10:
      - 307
      - 486
      J1.11:
      - 307
      - 524
      J1.12:
      - 307
      - 562
      J1.13:
      - 307
      - 601
      J1.14:
      - 307
      - 640
      J1.15:
      - 307
      - 677
      J1.16:
      - 307
      - 714
      J5.1:
      - 651
      - 145
      J5.2:
      - 651
      - 183
      J5.3:
      - 651
      - 221
      J5.4:
      - 651
      - 258
      J5.5:
      - 651
      - 296
      J5.6:
      - 651
      - 333
      J5.7:
      - 651
      - 372
      J5.8:
      - 651
      - 410
      J5.9:
      - 651
      - 448
      J5.10:
      - 651
      - 486
      J5.11:
      - 651
      - 524
      J5.12:
      - 651
      - 562
      J5.13:
      - 651
      - 600
      J5.14:
      - 651
      - 637
      J5.15:
      - 651
      - 675
      J5.16:
      - 651
      - 713
      J2.1:
      - 322
      - 814
      J2.2:
      - 334
      - 814
      J3.1:
      - 344
      - 814
      J3.2:
      - 351
      - 814
      J3.3:
      - 359
      - 814
      J3.4:
      - 366
      - 814
      J3.5:
      - 374
      - 814
      J3.6:
      - 381
      - 814
      J3.7:
      - 389
      - 814
      J3.8:
      - 396
      - 814
      J4.1:
      - 406
      - 814
      J4.2:
      - 418
      - 814
      J6.1:
      - 542
      - 812
      J6.2:
      - 554
      - 812
      J7.1:
      - 564
      - 812
      J7.2:
      - 571
      - 812
      J7.3:
      - 579
      - 812
      J7.4:
      - 586
      - 812
      J7.5:
      - 594
      - 812
      J7.6:
      - 601
      - 812
      J7.7:
      - 609
      - 812
      J7.8:
      - 616
      - 812
      J8.1:
      - 626
      - 812
      J8.2:
      - 638
      - 812
    axis: y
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
    - J1.11
    - J1.12
    - J1.13
    - J1.14
    - J1.15
    - J1.16
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_16_pin
    pitch_mm: 2.54
    basis: Two strips of sixteen. 2.54 gives 22.9 across rows and 9.3 mm USB shells. 2 mm implies about 7.3
      mm shells too narrow for Type C.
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
| Header · 16 way yellow rear | unmatched |
| USB · Type C, twelve exposed tails each | unmatched |
| Radio · DOIT ESPC6-32 N8 pictured | unmatched |
| Regulator · 1117 | unmatched |
| USB bridge · CP2102 | unmatched |
| Button · BOOT and RSET | unmatched |
| LED · RGB-IO8 and small indicator | unmatched |
| Link · Pair near GPIO10, check function | unmatched |
| Passives · Diodes, chip capacitors and resistors | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
