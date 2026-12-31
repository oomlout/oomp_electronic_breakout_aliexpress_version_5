<!-- oomp:readme:start -->
# ZY-MPU9250 motion sensor carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

ZY-MPU9250

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/imu/zy_mpu9250/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012817833198.html)

## Details

[oom.lt/373102](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress) · BIP39 **damp marine same shallow** · MD5-6 `373102`

PCB outline · 21 × 14.5 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: imu
taxonomy_6: zy_mpu9250
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N195
webpage_aliexpress: https://www.aliexpress.com/item/1005012817833198.html
part_number_aliexpress: '1005012817833198'
sources:
  listing: https://www.aliexpress.com/item/1005012817833198.html
title: ZY-MPU9250 motion sensor carrier
description: Blue motion sensor carrier with two groups of four castellated pads and a central square sensor.
  Nine-axis operation unverified.
variant: ZY-MPU9250
identity_evidence: WAVGAT ZY-MPU9250 selected. Rear ZY-MPU9250 code and two groups of four edge contacts agree
  with the pictured option. Distinct from GY-521 with one straight row.
listing_review:
  store: WAVGAT authorization Store
  observations:
  - G4 S7a58db2338a9 rear carrier code, VCC GND SCL SDA opposite 3V3 AUX_DA AUX_CL INT1. G5 S50cc411d16f front
    topology agrees with G6 S84ab6b65150. G6 arrows 21 by 14.5 mm.
  conflicts:
  - G4 and option differ in apparent aspect. Use G6 for scale and G4 for pin names. Seller D3 external magnetometer
    language and D8 MPU9230 conflict with the title. NP92-like marking insufficient to guarantee the fitted
    die.
  checked: '2026-12-31'
  item: '1005012817833198'
  selected_variant: ZY-MPU9250
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Check IC, magnetometer and 3V3 rail direction on a sample. Measure the castellations.
study_review:
  checked: '2026-12-31'
  option: ZY-MPU9250
  evidence:
  - WAVGAT authorization Store ZY-MPU9250. G4 rear mirrored across X to G5 and G6. V G C D down left. 3V3 DA
    CL INT1 down right. Seller specifications and D panels insufficient for electrical limits or magnetometer
    confirmation.
components:
- item: Solder lands
  marking: Two banks of four notched contacts
  quantity: 8
  status: unmatched
- item: Motion sensor
  marking: Central QFN, die unknown
  quantity: 1
  status: unmatched
- item: Regulator candidate
  marking: Three pin
  quantity: 1
  status: unmatched
- item: Auxiliary IC
  marking: Six lead
  quantity: 1
  status: unmatched
- item: Passives
  marking: Resistor and capacitor group
  quantity: 1
  status: unmatched
breakout_pcb_width: 21
breakout_pcb_height: 14.5
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: G6 dimension arrows. 141 px over three intervals gives 2.53 mm. G5 aspect and contact positions
  agree with G6. Ignore distorted G4 proportions. Thickness assumed 1.6. No tolerance.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Blue motion sensor carrier with two groups of four castellated pads and a central square sensor.
    Nine-axis operation unverified.
  placement_assumption: Sensor up and VCC upper left.
  matching_notes: Centre on plated holes. Use lands as markers only. Castellations on the edge of each pad.
  unknowns: Check sensor ID, auxiliary bus, rail and interrupt polarity.
interface:
  kind: mixed
  mask: Blue
  orientation: Sensor up and VCC upper left.
  numbering: Local positions in physical order.
  row_order: Down left then down right.
  placement: Sensor up and VCC upper left.
  mounting_note: No dedicated bores visible.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check sensor ID, auxiliary bus, rail and interrupt polarity.
  connectors:
  - ref: J1
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 1.04
    - 3.38
    pads:
    - 1
    signals:
    - VCC
    label_edge: left
  - ref: J2
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 1.04
    - 5.92
    pads:
    - 1
    signals:
    - GND
    label_edge: left
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 1.04
    - 8.46
    pads:
    - 1
    signals:
    - SCL
    label_edge: left
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 1.04
    - 11.0
    pads:
    - 1
    signals:
    - SDA
    label_edge: left
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 19.98
    - 3.38
    pads:
    - 1
    signals:
    - 3V3
    label_edge: right
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 19.98
    - 5.92
    pads:
    - 1
    signals:
    - AUX_DA
    label_edge: right
  - ref: J7
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 19.98
    - 8.46
    pads:
    - 1
    signals:
    - AUX_CL
    label_edge: right
  - ref: J8
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.75
    size_mm:
    - 1.75
    - 1.75
    angle: 0
    direction: 1
    pad1_mm:
    - 19.98
    - 11.0
    pads:
    - 1
    signals:
    - INT1
    label_edge: right
  pin_descriptions:
    VCC: Supply input
    GND: Return
    SCL: Serial clock
    SDA: Serial data
    3V3: Local rail, verify
    AUX_DA: Auxiliary data
    AUX_CL: Auxiliary clock
    INT1: Interrupt output
  survey:
  - - Carrier
    - ZY-MPU9250
  - - Bus
    - I2C
  - - Pitch
    - About 2.54
  - - Compass
    - Unverified
  land_location_note: G6 spans about 34 px across each contact. Marker excludes edge notch and drill.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Sensor
    - charcoal
    - 10.43
    - 7.24
    - 0
    - 3.45
    - 3.45
    - 1
  - - Reg
    - charcoal
    - 7.03
    - 3.73
    - 0
    - 3
    - 1.7
    - 1.1
  - - IC
    - charcoal
    - 14.29
    - 7.08
    - 0
    - 2.1
    - 1.45
    - 1
  - - Passives
    - silver
    - 13.7
    - 11.34
    - 0
    - 3.25
    - 2.95
    - 1
photo_metrology:
  views:
  - image: G6 S84ab6b65150 800 square
    source: Front marked dimension view and G4 rear names.
    option: ZY-MPU9250
    face: front
    straight_on: true
    bounds_px:
    - 200
    - 232
    - 592
    - 502
    error_px: 2
    points_px:
      J1.1:
      - 219
      - 295
      J2.1:
      - 219
      - 342
      J3.1:
      - 219
      - 389
      J4.1:
      - 219
      - 436
      J5.1:
      - 573
      - 295
      J6.1:
      - 573
      - 342
      J7.1:
      - 573
      - 389
      J8.1:
      - 573
      - 436
    size_mm:
    - 21
    - 14.5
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
| Solder lands · Two banks of four notched contacts | unmatched |
| Motion sensor · Central QFN, die unknown | unmatched |
| Regulator candidate · Three pin | unmatched |
| Auxiliary IC · Six lead | unmatched |
| Passives · Resistor and capacitor group | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
