<!-- oomp:readme:start -->
# CH32V003 minimum system board V1.0

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/ch32v003/minimum_system/ch32v003f4u6/v1_0/usb_c/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007639289248.html)

## Details

[oom.lt/600326](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_ch32v003_minimum_system_ch32v003f4u6_v1_0_usb_c_black_pcb_aliexpress) · BIP39 **gas bomb picnic buffalo** · MD5-6 `600326`

PCB outline · 17.35 × 28.28 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_microcontroller_ch32v003_minimum_system_ch32v003f4u6_v1_0_usb_c_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: ch32v003
taxonomy_5: minimum_system
taxonomy_6: ch32v003f4u6
taxonomy_7: v1_0
taxonomy_8: usb_c
taxonomy_9: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N243
webpage_aliexpress: https://www.aliexpress.com/item/1005007639289248.html
part_number_aliexpress: '1005007639289248'
sources:
  listing: https://www.aliexpress.com/item/1005007639289248.html
title: CH32V003 minimum system board V1.0
description: Black USB-C development board with two eleven-pin rows, three debug pads, a reset button and a
  24 MHz crystal.
variant: Single pictured module
identity_evidence: Global Super Factory Store single item names CH32V003F4U6. G3 rear reads 32 003 V1.0. G4
  shows the square controller, RST and 24.000 MHz marking. This combination of 22 side pads and a separate
  DIO group is distinct from the USB-C ESP32 and STM32 carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005007639289248'
  store: Global Super Factory Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G4 USB at bottom. Side rows start at D1 and D7 and end at G. G3 confirms both grounds and the three debug
    legends. G6 shows two long strips and one three-pin strip loose. No mounting holes visible.
  conflicts:
  - Seller DIP category does not identify the surface-mounted MCU package. Exact suffix from listing only.
    No USB data function inferred.
open_questions:
- Check the chip top code, USB connections, debug function and power selection, bare outline, pitches, drill
  centres and port clearance.
observed_interface:
  reference: G4 component face, USB below, side rows top to bottom. Debug row left to right, checked mirrored
    against G3.
  left:
  - D1
  - A1
  - A2
  - 3V3
  - D0
  - C0
  - C1
  - C2
  - C3
  - C4
  - G
  right:
  - D7
  - D6
  - D5
  - D4
  - D3
  - D2
  - C7
  - C6
  - C5
  - 5V
  - G
  debug:
  - 3V3
  - DIO
  - GND
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Global Super Factory Store sole CH32V003F4U6, description repeats Type C 22Pin. G4 S980f121be8a front RST
    and 24.000. G3 Sb024cf04c77 rear V1.0. G6 S0c7c770ce97 strips loose. D3 and D4 repeat. Ignore DIP field.
components:
- item: Header
  marking: Two eleven and one three loose
  quantity: 3
  status: unmatched
- item: USB
  marking: Type C, twelve visible feet
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Four USB anchors
  quantity: 4
  status: unmatched
- item: Controller
  marking: CH32V003F4U6 claimed
  quantity: 1
  status: unmatched
- item: Crystal
  marking: '24.000'
  quantity: 1
  status: unmatched
- item: Button
  marking: RST
  quantity: 1
  status: unmatched
- item: Regulator
  marking: Five pad device
  quantity: 1
  status: unmatched
- item: LED
  marking: Upper right
  quantity: 1
  status: unmatched
- item: Power chip
  marking: Marked 5
  quantity: 1
  status: unmatched
- item: Passives
  marking: Chip R and C
  quantity: 1
  status: unmatched
breakout_pcb_width: 17.35
breakout_pcb_height: 28.28
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: G4 530 by 864 px scaled by 776 span. USB tongue below PCB, profile cropped. G3 confirms
  shell and two small locator holes. Assume thickness 1.6.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Black USB-C development board with two eleven-pin rows, three debug pads, a reset button and a
    24 MHz crystal.
  placement_assumption: USB below, reset up, component view.
  matching_notes: USB tails left pair, centre eight and right pair. No USB data inferred. Strip holes only.
  unknowns: Check USB type, power routing and debug pins.
