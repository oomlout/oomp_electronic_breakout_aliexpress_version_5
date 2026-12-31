<!-- oomp:readme:start -->
# ZK-USB3 USB-A female breakout with Micro-USB

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs (first option, orange USB-A receptacle)

USB connector housings, shell anchors and pins inventoried but not modelled; row position estimated.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/usb_a/socket_breakout/zk_usb3/micro_usb/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013459574366.html)

## Details

[oom.lt/d929f1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_a_socket_breakout_zk_usb3_micro_usb_blue_pcb_aliexpress) · BIP39 **summer exhibit gasp dune** · MD5-6 `D929F1`

PCB outline · 25 × 16.5 mm<br>
[Part folder](./) · `electronic_breakout_interface_usb_a_socket_breakout_zk_usb3_micro_usb_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: usb_a
taxonomy_5: socket_breakout
taxonomy_6: zk_usb3
taxonomy_7: micro_usb
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N082
webpage_aliexpress: https://www.aliexpress.com/item/1005013459574366.html
part_number_aliexpress: '1005013459574366'
sources:
  listing: https://www.aliexpress.com/item/1005013459574366.html
title: ZK-USB3 USB-A female breakout with Micro-USB
description: Multiport breakout with an orange USB-A receptacle, USB-A plug, Micro-USB socket and four
  exposed contacts.
variant: 1pcs (first option, orange USB-A receptacle)
identity_evidence: First 1pcs control, identified by gallery 7 image stem S643356dbf28. Gallery 6 shows
  ZK-USB3, four holes and orange socket. Other 1pcs photo shows the wider ZK-USB4 with Type-C. Distinct
  from the green USB-01 board.
listing_review:
  checked: '2026-12-29'
  item: '1005013459574366'
  store: Shop1104111898 Store
  selected_variant: 1pcs (first option, orange USB-A receptacle)
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 3 right shows opposite face, shell anchors and routing. Seller specifies 2.54 mm pin pitch
    and fibreglass PCB. No dedicated fixing bores visible.
  conflicts:
  - Duplicate selector text requires the option image for identity. Type-C in combined description belongs
    to the other version. ZK-USB3 is a board mark, not confirmation of SuperSpeed.
breakout_pcb_width: 25
breakout_pcb_height: 16.5
geometry_evidence: Gallery 2 left-hand dimension arrows, USB-A plug pointing up, Micro-USB below. Board
  only, no tolerance. Thickness and square corners illustrative; header centre estimated. USB connector
  protrusions not included.
observed_interface:
  reference: Gallery 7 front with USB-A plug up. Gallery 6 confirms labels.
  right_top_down: 5V D- D+ GND
  pitch_mm: 2.54
open_questions:
- Verify connector pad and shell net sharing, ID wiring, hole pitch, overhangs, PCB material and thickness.
study_review:
  checked: '2026-12-29'
  option: 1pcs (first option, orange USB-A receptacle)
  evidence: Live Shop1104111898 listing selected first 1pcs image. Orange USB-A receptacle, USB-A plug,
    Micro-USB and ZK-USB3 marking distinguish it from the other 1pcs Type-C option.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, USB-A plug up, Micro-USB below; X right and Y down.
electronics:
  function: Multiport USB-A and Micro-USB breakout board.
  matching_notes: Selected orange socket ZK-USB3, not the Type-C version.
  unknowns: Socket and shell net sharing, Micro-USB ID, power limits and SuperSpeed capability unverified.
components:
- item: Breakout contacts
  quantity: 4
  marking: 5V D- D+ GND
  status: unmatched
- item: USB-A receptacle
  quantity: 1
  marking: Orange insert
  status: unmatched
- item: USB-A plug
  quantity: 1
  marking: USB-A
  status: unmatched
- item: Micro-USB socket
  quantity: 1
  marking: Micro-USB
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: USB-A plug up, Micro-USB down, breakout row right.
  numbering: Breakout row top to bottom.
  row_order: Four-contact breakout row.
  placement: Location markers only.
  mounting_note: No dedicated mounting holes apparent in selected photos.
  model_note: USB connector housings, shell anchors and pins inventoried but not modelled; row position
    estimated.
  pinout_note: Verify port-to-port continuity and Micro-USB ID before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Breakout contacts
    location_only: true
    location_basis: 2.54 mm seller pitch, row position estimated from selected photo.
    face: front
    pad1_mm:
    - 23.2
    - 4.45
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - V5
    - DM
    - DP
    - GND
    label_edge: right
  pin_names:
    V5: 5V
    DM: D−
    DP: D+
    GND: GND
  pin_descriptions:
    V5: USB power label; port sharing and voltage require checking.
    DM: USB data minus label; port continuity unverified.
    DP: USB data plus label; port continuity unverified.
    GND: USB ground label; shell connection unverified.
  survey:
  - - Ports
    - USB-A plug and socket, Micro-USB
  - - Header
    - Four pins, 2.54 mm
  - - Marking
    - ZK-USB3
  - - Sharing
    - Unverified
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
| Breakout contacts · 5V D- D+ GND | unmatched |
| USB-A receptacle · Orange insert | unmatched |
| USB-A plug · USB-A | unmatched |
| Micro-USB socket · Micro-USB | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
