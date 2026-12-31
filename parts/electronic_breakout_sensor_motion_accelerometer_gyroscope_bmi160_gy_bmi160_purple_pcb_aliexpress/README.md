<!-- oomp:readme:start -->
# GY-BMI160 six-axis motion sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/accelerometer_gyroscope/bmi160/gy_bmi160/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006982538047.html)

## Details

[oom.lt/d10369](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress) · BIP39 **speed brave leave cart** · MD5-6 `D10369`

PCB outline · 18 × 13 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: accelerometer_gyroscope
taxonomy_6: bmi160
taxonomy_7: gy_bmi160
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N202
webpage_aliexpress: https://www.aliexpress.com/item/1005006982538047.html
part_number_aliexpress: '1005006982538047'
sources:
  listing: https://www.aliexpress.com/item/1005006982538047.html
title: GY-BMI160 six-axis motion sensor
description: Purple BMI160 carrier with a seven-pad row, a shorter five-pad row and two holes.
variant: Single pictured module
identity_evidence: TENSTAR ROBOT Store single pictured module. G2 underside, G5 BMI160 face and D1 dimensioned
  drawing agree on asymmetric 7+5 rows. Distinct from GY-521 and single accelerometer layouts.
listing_review:
  checked: '2026-12-29'
  item: '1005006982538047'
  store: TENSTAR ROBOT Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 to G6 include loose header strips, axis graphic, BMI160 silk, four 392 resistors and a five-lead package.
    G7 is a shop badge.
  - D2 pin table and circuit include auxiliary bus, interrupts and a regulator. G2 read with seven pads on
    right.
  conflicts:
  - Title 3–5 V, prose 3.2–6 V, D2 table 3.3–6 V and generic regulator specifications conflict. No verified
    limits.
open_questions:
- Confirm chip identity, regulator and pull-up rails, supply limits, board thickness, hole centres and actual
  pad connections.
breakout_pcb_width: 18
breakout_pcb_height: 13
geometry_evidence: D1 component side BMI160 upright. 18 x 13 mm outline, 2.54 mm pitch, rows 10.16 mm apart.
  Two 3 mm bores 13.5 mm apart. No tolerance stated. G5 has matching features. D1 side view 1.6 mm. Bore line
  161 of 238 px below top or 8.8 mm, estimate 8.85. Rounded corner estimate 1.5 mm. Symmetric row insets 1.42
  mm.
observed_interface:
  reference: G2 rear, top to bottom as printed. Reflect before mapping to front.
  left:
  - OCS
  - INT2
  - INT1
  - SCX
  - SDX
  right:
  - VIN
  - 3V3
  - GND
  - SCL
  - SDA
  - CS
  - SA0
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - TENSTAR ROBOT single item. G2 Ha0aa95469be printed order. G5 H444064843e1 component face upside down. D1
    Hd94168d0891 upright BMI160 drawing includes 1.6 mm side view. D2 H38eb395886d0 pin table and circuit.
    Expanded text 2.54 pitch and LDO. Supply claims disagree.
  - Rotate G2 counterclockwise so seven pads are above. Reflect X once for front, placing VIN at upper right
    next to regulator. G5 has three chip capacitors beside regulator where D1 shows generic R artwork. Prefer
    populated photo and circuit for families.
components:
- item: Header
  marking: 7 and 5 position strips supplied loose
  quantity: 2
  status: unmatched
- item: IMU
  marking: BMI160 per seller
  quantity: 1
  status: unmatched
- item: LDO
  marking: D2 ME6211 family, confirm marking
  quantity: 1
  status: unmatched
- item: Resistors
  marking: 392 likely 3.9k
  quantity: 4
  status: unmatched
- item: Capacitors
  marking: Ceramics
  quantity: 4
  status: unmatched
corner_radius_mm: 1.5
thickness_mm: 1.6
mounting_holes:
- - -6.75
  - -2.35
- - 6.75
  - -2.35
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3
electronics:
  function: Purple BMI160 carrier with a seven-pad row, a shorter five-pad row and two holes.
  placement_assumption: BMI160 upright, regulator right and two mounting bores near lower edge.
  matching_notes: D2 P2 is upper J1, P1 lower J2. Four 392 resistors. D2 shows VIN pull-ups, verify actual
    bus levels.
  unknowns: Check input and IO limits, regulator and pull-up rails.
  axis_note: D1 X arrow toward lower edge and Y arrow toward right. Verify sensor frame before use.
interface:
  kind: mixed
  mask: Purple
  orientation: BMI160 upright, regulator right and two mounting bores near lower edge.
  numbering: Local positions in physical order.
  row_order: Both left to right, VIN and OCS at right ends.
  placement: BMI160 upright, regulator right and two mounting bores near lower edge.
  mounting_note: Two 3 mm bores on 13.5 mm centres. Check screw head clearances.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check input and IO limits, regulator and pull-up rails.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_7
    inventory_item: Header
    location_only: true
    location_basis: D1 and G2 mirrored order
    face: front
    pad1_mm:
    - 1.38
    - 1.42
    pitch_mm: 2.54
    marker_mm: 1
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
    signals:
    - SA0
    - CS
    - SDA
    - SCL
    - GND
    - 3V3
    - VIN
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: D1 and G2 mirrored order
    face: front
    pad1_mm:
    - 3.92
    - 11.58
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - SDX
    - SCX
    - INT1
    - INT2
    - OCS
    label_edge: bottom
  pin_descriptions:
    SA0: I2C address or SPI MISO
    CS: SPI select or bus mode
    SDA: I2C data or SPI MOSI
    SCL: I2C or SPI clock
    GND: Ground return
    3V3: Regulated rail, check use
    VIN: Regulator input
    SDX: Auxiliary data
    SCX: Auxiliary clock
    INT1: Interrupt one
    INT2: Interrupt two
    OCS: OIS select per D2
  survey:
  - - Motion
    - Six axes
  - - Bus
    - I2C or SPI
  - - Header
    - 2.54 mm
  - - Auxiliary
    - SCX SDX
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - IMU
    - charcoal
    - 8.25
    - 6.45
    - 0
    - 3.1
    - 2.55
    - 0.85
  - - Regulator
    - charcoal
    - 16.1
    - 5.25
    - 0
    - 3
    - 1.7
    - 1.05
  - - R1
    - charcoal
    - 3.55
    - 5.1
    - 0
    - 0.85
    - 1.65
    - 0.58
  - - R2
    - charcoal
    - 4.9
    - 5.1
    - 0
    - 0.85
    - 1.65
    - 0.58
  - - R3
    - charcoal
    - 7
    - 3.25
    - 0
    - 1.65
    - 0.85
    - 0.58
  - - R4
    - charcoal
    - 9.65
    - 3.25
    - 0
    - 1.65
    - 0.85
    - 0.58
  - - C1
    - amber
    - 11.65
    - 8.98
    - 0
    - 0.85
    - 1.65
    - 0.58
  - - C2
    - amber
    - 11.35
    - 5.12
    - 0
    - 0.85
    - 1.65
    - 0.58
  - - C3
    - amber
    - 12.55
    - 5.12
    - 0
    - 0.85
    - 1.65
    - 0.58
  - - C4
    - amber
    - 13.75
    - 5.12
    - 0
    - 0.85
    - 1.65
    - 0.58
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
| Header · 7 and 5 position strips supplied loose | unmatched |
| IMU · BMI160 per seller | unmatched |
| LDO · D2 ME6211 family, confirm marking | unmatched |
| Resistors · 392 likely 3.9k | unmatched |
| Capacitors · Ceramics | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
