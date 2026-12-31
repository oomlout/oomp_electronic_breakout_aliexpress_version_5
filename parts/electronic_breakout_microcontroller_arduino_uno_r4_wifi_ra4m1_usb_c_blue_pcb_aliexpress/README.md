<!-- oomp:readme:start -->
# Uno R4 WiFi ABX00087 V1.1

AI-generated CAD images and instructions. Errors possible.

## Summary

ABX00087

Approximate rectangular outline and main header positions. Auxiliary connectors, board steps and copper omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/arduino/uno_r4_wifi/ra4m1/usb_c/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010441693428.html)

## Details

[oom.lt/d55bd7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_arduino_uno_r4_wifi_ra4m1_usb_c_blue_pcb_aliexpress) · BIP39 **stem team trust valley** · MD5-6 `D55BD7`

PCB outline · 68.85 × 53.34 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_arduino_uno_r4_wifi_ra4m1_usb_c_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: arduino
taxonomy_5: uno_r4_wifi
taxonomy_6: ra4m1
taxonomy_7: usb_c
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N048
webpage_aliexpress: https://www.aliexpress.com/item/1005010441693428.html
part_number_aliexpress: '1005010441693428'
sources:
  listing: https://www.aliexpress.com/item/1005010441693428.html
title: Uno R4 WiFi ABX00087 V1.1
description: Uno-format development board with an RA4M1 host, Espressif radio module and LED matrix.
variant: ABX00087
identity_evidence: ABX00087 selected. Gallery 1 shows SKU ABX00087, UNO R4 WIFI and V1.1. Gallery 2 shows
  an ESP32-S3-MINI-1 module, USB-C and matrix absent from the registered Rev3.
listing_review:
  checked: '2026-12-29'
  item: '1005010441693428'
  store: Shop1103306089 Store
  selected_variant: ABX00087
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Four mounting holes, reset at upper left, barrel socket at lower left, two 2 by 3 headers, four shield
    sockets and white side connector. Reverse has ESP_DOWNLOAD, ESP_EN and RA4M1 USB labels.
  conflicts:
  - Listing metadata claims RUIHONGXIN and US origin while reverse reads designed and assembled in Italy.
    Photos establish the advertised layout, not authenticity.
observed_interface:
  reference: Gallery 2 front with USB left. Legends only, confirm power row first contact.
  upper_left_to_right: SCL SDA AREF GND 13 12 11 10 9 8 | 7 6 5 4 3 2 TX1 RX0
  analog_left_to_right: A0 A1 A2 A3 A4 A5
  auxiliary: OFF GND VRTC
open_questions:
- Check RA4M1 package code, USB selection jumpers, matrix pattern, header positions, mounting centres
  and nonrectangular edges against matching V1.1 sources.
study_review:
  checked: '2026-12-29'
  option: ABX00087
  evidence: Live Shop1103306089 listing shows ABX00087 selected, with UNO R4 WIFI and Italy markings on
    the blue reverse. Listing photos identify the advertised layout but do not establish authenticity.
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005010441693428.html
  option: ABX00087
  question: Check board size and main header labels.
  sources:
  - url: https://docs.arduino.cc/hardware/uno-r4-wifi/
    status: candidate
    match: Official ABX00087 Uno R4 WiFi has matching LED matrix, USB-C, shield sockets and ESP32 module.
      Seller photos alone cannot establish authenticity.
    finding: Arduino lists nominal 68.85 by 53.34 mm and identifies RA4M1, ESP32-S3, and 12 by 8 LED matrix.
      ESP and Qwiic interfaces are 3.3 V only.
    use: Candidate reference for overall size and functional description. Verify selected sample revision
      and all pin functions.
  next_check: Check physical positions and internal connections, especially the power row and auxiliary
    headers.
geometry_evidence:
  estimate: 68.85 by 53.34 mm from Arduino ABX00087 documentation, candidate match to listing photo. Main
    header positions are approximated from Uno form-factor locations and selected image, pitch 2.54 mm.
    Outline simplified to rectangle, omitting UNO steps. Assumed 1.6 mm thickness and square corners.
    Confirm all dimensions on the actual item.
breakout_pcb_width: 68.85
breakout_pcb_height: 53.34
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, USB-C left and LED matrix right; +X right and +Y down.
electronics:
  function: Uno-format microcontroller board with Wi-Fi and LED matrix.
  placement_assumption: Main sockets on front; other debug and power connectors omitted from contact map.
  matching_notes: Arduino documentation identifies RA4M1 and ESP32-S3-MINI-1-N8. Seller photographs show
    UNO R4 WiFi markings; authenticity not established.
  unknowns: Auxiliary connector locations and functions, power header first pin, mounting holes and exact
    outline require verification.
components:
- item: Shield sockets
  quantity: 4
  marking: Uno-format headers
  status: unmatched
- item: Microcontroller
  quantity: 1
  marking: RA4M1 seller identification
  status: unmatched
- item: Radio module
  quantity: 1
  marking: ESP32-S3-MINI-1
  status: unmatched
- item: LED matrix
  quantity: 1
  marking: 12 by 8
  status: unmatched
