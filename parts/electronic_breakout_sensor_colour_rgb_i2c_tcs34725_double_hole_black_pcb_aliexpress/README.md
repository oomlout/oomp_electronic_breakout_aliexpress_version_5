<!-- oomp:readme:start -->
# TCS34725 colour sensor double-hole module

AI-generated CAD images and instructions. Errors possible.

## Summary

Black Double Hole

Seven markers and approximate bodies. Loose strips omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/colour/rgb/i2c/tcs34725/double_hole/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007729008989.html)

## Details

[oom.lt/5fb681](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress) · BIP39 **garden reduce lawn trigger** · MD5-6 `5FB681`

PCB outline · 30.65 × 10.56 mm<br>
[Part folder](./) · `electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: colour
taxonomy_5: rgb
taxonomy_6: i2c
taxonomy_7: tcs34725
taxonomy_8: double_hole
taxonomy_9: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 100
webpage_aliexpress: https://www.aliexpress.com/item/1005007729008989.html
part_number_aliexpress: '1005007729008989'
sources:
  listing: https://www.aliexpress.com/item/1005007729008989.html
title: TCS34725 colour sensor double-hole module
description: Black rectangular colour sensor module with two mounting ears and illumination
  LEDs.
variant: Black Double Hole
identity_evidence: Seller title identifies TCS34725; selected Black Double Hole image
  shows rectangular LED-equipped board marked TCS3472.
listing_review:
  checked: '2026-12-22'
  item: '1005007729008989'
  store: Shenzhen BaoXin Electronic Store Store
  selected_variant: Black Double Hole
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Black rectangular board has two mounting ears, two LEDs flanking sensor and a
    seven-position connection row.
  - Board silkscreen says TCS3472 Colour Sensor; seller title specifies TCS34725.
  - Selected Black Double Hole photo labels seven loose-header positions VIN GND 3V3
    SCL SDA INT LED; the outline has two protruding round mounting ears.
  conflicts: []
open_questions:
- Verify exact IC marking, sensor and LED height, hole spacing, PCB dimensions and
  pin signals.
- Verify the estimated ear profiles and hole centres against the delivered PCB.
recovery_attempts:
  - checked: '2026-12-23'
    option: Black Double Hole
    images: 'Exact configured listing selected option image.'
    observations: 'Central black sensor body has two projecting round mounting ears and a seven-position row labelled VIN GND 3V3 SCL SDA INT LED; two loose yellow headers are pictured separately. Two LEDs flank the sensor.'
    limits: 'The drawing does not specify a metric ear-to-ear span, body size, bore diameter or contact pitch, and the loose headers are not an independently stated reference.'
    needed: 'Measured central PCB and both ear profiles, bore centres and diameters, seven contact centres and sensor/LED envelope.'
study_review:
  checked: '2026-12-27'
  option: Black Double Hole
  evidence: >-
    Shenzhen BaoXin Electronic Store Store 1005007729008989. Changed
    Purple Square to Black Double Hole and confirmed selection. Gallery
    1 and 2 compare three fronts and backs. Gallery 3 compares both black
    versions. Gallery 4 and 8 black square, 6 and 7 purple square excluded.
    Gallery 5 shows rear components. Selected gallery 9 has VIN through
    LED at bottom, two lights, TCS3472 Colour Sensor lettering and two
    loose yellow seven-way strips. Seller title and model say TCS34725.
    Description 1 compares black versions and describes TCS3472XFN,
    3.3 V or 5 V VIN, I2C 0x29, UNO A5 clock and A4 data, STM32
    example and FAQ. Seller shows a square schematic and describes an
    extra parallel LED for the two-hole board. Purple description separate.
    Both description panels inspected live but unavailable in asset export.
    No manual seen. Ignore conflicting analog, temperature sensor, voltage
    regulator and placeholder 1 specifications.
  uncertainty: >-
    Verify IC, bus levels, address, supply, LED control, 3V3 direction,
    pin pitch and drill sizes, height on both faces and screw clearance.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005007729008989.html
  option: Black Double Hole
  question: Does another drawing resolve the unclear full span of the two ears?
  sources:
  - url: https://www.adeept.com/3xtcs34725-color-sensor_p0393.html
    status: candidate
    match: Black ears, VIN through LED and two lights flanking the sensor.
    finding: Double-hole size 30.3 by 11.2 mm with no endpoints.
    use: Comparison only.
  - url: https://www.daraz.com.bd/products/2x-tcs34725-color-sensor-tcs3472-rgb-sensor-recognition-module-rgb-development-board-iic-for-stm32double-hole-i528065597.html
    status: conflict
    match: Same family and two-hole description. Exact revision unclear.
    finding: 31.3 by 11 mm differs from Adeept. No dimension endpoints.
    use: Do not correct the primary dimension by moving a decimal.
  - url: https://www.beemong.com/product/tcs34725-color-recognition-sensor-bright-light-sensing-module-rgb-iic-supports-uno-stm32-double-hole-version
    status: candidate
    match: Same front lettering, seven labels, lights, ears and sensor.
    finding: Perspective view shows a similar outline without a scale.
    use: Visual comparison only.
  next_check: Measure the selected carrier across both ears and compare hole spacing and thickness.
breakout_pcb_width: 30.65
breakout_pcb_height: 10.56
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer:
  - [5.36,0]
  - [25.25,0]
  - [25.25,2.02]
  - {via: [25.382,2.338], to: [25.70,2.47]}
  - [27.80,2.47]
  - {via: [30.65,5.32], to: [27.80,8.17]}
  - [25.70,8.17]
  - {via: [25.382,8.302], to: [25.25,8.62]}
  - [25.25,10.56]
  - [5.36,10.56]
  - [5.36,8.62]
  - {via: [5.228,8.302], to: [4.91,8.17]}
  - [2.85,8.17]
  - {via: [0,5.32], to: [2.85,2.47]}
  - [4.91,2.47]
  - {via: [5.228,2.338], to: [5.36,2.02]}
mounting_holes: [[-12.535,-0.03],[12.465,-0.03]]
hole_diameter_mm: 3.04
coordinate_system: Sensor up and lettering readable. Millimetres right and down from top left of bounds, mounting centres right and up from centre.
geometry_evidence:
  scale: >-
    Description 1 right-hand two-ear drawing in 1253 by 706 viewport.
    25.0 mm arrow on hole centres from x382 to 621 at y334. Overall
    label appears 3.13MM and is inconsistent. Bore callout unclear.
    Exclude left square dimensions. Scale selected front by 25 mm
    across 550.5 px. Three pixel reading allowance gives about 0.62
    and 0.40 mm size uncertainty excluding optical and seller errors.
    Stack assumed 1.6 mm. Material and tolerances unknown.
  check: >-
    Shoulder width 19.89 versus 20.4 mm on drawing. Below bore line
    5.25 versus apparent 5.6 mm. Retain photo estimates for the complete
    contour, including roughly 10 px shoulder blends and 125.5 px ear
    diameters. Rear rotated and reflected, scaled to estimated bounds,
    confirms all nine centres within 0.06 mm but cannot prove scale.
  contacts: >-
    Gallery 9 row span 15.01 mm versus nominal header 15.24 mm.
    Rear span about 14.96. Model seven positions at 2.50 mm pitch.
    No fitted connector, land geometry or contact drill claimed.
  holes: >-
    Both inner widths about 67 px. Outer side webs about 1.27
    and 1.34 mm. Check ear radius, plating and screw head clearance.
  clearance: >-
    Lights about 50 by 65 px and central sensor about 50 px square
    including leads. Reverse has four dark packages and about ten
    passives. Keep both faces and the sensor light path clear.
photo_metrology:
  views:
  - image: Gallery 9 at 800 square
    option: Black Double Hole
    source: Seller two-ear arrow between hole centres. Exclude both loose headers.
    face: front
    straight_on: true
    axis: x
    span_mm: 25
    reference_px: [[128.5,391],[679,391]]
    bounds_px: [67,274,742,506.5]
    error_px: 3
    points_px:
      H1: [128.5,391]
      H2: [679,391]
      H1a: [95,391]
      H1b: [162,391]
      H2a: [645.5,391]
      H2b: [712.5,391]
      J1.1: [238.5,478]
      J1.2: [293.5,478]
      J1.3: [348.5,478]
      J1.4: [403.5,478]
      J1.5: [458.5,478]
      J1.6: [513.5,478]
      J1.7: [569,478]
      ShoulderL: [185,274]
      ShoulderR: [623,274]
      EarLT: [128.5,328.5]
      EarLB: [128.5,454]
      EarRT: [679,328.5]
      EarRB: [679,454]
      LightL: [321,381]
      Sensor: [404,382]
      LightR: [486,381]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7]}
  - image: Gallery 5 reverse at 220 square
    option: Black Double Hole
    source: Scale to selected view to check row registration. Rotate then mirror X.
    face: rear
    straight_on: true
    rotate_cw: 180
    size_mm: [30.65,10.56]
    bounds_px: [16.5,74.5,206.5,140]
    error_px: 2
    points_px:
      H1: [33.5,107]
      H2: [189,107]
      J1.1: [64.75,82.5]
      J1.2: [80.25,82.5]
      J1.3: [95.75,82.5]
      J1.4: [111.25,82.5]
      J1.5: [126.75,82.5]
      J1.6: [142,82.5]
      J1.7: [157.5,82.5]
      IC: [67,116]
      Q1: [108,122]
      Q2: [132,106]
      Q3: [157,106]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7]}
electronics:
  function: RGB sensor with two illuminators. Confirm fitted IC and I2C wiring.
  placement_assumption: Sensor up, row below. Rear components below laminate.
  matching_notes: >-
    OOMP straight seven-way standard and long candidates have 2.54 mm
    symbols, footprints and models. Check pitch and tail length. Loose
    strips do not establish fit or bend. No local TCS3472 match.
  unknowns: Exact sensor suffix, ratings, direction of 3V3, LED control and reverse circuit.
components:
- {item: Header holes, quantity: 7, marking: VIN through LED, status: unmatched}
- {item: Loose strips, quantity: 2, marking: Seven yellow positions each, status: unmatched}
- {item: Straight candidate, marking: Check pitch, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin}
- {item: Long candidate, marking: Check reach, status: candidate, oomp: electronic_connector_header_long_2_54_mm_pitch_through_hole_7_pin}
- {item: Colour sensor, quantity: 1, marking: TCS3472 board text, status: unmatched}
- {item: Illumination LEDs, quantity: 2, marking: Either side of sensor, status: unmatched}
- {item: Rear devices, quantity: 4, marking: One multi-lead and three smaller packages, status: unmatched}
- {item: Rear passives, marking: About ten unidentified parts, status: unmatched}
interface:
  kind: mixed
  mask: Black
  orientation: Sensor facing up with lettering readable and holes below.
  numbering: Left to right on the unpopulated row.
  row_order: VIN GND 3V3 SCL SDA INT LED.
  placement: Front rings checked against rear solder openings.
  mounting_note: Two estimated bores on projecting ears. Check screw clearance.
  model_note: Seven markers and approximate bodies. Loose strips omitted.
  pinout_note: Check 3V3 and LED before use. Leave both lights clear.
  survey:
  - [Sensor, Between two lights.]
  - [Row, VIN left and LED right.]
  - [Rear, Check parts below PCB.]
  - [Check, Pitch and bore size.]
  pin_descriptions:
    VIN: Supply input. Verify voltage.
    GND: Supply and signal return.
    3V3: 3.3 V rail. Check direction.
    SCL: I2C clock input.
    SDA: I2C data line.
    INT: Interrupt output.
    LED: Light control. Check level.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_7, inventory_item: Header holes, location_only: true, face: front, location_basis: Gallery 9 unpopulated row., pad1_mm: [7.79,9.26], pitch_mm: 2.5, marker_mm: 1.1, angle: 90, direction: 1, pads: [1,2,3,4,5,6,7], signals: [VIN,GND,3V3,SCL,SDA,INT,LED], label_edge: bottom}
study_geometry:
  basis: >-
    Gallery 9 light and sensor envelopes. Gallery 5 reverse packages
    with guessed heights. Passive groups omitted. No loose strips fitted.
  contact_relief_mm: 0.05
  boxes:
  - [LeftLED, ivory, 11.53, 4.86, 0, 2.25, 2.95, 1.1]
  - [RightLED, ivory, 19.03, 4.86, 0, 2.25, 2.95, 1.1]
  - [Sensor, charcoal, 15.30, 4.90, 0, 2.25, 2.25, 1]
  - [Window, amber, 15.30, 4.90, 1, 1, 1.5, 0.05]
  - [RearIC, graphite, 8.15, 3.87, -2.7, 1.55, 2.9, 1.1]
  - [Rear1, charcoal, 14.76, 2.90, -2.6, 2.9, 1.5, 1]
  - [Rear2, charcoal, 18.63, 5.48, -2.6, 2.9, 1.5, 1]
  - [Rear3, charcoal, 22.66, 5.48, -2.6, 1.5, 2.9, 1]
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
| Header holes · VIN through LED | unmatched |
| Loose strips · Seven yellow positions each | unmatched |
| [Straight candidate · Check pitch](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| [Long candidate · Check reach](https://oom.lt/electronic_connector_header_long_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| Colour sensor · TCS3472 board text | unmatched |
| Illumination LEDs · Either side of sensor | unmatched |
| Rear devices · One multi-lead and three smaller packages | unmatched |
| Rear passives · About ten unidentified parts | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
