<!-- oomp:readme:start -->
# VEML7700 ambient light sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/ambient_light/i2c/veml7700/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009267990830.html)

## Details

[oom.lt/b2af49](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress) · BIP39 **razor kid general fly** · MD5-6 `B2AF49`

PCB outline · 17 × 17 mm<br>
[Part folder](./) · `electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: ambient_light
taxonomy_5: i2c
taxonomy_6: veml7700
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N221
webpage_aliexpress: https://www.aliexpress.com/item/1005009267990830.html
part_number_aliexpress: '1005009267990830'
sources:
  listing: https://www.aliexpress.com/item/1005009267990830.html
title: VEML7700 ambient light sensor
description: Square blue I²C lux sensor carrier with a central optical package, five header holes and a separate
  straight header.
variant: Single pictured module
identity_evidence: Single pictured module. G3 VEML 7700 silk and five positions, unlike the six-pin TSL2591
  and distinct from GY-302. G7 reads I2C Lux Sensor.
listing_review:
  checked: '2026-12-29'
  item: '1005009267990830'
  store: Great BOBOT 2 Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G3 shows two large upper openings, a 103 array and a five-hole row. G5 and G6 show loose header and both
    faces. D7 and D8 split the dimensioned image.
  - G7 reads Vin/logic 3-5V. Seller panels identify a digital light sensor.
  conflicts:
  - Generic fields describe Hall, vibration and temperature sensing. D5 gives 3.3–5 V. Actual level handling
    unverified.
open_questions:
- Confirm optical part and support ICs, 3Vo role, voltage limits, pitch, hole centres and corner radii.
breakout_pcb_width: 17
breakout_pcb_height: 17
geometry_evidence: G3 arrows nominal. Bounds 413 by 415 at 600. Apertures about 72 px and corner radius 53
  px. Row span 261 px implies 10.74 mm vs 10.16 nominal for loose strip. Use 2.54 pitch about measured centre,
  check possible 16 mm actual width. Thickness 1.6 assumed. No stated tolerance.
observed_interface:
  reference: G3 bottom row from left
  row:
  - VIN
  - 3Vo
  - GND
  - SCL
  - SDA
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S99288c937f5c4704a7b61ee5ab6179cdQ.pdf
  status: Generic module PDF without model, excluded.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Great BOBOT 2 Store single VEML7700. G3 S3ed1b124c7a arrows and VEML 7700. G7 S884c20135a3 I2C Lux Sensor,
    VIN logic 3-5V. D5 S4427586f131 and title suggest 3.3 to 5. Ignore Hall and vibration fields. Generic PDF
    excluded.
components:
- item: Header
  marking: Loose straight 5
  quantity: 1
  status: unmatched
- item: Sensor
  marking: VEML7700 per silk
  quantity: 1
  status: unmatched
- item: Regulator
  marking: Five leads AG33-like
  quantity: 1
  status: unmatched
- item: Array
  marking: '103'
  quantity: 1
  status: unmatched
- item: Translator
  marking: Six leads, likely level shift
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: Three unmarked chips
  quantity: 3
  status: unmatched
corner_radius_mm: 2.2
thickness_mm: 1.6
mounting_holes:
- - -6
  - 6
- - 6.08
  - 6
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3
electronics:
  function: Square blue I²C lux sensor carrier with a central optical package, five header holes and a separate
    straight header.
  placement_assumption: Holes up, VIN left, optics face up.
  matching_notes: Header loose. Five lead package likely regulates 3Vo. Six lead role inferred.
  unknowns: Verify pitch, 3Vo role and voltage limits.
interface:
  kind: mixed
  mask: Blue
  orientation: Holes up, VIN left, optics face up.
  numbering: Local positions in physical order.
  row_order: Bottom edge left to right.
  placement: Holes up, VIN left, optics face up.
  mounting_note: Two large top bores. Keep optics clear.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify pitch, 3Vo role and voltage limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G3 row centre and nominal loose strip
    face: front
    pad1_mm:
    - 3.56
    - 14.64
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VIN
    - 3Vo
    - GND
    - SCL
    - SDA
    label_edge: bottom
  pin_descriptions:
    VIN: Input supply
    3Vo: Likely regulator out
    GND: Supply return
    SCL: I2C clock
    SDA: I2C data
  survey:
  - - Sensor
    - VEML7700
  - - Bus
    - I2C
  - - Header
    - Loose
  - - Array
    - '103'
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Sensor
    - ivory
    - 8.55
    - 8.5
    - 0
    - 3.4
    - 6.9
    - 2
  - - Reg
    - charcoal
    - 3.15
    - 8.5
    - 0
    - 1.6
    - 3
    - 1
  - - Array
    - charcoal
    - 13.5
    - 6.8
    - 0
    - 3.3
    - 1.2
    - 0.7
  - - Shift
    - charcoal
    - 13.4
    - 10.3
    - 0
    - 1.25
    - 2.2
    - 1
  - - C1
    - amber
    - 3
    - 5.9
    - 0
    - 3.3
    - 1.5
    - 1
  - - C2
    - amber
    - 3
    - 11.2
    - 0
    - 3.3
    - 1.5
    - 1
  - - C3
    - amber
    - 6
    - 8.5
    - 0
    - 1
    - 3
    - 1
photo_metrology:
  views:
  - image: G3 scaled 600
    source: Arrows nominal, aperture centres and central ground. Other measured x 199 264 395 460. End offset
      about 0.3 mm vs ideal pitch.
    option: Single pictured module
    face: front
    straight_on: true
    bounds_px:
    - 120
    - 93
    - 533
    - 508
    error_px: 3
    points_px:
      H1:
      - 181
      - 154
      H2:
      - 474
      - 154
      J1.3:
      - 330
      - 450
    size_mm:
    - 17
    - 17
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
| Header · Loose straight 5 | unmatched |
| Sensor · VEML7700 per silk | unmatched |
| Regulator · Five leads AG33-like | unmatched |
| Array · 103 | unmatched |
| Translator · Six leads, likely level shift | unmatched |
| Capacitors · Three unmarked chips | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
