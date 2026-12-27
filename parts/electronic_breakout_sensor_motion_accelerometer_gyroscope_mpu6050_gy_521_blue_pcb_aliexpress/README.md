<!-- oomp:readme:start -->
# GY-521 MPU6050 motion sensor, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue GY-521-style board from selected 1PCS option with loose straight and angled header strips pictured.

Contacts are location markers only; sensor is a photo-estimated clearance box. Loose headers and small components omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/accelerometer_gyroscope/mpu6050/gy_521/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012722676424.html)

## Details

[oom.lt/959fba](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress) · BIP39 **night worry measure seat** · MD5-6 `959FBA`

PCB outline · 16 × 21 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: accelerometer_gyroscope
taxonomy_6: mpu6050
taxonomy_7: gy_521
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 33
webpage_aliexpress: https://www.aliexpress.com/item/1005012722676424.html
part_number_aliexpress: '1005012722676424'
sources:
  listing: https://www.aliexpress.com/item/1005012722676424.html
title: GY-521 MPU6050 motion sensor, blue PCB
description: I2C accelerometer and gyroscope carrier with eight-pad interface and
  two mounting holes.
variant: Blue GY-521-style board from selected 1PCS option with loose straight and
  angled header strips pictured.
identity_evidence: Listing identifies GY-521 MPU6050; selected option and gallery
  show a blue eight-pad board with two mounting holes and motion sensor.
breakout_pcb_width: 16
breakout_pcb_height: 21
geometry_evidence:
  seller: First gallery image labels 16 x 21 mm; seller description claims 2.54 mm
    pin pitch.
  estimate: Dimensioned front photo shows eight contact centers on right and two mounting
    holes on left. Approximate column x14.3 and y1.61 through 19.39 at seller-claimed
    2.54 mm pitch. Hole centers estimated x2.7 and y3.4/18.0; hole diameter estimated
    2.6 mm.
  limits: Gallery depicts different board markings/revisions, so confirm that dimensions,
    holes and row all belong to delivered specimen. Contact circle 1.5 mm depicts
    estimated position only, not copper or drill. Thickness 1.6 mm and square corners
    assumed.
listing_review:
  checked: '2026-12-22'
  item: '1005012722676424'
  store: Nextronics Store
  selected_variant: 1PCS
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Gallery shows blue PCB with eight interface pads, two mounting holes and loose
    header strips.
  - First gallery image claims 16 by 21 mm and shows HW-123 marking; other gallery
    views show differently marked PCB.
  - Seller describes MPU6050 I2C motion sensor and 2.54 mm pin pitch; verify hardware.
  conflicts:
  - Gallery PCB markings differ between images; confirm the exact revision delivered.
  - Seller description mixes MPU6000 family SPI claims with the MPU6050 listing; confirm
    interface for the actual device.
open_questions:
- Measure PCB size, mounting-hole centres, header pitch and installed height on the
  actual variant.
- Confirm fitted sensor marking, pin order and orientation axes.
- Determine which headers are included and whether they are installed.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.6
mounting_holes:
- - -5.3
  - 7.1
- - -5.3
  - -7.5
coordinate_system: Component face up, contact column right, INT uppermost; hole positions
  from board centre (+Y up), contacts and bodies from upper left (+Y down), mm.
study_review:
  checked: '2026-12-23'
  option: 1PCS
  evidence:
  - Dimensioned first gallery image claims 16 x 21 mm and shows a blue HW-123 board,
    eight contacts and two left holes; other gallery photos show MPU-6050-marked board.
  - Top-to-bottom row on dimensioned image reads INT AD0 XCL XDA SDA SCL GND VCC;
    both straight and angled headers shown loose. Seller claims 2.54 mm pitch.
  - Seller describes MPU6050 I2C, but family text also makes SPI claims; actual chip
    marking and interface must be checked.
  uncertainty: Verify delivered revision, dimensions, holes, contact copper and drills,
    header inclusion, sensor axes and operating limits.
electronics:
  function: Three-axis accelerometer and gyroscope sensor carrier with I2C interface.
  placement_assumption: Dimensioned front image face up, exposed contact row right,
    INT uppermost.
  matching_notes: Both straight and angled headers are shown loose. Eight location
    markers have unknown copper and drill geometry; do not assume a fitted header.
  unknowns: Delivered revision, sensor marking, axes, operating limits and exact contact
    geometry.
components:
- item: Solder lands
  quantity: 8
  marking: INT AD0 XCL XDA SDA SCL GND VCC
  status: unmatched
- item: Loose eight-pin straight header
  quantity: 1
  marking: Shown separate
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
- item: Loose angled header
  quantity: 1
  marking: Shown separate
  status: unmatched
- item: Motion sensor
  quantity: 1
  marking: MPU6050 per seller
  status: unmatched
- item: Regulator and passives
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up; contact column right, INT uppermost.
  numbering: Eight independent contacts top to bottom; physical pad numbering not
    established.
  row_order: INT AD0 XCL XDA SDA SCL GND VCC
  placement: Seller 16 x 21 mm outline and claimed 2.54 mm pitch; contact and hole
    positions estimated from dimensioned photo.
  land_location_note: Eight drawing-only contact positions; copper and drilled sizes
    unknown. Loose headers not installed.
  model_note: Contacts are location markers only; sensor is a photo-estimated clearance
    box. Loose headers and small components omitted.
  pinout_note: Check the exact delivered PCB revision, axes, contact dimensions and
    signal order.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 1.61
    pads:
    - 1
    signals:
    - INT
    label_edge: right
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 4.15
    pads:
    - 1
    signals:
    - AD0
    label_edge: right
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 6.69
    pads:
    - 1
    signals:
    - XCL
    label_edge: right
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 9.23
    pads:
    - 1
    signals:
    - XDA
    label_edge: right
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 11.77
    pads:
    - 1
    signals:
    - SDA
    label_edge: right
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 14.31
    pads:
    - 1
    signals:
    - SCL
    label_edge: right
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 16.85
    pads:
    - 1
    signals:
    - GND
    label_edge: right
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.3
    - 19.39
    pads:
    - 1
    signals:
    - VCC
    label_edge: right
  pin_descriptions:
    INT: Interrupt output per legend.
    AD0: Address selection input per legend.
    XCL: Auxiliary sensor clock per legend.
    XDA: Auxiliary sensor data per legend.
    SDA: Host I2C data per legend.
    SCL: Host I2C clock per legend.
    GND: Supply return.
    VCC: Supply input; seller claims 3–5 V module input.
  survey:
  - - Contacts
    - Eight drawing-only positions
  - - Header
    - Straight and bent shown loose
  - - Mounting
    - Two estimated bores
  - - Revision
    - Listing images differ
study_geometry:
  basis: Sensor body simplified as estimated clearance box; other components and separate
    headers omitted. Contact relief is illustrative, not copper.
  contact_relief_mm: 0.05
  boxes:
  - - Sensor
    - charcoal
    - 7.4
    - 10.2
    - 0
    - 4
    - 4
    - 1.2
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
| Solder lands · INT AD0 XCL XDA SDA SCL GND VCC | unmatched |
| [Loose eight-pin straight header · Shown separate](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Loose angled header · Shown separate | unmatched |
| Motion sensor · MPU6050 per seller | unmatched |
| Regulator and passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
