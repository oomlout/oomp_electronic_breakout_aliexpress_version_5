<!-- oomp:readme:start -->
# TDS Board V1.0 analogue interface

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs

Socket envelopes approximate; mating clearance unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/water_quality/tds/analog/v1_0/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007511446508.html)

## Details

[oom.lt/3e69b5](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress) · BIP39 **dinosaur ethics hurry network** · MD5-6 `3E69B5`

PCB outline · 42 × 31.2 mm<br>
[Part folder](./) · `electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: water_quality
taxonomy_5: tds
taxonomy_6: analog
taxonomy_7: v1_0
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N140
webpage_aliexpress: https://www.aliexpress.com/item/1005007511446508.html
part_number_aliexpress: '1005007511446508'
sources:
  listing: https://www.aliexpress.com/item/1005007511446508.html
title: TDS Board V1.0 analogue interface
description: Conductivity probe interface with analogue output and a separate temperature sensor connection.
variant: 1pcs
identity_evidence: 1pcs selected. Gallery 7 shows blue interface and two-electrode probe. Gallery 5 marked
  TDS BOARD V1.0, two probe sockets and four host pads. Distinct from DS18B20-only adapter.
listing_review:
  checked: '2026-12-29'
  item: '1005007511446508'
  store: Hornaxy Electronic Store
  selected_variant: 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Four corner holes, U1 and U2 fourteen-lead packages, U4 and U5 near lower edge. Seller claims AC excitation,
    3.3–5 V supply and 0–2.3 V output. Additional DS18B20 not pictured as supplied.
  conflicts: []
breakout_pcb_width: 42
breakout_pcb_height: 31.2
geometry_evidence:
  basis: Nominal seller dimensions 42 x 31.2 mm. Gallery 5 front gives estimated holes 2.5 mm inset, roughly
    3 mm bore; socket contact row centres x 2.7 y 8.8 and 18.0 mm, host row x 39.2 y 12.1 mm. 2.54 mm
    pitch taken from seller socket type and assumed for host. Socket and IC envelopes, thickness and bore
    are approximate.
  uncertainty: Measure connector placement, holes, PCB thickness and cable clearance on actual board.
observed_interface:
  reference: Gallery 5 top to bottom per group
  left_upper: 2 1 (TDS probe)
  left_lower: − T + (temperature)
  right: AO T1 − +
  signals: Analogue reading, external temperature signal, return, supply
  seller_socket_type: XH-2.54 two and three position
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S61e8af37a73b409c82b25c8554460a41S.pdf
  status: Unverified listing link.
open_questions:
- Verify connector pitch, pin offsets, probe clearance and bore diameters. Identify fitted ICs, check
  compensation signal and sensor calibration.
study_review:
  checked: '2026-12-30'
  option: 1pcs
  evidence: 1pcs selected. Gallery 5 component face shows blue TDS BOARD V1.0, four corner holes, 2- and
    3-way probe sockets on left and four host lands on right. Seller states nominal 42 x 31.2 mm.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -18.5
  - 13.1
- - 18.5
  - 13.1
- - -18.5
  - -13.1
- - 18.5
  - -13.1
hole_diameter_mm: 3.0
coordinate_system: Component face, probe sockets left. Contact coordinates X right Y down from upper-left;
  holes X right Y up from centre.
electronics:
  function: TDS probe interface with analogue output and separate temperature-sensor connection.
  matching_notes: Seller claims AC probe excitation and external temperature sensor; DS18B20 sensor not
    shown as supplied.
  unknowns: IC markings, calibration, compensation method and operating limits unverified.
components:
- item: TDS probe contacts
  quantity: 2
  marking: 2 1
  status: unmatched
- item: Temperature contacts
  quantity: 3
  marking: − T +
  status: unmatched
- item: Host contacts
  quantity: 4
  marking: AO T1 − +
  status: unmatched
- item: Probe sockets
  quantity: 2
  marking: XH-2.54 per seller
  status: unmatched
- item: ICs
  marking: U1 U2 fourteen-lead; U4 U5 smaller, markings unread
  status: unmatched
- item: Mounting holes
  quantity: 4
  marking: Corners
  status: unmatched
- item: TDS probe
  quantity: 1
  marking: Separate two-electrode probe shown
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, sockets left and host lands right.
  numbering: Each group top to bottom.
  row_order: Probe 2 1; temperature − T +; host AO T1 − +.
  placement: Contact locations estimated; socket contact footprints omitted.
  mounting_note: Four holes estimated from image; drill size unverified.
  model_note: Socket envelopes approximate; mating clearance unverified.
  pinout_note: Verify probe connections, sensor supply and calibration.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: TDS probe contacts
    location_only: true
    location_basis: Seller board dimensions and photo-estimated centre; 2.54 mm pitch.
    face: front
    pad1_mm:
    - 2.7
    - 8.8
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - PROBE2
    - PROBE1
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Temperature contacts
    location_only: true
    location_basis: Seller board dimensions and photo-estimated centre; 2.54 mm pitch.
    face: front
    pad1_mm:
    - 2.7
    - 18
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - TEMP_NEG
    - TEMP_T
    - TEMP_POS
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Host contacts
    location_only: true
    location_basis: Seller board dimensions and photo-estimated centre; 2.54 mm pitch.
    face: front
    pad1_mm:
    - 39.2
    - 12.1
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
    - AO
    - T1
    - GND
    - VCC
    label_edge: right
  pin_names:
    PROBE2: '2'
    PROBE1: '1'
    TEMP_NEG: −
    TEMP_T: T
    TEMP_POS: +
    AO: AO
    T1: T1
    GND: −
    VCC: +
  pin_descriptions:
    PROBE2: TDS probe contact 2; excitation unverified.
    PROBE1: TDS probe contact 1; excitation unverified.
    TEMP_NEG: Temperature sensor negative marking; verify wiring.
    TEMP_T: Temperature sensor signal marking; verify compatibility.
    TEMP_POS: Temperature sensor positive marking; verify supply.
    AO: Analogue TDS output; scaling unverified.
    T1: Temperature signal label; routing unverified.
    GND: Host ground marking.
    VCC: Host positive supply marking; limits unverified.
  survey:
  - - Function
    - TDS analogue interface
  - - Probe
    - Two-contact conductivity probe
  - - Temperature
    - Three-contact external sensor
  - - Geometry
    - Seller outline and photo estimates
study_geometry:
  basis: Two socket bodies estimated from gallery; cable opening and component heights illustrative.
  boxes:
  - - ProbeSocket
    - white
    - 1
    - 10
    - 0
    - 5
    - 6
    - 5
  - - TempSocket
    - white
    - 1
    - 20.5
    - 0
    - 5
    - 8
    - 5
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
| TDS probe contacts · 2 1 | unmatched |
| Temperature contacts · − T + | unmatched |
| Host contacts · AO T1 − + | unmatched |
| Probe sockets · XH-2.54 per seller | unmatched |
| ICs · U1 U2 fourteen-lead; U4 U5 smaller, markings unread | unmatched |
| Mounting holes · Corners | unmatched |
| TDS probe · Separate two-electrode probe shown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
