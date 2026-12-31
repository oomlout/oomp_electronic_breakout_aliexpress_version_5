<!-- oomp:readme:start -->
# ESP-01S Wi-Fi module

AI-generated CAD images and instructions. Errors possible.

## Summary

ESP-01S 1pcs

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/esp8266/esp_01s/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008186664169.html)

## Details

[oom.lt/cc44e1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp8266_esp_01s_black_pcb_aliexpress) · BIP39 **slush check face learn** · MD5-6 `CC44E1`

PCB outline · 14.36 × 23.78 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_esp8266_esp_01s_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: esp8266
taxonomy_5: esp_01s
taxonomy_6: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N176
webpage_aliexpress: https://www.aliexpress.com/item/1005008186664169.html
part_number_aliexpress: '1005008186664169'
sources:
  listing: https://www.aliexpress.com/item/1005008186664169.html
title: ESP-01S Wi-Fi module
description: Compact ESP8266 radio board with a printed antenna and fitted two-row eight-pin header.
variant: ESP-01S 1pcs
identity_evidence: ESP-01S 1pcs loads gallery 11. ESP-01S and S Series silk match front gallery 3. Black board
  with no USB port, distinct from the ESP-01 socket programmer, D1 Mini and NodeMCU.
listing_review:
  checked: '2026-12-29'
  item: '1005008186664169'
  store: SZHJW Technology Store
  selected_variant: ESP-01S 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G3 antenna up. Two rows of four solder joints below the square ESP8266 package and an eight-lead IC. Gold
    meander, metal can and a light package near antenna. G7 shows projecting pins.
  - G6 reads ESP-01 and is excluded. Expanded description and linked two-page PDF describe ESP8266 serial AT
    functionality and chip features, with no usable board pin map.
  conflicts: []
open_questions:
- Check reverse legends, header pitch, orientation and seating depth, flash code and capacity, antenna keepout,
  outline and physical pin mapping.
observed_interface:
  orientation: Antenna up, ESP-01S at lower left, S Series right. 2×4 male header at bottom with pins to rear.
  labels: No individual legends visible on this face.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sc3185c5647b94af7ac967932d92a7178u.pdf
  status: Reviewed both pages. Generic ESP8266 and ESP-01 family information only.
study_review:
  checked: '2026-12-31'
  option: ESP-01S 1pcs
  evidence:
  - SZHJW Technology Store. Changed ESP-01 1pcs to ESP-01S 1pcs. Selected G11 S880b63b3a64 matches D2. G3 S14ff2256616
    shows ESP-01S, S Series, single light package, meander and both rows. G6 different. Expanded text describes
    serial AT features and repeats the registered generic manual.
  - Eight joint positions for drawing only. No pin legends visible on front. Use matched ESP-01S reference
    numbering conditionally.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005008186664169.html
  option: ESP-01S 1pcs
  question: Eight-pin order, pitch and antenna zone
  sources:
  - url: https://datasheet.lcsc.com/datasheet/pdf/d2966a73d1e95869493cb148af7002bc.pdf?productCode=C503582
    status: matched
    match: Ai-Thinker ESP-01S v1.2 p1. Same meander, single indicator near end, ESP-01S left and S Series right,
      flash on right and 2x4 through row.
    finding: 14.4 by 24.7, pitch and rows 2.54, first X 3.5, lower setback 1.5, lands 1.5 with 0.8 bores. Antenna
      region 6.7.
    use: Use signal sequence and pitch. G3 shorter than reference and lower joints closer to edge, so do not
      adopt full reference outline, land sizes or tolerances.
  next_check: Measure finished outline, row offset, seating depth and verify pin 1.
components:
- item: Header
  marking: Rear 2 x 4 fitted strip
  quantity: 1
  status: unmatched
- item: Wi-Fi MCU
  marking: ESP8266 family
  quantity: 1
  status: unmatched
- item: Flash
  marking: Eight leads, capacity unknown
  quantity: 1
  status: unmatched
- item: Crystal
  marking: Metal can
  quantity: 1
  status: unmatched
- item: Indicator
  marking: White package by antenna
  quantity: 1
  status: unmatched
