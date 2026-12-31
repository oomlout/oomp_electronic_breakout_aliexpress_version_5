<!-- oomp:readme:start -->
# AMG8833 8 × 8 infrared array

AI-generated CAD images and instructions. Errors possible.

## Summary

Single AMG8833 8x8 sensor with separate six-pin strip

Drawing only. Copper, drills and strip fit unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/temperature/thermal_array/amg8833/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006574741252.html)

## Details

[oom.lt/b95f93](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress) · BIP39 **rich wish search grain** · MD5-6 `B95F93`

PCB outline · 18 × 18 mm<br>
[Part folder](./) · `electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: temperature
taxonomy_5: thermal_array
taxonomy_6: amg8833
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N156
webpage_aliexpress: https://www.aliexpress.com/item/1005006574741252.html
part_number_aliexpress: '1005006574741252'
sources:
  listing: https://www.aliexpress.com/item/1005006574741252.html
title: AMG8833 8 × 8 infrared array
description: Square blue thermal sensor carrier with interrupt and address pads, two fixing holes and a loose
  six-pin strip.
variant: Single AMG8833 8x8 sensor with separate six-pin strip
identity_evidence: Single listing and description specify AMG8833. Gallery 2 can reads P and 33, gallery 7 has
  ink by AMG8833. Distinct from black MLX90640 board.
listing_review:
  checked: '2026-12-29'
  item: '1005006574741252'
  store: Your Cee
  selected_variant: Single AMG8833 8x8 sensor with separate six-pin strip
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller specifies I2C, 64 readings, up to 10 Hz, 0 to 80 °C, ±2.5 °C and 3 to 5 V board supply.
  - Gallery 3 front has chamfer at AD0 corner. Gallery 6 shows regulator-side parts.
  conflicts:
  - Shared board silk names AMG8831 and AMG8833. Gallery 3 boxes blank. Use marked example for model identity.
breakout_pcb_width: 18
breakout_pcb_height: 18
geometry_evidence: G4 arrows 18 mm on both axes. G3 face 305 x 313 px with roughly 2.5 px edge and centre uncertainty.
  Scale axes independently. Six-hole span 229 px gives 13.17 mm, 0.47 longer than a 2.54 header across five gaps.
  G6 shows the same arrangement. G3 clear openings about 49 px, radius corners about 39 px except 26 px AD0 chamfer.
  Custom profile contains all corner estimates. Thickness 1.6 mm and custom corner geometry are study assumptions.
  Verify on sample.
observed_interface:
  reference: Gallery 3 component side, left edge top down
  pins: &id001
  - VIN
  - GND
  - SCL
  - SDA
  - INT
  - AD0
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sb38507b1452d4752b2a30739bbd975baB.pdf
  status: Unverified listing link.
open_questions:
- Confirm sensor body and aperture offset, chamfer and radii, thickness, hole centres and drill sizes, header
  pitch and address selection.
study_review:
  checked: '2026-12-31'
  option: Single AMG8833 8x8 sensor with separate six-pin strip
  evidence:
  - Your Cee, single AMG8833 plus separate strip. Live G2-7 IDs match registration. G2 shows six holes and P/33
    can, G7 identifies AMG8833 on shared AMG8831/33 silk. G4 repeated in description 2. Specifications list 3
    to 5 V, description I2C and 64 readings.
  - G3 left row VIN to AD0. Separate unlabelled silver dot within upper mask opening. G6 reverse reflected vertically
    to keep header left and chamfer by AD0, two 103 chips, 220, 103 array and active devices. No second external
    row.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - 6.29
  - 6.99
- - 6.4
  - -6.7
coordinate_system: Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.
electronics:
  function: Infrared 8 by 8 array on I2C.
  placement_assumption: Window up, loose strip omitted, pin row at left.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin has shorter span and rectangular
    pad one. Survey actual centres only. No exact local sensor match.
  unknowns: Verify pitch, disc function, address straps and levels.
components:
- item: Header
  marking: Loose six-way strip
  status: unmatched
  quantity: 1
- item: Solder lands
  marking: Silver disc, possible fiducial
  status: unmatched
  quantity: 1
- item: Thermal sensor
  marking: P and 33, shared AMG8831/8833 carrier
  status: unmatched
  quantity: 1
- item: Regulator candidate
  marking: Three leads, reverse
  status: unmatched
  quantity: 1
- item: Six-lead device
  marking: Unreadable
  status: unmatched
  quantity: 1
- item: Resistor array
  marking: '103'
  status: unmatched
  quantity: 1
- item: Resistors
  marking: 103 x2 and 220
  status: unmatched
  quantity: 3
- item: Capacitors
  marking: Unmarked tan
  status: unmatched
  quantity: 6
interface:
  kind: mixed
  mask: Blue
  orientation: Window up, loose strip omitted, pin row at left.
  numbering: Local positions in physical order.
  row_order: VIN down to AD0, then the isolated disc.
  placement: Window up, loose strip omitted, pin row at left.
  mounting_note: Two estimated 2.85 mm bores on right. Verify edge clearance.
  model_note: Drawing only. Copper, drills and strip fit unverified.
  pinout_note: Verify pitch, disc function, address straps and levels.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G3 six centres and G6 reflected holes. Copper and drills not established.
    face: front
    pad1_mm:
    - 1.12
    - 2.42
    pitch_mm: 2.63
    marker_mm: 1.1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals: *id001
    label_edge: left
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.05
    size_mm:
    - 1.05
    - 1.05
    angle: 0
    direction: 1
    pad1_mm:
    - 12.04
    - 2.07
    pads:
    - 1
    signals:
    - TP
    label_edge: top
  pin_descriptions:
    VIN: Supply input
    GND: Ground return
    SCL: I2C clock
    SDA: I2C data
    INT: Interrupt, verify polarity
    AD0: Address select, check strap
    TP: Unlabelled upper disc
  survey:
  - - Array
    - 8 x 8 infrared
  - - Window
    - Offset right
  - - Header
    - Separate strip
  - - Study
    - Locations only
  land_location_note: Visible land extents are photo estimates. Copper dimensions, plating and drill details unverified.
study_geometry:
  contact_relief_mm: 0.04
  basis: G3 sensor base, can and dark aperture projected separately. G6 components reflected in Y. Heights illustrative.
    Thin disc and pin markers for location only.
  boxes:
  - - Base
    - graphite
    - 11.04
    - 8.9
    - 0
    - 12.3
    - 8.75
    - 0.95
  - - Can
    - silver
    - 11.04
    - 8.9
    - 0.95
    - 10.3
    - 6.7
    - 2.35
  - - Window
    - charcoal
    - 13.32
    - 8.76
    - 3.3
    - 2.7
    - 2.7
    - 0.05
  - - Rear0
    - charcoal
    - 6.1
    - 8.6
    - -2.7
    - 2
    - 2.05
    - 1.1
  - - Rear1
    - charcoal
    - 5.8
    - 5.75
    - -2.7
    - 3
    - 1.25
    - 1.1
  - - Rear2
    - charcoal
    - 6.6
    - 2.55
    - -2.7
    - 1.65
    - 3
    - 1.1
  - - Chip0
    - ivory
    - 3.3
    - 2.55
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip1
    - ivory
    - 9
    - 2.55
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip2
    - ivory
    - 10.6
    - 2.55
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip3
    - ivory
    - 12.25
    - 2.55
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip4
    - ivory
    - 8.9
    - 9.3
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip5
    - ivory
    - 12.15
    - 9.3
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip6
    - graphite
    - 3.4
    - 11.8
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip7
    - graphite
    - 5.1
    - 11.8
    - -2.3
    - 0.92
    - 2.2
    - 0.7
  - - Chip8
    - graphite
    - 10.6
    - 9.3
    - -2.3
    - 0.92
    - 2.2
    - 0.7
hole_diameter_mm: 2.85
photo_metrology:
  views:
  - image: G3 Sbf0ef4e29 800 square
    source: G4 bare dimension arrows, G3 component view.
    face: front
    option: Single AMG8833 8x8 sensor with separate six-pin strip
    straight_on: true
    bounds_px:
    - 257
    - 240
    - 562
    - 553
    error_px: 2.5
    points_px:
      J1.1:
      - 276
      - 282
      J1.2:
      - 276
      - 328
      J1.3:
      - 277
      - 374
      J1.4:
      - 277
      - 419
      J1.5:
      - 277
      - 465
      J1.6:
      - 277
      - 511
      J2.1:
      - 461
      - 276
      H1:
      - 516
      - 275
      H2:
      - 518
      - 513
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
    size_mm:
    - 18
    - 18
breakout_outline:
  outer:
  - - 2.25
    - 0
  - - 15.75
    - 0
  - via:
    - 17.34099
    - 0.65901
    to:
    - 18
    - 2.25
  - - 18
    - 15.75
  - via:
    - 17.34099
    - 17.34099
    to:
    - 15.75
    - 18
  - - 1.58
    - 18
  - - 0
    - 16.5
  - - 0
    - 2.25
  - via:
    - 0.65901
    - 0.65901
    to:
    - 2.25
    - 0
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
| Header · Loose six-way strip | unmatched |
| Solder lands · Silver disc, possible fiducial | unmatched |
| Thermal sensor · P and 33, shared AMG8831/8833 carrier | unmatched |
| Regulator candidate · Three leads, reverse | unmatched |
| Six-lead device · Unreadable | unmatched |
| Resistor array · 103 | unmatched |
| Resistors · 103 x2 and 220 | unmatched |
| Capacitors · Unmarked tan | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
