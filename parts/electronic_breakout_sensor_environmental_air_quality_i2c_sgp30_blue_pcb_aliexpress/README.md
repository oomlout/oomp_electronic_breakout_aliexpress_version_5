<!-- oomp:readme:start -->
# SGP30 eCO2 and TVOC module

AI-generated CAD images and instructions. Errors possible.

## Summary

1PC

Four solder centre markers. Rear strip is an estimated envelope only. No copper or drills for contacts.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/air_quality/i2c/sgp30/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008709547410.html)

## Details

[oom.lt/528b35](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress) · BIP39 **family fluid dream idle** · MD5-6 `528B35`

PCB outline · 12 × 12 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: air_quality
taxonomy_6: i2c
taxonomy_7: sgp30
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N155
webpage_aliexpress: https://www.aliexpress.com/item/1005008709547410.html
part_number_aliexpress: '1005008709547410'
sources:
  listing: https://www.aliexpress.com/item/1005008709547410.html
title: SGP30 eCO2 and TVOC module
description: I2C air quality sensor reporting total volatile organic compounds and an equivalent CO2 estimate.
variant: 1PC
identity_evidence: 1PC selected. Gallery 5 to 7 and panel 7 show SGP30 on front, SENSIRION and eCO2 & TVOC on
  rear. Single sensor with four pins and two holes differs from dual ENS160/AHT21.
listing_review:
  checked: '2026-12-29'
  item: '1005008709547410'
  store: CLT IT Store
  selected_variant: 1PC
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Component side has a 103 network and a device marked 65ML. Seller claims a 1.8 V regulator and level conversion.
  conflicts:
  - Panel 4 text 12 x 12 x 1.6 mm conflicts with arrows of 11 x 17 mm including pins. Board appears approximately
    square.
  - Supply given as 3.3 or 5 V in panel 3 versus 1.8 to 5 V in panel 4. Direct CO2 and formaldehyde claims unsupported.
observed_interface:
  reference: Description 7 rotated 180 degrees, SGP30 upright with pins above
  component_side_left_to_right:
  - scl
  - sda
  - gnd
  - vcc
  reverse_left_to_right:
  - vcc
  - gnd
  - sda
  - scl
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S8aae17f3d3d64316acd97168463bbbc04.pdf
  status: Unverified listing link.
open_questions:
- Confirm bare PCB measurements, header orientation and projection, hole locations and size, actual regulator,
  logic and supply compatibility.
study_review:
  checked: '2026-12-31'
  option: 1PC
  evidence:
  - CLT IT Store, Model Number 1PC reselected. G5 zoom shows the 103 array and a four-position header. Seven
    description panels. G5-7 and D3-7 agree with the saved board views.
  - D7 after half turn reads scl sda gnd vcc on the SGP30 face and vcc gnd sda scl on the SENSIRION eCO2 & TVOC
    face. D5-6 show the rear right-angle header projecting beyond the pin edge.
  - Specifications give 3.3V-5V and D3 suggests 3.3 or 5 V. D4 gives 1.8-5 V. Do not infer the acceptable rail,
    logic levels or direct gas measurements from these claims.
breakout_pcb_width: 12
breakout_pcb_height: 12
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -4.71
  - -4.29
- - 4.59
  - -4.23
hole_diameter_mm: 2.1
coordinate_system: SGP30 upright and header at top. Components and contacts from upper left in mm, +Y down.
  Bore offsets from centre, +Y up.
geometry_evidence:
  outline: D4 nominal 12 x 12 x 1.6 mm. Treat thickness as a seller estimate and corners as square per D7. D4
    17 mm arrow includes projecting pins. The 11 mm width would shift the rightmost joint about 0.82 mm left
    and implies 2.37 mm mean pitch. Prefer the nominal square and check on a sample.
  calibration: D7 front scale 12/401 by 12/394 mm per pixel. Rear 12/399 by 12/392. Allow 3 px for edge blur,
    watermark and joint centres. Rear mirrored once after rotation, bore centres agree within 0.06 mm.
  pitch: D7 front solder joints give a 259 px span across three intervals, 7.75 mm with nominal width. Conditional
    OOMP 2.54 mm pitch gives 11.80 x 11.59 mm with about 0.46 mm reading uncertainty. A 2 mm row predicts only
    9.29 mm width. Use the 2.54 mm candidate for placement only. Fit first centre to all four observed joints.
    Verify on a sample.
  bores: D7 front clear openings roughly 70 px horizontally, about 2.1 mm. Rear view suggests slightly larger
    openings. Left web only about 0.24 mm and subject to image and drill uncertainty. Confirm mounting suitability
    before use.
