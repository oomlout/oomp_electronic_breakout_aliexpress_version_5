<!-- oomp:readme:start -->
# TSL2591 I2C lux sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Single listed TSL2591 with separate header

Drawing only. Copper, drills and strip fit unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/ambient_light/i2c/tsl2591/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012939693194.html)

## Details

[oom.lt/5921a7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress) · BIP39 **float artwork vague alien** · MD5-6 `5921A7`

PCB outline · 18.6 × 16.01 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: ambient_light
taxonomy_5: i2c
taxonomy_6: tsl2591
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N152
webpage_aliexpress: https://www.aliexpress.com/item/1005012939693194.html
part_number_aliexpress: '1005012939693194'
sources:
  listing: https://www.aliexpress.com/item/1005012939693194.html
title: TSL2591 I2C lux sensor
description: Blue light sensor breakout with a six-pin header strip, two mounting holes and a central optical
  package.
variant: Single listed TSL2591 with separate header
identity_evidence: Single listed board. Gallery 5 reads TSL2591 and shows an interrupt pin and 3vo pad. Six-pad
  row and device legend distinguish this layout from BH1750 and TEMT6000.
listing_review:
  checked: '2026-12-29'
  item: '1005012939693194'
  store: A23U Store
  selected_variant: Single listed TSL2591 with separate header
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 2 shows bare reverse and rounded corners. Gallery 5 has four 103 resistors and two three-lead devices.
    Seller specifies fixed 0x29 I2C address, regulator and 3.3 to 5 V input.
  conflicts:
  - Gallery 6 shows 19 by 17 mm. Seller text reads 1 9mmx16mmx1mm. No reliable substrate thickness or tolerance.
    Seller pin list omits 3vo.
breakout_pcb_width: 18.6
breakout_pcb_height: 16.01
geometry_evidence: G5 front aspect 410 by 353 and G2 rear 417 by 361 suggest height near 16.4 at 19 mm width.
  Use provisional pitch instead of either rounded height. G5 280 px over five intervals. Near openings roughly
  69 px or 3.1 mm. G3-5 show two distinct silver centres, about 22 px (1 mm) at G5, with larger 42 px halos. The
  left halo runs off the edge and cannot be represented by a complete circular land. Preserve these as unresolved
  surface features. Marker extents represent only the silver centres, not copper or mask openings. Thickness 1
  mm and corner radius 1.85 mm are study assumptions. Verify on sample.
observed_interface:
  reference: Gallery 5 component side, mounting holes above
  left_to_right: &id001
  - Vin
  - GND
  - 3vo
  - Int
  - SDA
  - SCL
  unidentified_rings:
    diameter_px: 42
    left_clipped: true
    silver_centre_diameter_px: 22
    status: Check for test points or fiducials before assigning.
open_questions:
- Resolve board height and thickness, mounting and header dimensions. Check 3vo function, regulator, level shifting
  and interrupt behaviour.
study_review:
  checked: '2026-12-31'
  option: Single listed TSL2591 with separate header
  evidence:
  - A23U Store, one blue board with loose header. All six live gallery IDs match the local capture. Expanded text
    omits 3vo and gives 19 x 16 x 1 mm. G6 arrows read 19 x 17. No reliable exact stack.
  - G5 TSL2591 Lux Sensor, Vin GND 3vo Int SDA SCL. G2 plain reverse with six matching holes, two mounting holes,
    and smaller vias. Two additional round exposed front features have no labels. No continuity inferred.
thickness_mm: 1
corner_radius_mm: 1.85
mounting_holes:
- - -7.08
  - 5.87
- - 6.89
  - 5.87
coordinate_system: Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.
electronics:
  function: Ambient light and IR sensor with I2C.
  placement_assumption: Optical window up, holes at top. Keep sensor clear.
  matching_notes: Loose strip and six round pads support conditional pitch. OOMP square pad 1 and drill sizes
    unconfirmed. No exact TSL2591 package identified locally.
  unknowns: Verify 3vo, signal levels and both unlabelled spots.
components:
- item: Header
  marking: Six loose posts
  status: unmatched
  quantity: 1
- item: Solder lands
  marking: Two exposed discs of unknown purpose
  status: unmatched
  quantity: 2
- item: Optical sensor
  marking: TSL2591 silk, six leads
  status: unmatched
  quantity: 1
- item: Regulator candidate
  marking: Five leads
  status: unmatched
  quantity: 1
- item: Three-lead devices
  marking: Codes unclear
  status: unmatched
  quantity: 2
- item: Resistors
  marking: '103'
  status: unmatched
  quantity: 4
- item: Capacitors
  marking: Tan
  status: unmatched
  quantity: 2
