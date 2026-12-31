<!-- oomp:readme:start -->
# GY-61 ADXL335 analogue accelerometer

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

GY-61 ADXL335 with loose five-pin header

Six locations only. No strip, copper or drilled contacts.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/accelerometer/adxl335/gy_61/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008638017597.html)

## Details

[oom.lt/194a61](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress) · BIP39 **bone fantasy eternal air** · MD5-6 `194A61`

PCB outline · 20.48 × 15.06 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: accelerometer
taxonomy_6: adxl335
taxonomy_7: gy_61
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N158
webpage_aliexpress: https://www.aliexpress.com/item/1005008638017597.html
part_number_aliexpress: '1005008638017597'
sources:
  listing: https://www.aliexpress.com/item/1005008638017597.html
title: GY-61 ADXL335 analogue accelerometer
description: Three-axis accelerometer with individual analogue outputs, a separate self-test pad and loose five-pin
  strip.
variant: GY-61 ADXL335 with loose five-pin header
identity_evidence: Single GY-61 module. Gallery 3 chip marked XL 335B, gallery 4 rear GY-61. Five analogue header
  pads and ST distinguish from digital ADXL345 GY-291.
listing_review:
  checked: '2026-12-29'
  item: '1005008638017597'
  store: Jessinie Store
  selected_variant: GY-61 ADXL335 with loose five-pin header
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial browser
    export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 3 front with header right has X arrow down, Y right, Z cross into board, two large holes left. Description
    2 schematic shows 3.3 V regulator and filtered outputs.
  conflicts:
  - Listing says 3 to 5 V, schematic labels VCC_5V and a 3.3 V regulator. Verify low input operation.
observed_interface:
  reference: Gallery 4 rear with holes right and J3 at left, description 2 schematic
  J3_top_to_bottom:
  - VCC
  - X_OUT
  - Y_OUT
  - Z_OUT
  - GND
  J4: ST to ADXL335 pin 2
  output_device_pins:
  - 12
  - 10
  - 8
seller_schematic:
  reference: Description 2, values unverified on pictured board
  output_filter_uF:
    C5: 0.1
    C7: 0.1
    C9: 0.1
  regulator_capacitors_uF:
    C4: 2.2
    C6: 4.7
    C8: 0.1
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S2f7371348e53479f9b0d7026206ab8c59.pdf
  status: Unverified listing link.
open_questions:
- Confirm regulator code and values, PCB, drill, mounting, ST and header geometry and sensor axis origin.
study_review:
  checked: '2026-12-31'
  option: GY-61 ADXL335 with loose five-pin header
  evidence:
  - Jessinie Store. Single GY-61 selection. All four gallery and five description image IDs match the capture. G1
    pairs the two faces, G2 shows a separate header strip. D3 and D4 repeat G3 and G4.
  - 'G3 component face, header at right, package reads XL 335B #1643 625BK. Three-lead part appears 662K. ST left
    of chip. Axis arrows X down, Y right, crossed Z into PCB. G4 GY-61 rear reflected horizontally with VCC remaining
    uppermost.'
  - D2 diagram J3 VCC through GND, J4 ST. Six chip capacitors visible, values unverified. Seller states 3 to 5 V,
    diagram labels VCC_5V and 3.3 V rail. Do not assume regulation at low input.
breakout_pcb_width: 20.48
breakout_pcb_height: 15.06
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: Component face, VCC top right. Connector positions from upper left in mm with Y down. Bores from
  board centre with Y up.
geometry_evidence: G3 primary scale 10.16/253 mm per pixel across five header positions. G4 mirrored reverse independently
  gives 20.52 by 15.08 mm with 10.16/250 scale, largest centre difference 0.173 mm. G3 inner bore spans about 88
  px at y=290 and y=542, G4 about 86 px, hence about 3.5 mm opening with a few tenths uncertainty. Smallest nominal
  web around 0.66 mm. Slight header skew treated as photo error, use centreline X 17.95. Assume 1.6 mm thickness
  and square corners. G3 geometric centre of the package near [389,418] px is not necessarily the sensing origin.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_5_pin
    pitch_mm: 2.54
    basis: G2 separate single straight five-post strip and G3/G4 regular five bare positions. A 2.54 mm row gives
      a roughly 4 mm wide sensor body consistent with the package appearance. Scale is conditional.
    limits: A 2 mm pitch instead of 2.54 would scale every length by 2/2.54. Confirm the 10.16 mm end span, board
      and drills on a sample before fit.
  views:
  - image: G3 component side 800 x 800
    source: Jessinie Store single GY-61, five aligned plated holes and two larger rings. G2 shows loose strip.
    option: GY-61 ADXL335 with loose five-pin header
    face: front
    straight_on: true
    bounds_px:
    - 141
    - 230
    - 651
    - 605
    axis: y
    error_px: 2
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
    - J1.5
    points_px:
      J1.1:
      - 589
      - 291
      J1.2:
      - 588
      - 354
      J1.3:
      - 588
      - 418
      J1.4:
      - 587
      - 481
      J1.5:
      - 587
      - 544
      J2.1:
      - 272
      - 416
      H1:
      - 209
      - 290
      H2:
      - 207
      - 542
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
  - image: G4 GY-61 legend 800 x 800
    source: Jessinie Store single GY-61, five aligned plated holes and two larger rings. G2 shows loose strip.
    option: GY-61 ADXL335 with loose five-pin header
    face: rear
    straight_on: true
    bounds_px:
    - 145
    - 214
    - 650
    - 585
    axis: y
    error_px: 2
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
    - J1.5
    points_px:
      J1.1:
      - 211
      - 273
      J1.2:
      - 210
      - 335
      J1.3:
      - 210
      - 398
      J1.4:
      - 210
      - 460
      J1.5:
      - 209
      - 523
      J2.1:
      - 523
      - 398
      H1:
      - 587
      - 274
      H2:
      - 586
      - 523
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
hole_diameter_mm: 3.5
mounting_holes:
- - -7.51
  - 5.12
