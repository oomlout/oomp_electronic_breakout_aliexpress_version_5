<!-- oomp:readme:start -->
# CP2102 five-pin USB serial adapter

AI-generated CAD images and instructions. Errors possible.

## Summary

CP2102 Red option

Header uses candidate pads only; projecting tails and USB-A plug are approximate clearance bodies. USB contacts and small components omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/usb_serial/cp2102/usb_a/five_pin/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008880984585.html)

## Details

[oom.lt/a87f4f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress) · BIP39 **position whip try vacant** · MD5-6 `A87F4F`

PCB outline · 15.6 × 26.5 mm<br>
[Part folder](./) · `electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: usb_serial
taxonomy_5: cp2102
taxonomy_6: usb_a
taxonomy_7: five_pin
taxonomy_8: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 47
webpage_aliexpress: https://www.aliexpress.com/item/1005008880984585.html
part_number_aliexpress: '1005008880984585'
sources:
  listing: https://www.aliexpress.com/item/1005008880984585.html
title: CP2102 five-pin USB serial adapter
description: Red USB-A plug to five-pin UART serial adapter.
variant: CP2102 Red option
identity_evidence: Seller selected CP2102 Red option distinguishes CP9102 and black
  variants; image shows red PCB with USB-A plug and five-pin header.
listing_review:
  checked: '2026-12-22'
  item: '1005008880984585'
  store: Keshy Store
  selected_variant: CP2102 Red
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - USB-A male plug and five-pin row distinguish it from rank 035 USB-C FT232RL adapter.
  - Reverse photo is marked CP2102 module; chip marking and pin labels need closer
    inspection.
  conflicts: []
open_questions:
- Verify chip identity, pin order, logic voltage, header pitch and overall dimensions
  against a physical sample.
breakout_pcb_width: 15.6
breakout_pcb_height: 26.5
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, USB-A plug at top, UART header bottom; positions
  from upper left, +X right and +Y down, mm.
geometry_evidence:
  seller: Seller description specifically lists red CP2102 5PIN PCB 26.5 x 15.6 mm;
    other generic sections mention 31 x 18 mm and overall 45 x 14 x 8 mm. Treat 26.5
    x 15.6 as provisional PCB dimensions.
  estimate: Photograph shows five fitted pins at board end. Header row center at [7.8,25.0]
    and 2.54 mm pitch assumed; USB-A plug extends beyond opposite edge and is a rough
    clearance envelope.
  limits: Measure PCB outline, pin pitch, row center and copper, USB plug location,
    projection and actual pin order. Thickness 1.6 mm and square corners assumed.
study_review:
  checked: '2026-12-23'
  option: CP2102 Red
  evidence:
  - Selected red option shows USB-A male plug and five fitted header pins. Enlarged
    image labels 3V3 TXD RXD GND +5V along the end, which rotate to +5V GND RXD TXD
    3V3 left-to-right when USB is at top.
  - Seller lists red PCB 26.5 x 15.6 mm and 3.3 V and 5 V outputs; description mixes
    unrelated serial interfaces and other dimensions.
  - USB-A mating internals and serial logic levels are not established by these views.
  uncertainty: Check actual chip, connector pitch, copper clearances, USB shell envelope,
    physical order and logic/output voltage behavior.
electronics:
  function: USB-A to UART serial adapter with five-pin external header.
  placement_assumption: Component face up, USB-A plug top, five-pin header bottom.
  matching_notes: Local five-pin 2.54 mm header is a candidate; pads-only due to pictured
    bent projecting tails. USB-A body is an unmatched rough envelope; internal USB
    pin assignments omitted.
  unknowns: Actual device identity, logic voltage, USB mating geometry and current
    limits need specimen verification.
components:
- item: Five-pin header
  quantity: 1
  marking: 5V GND RXD TXD 3V3
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_5_pin
- item: USB-A male plug
  quantity: 1
  marking: USB 2.0 per seller
  status: unmatched
- item: USB serial controller
  quantity: 1
  marking: CP2102 per seller
  status: unmatched
- item: Indicators and passives
  status: unmatched
interface:
  kind: mixed
  mask: Red
  mounting_note: No separate mounting bores visible.
  orientation: Component face up, USB-A plug top, header bottom.
  numbering: 5V GND RXD TXD 3V3 left to right based on rotated selected image.
  row_order: 5V GND RXD TXD 3V3
  placement: Seller 15.6 x 26.5 mm red PCB claim; row position photo-estimated, 2.54
    mm pitch assumed.
  model_note: Header uses candidate pads only; projecting tails and USB-A plug are
    approximate clearance bodies. USB contacts and small components omitted.
  pinout_note: Verify chip, PCB, pin order, USB plug geometry and logic levels on
    a sample.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_5_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 2.72
    - 25.0
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - 5V
    - GND
    - RXD
    - TXD
    - 3V3
    pads_only: true
  pin_descriptions:
    5V: 5 V output per seller.
    GND: Common return.
    RXD: Serial receive input per board legend.
    TXD: Serial transmit output per board legend.
    3V3: 3.3 V output per seller.
  survey:
  - - Header
    - 5V GND RXD TXD 3V3
  - - USB
    - Male plug envelope only
  - - PCB
    - Seller 15.6 x 26.5 mm
  - - Fit
    - Logic levels unverified
study_geometry:
  basis: USB-A plug and bent header are estimated clearance boxes; shell opening,
    mating contacts, controller and small parts omitted.
  boxes:
  - - USBPlug
    - silver
    - 7.8
    - 0
    - 0
    - 12
    - 14
    - 4
  - - HeaderBody
    - charcoal
    - 7.8
    - 25
    - 0
    - 12.7
    - 2.54
    - 2.54
  - - Pin1
    - silver
    - 2.72
    - 29
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin2
    - silver
    - 5.26
    - 29
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin3
    - silver
    - 7.8
    - 29
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin4
    - silver
    - 10.34
    - 29
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin5
    - silver
    - 12.88
    - 29
    - 1.1
    - 0.64
    - 7
    - 0.64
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
| [Five-pin header · 5V GND RXD TXD 3V3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) (J1) | Candidate — unverified |
| USB-A male plug · USB 2.0 per seller | unmatched |
| USB serial controller · CP2102 per seller | unmatched |
| Indicators and passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
