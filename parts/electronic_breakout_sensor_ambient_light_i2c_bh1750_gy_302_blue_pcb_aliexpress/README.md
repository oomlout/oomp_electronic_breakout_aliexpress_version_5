<!-- oomp:readme:start -->
# GY-302 BH1750 ambient light sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

GY-302 1PCS, blue PCB

Contact relief markers only; optical sensor on opposite face and header omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/ambient_light/i2c/bh1750/gy_302/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010446317363.html)

## Details

[oom.lt/098a48](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ambient_light_i2c_bh1750_gy_302_blue_pcb_aliexpress) · BIP39 **another false boat world** · MD5-6 `098A48`

PCB outline · 13.9 × 18.5 mm<br>
[Part folder](./) · `electronic_breakout_sensor_ambient_light_i2c_bh1750_gy_302_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: ambient_light
taxonomy_5: i2c
taxonomy_6: bh1750
taxonomy_7: gy_302
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 74
webpage_aliexpress: https://www.aliexpress.com/item/1005010446317363.html
part_number_aliexpress: '1005010446317363'
sources:
  listing: https://www.aliexpress.com/item/1005010446317363.html
title: GY-302 BH1750 ambient light sensor
description: Blue digital light sensor breakout with five connection pads and two
  mounting holes.
variant: GY-302 1PCS, blue PCB
identity_evidence: Seller title identifies GY-302 BH1750FVI; selected image shows
  blue PCB marked BH1750, with sensor, two mounting holes and five pads.
listing_review:
  checked: '2026-12-22'
  item: '1005010446317363'
  store: Module Wholesale Store
  selected_variant: GY-302 1PCS
  source: Exact AliExpress listing in visible in-app browser and selected option photograph.
  observations:
  - Optical sensor is on the component face between the mounting-hole end and the
    header row.
  - Loose five-pin header is shown separately.
  - Expanded description states 13.9 x 18.5 mm and 3-5 V supply.
  - Reverse photo labels contacts VCC GND SCL SDA ADDR in order; five-pin header is
    loose.
  conflicts: []
open_questions:
- Measure optical sensor position and clear-view aperture relative to holes and board
  edges.
- Verify signal positions, actual pitch, hole centres and chip marking on a sample.
breakout_pcb_width: 13.9
breakout_pcb_height: 18.5
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.0
mounting_holes:
- - -4.75
  - -6.8
- - 4.65
  - -6.8
geometry_evidence:
  seller_dimensions: Expanded listing description states 13.9 x 18.5 mm.
  estimate: Reverse-face gallery photo shows header row on one short edge and two
    bores on opposite short edge. Approximate corners (142,291), (269,426), (459,270),
    (331,145) px; bore centres (327,186) and (410,256), projected to board axes give
    approximately x2.2/11.6 y16.0 mm. Five contacts spaced 2.54 mm assumed, centred
    at x1.87..12.03 y1.3 mm.
  limits: Contact pitch, row position, hole centres and 3 mm diameter are photo-based
    estimates, not measurements. PCB thickness 1.6 mm assumed. One millimetre markers
    are illustrative locations only; sensor position and clear-view aperture unmeasured.
study_review:
  checked: '2026-12-23'
  option: GY-302 1PCS blue
  evidence:
  - Seller states 13.9 x 18.5 mm, 3-5 V and BH1750 sensor.
  - Reverse photograph labels VCC GND SCL SDA ADDR; two opposite-end holes visible,
    loose header.
  uncertainty: Image-estimated mounting and contact positions and optical alignment
    require a measured sample.
electronics:
  function: BH1750 digital ambient light sensor with I2C interface.
  placement_assumption: Labelled reverse face up; VCC-to-ADDR contact row at top.
    Optical sensor is on opposite face.
  matching_notes: Header loose; five contact markers show locations only.
  unknowns: Verify sensor and optical aperture position, hole geometry and electrical
    details.
components:
- item: Solder lands
  quantity: 5
  marking: VCC GND SCL SDA ADDR
  status: unmatched
- item: Loose five-pin header
  quantity: 1
  marking: 2.54 mm pitch assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_5_pin
- item: Ambient light sensor
  quantity: 1
  marking: BH1750 per seller
  status: unmatched
- item: Passive components
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Labelled reverse face up; contacts along upper edge VCC left to ADDR
    right.
  numbering: Independent contact locations; physical pad numbers unverified.
  row_order: VCC GND SCL SDA ADDR left to right.
  placement: Seller outline, assumed pitch and image-estimated row and holes.
  land_location_note: Five drawing-only contact locations; copper and drills unverified,
    header loose.
  mounting_note: Two image-estimated bores; verify positions relative to sensor aperture.
  model_note: Contact relief markers only; optical sensor on opposite face and header
    omitted.
  pinout_note: Verify optical aperture alignment, signal positions and address selection
    on sample.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.87
    - 1.3
    pads:
    - 1
    signals:
    - VCC
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 4.41
    - 1.3
    pads:
    - 1
    signals:
    - GND
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 6.95
    - 1.3
    pads:
    - 1
    signals:
    - SCL
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.49
    - 1.3
    pads:
    - 1
    signals:
    - SDA
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 12.03
    - 1.3
    pads:
    - 1
    signals:
    - ADDR
  pin_descriptions:
    VCC: Power supply; seller states 3-5 V.
    GND: Power return.
    SCL: I2C clock.
    SDA: I2C data.
    ADDR: I2C address selection; verify board pull and voltage limits.
  survey:
  - - Contacts
    - Five drawing-only locations
  - - Mounting
    - Two photo-estimated bores
  - - Outline
    - Seller 13.9 x 18.5 mm
  - - Supply
    - 3-5 V per seller
  front_view_caption: Labelled face
  back_view_caption: Sensor side
study_geometry:
  basis: Five illustrative contact relief markers; sensor on reverse, passives and
    loose header omitted.
  contact_relief_mm: 0.05
coordinate_system: Labelled reverse face up; contacts along upper edge VCC left to
  ADDR right. Contacts from upper left (+Y down); holes from board centre (+Y up),
  mm.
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
| Solder lands · VCC GND SCL SDA ADDR | unmatched |
| [Loose five-pin header · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Candidate — unverified |
| Ambient light sensor · BH1750 per seller | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