- - -7.59
  - -5.0
electronics:
  function: Three-axis analogue acceleration and self-test.
  placement_assumption: G3 component face with loose header omitted. Sensor centred between ST and five-pin row.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_5_pin has 2.54 mm intervals and a
    square first pad unlike the round plated G3 row. Use as a conditional reference only. The regulator candidate
    agrees with the apparent 662K marking, three leads and schematic 3.3 V rail, but does not establish the manufacturer
    or pinout.
  unknowns: Regulation, self-test level, sensitivity, capacitor values, exact packages and mounting clearances.
components:
- item: Accelerometer
  quantity: 1
  marking: 'XL 335B #1643 625BK, ADXL335 per D2'
  status: unmatched
- item: Regulator
  quantity: 1
  marking: Apparent 662K, three leads
  status: candidate
  oomp: electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr
- item: Capacitors
  quantity: 6
  marking: Unmarked tan chips, D2 values unverified
  status: unmatched
- item: Header
  quantity: 1
  marking: Loose five-pin strip
  status: unmatched
- item: Solder lands
  quantity: 1
  marking: ST, bare plated position
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Two holes left, VCC top right.
  numbering: J1 positions correspond to D2 J3. J2 is D2 J4.
  row_order: Right edge top down, then ST.
  placement: Component view. Header supplied loose.
  mounting_note: Two estimated 3.5 mm bores. Check edge web.
  model_note: Six locations only. No strip, copper or drilled contacts.
  pinout_note: Check supply and self-test levels. Pitch provisional.
  land_location_note: G3 ST ring about 38 px across. Drill and plating unknown. Display circle only.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G3 and G4 VCC to GND, five round holes. Conditional pitch, exact copper unknown.
    face: front
    pad1_mm:
    - 17.95
    - 2.45
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC
    - X_OUT
    - Y_OUT
    - Z_OUT
    - GND
    label_edge: right
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 5.26
    - 7.47
    pads:
    - 1
    signals:
    - ST
    label_edge: left
  pin_descriptions:
    VCC: Module supply input
    X_OUT: Analogue X, arrow down
    Y_OUT: Analogue Y, arrow right
    Z_OUT: Analogue Z, into board
    GND: Ground return
    ST: Self-test input, verify level
  survey:
  - - Sensor
    - Analogue X Y Z
  - - Test
    - Separate ST pad
  - - Header
    - Loose five-way
  - - Scale
    - Provisional 2.54 mm
study_geometry:
  contact_relief_mm: 0.04
  basis: G3 approximate component centres and projected bodies. Capacitor numbering for drawing only. Heights and
    marker relief illustrative. No rear components seen.
  boxes:
  - - Sensor
    - charcoal
    - 9.96
    - 7.55
    - 0
    - 4
    - 4
    - 1.45
  - - Regulator
    - charcoal
    - 11.48
    - 2.69
    - 0
    - 1.55
    - 2.95
    - 1.1
  - - Chip1
    - ivory
    - 7.8
    - 1.6
    - 0
    - 2.75
    - 1.1
    - 0.9
  - - Chip2
    - ivory
    - 7.8
    - 3.7
    - 0
    - 2.75
    - 1.1
    - 0.9
  - - Chip3
    - ivory
    - 14.8
    - 1.25
    - 0
    - 2.75
    - 1.1
    - 0.9
  - - Chip4
    - ivory
    - 14.8
    - 5
    - 0
    - 2.75
    - 1.1
    - 0.9
  - - Chip5
    - ivory
    - 14.8
    - 7.55
    - 0
    - 2.75
    - 1.1
    - 0.9
  - - Chip6
    - ivory
    - 14.8
    - 10
    - 0
    - 2.75
    - 1.1
    - 0.9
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
| Accelerometer · XL 335B #1643 625BK, ADXL335 per D2 | unmatched |
| [Regulator · Apparent 662K, three leads](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr) | Candidate — unverified |
| Capacitors · Unmarked tan chips, D2 values unverified | unmatched |
| Header · Loose five-pin strip | unmatched |
| Solder lands · ST, bare plated position | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
