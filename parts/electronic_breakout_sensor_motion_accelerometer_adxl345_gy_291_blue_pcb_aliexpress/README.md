<!-- oomp:readme:start -->
# GY-291 ADXL345 three-axis accelerometer

AI-generated CAD images and instructions. Errors possible.

## Summary

1pc GY-291 blue PCB

Contact relief markers only; sensor, passives and loose header omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/accelerometer/adxl345/gy_291/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006861300476.html)

## Details

[oom.lt/848182](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress) · BIP39 **loyal army orphan dignity** · MD5-6 `848182`

PCB outline · 15.5 × 20.6 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: accelerometer
taxonomy_6: adxl345
taxonomy_7: gy_291
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 76
webpage_aliexpress: https://www.aliexpress.com/item/1005006861300476.html
part_number_aliexpress: '1005006861300476'
sources:
  listing: https://www.aliexpress.com/item/1005006861300476.html
title: GY-291 ADXL345 three-axis accelerometer
description: Blue digital accelerometer breakout with I2C and SPI interface pads.
variant: 1pc GY-291 blue PCB
identity_evidence: Seller title and selected option identify GY-291 ADXL345; image
  shows blue board with sensor, two mounting holes and a single header row.
listing_review:
  checked: '2026-12-22'
  item: '1005006861300476'
  store: HNX Electric Store
  selected_variant: 1pc
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - The component face has a row of signal pads along one long edge and two holes
    along the opposite edge.
  - Seller identifies IIC and SPI communication; axis orientation is not sufficiently
    legible in the selected image.
  - Selected image labels row GND VCC CS INT1 INT2 SDO SDA SCL, top to bottom, with
    a loose eight-pin header.
  - Expanded description claims 3-5 V supply and I2C/SPI; image axis arrows are too
    small to establish their directions reliably.
  conflicts: []
open_questions:
- Determine X, Y and Z directions relative to board edges and header; verify device
  marking and logic-voltage limits.
- Measure PCB, mounting holes, contact positions, pitch and copper on a sample.
breakout_pcb_width: 15.5
breakout_pcb_height: 20.6
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.4
mounting_holes:
- - 5.25
  - 7.7
- - 5.25
  - -7.8
geometry_evidence:
  estimate: Selected front image outline approximately x148..251, y232..369 px; eight
    contacts span y242..360 px over seven intervals. Assuming 2.54 mm pitch gives
    6.64 px/mm, yielding approximately 15.5 x 20.6 mm. Bore centres x234 y249/352
    correspond to x13.0 y2.6/18.1 mm; contact row x1.35, y1.6..19.38 mm.
  limits: Dimensions, hole centres and 2.4 mm diameter are photo estimates based on
    assumed 2.54 mm pitch; thickness 1.6 mm assumed. Contact markers 1 mm illustrative,
    not copper/drill dimensions. Verify axes and all geometry on specimen.
study_review:
  checked: '2026-12-23'
  option: GY-291 1pc blue
  evidence:
  - Seller says ADXL345, 3-5 V board supply and I2C/SPI; selected image labels eight
    contacts and shows two holes.
  - Image-scaled geometry assumes 2.54 mm header pitch; X/Y/Z direction is not established.
  uncertainty: Measure board, bores and contact centres; identify chip and axis directions
    and verify logic voltage.
electronics:
  function: Three-axis accelerometer breakout with I2C/SPI and interrupts.
  placement_assumption: Component face up, contact row left with GND at top.
  matching_notes: Loose header candidate; eight individual location markers with no
    copper or drill assumptions.
  unknowns: Sensor axis directions, chip identity, contact geometry and logic limits
    require sample verification.
components:
- item: Solder lands
  quantity: 8
  marking: GND VCC CS INT1 INT2 SDO SDA SCL
  status: unmatched
- item: Loose eight-pin header
  quantity: 1
  marking: 2.54 mm pitch assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
- item: Accelerometer
  quantity: 1
  marking: ADXL345 per seller
  status: unmatched
- item: Passive components
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up; contact row left, GND at top.
  numbering: Independent locations; physical pad numbering unverified.
  row_order: GND VCC CS INT1 INT2 SDO SDA SCL top to bottom.
  placement: Dimensions and holes scaled from seller image using assumed pitch.
  land_location_note: Eight drawing-only locations; copper and drills unverified,
    header loose.
  mounting_note: Two photo-estimated bores; verify centres relative to sensor.
  model_note: Contact relief markers only; sensor, passives and loose header omitted.
  pinout_note: Verify X/Y/Z axis directions, supply/logic limits and mode selection
    on sample.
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
    - 1.35
    - 1.6
    pads:
    - 1
    signals:
    - GND
    label_edge: left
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
    - 1.35
    - 4.14
    pads:
    - 1
    signals:
    - VCC
    label_edge: left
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
    - 1.35
    - 6.68
    pads:
    - 1
    signals:
    - CS
    label_edge: left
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
    - 1.35
    - 9.22
    pads:
    - 1
    signals:
    - INT1
    label_edge: left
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
    - 1.35
    - 11.76
    pads:
    - 1
    signals:
    - INT2
    label_edge: left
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
    - 1.35
    - 14.3
    pads:
    - 1
    signals:
    - SDO
    label_edge: left
  - ref: J7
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
    - 1.35
    - 16.84
    pads:
    - 1
    signals:
    - SDA
    label_edge: left
  - ref: J8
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
    - 1.35
    - 19.38
    pads:
    - 1
    signals:
    - SCL
    label_edge: left
  pin_descriptions:
    GND: Power return.
    VCC: Board supply; seller states 3-5 V, verify logic limits.
    CS: SPI chip select / interface selection.
    INT1: Interrupt output 1.
    INT2: Interrupt output 2.
    SDO: SPI data output / I2C alternate address input.
    SDA: I2C data / SPI data input.
    SCL: I2C or SPI clock.
  survey:
  - - Contacts
    - Eight drawing-only locations
  - - Mounting
    - Two photo-estimated bores
  - - Outline
    - Photo estimate
  - - Axes
    - Directions unverified
study_geometry:
  basis: Eight illustrative contact relief markers; accelerometer, passives and loose
    header omitted.
  contact_relief_mm: 0.05
coordinate_system: Component face up; contact row left, GND at top. Contacts from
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
| Solder lands · GND VCC CS INT1 INT2 SDO SDA SCL | unmatched |
| [Loose eight-pin header · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Accelerometer · ADXL345 per seller | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
