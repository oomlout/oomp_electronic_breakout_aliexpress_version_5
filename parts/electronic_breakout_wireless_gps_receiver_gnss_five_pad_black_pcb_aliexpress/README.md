<!-- oomp:readme:start -->
# Five-pad GPS and BDS carrier with antenna socket

AI-generated CAD images and instructions. Errors possible.

## Summary

standalone module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/gps/receiver/gnss_five_pad/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012373253106.html)

## Details

[oom.lt/8e0ae8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress) · BIP39 **mix firm amazing snow** · MD5-6 `8E0AE8`

PCB outline · 15.7 × 13.1 mm<br>
[Part folder](./) · `electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: gps
taxonomy_5: receiver
taxonomy_6: gnss_five_pad
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N230
webpage_aliexpress: https://www.aliexpress.com/item/1005012373253106.html
part_number_aliexpress: '1005012373253106'
sources:
  listing: https://www.aliexpress.com/item/1005012373253106.html
title: Five-pad GPS and BDS carrier with antenna socket
description: Black standalone GNSS board with a backup component, snap-on RF socket and five serial, power
  and timing contacts. Receiver type unverified.
variant: standalone module
identity_evidence: Suzpng Limited Store standalone G3 and seller D1 show a five-position strip opposite an
  RF socket and eight-lead package. Distinct from BN-220 and four-position GY-NEO6MV2. Seller refers to ATGM336H
  both as a replacement target and in module prose.
listing_review:
  store: Suzpng Limited Store
  observations:
  - G3 S4487ec958cf24fb is tied to standalone module. D1 Sd6954aaa46a0 shows five pads at 2.54 mm and 15.7
    x 13.1 outline. D2 S53032829ab05 gives UART and PPS.
  conflicts:
  - Title says replacement. Description names ATGM336H-5N and AT6558. No shield marking or model guaranteed.
    D1 has similar layout with small component differences. Generic WIFI field ignored.
  checked: '2026-12-31'
  item: '1005012373253106'
  selected_variant: standalone module
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Confirm receiver, supply, actual pad order and GPS antenna connector on sample.
study_review:
  checked: '2026-12-31'
  option: standalone module
  evidence:
  - Suzpng Limited Store standalone module. G3 S4487ec958cf24fb square upper pad beside LED with metal backup
    and coax above, eight-lead part below coax. D1 layout agrees in outline and row, tiny passives differ.
    D2 lower diagram provides proposed sequence only. Square could be either end of sequence.
  - G3 960 square corners near 267,457 501,307 661,470 426,622 give rough five-pad span 10.7 mm. Prefer explicit
    D1 dimensions and pitch. Receiver side unseen. Do not assume particular chipset, battery or memory.
components:
- item: Serial pads
  marking: Five positions, square first
  quantity: 1
  status: unmatched
- item: RF socket
  marking: Small snap-on coax
  quantity: 1
  status: unmatched
- item: Backup
  marking: Metal button component
  quantity: 1
  status: unmatched
- item: Eight pin IC
  marking: Possible EEPROM
  quantity: 1
  status: unmatched
- item: Regulator candidate
  marking: Three lead
  quantity: 1
  status: unmatched
- item: LED candidate
  marking: White package
  quantity: 1
  status: unmatched
- item: GNSS
  marking: Unseen receiver, type unknown
  quantity: 1
  status: unmatched
breakout_pcb_width: 15.7
breakout_pcb_height: 13.1
corner_radius_mm: 0.6
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: Seller D1 arrows and artwork. Pitch 2.54. Five contact span about 244 px on 318 px edge.
  Corner radius roughly 1 mm at right, use common 0.6 approximation. Thickness assumed 1.6. No tolerance.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Black standalone GNSS board with a backup component, snap-on RF socket and five serial, power and
    timing contacts. Receiver type unverified.
  placement_assumption: Backup above, five pads left, antenna socket upper right.
  matching_notes: RF socket centre about 13.4,3 from D1 and G3. Antenna feed centre and shield return likely.
    Verify type, bias, mating clearance and hidden joints.
  unknowns: D2 order assumed. Verify orientation and levels before wiring.
interface:
  kind: mixed
  mask: Black
  orientation: Backup above, five pads left, antenna socket upper right.
  numbering: Local positions in physical order.
  row_order: Down from square using D2 list as hypothesis.
  placement: Backup above, five pads left, antenna socket upper right.
  mounting_note: No visible separate mounting holes.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: D2 order assumed. Verify orientation and levels before wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Serial pads
    location_only: true
    location_basis: D1 and G3 pads, drill or flat land unknown
    face: front
    pad1_mm:
    - 1.4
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
    signals:
    - 5V
    - RX
    - TX
    - GND
    - PPS
    label_edge: left
  pin_descriptions:
    5V: Supply per D2
    RX: UART data in
    TX: UART data out
    GND: Common return
    PPS: Timing pulse
  survey:
  - - Type
    - GNSS
  - - Serial
    - UART
  - - Antenna
    - Snap socket
  - - Receiver
    - Unverified
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Coax
    - ivory
    - 13.4
    - 3
    - 0
    - 2.8
    - 2.8
    - 1.4
  - - IC
    - charcoal
    - 13.37
    - 8.79
    - 0
    - 3.1
    - 4.7
    - 1.4
  - - Reg
    - charcoal
    - 5.82
    - 11
    - 0
    - 2.9
    - 1.6
    - 1
  - - LED
    - ivory
    - 4.8
    - 1.5
    - 0
    - 1.1
    - 1.9
    - 0.8
  cylinders:
  - - Backup
    - silver
    - 8.87
    - 3.48
    - 0
    - 2.36
    - 2.6
photo_metrology:
  views:
  - image: D1 Sd6954aaa46a0 native 1000 by 510
    source: Dimensioned PCB artwork. Component positions approximate from G3.
    option: standalone module
    face: front
    straight_on: true
    bounds_px:
    - 318
    - 138
    - 700
    - 456
    error_px: 4
    points_px:
      J1.1:
      - 352
      - 175
      J1.2:
      - 352
      - 236
      J1.3:
      - 352
      - 297
      J1.4:
      - 352
      - 358
      J1.5:
      - 352
      - 420
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
    size_mm:
    - 15.7
    - 13.1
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
| Serial pads · Five positions, square first | unmatched |
| RF socket · Small snap-on coax | unmatched |
| Backup · Metal button component | unmatched |
| Eight pin IC · Possible EEPROM | unmatched |
| Regulator candidate · Three lead | unmatched |
| LED candidate · White package | unmatched |
| GNSS · Unseen receiver, type unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
