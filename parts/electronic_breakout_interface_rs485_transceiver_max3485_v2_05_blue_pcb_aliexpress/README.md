<!-- oomp:readme:start -->
# MAX3485 RS485 V2.05 transceiver

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs

IC envelope approximate and contact positions provisional.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/rs485/transceiver/max3485/v2_05/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013023575574.html)

## Details

[oom.lt/1b32eb](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress) · BIP39 **brass nuclear start proof** · MD5-6 `1B32EB`

PCB outline · 19.0 × 13.5 mm<br>
[Part folder](./) · `electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: rs485
taxonomy_5: transceiver
taxonomy_6: max3485
taxonomy_7: v2_05
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N139
webpage_aliexpress: https://www.aliexpress.com/item/1005013023575574.html
part_number_aliexpress: '1005013023575574'
sources:
  listing: https://www.aliexpress.com/item/1005013023575574.html
title: MAX3485 RS485 V2.05 transceiver
description: Compact serial transceiver with a separate enable signal and three-pin bus header.
variant: 1pcs
identity_evidence: 1pcs selected. Gallery 2 and 4 chip appears MAX3485 ESA, gallery 6 reverse RS485 V2.05.
  Five and three pin rows, unlike long MAX485 screw board and red automatic direction board.
listing_review:
  checked: '2026-12-29'
  item: '1005013023575574'
  store: Shenzhen Xinyuan Digital Co., Ltd Store
  selected_variant: 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Two 472 resistors flank a 121, plus 103, T pads, LED and chip capacitor. No obvious regulator or mounting
    bores.
  conflicts:
  - Title and supply field state 5 V. No support for 5 V operation established by the visible circuitry.
    Verify chip limits and trace VCC independently.
observed_interface:
  reference: Gallery 6 underside, RS485 V2.05 upright, each from top.
  left: EN VCC RXD TXD GND
  right: GND A B
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S1271eea699d64bfebe6de060e7b8a5a0V.pdf
  status: Unverified listing link.
open_questions:
- Check MAX3485 supply data and VCC continuity, confirm device suffix, enable logic and termination. Measure
  outline and both row positions.
study_review:
  checked: '2026-12-30'
  option: 1pcs
  evidence: 1pcs selected. Gallery 5 near-straight front shows five-contact and three-contact rows; gallery
    6 rear has RS485 V2.05 marking and individual labels. IC appears MAX3485 ESA.
breakout_pcb_width: 19.0
breakout_pcb_height: 13.5
thickness_mm: 1.6
corner_radius_mm: 0.5
mounting_holes: []
coordinate_system: Component face, five-contact host row right and three-contact bus row left; X right
  Y down from upper left. Rear image mirrored to front.
geometry_evidence:
  basis: Gallery 5 near-straight photo shows five-contact row over about 68 image pixels against approximately
    90-pixel board span in same direction. Assuming 2.54 mm pitch, four intervals give 10.16 mm; estimated
    height 13.5 mm and other span about 19 mm by image proportion. Row centres and offsets estimated from
    photographs; rear labels mirrored to front.
  uncertainty: Pitch, perspective, outline, thickness and exact row positions are provisional; verify
    on physical sample.
electronics:
  function: MAX3485-labelled UART-to-RS485 transceiver.
  conflict: Seller calls it 5 V; chip supply and board VCC continuity unverified.
  unknowns: Enable polarity, termination, supply limits and fitted chip marking need confirmation.
components:
- item: Host contacts
  quantity: 5
  marking: EN VCC RXD TXD GND
  status: unmatched
- item: Bus contacts
  quantity: 3
  marking: GND A B
  status: unmatched
- item: RS485 transceiver
  quantity: 1
  marking: MAX3485 ESA appears on chip
  status: unmatched
- item: Resistors and LED
  marking: 472, 121, 103 and LED visible
  status: unmatched
- item: Pin headers
  marking: Fitted on seller photos; exact lengths unmeasured
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component side, bus row left and host row right.
  numbering: Both rows top to bottom after mirroring rear image.
  row_order: Host EN VCC RXD TXD GND; bus GND A B.
  placement: Approximate marker rows; actual header bodies omitted.
  mounting_note: No dedicated mechanical holes observed.
  model_note: IC envelope approximate and contact positions provisional.
  pinout_note: Confirm mirrored row orientation, voltage and enable logic on actual unit.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Host contacts
    location_only: true
    location_basis: Near-straight photo scaled with assumed 2.54 mm pitch; reverse projected to front.
    face: front
    pad1_mm:
    - 17.5
    - 1.67
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - EN
    - VCC
    - RXD
    - TXD
    - GND1
    label_edge: right
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Bus contacts
    location_only: true
    location_basis: Near-straight photo scaled with assumed 2.54 mm pitch; reverse projected to front.
    face: front
    pad1_mm:
    - 1.5
    - 2.94
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND2
    - A
    - B
    label_edge: left
  pin_names:
    EN: EN
    VCC: VCC
    RXD: RXD
    TXD: TXD
    GND1: GND
    GND2: GND
    A: A
    B: B
  pin_descriptions:
    EN: Direction enable label; polarity and logic unverified.
    VCC: Module supply; seller 5 V claim needs verification against actual IC.
    RXD: Serial receive-data label; direction relative to host should be checked.
    TXD: Serial transmit-data label; direction relative to host should be checked.
    GND1: Host-side ground label.
    GND2: Bus-side ground label; continuity to host ground unverified.
    A: Differential bus A label.
    B: Differential bus B label.
  survey:
  - - Function
    - UART to RS485
  - - IC
    - MAX3485 appears on package
  - - Geometry
    - Photo-scaled provisional
  - - Supply
    - Seller claim unverified
study_geometry:
  basis: Transceiver body approximated from photograph; package dimensions not confirmed.
  boxes:
  - - Transceiver
    - charcoal
    - 9.5
    - 6.75
    - 0
    - 5
    - 5
    - 1.8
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
| Host contacts · EN VCC RXD TXD GND | unmatched |
| Bus contacts · GND A B | unmatched |
| RS485 transceiver · MAX3485 ESA appears on chip | unmatched |
| Resistors and LED · 472, 121, 103 and LED visible | unmatched |
| Pin headers · Fitted on seller photos; exact lengths unmeasured | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