photo_metrology:
  views:
  - image: D7 1000 x 1073 (S7cc0df368ae44c68ab0a577adade88a9m) left, rotated 180 degrees
    source: D4 text specifies 12 x 12 x 1.6 mm, confirmed approximately by the four solder centres.
    option: 1PC
    face: front
    straight_on: true
    rotate_cw: 180
    error_px: 3
    bounds_px:
    - 103
    - 292
    - 504
    - 686
    points_px:
      J1.1:
      - 435
      - 640
      J1.2:
      - 346
      - 640
      J1.3:
      - 261
      - 640
      J1.4:
      - 176
      - 640
      H1:
      - 461
      - 348
      H2:
      - 150
      - 350
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
    size_mm:
    - 12
    - 12
  - image: D7 1000 x 1073 (S7cc0df368ae44c68ab0a577adade88a9m) right, rotated 180 degrees then mirrored
    source: D4 nominal square. Header joint centres concealed on this side.
    option: 1PC
    face: rear
    straight_on: true
    rotate_cw: 180
    error_px: 3
    bounds_px:
    - 525
    - 294
    - 924
    - 686
    size_mm:
    - 12
    - 12
    points_px:
      H1:
      - 569
      - 351
      H2:
      - 879
      - 351
  corroboration:
  - span:
    - J1.1
    - J1.4
    source: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin machine-solder
      footprint, pitch comparison only
    option: 1PC
    independent: false
    mm: 7.62
    error_mm: 0.01
electronics:
  function: I2C air quality sensor for total VOC and estimated equivalent CO2.
  placement_assumption: Component side up with an unobstructed sensor inlet. Right-angle header fitted behind
    the top edge.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin has four
    2.54 mm positions. Its rectangular first pad, 1 mm drills and pin lengths cannot be confirmed from the joints.
    The sensor package and regulator remain unmatched.
  unknowns: Check supply, logic translation, pull-ups, regulator and sensor calibration. No electrical ratings
    verified.
components:
- item: Gas sensor
  marking: SGP30 silk, vented six-lead package
  quantity: 1
  status: unmatched
- item: Regulator candidate
  marking: 65ML, three leads
  quantity: 1
  status: unmatched
- item: Six-lead IC
  marking: Code unreadable, possible level translator
  quantity: 1
  status: unmatched
- item: Resistor array
  marking: '103'
  quantity: 1
  status: unmatched
- item: Chip capacitor
  marking: Tan, no readable value
  quantity: 1
  status: unmatched
- item: Angled header
  marking: Four rear posts, solder joints on front
  quantity: 1
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: SGP30 upright, pins above.
  numbering: Local 1 to 4 from left.
  row_order: scl to vcc, front view.
  placement: Rear right-angle header projects upward.
  mounting_note: Two estimated bores near lower corners. Verify narrow edge webs.
  model_note: Four solder centre markers. Rear strip is an estimated envelope only. No copper or drills for
    contacts.
  pinout_note: Verify supply and I2C levels before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Angled header
    location_only: true
    location_basis: D7 front solder centres. D5 and D6 show bent pins on rear. Exact footprint unverified.
    face: front
    pad1_mm:
    - 2.16
    - 1.4
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - SCL
    - SDA
    - GND
    - VCC
    label_edge: top
  pin_descriptions:
    SCL: I2C serial clock
    SDA: I2C serial data
    GND: Ground return
    VCC: Supply input, verify rail
  pin_names:
    SCL: scl
    SDA: sda
    GND: gnd
    VCC: vcc
  survey:
  - - Air
    - Keep inlet clear
  - - Output
    - eCO2 and TVOC
  - - Header
    - Rear, four bent pins
  - - Scope
    - Locations only
study_geometry:
  contact_relief_mm: 0.04
  basis: D7 component positions. D5-7 rear strip and pins project about 6 mm beyond the board in D7 vs about
    5 mm inferred from D4. Use 6 mm for study. Body heights, pin sections and marker relief are illustrative.
    Confirm clearance.
  boxes:
  - - Sensor
    - graphite
    - 5.87
    - 8.65
    - 0
    - 2.6
    - 2.7
    - 1
  - - Regulator
    - charcoal
    - 10.02
    - 7.7
    - 0
    - 1.65
    - 3
    - 1.15
  - - Logic
    - charcoal
    - 1.52
    - 6.65
    - 0
    - 2.05
    - 1.4
    - 1
  - - Array
    - charcoal
    - 4.86
    - 4.8
    - 0
    - 3.3
    - 1.45
    - 0.65
  - - Capacitor
    - ivory
    - 9.46
    - 5.17
    - 0
    - 2.45
    - 1.1
    - 1
  - - RearStrip
    - charcoal
    - 5.97
    - 1.02
    - -4.1
    - 10.16
    - 2.5
    - 2.5
  - - Post1
    - silver
    - 2.16
    - -3.115
    - -3.2
    - 0.64
    - 5.77
    - 0.64
  - - Post2
    - silver
    - 4.7
    - -3.115
    - -3.2
    - 0.64
    - 5.77
    - 0.64
  - - Post3
    - silver
    - 7.24
    - -3.115
    - -3.2
    - 0.64
    - 5.77
    - 0.64
  - - Post4
    - silver
    - 9.78
    - -3.115
    - -3.2
    - 0.64
    - 5.77
    - 0.64
  cylinders:
  - - Inlet
    - silver
    - 5.87
    - 8.65
    - 1
    - 0.52
    - 0.03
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
| Gas sensor · SGP30 silk, vented six-lead package | unmatched |
| Regulator candidate · 65ML, three leads | unmatched |
| Six-lead IC · Code unreadable, possible level translator | unmatched |
| Resistor array · 103 | unmatched |
| Chip capacitor · Tan, no readable value | unmatched |
| Angled header · Four rear posts, solder joints on front | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
