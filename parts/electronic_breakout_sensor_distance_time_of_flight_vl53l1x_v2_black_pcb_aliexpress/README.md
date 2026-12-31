<!-- oomp:readme:start -->
# VL53L1X V2 time-of-flight ranger

AI-generated CAD images and instructions. Errors possible.

## Summary

VL53L1

Illustrative outline and thickness; confirm before fit.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/distance/time_of_flight/vl53l1x/v2/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007564138333.html)

## Details

[oom.lt/2773f0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress) · BIP39 **cherry panel cover intact** · MD5-6 `2773F0`

PCB outline · 25 × 10.7 mm<br>
[Part folder](./) · `electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: distance
taxonomy_5: time_of_flight
taxonomy_6: vl53l1x
taxonomy_7: v2
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N107
webpage_aliexpress: https://www.aliexpress.com/item/1005007564138333.html
part_number_aliexpress: '1005007564138333'
sources:
  listing: https://www.aliexpress.com/item/1005007564138333.html
title: VL53L1X V2 time-of-flight ranger
description: I²C distance sensor sold with programmable region of interest and interrupt and shutdown
  pins.
variant: VL53L1
identity_evidence: VL53L1 selected without lid. Title and description 1 specify VL53L1X and programmable
  ROI. Gallery 6 and 8 show black two-ear VL53L0/1XV2 carrier. Historical VL53L0X is purple with different
  nominal short dimension.
listing_review:
  checked: '2026-12-29'
  item: '1005007564138333'
  store: ZC Technology Store
  selected_variant: VL53L1
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Description 1 labels 16 mm central body, 25 mm with ears, two holes on 20 mm centres. Gallery 3 shows
    reverse components.
  conflicts:
  - Silkscreen shared by L0X and L1X. Sensor identity supported by SKU and listing only. Seller chip supply
    differs from module input claim, regulator unverified.
breakout_pcb_width: 25
breakout_pcb_height: 10.7
hole_diameter_mm: 3
mounting_holes:
- - -10
  - 0
- - 10
  - 0
coordinate_system: PCB bounding box centre in mm, +X right, +Y up, optical side with pads below.
geometry_evidence:
  source: Description 1 dimension drawing, nominal mm, tolerance unknown.
  body_width_mm: 16
  hole_spacing_mm: 20
  assumption: Hole centres at ±10 on midline by visible symmetry. Explicit 20 mm spacing and 3 mm bore.
    Check centring before use.
  estimate: Front gallery 6 proportions indicate a 16 mm central body, rounded ears, header first centre
    x about 6.2 mm, y 8.7 mm; 2.54 mm pitch assumed. Ear outline is illustrative from photo, thickness
    1.6 mm assumed; measure sample before fit.
observed_interface:
  reference: Gallery 6 face with row along bottom from left
  row: VIN GND SCL SDA GPIO1 XSHUT
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S088b667c9a6d4962831ab91f0bf96a714.pdf
  status: Unverified listing link.
open_questions:
- Verify device ID before relying on L1X functionality. Confirm bore offsets, pad pitch, ear shape, stack
  thickness and optical keepout.
study_review:
  checked: '2026-12-29'
  option: VL53L1
  evidence: ZC Technology selected VL53L1 option without lid. Front gallery shows black VL53L0/1XV2 carrier
    with two rounded ears, six-contact row, two optical windows and matching reverse component photo.
thickness_mm: 1.6
corner_radius_mm: 0.0
breakout_outline:
  outer:
  - - 4.5
    - 0
  - - 20.5
    - 0
  - - 20.5
    - 2.85
  - - 22.5
    - 2.85
  - via:
    - 25
    - 5.35
    to:
    - 22.5
    - 7.85
  - - 20.5
    - 7.85
  - - 20.5
    - 10.7
  - - 4.5
    - 10.7
  - - 4.5
    - 7.85
  - - 2.5
    - 7.85
  - via:
    - 0
    - 5.35
    to:
    - 2.5
    - 2.85
  - - 4.5
    - 2.85
electronics:
  function: Time-of-flight distance sensor with I2C, interrupt and shutdown.
  matching_notes: Seller selected VL53L1 and title VL53L1X; shared L0/1 silkscreen does not establish
    device identity.
  unknowns: Verify device ID, regulator, power limits, optical keepout and actual ear geometry.
components:
- item: Header contacts
  quantity: 6
  marking: VIN GND SCL SDA GPIO1 XSHUT
  status: unmatched
- item: Optical ranging sensor
  quantity: 1
  marking: VL53L1X per listing; shared carrier silk
  status: unmatched
- item: Loose header strip
  quantity: 1
  marking: Six pins
  status: unmatched
- item: Support ICs and passives
  marking: Reverse components, values unverified
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Seller nominal 3 mm
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Optical component face, contacts bottom.
  numbering: Header left to right.
  row_order: VIN GND SCL SDA GPIO1 XSHUT.
  placement: Contact locations only; loose strip omitted.
  mounting_note: Two 3 mm bores, 20 mm apart per seller; ear shape estimated.
  model_note: Illustrative outline and thickness; confirm before fit.
  pinout_note: VL53L1 selected but confirm sensor identity and voltage limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header contacts
    location_only: true
    location_basis: Gallery 6 centre estimates and assumed 2.54 mm pitch.
    face: front
    pad1_mm:
    - 6.2
    - 8.7
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - VIN
    - GND
    - SCL
    - SDA
    - GPIO1
    - XSHUT
    label_edge: bottom
  pin_names:
    VIN: VIN
    GND: GND
    SCL: SCL
    SDA: SDA
    GPIO1: GPIO1
    XSHUT: XSHUT
  pin_descriptions:
    VIN: Supply input; module operating range unverified.
    GND: Ground return.
    SCL: I2C clock.
    SDA: I2C data.
    GPIO1: Sensor interrupt or GPIO output; configuration dependent.
    XSHUT: Sensor shutdown input; polarity and levels to verify.
  survey:
  - - Sensor
    - VL53L1X per selected option
  - - Interface
    - I2C and control pins
  - - Mounting
    - Two ears, 20 mm centres
  - - Geometry
    - Seller dimensions and photo outline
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
| Header contacts · VIN GND SCL SDA GPIO1 XSHUT | unmatched |
| Optical ranging sensor · VL53L1X per listing; shared carrier silk | unmatched |
| Loose header strip · Six pins | unmatched |
| Support ICs and passives · Reverse components, values unverified | unmatched |
| Mounting holes · Seller nominal 3 mm | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