interface:
  kind: mixed
  mask: Black
  orientation: USB below, reset up, component view.
  numbering: Local positions in physical order.
  row_order: Sides down. Debug across. Anchors then tails.
  placement: USB below, reset up, component view.
  mounting_note: No mount holes. Two USB locator apertures occupied or inside connector envelope.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check USB type, power routing and debug pins.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_11
    inventory_item: Header
    location_only: true
    location_basis: G4 side holes. G3 confirms ends.
    face: front
    pad1_mm:
    - 0.99
    - 1.47
    pitch_mm: 2.54
    marker_mm: 1.25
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
    signals:
    - D1
    - A1
    - A2
    - 3V3
    - D0
    - C0
    - C1
    - C2
    - C3
    - C4
    - GL
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_11
    inventory_item: Header
    location_only: true
    location_basis: G4 side holes. G3 confirms ends.
    face: front
    pad1_mm:
    - 16.12
    - 1.47
    pitch_mm: 2.54
    marker_mm: 1.25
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
    signals:
    - D7
    - D6
    - D5
    - D4
    - D3
    - D2
    - C7
    - C6
    - C5
    - 5V
    - GR
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header
    location_only: true
    location_basis: G3 debug row G4 visible holes
    face: front
    pad1_mm:
    - 6.02
    - 1.47
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - V3
    - DIO
    - GD
    label_edge: top
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 0.85
    size_mm:
    - 0.85
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 3.68
    - 21.66
    pads:
    - 1
    signals:
    - M1
    label_edge: left
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 0.85
    size_mm:
    - 0.85
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 13.45
    - 21.66
    pads:
    - 1
    signals:
    - M2
    label_edge: right
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 0.85
    size_mm:
    - 0.85
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 3.68
    - 25.83
    pads:
    - 1
    signals:
    - M3
    label_edge: left
  - ref: J7
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 0.85
    size_mm:
    - 0.85
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 13.45
    - 25.83
    pads:
    - 1
    signals:
    - M4
    label_edge: right
  - ref: J8
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB
    location_only: true
    location_basis: Visible solder centres in G4
    face: front
    pad1_mm:
    - 5.4
    - 20.26
    pitch_mm: 0.81
    marker_mm: 0.31
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - U1
    - U2
    label_edge: bottom
  - ref: J9
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB
    location_only: true
    location_basis: Visible solder centres in G4
    face: front
    pad1_mm:
    - 6.81
    - 20.26
    pitch_mm: 0.5
    marker_mm: 0.31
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
    - U3
    - U4
    - U5
    - U6
    - U7
    - U8
    - U9
    - U10
    label_edge: bottom
  - ref: J10
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB
    location_only: true
    location_basis: Visible solder centres in G4
    face: front
    pad1_mm:
    - 11.0
    - 20.26
    pitch_mm: 0.79
    marker_mm: 0.31
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - U11
    - U12
    label_edge: bottom
  pin_descriptions:
    3V3: 3V3 rail
    5V: 5V rail
    GL: Left ground
    GR: Right ground
    GD: Debug ground
    V3: Debug 3V3
    DIO: Debug data
    D1: Port D bit 1
    A1: Port A bit 1
    A2: Port A bit 2
    D0: Port D bit 0
    C0: Port C bit 0
    C1: Port C bit 1
    C2: Port C bit 2
    C3: Port C bit 3
    C4: Port C bit 4
    D7: Port D bit 7
    D6: Port D bit 6
    D5: Port D bit 5
    D4: Port D bit 4
    D3: Port D bit 3
    D2: Port D bit 2
    C7: Port C bit 7
    C6: Port C bit 6
    C5: Port C bit 5
    M1: USB shell tab 1
    M2: USB shell tab 2
    M3: USB shell tab 3
    M4: USB shell tab 4
    U1: USB tail 1 unknown
    U2: USB tail 2 unknown
    U3: USB tail 3 unknown
    U4: USB tail 4 unknown
    U5: USB tail 5 unknown
    U6: USB tail 6 unknown
    U7: USB tail 7 unknown
    U8: USB tail 8 unknown
    U9: USB tail 9 unknown
    U10: USB tail 10 unknown
    U11: USB tail 11 unknown
    U12: USB tail 12 unknown
  survey:
  - - MCU
    - CH32V003
  - - Crystal
    - 24 MHz
  - - Revision
    - V1.0
  - - Pitch
    - Assumed 2.54
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  detail_refs:
  - J8
  - J9
  - J10
  detail_title: USB solder tails
  land_location_note: G3 820 wide rear shield tabs at x534 and 310, y612 and 721. Reflect X. Tab sizes illustrative.
  pin_names:
    GL: G
    GR: G
    V3: 3V3
    GD: GND
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - MCU
    - charcoal
    - 8.55
    - 13.26
    - 0
    - 3.1
    - 3.1
    - 0.9
  - - RST
    - silver
    - 8.5
    - 5.22
    - 0
    - 4
    - 3
    - 1.9
  - - Y1
    - silver
    - 8.53
    - 8.8
    - 0
    - 3.3
    - 2.5
    - 0.9
  - - Reg
    - charcoal
    - 4.55
    - 13.35
    - 0
    - 3
    - 1.6
    - 1.1
  - - LED
    - ivory
    - 12.62
    - 8.8
    - 0
    - 1
    - 2
    - 0.8
  - - USB
    - silver
    - 8.58
    - 25
    - 0
    - 9
    - 7.7
    - 3.2
  - - Fuse
    - charcoal
    - 11.8
    - 17.38
    - 0
    - 1.5
    - 3.1
    - 0.9
