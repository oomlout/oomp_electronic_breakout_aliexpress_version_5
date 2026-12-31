<!-- oomp:readme:start -->
# CH340G Micro USB serial adapter

AI-generated CAD images and instructions. Errors possible.

## Summary

CH340G Micro USB adapter, sole pictured board

Nominal seller outline; connector locations estimated.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/usb_serial/ch340g/micro_usb/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012641462096.html)

## Details

[oom.lt/3af45d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress) · BIP39 **depend pepper idea logic** · MD5-6 `3AF45D`

PCB outline · 23 × 17.5 mm<br>
[Part folder](./) · `electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: usb_serial
taxonomy_5: ch340g
taxonomy_6: micro_usb
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N108
webpage_aliexpress: https://www.aliexpress.com/item/1005012641462096.html
part_number_aliexpress: '1005012641462096'
sources:
  listing: https://www.aliexpress.com/item/1005012641462096.html
title: CH340G Micro USB serial adapter
description: USB UART adapter with selectable supply and configurable handshake connection on a six-way
  socket.
variant: CH340G Micro USB adapter, sole pictured board
identity_evidence: Single option. Gallery 1 CH340G IC and Micro USB, gallery 2 CH340 WEMOS.CC reverse
  with six-way socket. No ESP-01 socket, distinct from CH340G programmer and FT232RL/CP2102 adapters.
listing_review:
  checked: '2026-12-29'
  item: '1005012641462096'
  store: JIE XIN Co.,LTD
  selected_variant: CH340G Micro USB adapter, sole pictured board
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 4 shows two indicators, metal crystal, R/C link and compact regulator. Gallery 2 has 5V and
    3V3 solder selection. No mounting holes evident.
  conflicts:
  - Description panel 1 photos show HW-694 instead of WEMOS.CC. Do not transfer link defaults, socket
    details or geometry between revisions.
breakout_pcb_width: 23
breakout_pcb_height: 17.5
geometry_evidence: Gallery 4 seller nominal 23 x 17.5 mm with USB left; socket first contact approximately
  x 21.7 y 2.4 mm, assumed 2.54 mm pitch, based on six-way header and image proportions. Thickness and
  corners illustrative. Verify connector overhang, cutout, contact offsets and actual pitch.
observed_interface:
  reference: Gallery 1 component face USB left, socket right, top to bottom.
  row: DTR RX TX VCC R/C GND
  signals: Data terminal ready, receive, transmit, supply, selectable RTS or CTS, ground.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S9186aae35b8149c2a79a0416f0850cbby.pdf
  status: Unverified listing link.
open_questions:
- Confirm fitted socket pitch, USB cutout, connector overhangs, default links, VCC selection versus UART
  levels and regulator identity.
study_review:
  checked: '2026-12-29'
  option: CH340G Micro USB adapter, sole pictured board
  evidence: JIE XIN single pictured black CH340G Micro USB adapter. Front marks DTR RX TX VCC R/C GND
    beside six-position socket; rear WEMOS.CC and supply selection. Seller description also contains different
    HW-694 revision.
thickness_mm: 1.6
corner_radius_mm: 0.2
mounting_holes: []
coordinate_system: Component face, Micro USB left and six-contact socket right; X right Y down from upper
  left.
electronics:
  function: CH340G USB to asynchronous serial adapter with six-position connector.
  matching_notes: WEMOS.CC rear and CH340G front identify selected carrier; HW-694 shown in description
    is a different revision.
  unknowns: VCC selection, default R/C link, output logic voltage, socket and USB dimensions, regulator
    marking and current limits require confirmation.
components:
- item: Serial socket contacts
  quantity: 6
  marking: DTR RX TX VCC R/C GND
  status: unmatched
- item: USB UART bridge
  quantity: 1
  marking: CH340G
  status: unmatched
- item: Micro USB connector
  quantity: 1
  marking: Micro USB
  status: unmatched
- item: Crystal
  quantity: 1
  marking: Unread
  status: unmatched
- item: Indicator LEDs
  quantity: 2
  marking: Unverified
  status: unmatched
- item: Regulator and links
  marking: 5V 3V3 and R/C selection; defaults unknown
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face, Micro USB left, socket right.
  numbering: Socket top to bottom.
  row_order: DTR RX TX VCC R/C GND.
  placement: Socket contact markers; hidden USB pins not modelled.
  mounting_note: No separate mounting holes visible.
  model_note: Nominal seller outline; connector locations estimated.
  pinout_note: Check VCC and UART logic levels and R/C link before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Serial socket contacts
    location_only: true
    location_basis: Image estimate and assumed 2.54 mm socket pitch; verify.
    face: front
    pad1_mm:
    - 21.7
    - 2.4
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
    - 6
    signals:
    - DTR
    - RX
    - TX
    - VCC
    - RC
    - GND
    label_edge: right
  pin_names:
    DTR: DTR
    RX: RX
    TX: TX
    VCC: VCC
    RC: R/C
    GND: GND
  pin_descriptions:
    DTR: Data-terminal-ready control; polarity unverified.
    RX: UART receive input, logic level unverified.
    TX: UART transmit output, logic level unverified.
    VCC: Selectable power rail; selection and current limit unverified.
    RC: RTS or CTS selectable by link; default unverified.
    GND: Ground return.
  survey:
  - - Bridge
    - CH340G
  - - USB
    - Micro USB
  - - Socket
    - Six contacts
  - - Geometry
    - Seller nominal and estimated socket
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
| Serial socket contacts · DTR RX TX VCC R/C GND | unmatched |
| USB UART bridge · CH340G | unmatched |
| Micro USB connector · Micro USB | unmatched |
| Crystal · Unread | unmatched |
| Indicator LEDs · Unverified | unmatched |
| Regulator and links · 5V 3V3 and R/C selection; defaults unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
