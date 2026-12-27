<!-- oomp:readme:start -->
# BMP280 3.3 V pressure sensor breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

BMP280 3.3V option

Markers illustrative; components on reverse and loose header omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/pressure_temperature/bmp280/3_3v/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008455214772.html)

## Details

[oom.lt/07877a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress) · BIP39 **always design ring avocado** · MD5-6 `07877A`

PCB outline · 11 × 14.7 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: pressure_temperature
taxonomy_6: bmp280
taxonomy_7: 3_3v
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 64
webpage_aliexpress: https://www.aliexpress.com/item/1005008455214772.html
part_number_aliexpress: '1005008455214772'
sources:
  listing: https://www.aliexpress.com/item/1005008455214772.html
title: BMP280 3.3 V pressure sensor breakout
description: Purple BMP280 pressure and temperature sensor breakout with six signal
  pads.
variant: BMP280 3.3V option
identity_evidence: Selected BMP280 3.3V option is distinct from BMP280 5V; image shows
  purple board with two mounting holes and six pads. This is separate from rank 039
  BME280 humidity-capable option.
breakout_pcb_width: 11
breakout_pcb_height: 14.7
geometry_evidence:
  seller_dimensions: Selected 3.3 V option image labels 11 by 14.7 mm; orientation
    here uses 11 mm width, 14.7 mm height.
  estimate: 'Straight-on gallery labels face: outline approximately x137..289, y175..381
    pixels; hole centres x164, y201 and 348; contact row x274. Scaling the outline
    independently to seller size gives hole centres x1.95 y1.85/12.35 and contact
    row x9.9 mm. Contact y positions estimated from 2.54 mm pitch beginning y0.8 mm.'
  limits: Hole diameter 3.2 mm and centres are photo estimates. Pitch 2.54 mm and
    PCB thickness 1.6 mm are assumed. Markers are illustrative locations, not copper
    or drills; verify on sample.
listing_review:
  checked: '2026-12-22'
  item: '1005008455214772'
  store: HONGWEIWEI Factory Store
  selected_variant: BMP280 3.3V
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Purple board and six-pad row are shown with loose header; seller image gives 14.7
    by 11 mm.
  - The seller offers a different 5 V board as a separate option.
  - Straight-on selected option image labels six contacts VCC GND SCL SDA CSB SDD
    in order; header is loose.
  - Expanded seller text states the 3.3 V board supports I2C/SPI and warns against
    5 V.
  conflicts:
  - Platform AI overview claims both voltages while seller distinguishes voltage variants.
open_questions:
- Verify fitted BMP280, pad/drill geometry, actual pitch, two hole centres and sensor
  placement on a measured sample.
- Confirm SDD mapping and I2C/SPI configuration; seller warns 3.3 V board is not 5
  V tolerant.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.2
mounting_holes:
- - -3.5
  - 5.5
- - -3.5
  - -5.0
study_review:
  checked: '2026-12-23'
  option: BMP280 3.3V purple
  evidence:
  - Seller gives 11 x 14.7 mm and labels VCC GND SCL SDA CSB SDD; two mounting holes
    visible.
  - Description specifies 3.3 V and I2C/SPI for selected variant, distinct from 5
    V variant.
  uncertainty: Photo-derived hole and contact locations, pitch, drills and component
    identity need sample verification.
electronics:
  function: BMP280 pressure and temperature carrier with I2C/SPI contacts.
  placement_assumption: Labelled face up, six contacts on right, VCC at top.
  matching_notes: Loose six-pin header candidate only; individual contact markers
    have no assumed copper geometry.
  unknowns: Confirm chip marking, pad/drill geometry, hole centres and sensor position
    on reverse.
components:
- item: Solder lands
  quantity: 6
  marking: VCC GND SCL SDA CSB SDD
  status: unmatched
- item: Loose six-pin header strip
  quantity: 1
  marking: 2.54 mm pitch assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
- item: Pressure sensor
  quantity: 1
  marking: BMP280 per seller
  status: unmatched
- item: Passive components
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Labelled face up; contact row right, VCC at top.
  numbering: Independent locations; physical pad numbering unverified.
  row_order: VCC GND SCL SDA CSB SDD top to bottom.
  placement: Hole and contact centres estimated from straight-on selected image.
  land_location_note: Six drawing-only contact locations; copper and drills unverified
    and header loose.
  mounting_note: Two photo-estimated holes; verify diameter and centres.
  model_note: Markers illustrative; components on reverse and loose header omitted.
  pinout_note: 3.3 V only per seller; verify SDD function and I2C/SPI configuration.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 0.8
    pads:
    - 1
    signals:
    - VCC
    label_edge: right
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 3.34
    pads:
    - 1
    signals:
    - GND
    label_edge: right
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 5.88
    pads:
    - 1
    signals:
    - SCL
    label_edge: right
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 8.42
    pads:
    - 1
    signals:
    - SDA
    label_edge: right
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 10.96
    pads:
    - 1
    signals:
    - CSB
    label_edge: right
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 13.5
    pads:
    - 1
    signals:
    - SDD
    label_edge: right
  pin_descriptions:
    VCC: 3.3 V power input per seller; do not apply 5 V.
    GND: Power return.
    SCL: I2C clock or SPI clock.
    SDA: I2C data or SPI data input.
    CSB: SPI chip-select; verify I2C configuration.
    SDD: Board marking SDD; data output or address selection, verify against sample.
  survey:
  - - Contacts
    - Six drawing-only locations
  - - Mounting
    - Two photo-estimated bores
  - - Outline
    - Seller 11 x 14.7 mm
  - - Supply
    - 3.3 V per seller
  front_view_caption: Labelled face
  back_view_caption: Sensor side
study_geometry:
  basis: Six illustrative contact relief markers only; reverse-side components and
    loose header omitted.
  contact_relief_mm: 0.05
coordinate_system: Labelled face up; contact row right, VCC at top. Contacts from
  upper left (+Y down); holes from board centre (+Y up), mm.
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
| Solder lands · VCC GND SCL SDA CSB SDD | unmatched |
| [Loose six-pin header strip · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Candidate — unverified |
| Pressure sensor · BMP280 per seller | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