breakout_outline:
  outer:
  - - 0
    - 0
  - - 17.35
    - 0
  - - 17.35
    - 28.28
  - - 0
    - 28.28
  cutouts:
  - center:
    - 5.72
    - 22.03
    diameter: 0.6
  - center:
    - 11.44
    - 22.03
    diameter: 0.6
photo_metrology:
  views:
  - image: G4 960
    source: G4 bare edges, socket overhang excluded
    option: Single pictured module
    face: front
    straight_on: true
    bounds_px:
    - 227
    - 59
    - 757
    - 923
    error_px: 4
    points_px:
      J1.1:
      - 257
      - 104
      J1.2:
      - 257
      - 181
      J1.3:
      - 257
      - 259
      J1.4:
      - 257
      - 336
      J1.5:
      - 257
      - 414
      J1.6:
      - 257
      - 491
      J1.7:
      - 257
      - 569
      J1.8:
      - 257
      - 646
      J1.9:
      - 257
      - 723
      J1.10:
      - 257
      - 801
      J1.11:
      - 257
      - 880
      J2.1:
      - 719
      - 104
      J2.2:
      - 719
      - 181
      J2.3:
      - 719
      - 259
      J2.4:
      - 719
      - 336
      J2.5:
      - 719
      - 414
      J2.6:
      - 719
      - 491
      J2.7:
      - 719
      - 569
      J2.8:
      - 719
      - 646
      J2.9:
      - 719
      - 725
      J2.10:
      - 719
      - 803
      J2.11:
      - 719
      - 882
      J3.1:
      - 411
      - 104
      J3.2:
      - 488
      - 104
      J3.3:
      - 565
      - 104
      J8.1:
      - 391
      - 677
      J8.2:
      - 416
      - 677
      J9.1:
      - 435
      - 677
      J9.2:
      - 450
      - 677
      J9.3:
      - 465
      - 677
      J9.4:
      - 480
      - 677
      J9.5:
      - 496
      - 677
      J9.6:
      - 511
      - 677
      J9.7:
      - 526
      - 677
      J9.8:
      - 541
      - 677
      J10.1:
      - 563
      - 677
      J10.2:
      - 587
      - 677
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
  - image: G3 820 square
    source: Rear through holes. Reflect X.
    option: Single pictured module
    face: rear
    straight_on: true
    bounds_px:
    - 192
    - 50
    - 646
    - 785
    error_px: 3
    points_px:
      J1.1:
      - 619
      - 86
      J2.1:
      - 223
      - 85
      J1.11:
      - 618
      - 750
      J2.11:
      - 224
      - 750
      J4.1:
      - 534
      - 612
      J5.1:
      - 310
      - 612
      J6.1:
      - 534
      - 721
      J7.1:
      - 310
      - 721
      C1:
      - 496
      - 624
      C2:
      - 346
      - 624
    paired_bounds:
      image: G4 960
      checks:
      - J1.1
      - J2.1
      - J1.11
      - J2.11
      max_error_mm: 0.4
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_11_pin
    pitch_mm: 2.54
    basis: Loose strips and 15.2 mm row spacing. At 2 mm the USB shell would be about 7 mm versus observed
      Type C proportions.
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
| Header · Two eleven and one three loose | unmatched |
| USB · Type C, twelve visible feet | unmatched |
| Solder lands · Four USB anchors | unmatched |
| Controller · CH32V003F4U6 claimed | unmatched |
| Crystal · 24.000 | unmatched |
| Button · RST | unmatched |
| Regulator · Five pad device | unmatched |
| LED · Upper right | unmatched |
| Power chip · Marked 5 | unmatched |
| Passives · Chip R and C | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
