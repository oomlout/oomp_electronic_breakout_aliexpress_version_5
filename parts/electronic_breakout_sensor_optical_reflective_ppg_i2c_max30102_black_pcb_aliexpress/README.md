<!-- oomp:readme:start -->
# MAX30102 reflective optical sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

Single MAX30102 black module

Bare board and position markers only. Verify header and optical clearance.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/optical/reflective_ppg/i2c/max30102/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010646216333.html)

## Details

[oom.lt/1272dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress) · BIP39 **bar notice enlist eternal** · MD5-6 `1272DD`

PCB outline · 20 × 15 mm<br>
[Part folder](./) · `electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: optical
taxonomy_5: reflective_ppg
taxonomy_6: i2c
taxonomy_7: max30102
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N164
webpage_aliexpress: https://www.aliexpress.com/item/1005010646216333.html
part_number_aliexpress: '1005010646216333'
sources:
  listing: https://www.aliexpress.com/item/1005010646216333.html
title: MAX30102 reflective optical sensor
description: Reflective optical waveform breakout for educational use with a central optical package and two rows
  of four pads.
variant: Single MAX30102 black module
identity_evidence: Only item, MAX30102 in title and pin descriptions. Galleries 2 to 4 show black PCB with pulse
  legend, two long slots and castellated edges. Distinct from gesture and interrupter sensors.
listing_review:
  checked: '2026-12-29'
  item: '1005010646216333'
  store: Three Whales IC Store
  selected_variant: Single MAX30102 black module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial browser
    export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Four small round holes in addition to slots. Gallery 3 shows fitted headers, gallery 4 bare pads. Seller describes
    red and infrared emitters, I2C SDA/SCL and interrupt.
  - RD and IRD described as LED return nodes normally left disconnected, GND on each row. Back has 1V8 and 3V3 by
    bus pull-up selector.
  conflicts:
  - Seller voltage statements conflict including 18V and 50V in prose. Do not use as electrical ratings. Slot claim
    0.5 x 8.5 mm needs physical confirmation.
breakout_pcb_width: 20
breakout_pcb_height: 15
geometry_evidence:
  outline: Description image 5, 20 mm along header rows, 15 mm parallel to slots. Tolerance unspecified. D3 and
    D9 straight edge fits independently reproduce seller 8.5 mm slot length within 0.14 mm. Allow 0.45 mm from blurred
    ends and edge fit, 3 px per pick. Thickness 1 mm assumed. Corner arcs roughly 1.8 mm from photo tangencies.
  cutouts: Seller 0.5 x 8.5 mm slots, centred approximately 1.4 mm from sides in D3. Apparent width near 0.7 mm
    may include plating. Round bores span about 26 px in D3, estimated 1.4 mm, no fastener claim. Approximate 1
    mm wide edge scallops at projected contact centres. Verify notch radii, plating and electrical continuity.
  contacts: D3 pitch means 2.54 and 2.56 mm, D9 about 2.63 on both. Prefer D3 for alignment, nominal 2.54. D3 selector
    intervals 0.87 and 0.76 mm. Mirroring places selector by left resistor bank, consistent with small via near
    D9 [230,257] and D3 [433,296]. Confirm face registration before wiring.
observed_interface:
  reference: Gallery 2 rear face with heart upright, left to right
  upper:
  - GND
  - RD
  - IRD
  - INT
  lower:
  - VIN
  - SDA
  - SCL
  - GND
open_questions:
- Verify power and level paths, chip identity, header fit and spacing, PCB thickness, radii, holes, slots and optical
  clearance.
study_review:
  checked: '2026-12-31'
  option: Single MAX30102 black module
  evidence:
  - Three Whales IC Store, single MAX30102. Visible review confirmed G2 markings and image identity for three distinct
    gallery and five useful description views. Generic specification and contradictory voltage prose cannot establish
    input limits.
  - G2 and D3 pulse upright show GND RD IRD INT above VIN SDA SCL GND and a three-land selector beside 1V8 and 3V3.
    D5 gives dimensions and D9 shows the bare header option. D1 loose and G3 fitted headers are excluded from the
    envelope.
thickness_mm: 1.0
corner_radius_mm: 0
mounting_holes: []
hole_diameter_mm: 1.4
coordinate_system: Sensor face, three-pin device left as D9. Millimetres from top left with Y down. Reflect upright
  rear across X coordinates only.
photo_metrology:
  views:
  - face: rear
    image: D3 642 x 656 rear, pulse upright
    option: Single MAX30102 black module
    source: D5 dimension arrows, seller slot length as held-out check.
    error_px: 3
    plane:
      mm:
      - - 0
        - 0
      - - 20
        - 0
      - - 20
        - 15
      - - 0
        - 15
      edge_samples_px:
        top:
        - - 165
          - 208
        - - 206
          - 208
        - - 319
          - 209
        - - 437
          - 209
        - - 463
          - 209
        right:
        - - 500
          - 245
        - - 502
          - 334
        - - 505
          - 430
        bottom:
        - - 168
          - 465
        - - 212
          - 465
        - - 310
          - 466
        - - 415
          - 466
        - - 467
          - 466
        left:
        - - 125
          - 242
        - - 125
          - 338
        - - 127
          - 432
      check_span_px:
      - - 153
        - 264
      - - 154
        - 410
      check_span_mm: 8.5
      max_error_mm: 0.45
    points_px:
      C3:
      - 423
      - 237
      C4:
      - 199
      - 236
      C5:
      - 201
      - 437
      C6:
      - 429
      - 439
      J1.1:
      - 383
      - 252
      J1.2:
      - 335
      - 252
      J1.3:
      - 287
      - 252
      J1.4:
      - 240
      - 252
      J2.1:
      - 387
      - 422
      J2.2:
      - 338
      - 422
      J2.3:
      - 290
      - 422
      J2.4:
      - 242
      - 422
      J3.1:
      - 442
      - 362
      J3.2:
      - 442
      - 377
      J3.3:
      - 442
      - 390
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
      J2:
        axis: x
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
      J3:
        axis: y
        points:
        - J3.1
        - J3.2
        - J3.3
  - face: front
    image: D9 640 x 699, 6S K5 device left
    option: Single MAX30102 black module
    source: D5 dimension arrows, seller slot length as held-out check.
    error_px: 3
    plane:
      mm:
      - - 0
        - 0
      - - 20
        - 0
      - - 20
        - 15
      - - 0
        - 15
      edge_samples_px:
        top:
        - - 165
          - 183
        - - 206
          - 183
        - - 320
          - 183
        - - 437
          - 182
        - - 484
          - 181
        right:
        - - 537
          - 213
        - - 548
          - 319
        - - 558
          - 428
        bottom:
        - - 161
          - 462
        - - 210
          - 461
        - - 310
          - 461
        - - 417
          - 461
        - - 508
          - 461
        left:
        - - 113
          - 215
        - - 109
          - 322
        - - 106
          - 425
      check_span_px:
      - - 135
        - 240
      - - 131
        - 400
      check_span_mm: 8.5
      max_error_mm: 0.45
    points_px:
      C3:
      - 191
      - 209
      C4:
      - 454
      - 208
      C5:
      - 470
      - 427
      C6:
      - 189
      - 429
      J1.1:
      - 238
      - 226
      J1.2:
      - 294
      - 226
      J1.3:
      - 350
      - 226
      J1.4:
      - 406
      - 226
      J2.1:
      - 239
      - 412
      J2.2:
      - 299
      - 412
      J2.3:
      - 358
      - 412
      J2.4:
      - 417
      - 412
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
      J2:
        axis: x
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
breakout_outline:
  outer:
  - - 1.8
    - 0
  - - 5.69
    - 0
  - via:
    - 6.19
    - 0.5
    to:
    - 6.69
    - 0
  - - 8.23
    - 0
  - via:
    - 8.73
    - 0.5
    to:
    - 9.23
    - 0
  - - 10.77
    - 0
  - via:
    - 11.27
    - 0.5
    to:
    - 11.77
    - 0
  - - 13.31
    - 0
  - via:
    - 13.81
    - 0.5
    to:
    - 14.31
    - 0
  - - 18.2
    - 0
  - via:
    - 19.472792
    - 0.527208
    to:
    - 20
    - 1.8
  - - 20
    - 13.2
  - via:
    - 19.472792
    - 14.472792
    to:
    - 18.2
    - 15
  - - 14.31
    - 15
  - via:
    - 13.81
    - 14.5
    to:
    - 13.31
    - 15
  - - 11.77
    - 15
  - via:
    - 11.27
    - 14.5
    to:
    - 10.77
    - 15
  - - 9.23
    - 15
  - via:
    - 8.73
    - 14.5
    to:
    - 8.23
    - 15
  - - 6.69
    - 15
  - via:
    - 6.19
    - 14.5
    to:
    - 5.69
    - 15
  - - 1.8
    - 15
  - via:
    - 0.527208
    - 14.472792
    to:
    - 0
    - 13.2
  - - 0
    - 1.8
  - via:
    - 0.527208
    - 0.527208
    to:
    - 1.8
    - 0
  cutouts:
  - - - 1.15
      - 3.5
    - via:
      - 1.4
      - 3.25
      to:
      - 1.65
      - 3.5
    - - 1.65
      - 11.5
    - via:
      - 1.4
      - 11.75
      to:
      - 1.15
      - 11.5
  - - - 18.35
      - 3.5
    - via:
      - 18.6
      - 3.25
      to:
      - 18.85
      - 3.5
    - - 18.85
      - 11.5
    - via:
      - 18.6
      - 11.75
      to:
      - 18.35
      - 11.5
  - center:
    - 4
    - 1.6
    diameter: 1.4
  - center:
    - 16
    - 1.6
    diameter: 1.4
  - center:
    - 16
    - 13.4
    diameter: 1.4
  - center:
    - 4
    - 13.4
    diameter: 1.4
electronics:
  function: Educational reflective optical waveform sensor with red and infrared emitters, I2C and interrupt.
  placement_assumption: Bare board. Sensor window faces up.
  matching_notes: No verified optical package identity or land pattern. Standard four-way 2.54 mm headers appear
    plausible by pitch but drill, post and housing dimensions unknown. Side devices by lead count only.
  unknowns: Verify actual supply, pull-up and LED circuits, selector default, component markings and optical standoff.
components:
- item: Optical package
  quantity: 1
  marking: MAX30102 per listing, exact silicon unverified
  status: unmatched
- item: Three-pin device
  quantity: 1
  marking: Appears 6SK5, possible regulator
  status: unmatched
- item: Six-pin device
  quantity: 1
  marking: Indistinct
  status: unmatched
- item: Chip resistors
  quantity: 3
  marking: Marking unclear
  status: unmatched
- item: Capacitor-like chips
  quantity: 7
  marking: Unmarked
  status: unmatched
- item: Small chip
  quantity: 1
  marking: Unclear
  status: unmatched
- item: Header sites
  quantity: 2
  marking: Four positions with adjacent scallops
  status: unmatched
- item: Selector
  quantity: 1
  marking: 1V8 and 3V3
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: D9 sensor up, three-pin device left.
  numbering: Across each row from left. Selector top down in same projected view.
  row_order: Upper, lower, rear selector.
  placement: D3 rear with X reflected, checked to D9.
  mounting_note: Two slots and four small bores as cutouts. Fixing use unknown.
  model_note: Bare board and position markers only. Verify header and optical clearance.
  pinout_note: Check supply limits, selector, ground and edge continuity before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header sites
    location_only: true
    location_basis: D3 joint centres with D9 front check. No verified drill or copper.
    face: front
    pad1_mm:
    - 6.19
    - 2.53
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
    - INT
    - IRD
    - RD
    - GND1
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header sites
    location_only: true
    location_basis: D3 joint centres with D9 front check. No verified drill or copper.
    face: front
    pad1_mm:
    - 6.19
    - 12.47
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
    - GND2
    - SCL
    - SDA
    - VIN
    label_edge: bottom
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Selector
    location_only: true
    location_basis: D3 rear selector centres, bridge state unknown.
    face: rear
    pad1_mm:
    - 3.25
    - 8.97
    pitch_mm: 0.81
    marker_mm: 0.47
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - V18
    - SEL
    - V33
    label_edge: left
  pin_names:
    GND1: GND
    GND2: GND
    V18: 1V8
    V33: 3V3
  pin_descriptions:
    INT: Sensor interrupt output
    IRD: Infrared LED return, usually open
    RD: Red LED return, usually open
    GND1: Upper ground contact
    GND2: Lower ground contact
    SCL: I2C clock
    SDA: I2C data
    VIN: Supply input, limits unverified
    V18: Pull-up selector 1V8 side
    SEL: Selector centre, state unknown
    V33: Pull-up selector 3V3 side
  survey:
  - - Sensor
    - MAX30102 per listing
  - - Interface
    - I2C and interrupt
  - - Option
    - Bare apertures
  - - Limits
    - Supply unverified
study_geometry:
  basis: D9 approximate plan envelopes with three-pin body left of optical module, six-pin right, capacitor bank
    upper right, resistor bank lower left. Heights, window, packages and marker relief illustrative.
  contact_relief_mm: 0.04
  boxes:
  - - Sensor
    - charcoal
    - 9.9
    - 7.45
    - 0
    - 3.55
    - 5.8
    - 1.5
  - - Window
    - graphite
    - 9.9
    - 7.95
    - 1.5
    - 1.7
    - 2.4
    - 0.08
  - - ThreePin
    - charcoal
    - 4.0
    - 5.8
    - 0
    - 2.9
    - 1.45
    - 1.1
  - - SixPin
    - charcoal
    - 15.65
    - 8.7
    - 0
    - 3.0
    - 1.55
    - 1.1
  - - Chip
    - graphite
    - 2.8
    - 9.9
    - 0
    - 0.55
    - 1
    - 0.5
  - - C1
    - ivory
    - 3.55
    - 3.9
    - 0
    - 1.6
    - 0.8
    - 0.75
  - - C2
    - ivory
    - 6.6
    - 6
    - 0
    - 0.8
    - 1.6
    - 0.75
  - - C3
    - ivory
    - 13.0
    - 8.95
    - 0
    - 0.8
    - 1.6
    - 0.75
  - - C4
    - ivory
    - 12.7
    - 5.65
    - 0
    - 0.8
    - 1.6
    - 0.75
  - - C5
    - ivory
    - 14.05
    - 5.65
    - 0
    - 0.8
    - 1.6
    - 0.75
  - - C6
    - ivory
    - 15.35
    - 5.65
    - 0
    - 0.8
    - 1.6
    - 0.75
  - - C7
    - ivory
    - 16.65
    - 5.65
    - 0
    - 0.8
    - 1.6
    - 0.75
  - - R1
    - graphite
    - 4.3
    - 9.7
    - 0
    - 0.8
    - 1.6
    - 0.5
  - - R2
    - graphite
    - 5.6
    - 9.7
    - 0
    - 0.8
    - 1.6
    - 0.5
  - - R3
    - graphite
    - 6.95
    - 9.7
    - 0
    - 0.8
    - 1.6
    - 0.5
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
| Optical package · MAX30102 per listing, exact silicon unverified | unmatched |
| Three-pin device · Appears 6SK5, possible regulator | unmatched |
| Six-pin device · Indistinct | unmatched |
| Chip resistors · Marking unclear | unmatched |
| Capacitor-like chips · Unmarked | unmatched |
| Small chip · Unclear | unmatched |
| Header sites · Four positions with adjacent scallops | unmatched |
| Selector · 1V8 and 3V3 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
