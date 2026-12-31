<!-- oomp:readme:start -->
# GY-68 BMP180 double-hole pressure sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

GY68 Double hole

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/pressure_temperature/bmp180/gy_68/double_hole/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007935373624.html)

## Details

[oom.lt/3a0d64](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress) · BIP39 **deliver hen buffalo venue** · MD5-6 `3A0D64`

PCB outline · 13.5 × 15 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: pressure_temperature
taxonomy_6: bmp180
taxonomy_7: gy_68
taxonomy_8: double_hole
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N188
webpage_aliexpress: https://www.aliexpress.com/item/1005007935373624.html
part_number_aliexpress: '1005007935373624'
sources:
  listing: https://www.aliexpress.com/item/1005007935373624.html
title: GY-68 BMP180 double-hole pressure sensor
description: Digital barometric pressure and temperature sensor with two mounting bores, regulator and five
  I²C and power contacts.
variant: GY68 Double hole
identity_evidence: GY68 Double hole selected, G7. Blue five-hole signal row, two large bores flanking the metal
  sensor and loose strip. G4 rear confirms two distinct layouts. Exclude G8 single-hole four-contact carrier
  and the purple BMP280 family.
listing_review:
  checked: '2026-12-29'
  item: '1005007935373624'
  store: NUORMK Wholesale Store
  selected_variant: GY68 Double hole
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 6 dimensions apply to the same five-hole face as G7. Two 472 resistors, SOT-style three-lead package
    and a vented metal case.
  - Seller names BMP180. The can suffix is indistinct. Gallery 4 GY-68 rear silk is on the other board.
  conflicts:
  - Description 1 shows only four J1 contacts and VIN. Double-hole silk shows five including VCC and 3.3. Do
    not transfer the drawing or assume power direction.
open_questions:
- Check sensor marking, regulator and 3.3 contact role, pitch and bore locations, thickness and component clearance.
breakout_pcb_width: 13.5
breakout_pcb_height: 15
geometry_evidence: G6 seller arrows along the two-hole edge 13.5 mm and from sensor to header 15 mm. Orient
  five pads at top. Tolerance unlisted. G6 rectified. Header span 10.56 versus nominal 10.16 for loose strip.
  Keep centred nominal pitch and seller outline, check fit. Inner white bore width about 82 px equivalent to
  3.22 mm. Sharp corners, assumed 1.6 mm laminate.
observed_interface:
  orientation: G7 component face with row at top, sensor below. Loose five-pin strip.
  row:
  - VCC
  - GND
  - SCL
  - SDA
  - '3.3'
study_review:
  checked: '2026-12-31'
  option: GY68 Double hole
  evidence:
  - NUORMK Wholesale Store, GY68 Double hole selected G7 S04c391541c9. G6 S4c17d2855e5 size, G4 Sba0bbe368e8
    left rear. No extra rear contacts. Seller calls BMP180 digital I2C, 300 to 1100 hPa. Chip supply figures
    do not establish board input limits. D1 four-pin layout excluded.
  - G7 order confirmed by G6. Loose straight 5P. Two 472 parts beside three small capacitors and three-terminal
    device. Vented package between large holes.
components:
- item: Header
  marking: Straight loose 5P
  quantity: 1
  status: unmatched
- item: Pressure sensor
  marking: BMP180 per listing, code faint
  quantity: 1
  status: unmatched
- item: Regulator
  marking: Likely SOT-23, three terminals
  quantity: 1
  status: unmatched
- item: Resistors
  marking: 472 likely 4.7k pull-ups
  quantity: 2
  status: unmatched
- item: Capacitors
  marking: C1 C2 C3 ceramics
  quantity: 3
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -4.7
  - -4.97
- - 4.59
  - -4.95
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.2
electronics:
  function: Digital barometric pressure and temperature sensor with two mounting bores, regulator and five
    I²C and power contacts.
  placement_assumption: Row uppermost, vent below. Keep both screw heads away from the sensor.
  matching_notes: Strip pitch plausible but end residual 0.2 mm. Location only.
  unknowns: Verify sensor ID, VCC limits and 3.3 rail direction.
interface:
  kind: mixed
  mask: Blue
  orientation: Row uppermost, vent below. Keep both screw heads away from the sensor.
  numbering: Local positions in physical order.
  row_order: VCC at left, 3.3 at right.
  placement: Row uppermost, vent below. Keep both screw heads away from the sensor.
  mounting_note: Two bores about 9.3 mm apart. Check edge and head clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify sensor ID, VCC limits and 3.3 rail direction.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G6 and G7 five holes, loose strip.
    face: front
    pad1_mm:
    - 1.52
    - 1.56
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
    - VCC
    - GND
    - SCL
    - SDA
    - '3.3'
    label_edge: top
  pin_descriptions:
    VCC: Supply, check range
    GND: Ground return
    SCL: I2C clock
    SDA: I2C bidirectional data
    '3.3': 3.3 V rail, verify role
  survey:
  - - Sensor
    - BMP180 claimed
  - - Bus
    - I2C
  - - Mounts
    - Two lower bores
  - - Range
    - 300 to 1100 hPa
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Sensor
    - silver
    - 6.62
    - 12.3
    - 0
    - 3.6
    - 3.8
    - 1.1
  - - Regulator
    - charcoal
    - 3.55
    - 7.4
    - 0
    - 1.65
    - 3
    - 0.95
  - - C1
    - amber
    - 0.82
    - 7.25
    - 0
    - 0.85
    - 1.6
    - 0.6
  - - C2
    - amber
    - 7.06
    - 7.25
    - 0
    - 0.85
    - 1.6
    - 0.6
  - - C3
    - amber
    - 8.52
    - 7.25
    - 0
    - 0.85
    - 1.6
    - 0.6
  - - R2
    - charcoal
    - 10.36
    - 7.25
    - 0
    - 0.85
    - 1.6
    - 0.6
  - - R1
    - charcoal
    - 12.17
    - 7.25
    - 0
    - 0.85
    - 1.6
    - 0.6
photo_metrology:
  views:
  - image: G6 800 square
    source: Bare arrows on five-contact carrier. Check loose header nominal 4 x 2.54 mm against separate pad
      endpoints.
    face: front
    option: GY68 Double hole
    error_px: 3
    bounds_px: &id001
    - - 430
      - 171
    - - 657
      - 386
    - - 368
      - 613
    - - 142
      - 394
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 13.5
        - 0
      - - 13.5
        - 15
      - - 0
        - 15
      check_span_px:
      - - 422
        - 215
      - - 600
        - 383
      check_span_mm: 10.16
      max_error_mm: 0.55
    points_px:
      H1:
      - 225
      - 389
      H2:
      - 381
      - 539
      J1.1:
      - 422
      - 215
      J1.2:
      - 466
      - 256
      J1.3:
      - 510
      - 299
      J1.4:
      - 555
      - 341
      J1.5:
      - 600
      - 383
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
| Header · Straight loose 5P | unmatched |
| Pressure sensor · BMP180 per listing, code faint | unmatched |
| Regulator · Likely SOT-23, three terminals | unmatched |
| Resistors · 472 likely 4.7k pull-ups | unmatched |
| Capacitors · C1 C2 C3 ceramics | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
