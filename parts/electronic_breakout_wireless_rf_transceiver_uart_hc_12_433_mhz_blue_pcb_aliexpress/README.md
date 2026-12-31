<!-- oomp:readme:start -->
# HC-12 UART radio module

AI-generated CAD images and instructions. Errors possible.

## Summary

HC-12 5PCS

Approximate host locations. Castellations, antenna socket, spring pad and keepout need verification before CAD.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/rf_transceiver/uart/hc_12/433_mhz/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012000106568.html)

## Details

[oom.lt/e0478c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress) · BIP39 **theory detect absent pipe** · MD5-6 `E0478C`

PCB outline · 13.2 × 27.4 mm<br>
[Part folder](./) · `electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: rf_transceiver
taxonomy_5: uart
taxonomy_6: hc_12
taxonomy_7: 433_mhz
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N054
webpage_aliexpress: https://www.aliexpress.com/item/1005012000106568.html
part_number_aliexpress: '1005012000106568'
sources:
  listing: https://www.aliexpress.com/item/1005012000106568.html
title: HC-12 UART radio module
description: Sub-GHz serial transceiver with five host contacts, a miniature antenna socket and an alternative
  spring antenna pad.
variant: HC-12 5PCS
identity_evidence: HC-12 5PCS. Panel 1 reverse reads HC-12 and www.hc01.com. Five castellated contacts,
  HC logo and ANT1 socket match the gallery, distinct from the SPI CC1101 board. One module modelled per
  pack.
listing_review:
  checked: '2026-12-29'
  item: '1005012000106568'
  store: RJD Tech Store
  selected_variant: HC-12 5PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller table 5 lists 433.4–473.0 MHz and 4 mm assembly height. Panel 10 marks the separate spring
    length 25.5 mm.
  - Panel 11 labels ANT1 IPEX20279-001E-03, ANT2 for spring, adjacent ground pads and a separate NC fixing
    pad.
  conflicts:
  - Panel 5 gives 3.2–5.5 V operating voltage but panel 11 gives 3.3–5 V input. Range and power claims
    are unverified.
breakout_pcb_width: 13.2
breakout_pcb_height: 27.4
geometry_evidence: Gallery 2 and description 10 drawing, corroborated by panel 5. Antenna up, host row
  down. Tolerances unknown. Thickness 1.6 mm, square corners and 2.54 mm host pitch are provisional; pad
  positions are estimated.
observed_interface:
  reference: Panel 11 component side, bottom edge from left.
  left_to_right: VCC GND RXD TXD SET
  signals:
    VCC: Supply input
    GND: Common ground
    RXD: UART input
    TXD: UART output
    SET: Active-low AT command mode
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S4f6550bcbefb4d4b89009ba3305a79b3U.pdf
  status: Unverified listing link.
open_questions:
- Confirm pad centres, castellations, NC fixing, antenna keepout and socket, IC markings, voltage range
  and radio revision.
study_review:
  checked: '2026-12-29'
  option: HC-12 5PCS
  evidence: Live RJD Tech Store listing shows HC-12 5PCS selected and the blue five-contact module with
    miniature antenna socket. One module represents the pack.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, antenna up and host contacts down; X right and Y down.
electronics:
  function: 433 MHz UART radio transceiver module.
  matching_notes: Seller reports HC-12. Five contacts and antenna socket match listing.
  unknowns: Radio IC marking, antenna socket model and supply range require confirmation.
components:
- item: Host contacts
  quantity: 5
  marking: VCC GND RXD TXD SET
  status: unmatched
- item: Antenna socket
  quantity: 1
  marking: ANT1
  status: unmatched
- item: Radio and control ICs
  quantity: 2
  marking: Unverified
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Antenna at top, host contacts bottom.
  numbering: Host row left to right.
  row_order: Host row.
  placement: Location markers only.
  mounting_note: No dedicated mounting holes apparent; seller drawing mentions a separate NC fixing pad.
  model_note: Approximate host locations. Castellations, antenna socket, spring pad and keepout need verification
    before CAD.
  pinout_note: Verify power range and pad order against the actual module.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Host contacts
    location_only: true
    location_basis: Estimated from seller geometry and a provisional 2.54 mm pitch, not measured.
    face: front
    pad1_mm:
    - 1.52
    - 26.0
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC
    - GND
    - RXD
    - TXD
    - SET
    label_edge: bottom
  pin_names:
    VCC: VCC
    GND: GND
    RXD: RXD
    TXD: TXD
    SET: SET
  pin_descriptions:
    VCC: Supply input; seller voltage ranges conflict.
    GND: Common ground.
    RXD: UART data input.
    TXD: UART data output.
    SET: Low selects AT command mode.
  survey:
  - - Radio
    - 433 MHz nominal
  - - Host
    - Five UART and control pads
  - - Antenna
    - Socket and alternative spring pad
  - - Scope
    - Locations provisional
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
| Host contacts · VCC GND RXD TXD SET | unmatched |
| Antenna socket · ANT1 | unmatched |
| Radio and control ICs · Unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
