<!-- oomp:readme:start -->
# ESP-01 breadboard adapter

AI-generated CAD images and instructions. Errors possible.

## Summary

esp-01 Adapter

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/expansion/breadboard_adapter/esp_01/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012705859822.html)

## Details

[oom.lt/9d1cdf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress) · BIP39 **other tragic where inflict** · MD5-6 `9D1CDF`

PCB outline · 15.4 × 18.9 mm<br>
[Part folder](./) · `electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: expansion
taxonomy_5: breadboard_adapter
taxonomy_6: esp_01
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N187
webpage_aliexpress: https://www.aliexpress.com/item/1005012705859822.html
part_number_aliexpress: '1005012705859822'
sources:
  listing: https://www.aliexpress.com/item/1005012705859822.html
title: ESP-01 breadboard adapter
description: ESP-01 socket carrier that fans eight contacts out to two parallel breadboard rows.
variant: esp-01 Adapter
identity_evidence: esp-01 Adapter loads G7 showing black ESP01 Breakout, yellow two-by-four socket and two
  loose four-pin strips. No USB bridge as on the CH340G programmer, and no radio included per description 6.
  Separate from N176.
listing_review:
  checked: '2026-12-29'
  item: '1005012705859822'
  store: Great BOBOT Store
  selected_variant: esp-01 Adapter
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G7 front and rear show the eight labelled plated holes and socket joints. G4 gives the adapter size. Description
    9 shows a disc marked 104 by the yellow socket.
  - G3 dimensions apply to the separate radio only. Description 6 lists an adapter and two male four-contact
    strips.
  conflicts: []
open_questions:
- Confirm physical socket numbering, contact mapping and pitch, header spacing, drill sizes, board thickness
  and socket overhang.
breakout_pcb_width: 15.4
breakout_pcb_height: 18.9
geometry_evidence: Gallery 4 and description 8 show 18.9 × 15.4 mm arrows at PCB edges. Rotated clockwise into
  G7 orientation with yellow socket below. Tolerance unspecified. G7 rear 426 x 514 px. Strip spans 218 and
  215 px support nominal 2.54 mm, separation about 13 mm vs expected 12.7. Socket pitch about 2.6. Use nominal
  pitch and estimated centres. Sharp corners and 1.6 mm thickness assumed. Raised housing appears past edge
  due to parallax.
observed_interface:
  orientation: G7 front with socket down. Empty breadboard rows top to bottom.
  left:
  - TXD
  - CHPD
  - RST
  - VCC
  right:
  - GND
  - GP2
  - GP0
  - RXD
  socket: Fitted yellow two rows of four. Pin one and continuity unverified.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S7054353dd00d4894a35855ee00c3c758I.pdf
  status: Generic module instructions, model field empty. No board-specific basis.
study_review:
  checked: '2026-12-31'
  option: esp-01 Adapter
  evidence:
  - Great BOBOT Store selected esp-01 Adapter G7 S81b753dce3c. All 14 description images and generic manual
    match. G4 Saff1c72a395 dimensions, G7 shows ESP01 Breakout rear, front labels and loose straight strips.
    D9 Se5d2cc78372 disc 104. DIP spec gives no usable supply rating.
  - Socket names inferred conditionally from N176 module mating pattern with antenna toward free board edge.
    Check insertion and continuity independently.
components:
- item: Header
  marking: Loose 1 x 4 male strips
  quantity: 2
  status: unmatched
- item: Socket
  marking: Fitted yellow 2 x 4
  quantity: 1
  status: unmatched
- item: Capacitor
  marking: 104 ceramic disc, likely 100 nF
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: ESP-01 socket carrier that fans eight contacts out to two parallel breadboard rows.
  placement_assumption: Yellow socket at bottom. Loose strips assumed installed toward rear.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_4_pin candidate only. No socket
    footprint assigned.
  unknowns: Check module direction, socket nets, supply and strip separation.
interface:
  kind: mixed
  mask: Black
  orientation: Yellow socket at bottom. Loose strips assumed installed toward rear.
  numbering: Local positions in physical order.
  row_order: J1 left and J2 right down, J3 and J4 across socket.
  placement: Yellow socket at bottom. Loose strips assumed installed toward rear.
  mounting_note: No dedicated mounting bores visible.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check module direction, socket nets, supply and strip separation.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G7 left labels and rear bores
    face: rear
    pad1_mm:
    - 1.29
    - 1.62
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - TXD
    - CHPD
    - RST
    - VCC
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G7 right labels and rear bores
    face: rear
    pad1_mm:
    - 14.08
    - 1.62
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - GND
    - GP2
    - GP0
    - RXD
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Socket
    location_only: true
    location_basis: G7 inner socket joints reflected to front
    face: front
    pad1_mm:
    - 3.89
    - 15.14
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
    - S1
    - S2
    - S3
    - S4
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Socket
    location_only: true
    location_basis: G7 lower socket joints reflected to front
    face: front
    pad1_mm:
    - 3.89
    - 17.68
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
    - S5
    - S6
    - S7
    - S8
    label_edge: bottom
  pin_descriptions:
    TXD: UART transmit
    CHPD: Chip enable
    RST: Module reset
    VCC: Module supply
    GND: Ground return
    GP2: GPIO2 boot strap
    GP0: GPIO0 boot select
    RXD: UART receive
    S1: Likely GND, check routing
    S2: Likely GP2, check routing
    S3: Likely GP0, check routing
    S4: Likely RXD, check routing
    S5: Likely TXD, check routing
    S6: Likely CHPD, check routing
    S7: Likely RST, check routing
    S8: Likely VCC, check routing
  survey:
  - - Adapter
    - ESP01 Breakout
  - - Socket
    - 2 by 4
  - - Strips
    - Loose pair
  - - Disc
    - '104'
  guide_layout: indexed_rows
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Socket
    - amber
    - 7.7
    - 16.4
    - 0
    - 10.5
    - 5.15
    - 8.5
  - - Disc
    - amber
    - 1.35
    - 13.82
    - 0
    - 1.7
    - 4.7
    - 5
photo_metrology:
  views:
  - image: G7 right, native 960
    source: G4 bare dimensions. Rear joint centres with capacitor at right.
    option: esp-01 Adapter
    face: rear
    straight_on: true
    bounds_px:
    - 486
    - 370
    - 912
    - 884
    error_px: 5
    points_px:
      J1.1:
      - 878
      - 415
      J1.2:
      - 878
      - 488
      J1.3:
      - 878
      - 557
      J1.4:
      - 878
      - 630
      J2.1:
      - 518
      - 410
      J2.2:
      - 518
      - 486
      J2.3:
      - 518
      - 556
      J2.4:
      - 518
      - 628
      J3.1:
      - 806
      - 782
      J3.2:
      - 736
      - 783
      J3.3:
      - 662
      - 782
      J3.4:
      - 590
      - 782
      J4.1:
      - 806
      - 855
      J4.2:
      - 735
      - 854
      J4.3:
      - 663
      - 855
      J4.4:
      - 589
      - 855
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
      J2:
        axis: y
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
      J3:
        axis: x
        points:
        - J3.1
        - J3.2
        - J3.3
        - J3.4
      J4:
        axis: x
        points:
        - J4.1
        - J4.2
        - J4.3
        - J4.4
    size_mm:
    - 15.4
    - 18.9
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
| Header · Loose 1 x 4 male strips | unmatched |
| Socket · Fitted yellow 2 x 4 | unmatched |
| Capacitor · 104 ceramic disc, likely 100 nF | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
