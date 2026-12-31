<!-- oomp:readme:start -->
# GY-9960 APDS-9960 gesture sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

Single GY-9960 sensor module

Approximate outline and contact markers only. No contact copper or drills established.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/optical/gesture/i2c/apds9960/gy_9960/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012674109402.html)

## Details

[oom.lt/5e320d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_optical_gesture_i2c_apds9960_gy_9960_purple_pcb_aliexpress) · BIP39 **funny motor erupt feed** · MD5-6 `5E320D`

PCB outline · 15.24 × 19.5 mm<br>
[Part folder](./) · `electronic_breakout_sensor_optical_gesture_i2c_apds9960_gy_9960_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: optical
taxonomy_5: gesture
taxonomy_6: i2c
taxonomy_7: apds9960
taxonomy_8: gy_9960
taxonomy_9: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N039
webpage_aliexpress: https://www.aliexpress.com/item/1005012674109402.html
part_number_aliexpress: '1005012674109402'
sources:
  listing: https://www.aliexpress.com/item/1005012674109402.html
title: GY-9960 APDS-9960 gesture sensor
description: Purple optical breakout for gesture, proximity, colour and ambient light sensing over I²C.
variant: Single GY-9960 sensor module
identity_evidence: Single product with no selectable option. Description 1 reads APDS-9960 RGB/Gesture
  and I2C 0x39, panel 2 shows the matching sensor and six contacts. Distinct from simple infrared proximity
  boards.
listing_review:
  checked: '2026-12-29'
  item: '1005012674109402'
  store: EstarDyn Factory Store
  selected_variant: Single GY-9960 sensor module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Pair of mounting holes above sensor, PS and I2C PU links, J107 marking and loose straight header in
    description 3.
  - Seller describes 3.3 V operation and 10–20 cm detection. Actual range and jumper state require verification.
  conflicts: []
observed_interface:
  reference: Description 2 component face, mounting holes at top. Functions from seller text.
  left_to_right: VL GND VCC SDA SCL INT
  signals:
    VL: Optional IR LED supply
    GND: Ground
    VCC: Sensor supply
    SDA: I²C data
    SCL: I²C clock
    INT: Interrupt
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Saf1da7e431184052b676c1bf75af2d41e.pdf
  status: Unverified listing link.
open_questions:
- Check outline and drill geometry, jumper connectivity, optical clearance and linked manual. Confirm
  actual supply limits and address.
study_review:
  checked: '2026-12-29'
  option: Single GY-9960 sensor module
  evidence: Live EstarDyn listing shows a single purple GY-9960 board, two large openings, six contact
    pads and the PS and I2C PU markings. Listing title identifies APDS-9960 and 3.3 V.
breakout_pcb_width: 15.24
breakout_pcb_height: 19.5
geometry_evidence:
  estimate: Listing hero image component side with holes upper edge and six contacts lower edge. Approximate
    15.24 by 19.5 mm outline inferred from the pictured loose six-pin header at assumed 2.54 mm pitch
    and photo aspect. This is a candidate scale and must be verified on a sample. Board thickness 1.6
    mm and square corners are illustrative. Hole centres and bores are not established.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, openings at top, contacts at bottom. +X right and +Y down.
electronics:
  function: APDS-9960 gesture, proximity, colour and ambient light sensor.
  placement_assumption: Optical device on front. Loose header excluded.
  matching_notes: Listing identifies APDS-9960 and labels PS and I2C PU links.
  unknowns: Jumper connectivity, exact package, supply limits and optical clearance unverified.
components:
- item: Sensor
  quantity: 1
  marking: APDS-9960 seller identification
  status: unmatched
- item: Header contacts
  quantity: 6
  marking: VL GND VCC SDA SCL INT
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Component face up, two openings above, contacts below.
  numbering: Left to right.
  row_order: VL GND VCC SDA SCL INT
  placement: Loose header omitted.
  mounting_note: Two large openings visible. Their exact centres, sizes and suitability for mounting remain
    unverified and are omitted from the model.
  model_note: Approximate outline and contact markers only. No contact copper or drills established.
  pinout_note: Verify supply limits and jumper connectivity on a sample.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header contacts
    location_only: true
    location_basis: Candidate 2.54 mm pitch inferred from loose strip and observed row; actual scale requires
      sample verification.
    face: front
    pad1_mm:
    - 1.27
    - 18.2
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
    - VL
    - GND
    - VCC
    - SDA
    - SCL
    - INT
    label_edge: bottom
  pin_descriptions:
    VL: Optional IR LED supply label. Confirm circuitry.
    GND: Ground return label.
    VCC: Sensor supply label. Verify supply limits.
    SDA: I2C data label. Check pull-ups.
    SCL: I2C clock label. Check pull-ups.
    INT: Interrupt output label. Check interface requirements.
  survey:
  - - Orientation
    - Openings at top
  - - Contact row
    - VL through INT
  - - Scale
    - Candidate 2.54 mm
  - - Scope
    - Provisional contacts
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
| Sensor · APDS-9960 seller identification | unmatched |
| Header contacts · VL GND VCC SDA SCL INT | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
