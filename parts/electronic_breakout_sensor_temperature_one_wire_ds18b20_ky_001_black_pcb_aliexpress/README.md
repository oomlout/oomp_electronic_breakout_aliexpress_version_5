<!-- oomp:readme:start -->
# KY-001 DS18B20 temperature sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

KY-001 3pin DS18B20 temperature module

Sensor projects beyond PCB; actual package and clearance unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/temperature/one_wire/ds18b20/ky_001/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013400777029.html)

## Details

[oom.lt/777d1a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_one_wire_ds18b20_ky_001_black_pcb_aliexpress) · BIP39 **jazz trip mango danger** · MD5-6 `777D1A`

PCB outline · 15 × 18.8 mm<br>
[Part folder](./) · `electronic_breakout_sensor_temperature_one_wire_ds18b20_ky_001_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: temperature
taxonomy_5: one_wire
taxonomy_6: ds18b20
taxonomy_7: ky_001
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N112
webpage_aliexpress: https://www.aliexpress.com/item/1005013400777029.html
part_number_aliexpress: '1005013400777029'
sources:
  listing: https://www.aliexpress.com/item/1005013400777029.html
title: KY-001 DS18B20 temperature sensor
description: Three-pin temperature module with a board-mounted 1-Wire sensor.
variant: KY-001 3pin DS18B20 temperature module
identity_evidence: Single item titled KY-001 DS18B20. Galleries 2 and 5 show HW-477 marking under projecting
  three-lead sensor, two mounting holes, indicator and right-angle header. Distinct from existing remote
  probe screw adapter.
listing_review:
  checked: '2026-12-29'
  item: '1005013400777029'
  store: WAVGAT Official Store
  selected_variant: KY-001 3pin DS18B20 temperature module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - R1 marked 472 beside indicator L. Two unpopulated three-pad rows. Gallery 6 confirms two large holes.
    Seller lists 3–5 V and 1.2 g.
  conflicts:
  - Some description text refers to threaded probes absent in photos. Device face marking unreadable.
breakout_pcb_width: 15
breakout_pcb_height: 18.8
geometry_evidence: Seller description drawing nominal 15 x 18.8 mm, excluding projecting sensor. Gallery
  5 photo approximate header and exposed pad pitch 2.54 mm; hole centres about x 2.65 and 13 mm, y 2.25
  mm and bores about 2.5 mm. Header first contact x 5.2 y 16.2 mm; spare rows x 5.1 y 8.1 and 11.5 mm.
  Thickness and corners illustrative; verify dimensions and hole centres.
observed_interface:
  reference: Gallery 5 component side, sensor up and header below from left
  row: −, unlabelled, S
open_questions:
- Verify fitted device and centre supply pin, pull-up arrangement, extra pad nets, bore positions, pitch,
  overhang and body height.
study_review:
  checked: '2026-12-29'
  option: KY-001 3pin DS18B20 temperature module
  evidence: WAVGAT KY-001 listing shows HW-477 black carrier, projecting three-lead sensor, three-pin
    right-angle header, two unused three-pad rows, two large holes, indicator and 472 resistor.
thickness_mm: 1.6
corner_radius_mm: 0.1
mounting_holes:
- - -4.85
  - 7.15
- - 5.5
  - 7.15
hole_diameter_mm: 2.5
coordinate_system: Component face, sensor above and header below; contacts upper-left origin X right Y
  down, holes centre-origin X right Y up.
electronics:
  function: Board-mounted 1-Wire temperature sensor, DS18B20 per listing.
  matching_notes: HW-477 marking and 472 resistor visible; sensor marking unreadable.
  unknowns: Unlabelled middle header pin and spare pad connectivity, sensor identity, pull-up topology
    and supply limits require verification.
components:
- item: Header contacts
  quantity: 3
  marking: Minus, unlabelled, S
  status: unmatched
- item: Upper unpopulated contacts
  quantity: 3
  marking: Connectivity unknown
  status: unmatched
- item: Lower unpopulated contacts
  quantity: 3
  marking: Connectivity unknown
  status: unmatched
- item: Temperature sensor
  quantity: 1
  marking: DS18B20 per seller; unread
  status: unmatched
- item: Resistor
  quantity: 1
  marking: '472'
  status: unmatched
- item: Indicator
  quantity: 1
  marking: L
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Upper corners
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face, sensor above and header below.
  numbering: Rows left to right.
  row_order: Header then upper and lower unpopulated rows.
  placement: Contact locations only.
  mounting_note: Two upper holes estimated from photograph.
  model_note: Sensor projects beyond PCB; actual package and clearance unverified.
  pinout_note: Do not assume unlabelled centre contact or spare-row connectivity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header contacts
    location_only: true
    location_basis: Gallery 5 photo estimate; 2.54 mm assumed pitch.
    face: front
    pad1_mm:
    - 5.2
    - 16.2
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND
    - MID
    - S
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Upper unpopulated contacts
    location_only: true
    location_basis: Gallery 5 photo estimate; 2.54 mm assumed pitch.
    face: front
    pad1_mm:
    - 5.1
    - 8.1
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - U1
    - U2
    - U3
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Lower unpopulated contacts
    location_only: true
    location_basis: Gallery 5 photo estimate; 2.54 mm assumed pitch.
    face: front
    pad1_mm:
    - 5.1
    - 11.5
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - L1
    - L2
    - L3
    label_edge: bottom
  pin_names:
    GND: GND
    MID: MID
    S: S
    U1: U1
    U2: U2
    U3: U3
    L1: L1
    L2: L2
    L3: L3
  pin_descriptions:
    GND: Minus-labelled contact; verify ground.
    MID: Unlabelled centre contact; likely supply but unverified.
    S: Sensor signal label; protocol per seller 1-Wire.
    U1: Unpopulated contact; continuity and function unknown.
    U2: Unpopulated contact; continuity and function unknown.
    U3: Unpopulated contact; continuity and function unknown.
    L1: Unpopulated contact; continuity and function unknown.
    L2: Unpopulated contact; continuity and function unknown.
    L3: Unpopulated contact; continuity and function unknown.
  survey:
  - - Sensor
    - DS18B20 per seller
  - - Board
    - HW-477
  - - Mounting
    - Two holes
  - - Extra contacts
    - Two rows, functions unknown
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
| Header contacts · Minus, unlabelled, S | unmatched |
| Upper unpopulated contacts · Connectivity unknown | unmatched |
| Lower unpopulated contacts · Connectivity unknown | unmatched |
| Temperature sensor · DS18B20 per seller; unread | unmatched |
| Resistor · 472 | unmatched |
| Indicator · L | unmatched |
| Mounting holes · Upper corners | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