- item: Antenna
  marking: Printed meander
  quantity: 1
  status: unmatched
- item: Passives
  marking: Small chips, unreadable
  quantity: 1
  status: unmatched
photo_metrology:
  views:
  - image: G3 S14ff2256616 960 square
    source: Ai-Thinker ESP-01S p1 pitch, aligned G3 upper row solder centres. Lower span 206 px vs upper 208.
    option: ESP-01S 1pcs
    face: front
    straight_on: true
    bounds_px:
    - 290
    - 263
    - 682
    - 912
    error_px: 4
    points_px:
      J1.1: &id001
      - 386
      - 812
      J1.2: &id002
      - 457
      - 812
      J1.3: &id003
      - 523
      - 811
      J1.4: &id004
      - 594
      - 812
      J2.1:
      - 386
      - 883
      J2.2:
      - 455
      - 882
      J2.3:
      - 524
      - 883
      J2.4:
      - 592
      - 882
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
      J2:
        axis: x
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
    axis: x
    pitch_mm: 2.54
    reference_px:
    - *id001
    - *id002
    - *id003
    - *id004
breakout_pcb_width: 14.36
breakout_pcb_height: 23.78
corner_radius_mm: 0
thickness_mm: 1
mounting_holes: []
geometry_evidence: G3 at 208 px over 7.62 mm gives 14.36 by 23.78 mm. Lower edge inset 1.08 mm vs reference
  1.5. Width and 70 px inter-row span agree. Preserve reported 24.7 mm length as alternate. Nominal 1 mm laminate,
  sharp corners and package heights assumed.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Compact ESP8266 radio board with a printed antenna and fitted two-row eight-pin header.
  placement_assumption: Meander above, flash right. Header projects rearward. Keep antenna end clear.
  matching_notes: No confirmed dual eight-pin OOMP match. Two surveyed banks share one body. Drawing locations
    only.
  unknowns: Check supply, flash, boot straps and antenna clearance.
  antenna_note: Reference upper 6.7 mm zone, clear of host copper and metal pending RF review. Keepout not
    validated.
interface:
  kind: mixed
  mask: Black
  orientation: Meander above, flash right. Header projects rearward. Keep antenna end clear.
  numbering: Local positions in physical order.
  row_order: Upper row 1 to 4 then lower 5 to 8, left to right.
  placement: Meander above, flash right. Header projects rearward. Keep antenna end clear.
  mounting_note: No mounting holes visible. Support by header if suitable.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check supply, flash, boot straps and antenna clearance.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G3 upper joints
    face: rear
    pad1_mm:
    - 3.52
    - 20.11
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
    - GND
    - IO2
    - IO0
    - RXD
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G3 lower joints
    face: rear
    pad1_mm:
    - 3.52
    - 22.65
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
    - TXD
    - EN
    - RST
    - VCC
    label_edge: bottom
  pin_descriptions:
    GND: Ground return
    IO2: GPIO2 and boot strap
    IO0: GPIO0 and boot select
    RXD: UART receive
    TXD: UART transmit
    EN: Chip enable
    RST: Reset input
    VCC: Module supply input
  survey:
  - - Radio
    - ESP8266
  - - Serial
    - UART
  - - Antenna
    - Printed meander
  - - Header
    - Rear 2 x 4
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - MCU
    - charcoal
    - 5.05
    - 13.55
    - 0
    - 5
    - 5
    - 1
  - - Flash
    - charcoal
    - 11.35
    - 13.45
    - 0
    - 5.05
    - 4.85
    - 1.45
  - - Crystal
    - charcoal
    - 7.08
    - 8.55
    - 0
    - 3.2
    - 2.45
    - 0.9
  - - Indicator
    - amber
    - 12.45
    - 5.7
    - 0
    - 2.25
    - 1
    - 0.8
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
| Header · Rear 2 x 4 fitted strip | unmatched |
| Wi-Fi MCU · ESP8266 family | unmatched |
| Flash · Eight leads, capacity unknown | unmatched |
| Crystal · Metal can | unmatched |
| Indicator · White package by antenna | unmatched |
| Antenna · Printed meander | unmatched |
| Passives · Small chips, unreadable | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