interface:
  kind: mixed
  mask: Blue
  orientation: Optical window up, holes at top. Keep sensor clear.
  numbering: Local positions in physical order.
  row_order: Bottom row Vin to SCL, then the two unlabelled circles.
  placement: Optical window up, holes at top. Keep sensor clear.
  mounting_note: Two large bores above sensor. Check diameter and edge web.
  model_note: Drawing only. Copper, drills and strip fit unverified.
  pinout_note: Verify 3vo, signal levels and both unlabelled spots.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G5 round row. G6 shows separate header.
    face: front
    pad1_mm:
    - 2.86
    - 13.56
    pitch_mm: 2.54
    marker_mm: 1.1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals: *id001
    label_edge: bottom
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1
    size_mm:
    - 1
    - 1
    angle: 0
    direction: 1
    pad1_mm:
    - 0.68
    - 12.97
    pads:
    - 1
    signals:
    - TP_L
    label_edge: left
  - ref: J3
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1
    size_mm:
    - 1
    - 1
    angle: 0
    direction: 1
    pad1_mm:
    - 13.79
    - 4.67
    pads:
    - 1
    signals:
    - TP_R
    label_edge: top
  pin_descriptions:
    Vin: Supply input
    GND: Ground
    3vo: Possible 3.3 V out, verify
    Int: Interrupt line
    SDA: I2C data
    SCL: I2C clock
    TP_L: Left disc, function unknown
    TP_R: Upper disc, function unknown
  survey:
  - - Bus
    - I2C 0x29 per seller
  - - Optics
    - Keep window clear
  - - Header
    - Loose six way
  - - Scale
    - Provisional 2.54 mm
  land_location_note: G5 silver spots only. Unidentified outer rings about 1.9 mm, left ring clipped by edge.
    No claim of plated area or electrical function.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component envelopes from front image. Heights illustrative. Marker sizes and relief for display
    only.
  boxes:
  - - Sensor
    - amber
    - 9.44
    - 6.56
    - 0
    - 2.2
    - 2.1
    - 1
  - - Regulator
    - charcoal
    - 3.16
    - 7.84
    - 0
    - 1.65
    - 3.15
    - 1.15
  - - Q1
    - charcoal
    - 9.43
    - 9.7
    - 0
    - 3
    - 1.5
    - 1
  - - Q2
    - charcoal
    - 15.96
    - 7.8
    - 0
    - 3
    - 1.5
    - 1
  - - C0
    - ivory
    - 3.14
    - 5.14
    - 0
    - 3.25
    - 1.6
    - 0.9
  - - C1
    - ivory
    - 3.14
    - 10.55
    - 0
    - 3.25
    - 1.6
    - 0.9
  - - R0
    - charcoal
    - 6.4
    - 5.8
    - 0
    - 1.6
    - 3.2
    - 0.55
  - - R1
    - charcoal
    - 6.4
    - 9.5
    - 0
    - 1.6
    - 3.2
    - 0.55
  - - R2
    - charcoal
    - 12.61
    - 7.45
    - 0
    - 1.6
    - 3.2
    - 0.55
  - - R3
    - charcoal
    - 14.25
    - 10.4
    - 0
    - 3.2
    - 1.5
    - 0.55
hole_diameter_mm: 3.1
photo_metrology:
  views:
  - image: G5 S468c8fc0b 800 square
    source: G5 face-on. G2 and G6 confirm layout.
    face: front
    option: Single listed TSL2591 with separate header
    straight_on: true
    bounds_px:
    - 195
    - 222
    - 605
    - 575
    error_px: 2
    points_px:
      J1.1:
      - 258
      - 521
      J1.2:
      - 314
      - 521
      J1.3:
      - 370
      - 521
      J1.4:
      - 426
      - 521
      J1.5:
      - 482
      - 521
      J1.6:
      - 538
      - 521
      J2.1:
      - 210
      - 508
      J3.1:
      - 499
      - 325
      H1:
      - 244
      - 269
      H2:
      - 552
      - 269
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
    axis: x
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
    - J1.5
    - J1.6
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
    pitch_mm: 2.54
    basis: Separate six-way strip, regular row and seller width near 19 mm support 2.54 over 2.0 mm.
    limits: Drawing only. A different true pitch scales every length by actual pitch divided by assumed pitch.
      Measure pitch, outline and drills before fit.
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
| Header · Six loose posts | unmatched |
| Solder lands · Two exposed discs of unknown purpose | unmatched |
| Optical sensor · TSL2591 silk, six leads | unmatched |
| Regulator candidate · Five leads | unmatched |
| Three-lead devices · Codes unclear | unmatched |
| Resistors · 103 | unmatched |
| Capacitors · Tan | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