- item: USB-C
  quantity: 1
  marking: USB-C
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: USB-C left, LED matrix right.
  numbering: Each main header left to right.
  row_order: Digital top, power and analog bottom.
  placement: Main header contact markers only.
  mounting_note: Four mounting holes visible; positions and bore diameters omitted pending confirmation.
  model_note: Approximate rectangular outline and main header positions. Auxiliary connectors, board steps
    and copper omitted.
  pinout_note: Power row, additional connectors, electrical limits and authenticity require verification.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_10
    inventory_item: Shield sockets
    location_only: true
    location_basis: Approximate standard Uno positions compared with selected listing, verify actual offsets.
    face: front
    pad1_mm:
    - 18.8
    - 2.54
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
    - 6
    - 7
    - 8
    - 9
    - 10
    signals:
    - SCL
    - SDA
    - AREF
    - G1
    - D13
    - D12
    - D11
    - D10
    - D9
    - D8
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_8
    inventory_item: Shield sockets
    location_only: true
    location_basis: Approximate standard Uno positions compared with selected listing, verify actual offsets.
    face: front
    pad1_mm:
    - 45.72
    - 2.54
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
    - 6
    - 7
    - 8
    signals:
    - D7
    - D6
    - D5
    - D4
    - D3
    - D2
    - TX1
    - RX0
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_8
    inventory_item: Shield sockets
    location_only: true
    location_basis: Approximate standard Uno positions compared with selected listing, verify actual offsets.
    face: front
    pad1_mm:
    - 27.94
    - 50.8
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
    - 6
    - 7
    - 8
    signals:
    - P1
    - P2
    - P3
    - P4
    - P5
    - P6
    - P7
    - P8
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_6
    inventory_item: Shield sockets
    location_only: true
    location_basis: Approximate standard Uno positions compared with selected listing, verify actual offsets.
    face: front
    pad1_mm:
    - 50.8
    - 50.8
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
    - 6
    signals:
    - A0
    - A1
    - A2
    - A3
    - A4
    - A5
    label_edge: bottom
  pin_names:
    SCL: SCL
    SDA: SDA
    AREF: AREF
    G1: GND
    D13: D13
    D12: D12
    D11: D11
    D10: D10
    D9: D9
    D8: D8
    D7: D7
    D6: D6
    D5: D5
    D4: D4
    D3: D3
    D2: D2
    TX1: TX1
    RX0: RX0
    P1: P1
    P2: P2
    P3: P3
    P4: P4
    P5: P5
    P6: P6
    P7: P7
    P8: P8
    A0: A0
    A1: A1
    A2: A2
    A3: A3
    A4: A4
    A5: A5
  pin_descriptions:
    SCL: Printed SCL header label; confirm exact signal functions and electrical limits.
    SDA: Printed SDA header label; confirm exact signal functions and electrical limits.
    AREF: Printed AREF header label; confirm exact signal functions and electrical limits.
    G1: Printed GND header label; confirm exact signal functions and electrical limits.
    D13: Printed D13 header label; confirm exact signal functions and electrical limits.
    D12: Printed D12 header label; confirm exact signal functions and electrical limits.
    D11: Printed D11 header label; confirm exact signal functions and electrical limits.
    D10: Printed D10 header label; confirm exact signal functions and electrical limits.
    D9: Printed D9 header label; confirm exact signal functions and electrical limits.
    D8: Printed D8 header label; confirm exact signal functions and electrical limits.
    D7: Printed D7 header label; confirm exact signal functions and electrical limits.
    D6: Printed D6 header label; confirm exact signal functions and electrical limits.
    D5: Printed D5 header label; confirm exact signal functions and electrical limits.
    D4: Printed D4 header label; confirm exact signal functions and electrical limits.
    D3: Printed D3 header label; confirm exact signal functions and electrical limits.
    D2: Printed D2 header label; confirm exact signal functions and electrical limits.
    TX1: Printed TX1 header label; confirm exact signal functions and electrical limits.
    RX0: Printed RX0 header label; confirm exact signal functions and electrical limits.
    P1: Power header position 1; function unverified.
    P2: Power header position 2; function unverified.
    P3: Power header position 3; function unverified.
    P4: Power header position 4; function unverified.
    P5: Power header position 5; function unverified.
    P6: Power header position 6; function unverified.
    P7: Power header position 7; function unverified.
    P8: Power header position 8; function unverified.
    A0: Printed A0 header label; confirm exact signal functions and electrical limits.
    A1: Printed A1 header label; confirm exact signal functions and electrical limits.
    A2: Printed A2 header label; confirm exact signal functions and electrical limits.
    A3: Printed A3 header label; confirm exact signal functions and electrical limits.
    A4: Printed A4 header label; confirm exact signal functions and electrical limits.
    A5: Printed A5 header label; confirm exact signal functions and electrical limits.
  survey:
  - - Orientation
    - USB-C left
  - - Display
    - 12 by 8 LED matrix
  - - Headers
    - Four main groups
  - - Scope
    - Provisional markers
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
| Shield sockets · Uno-format headers | unmatched |
| Microcontroller · RA4M1 seller identification | unmatched |
| Radio module · ESP32-S3-MINI-1 | unmatched |
| LED matrix · 12 by 8 | unmatched |
| USB-C · USB-C | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
