<!-- oomp:readme:start -->
# BNO055 nine-axis orientation sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue

Outline and bore sizes are photo estimates, not manufacturing measurements.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/orientation/bno055/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005011877767338.html)

## Details

[oom.lt/35757e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_orientation_bno055_blue_pcb_aliexpress) · BIP39 **cube program render junior** · MD5-6 `35757E`

PCB outline · 26.5 × 20.4 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_orientation_bno055_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: orientation
taxonomy_6: bno055
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N086
webpage_aliexpress: https://www.aliexpress.com/item/1005011877767338.html
part_number_aliexpress: '1005011877767338'
sources:
  listing: https://www.aliexpress.com/item/1005011877767338.html
title: BNO055 nine-axis orientation sensor
description: Combines accelerometer, gyroscope and magnetometer data for absolute orientation over I²C.
variant: Blue
identity_evidence: Blue selected. Gallery 1–6 show BNO055 and 9-Axis Abs. Orientation with four plated
  corner holes and unequal header rows. Distinct from the GY-521 and GY-291.
listing_review:
  checked: '2026-12-29'
  item: '1005011877767338'
  store: Victory daily Store
  selected_variant: Blue
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 4 includes a loose ten-pin strip. Gallery 6 reverse describes quaternion, Euler and I2C output
    with Vin 3-5V and 3V logic.
  conflicts:
  - Bluetooth-Compatible attribute unsupported by the visible PCB or description. AS95 is title text only.
observed_interface:
  reference: Gallery 1 component side, BNO055 at left, both rows left to right
  top: PS0 PS1 INT ADR
  bottom: Vin 3vo GND SDA SCL RST
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sd8e0a46f3b82402496b63447f351e53dD.pdf
  status: Unverified listing link.
open_questions:
- Check outline, hole centres, pad pitch and row spacing. Identify support parts, strap defaults and signal
  levels.
study_review:
  checked: '2026-12-29'
  option: Blue
  evidence: Live Victory daily listing Blue option shows BNO055 9-Axis Abs. Orientation carrier, four
    corner holes, four top contacts and six bottom contacts, with loose ten-pin strip.
breakout_pcb_width: 26.5
breakout_pcb_height: 20.4
thickness_mm: 1.6
corner_radius_mm: 2.0
mounting_holes:
- - -10.9
  - 7.9
- - 10.9
  - 7.9
- - -10.9
  - -7.9
- - 10.9
  - -7.9
hole_diameter_mm: 2.5
coordinate_system: Component face, four contacts top and six bottom; contacts top-left origin, holes centre-origin
  X right Y up.
geometry_evidence: 'Provisional photo estimate from gallery 1: assume 2.54 mm lower header pitch; about
  27 px per interval, board roughly 278 × 214 px, yielding about 26.5 × 20.4 mm. Hole centres and 2.5
  mm diameter estimated from the same image; rounding and perspective unquantified. Thickness and corner
  radius illustrative. Check actual part before fit.'
electronics:
  function: Nine-axis fused orientation sensor with I2C interface.
  matching_notes: BNO055 and 9-Axis Abs. Orientation printed; seller claims 3–5 V Vin and 3 V logic.
  unknowns: Logic limits, strap defaults and support component identities need verification.
components:
- item: Top header contacts
  quantity: 4
  marking: PS0 PS1 INT ADR
  status: unmatched
- item: Bottom header contacts
  quantity: 6
  marking: Vin 3vo GND SDA SCL RST
  status: unmatched
- item: Orientation sensor
  quantity: 1
  marking: BNO055
  status: unmatched
- item: Support ICs
  quantity: 2
  marking: Unverified
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component side with short row top, long row bottom.
  numbering: Both rows left to right.
  row_order: Top four, bottom six.
  placement: Location markers only.
  mounting_note: Four corner holes provisionally estimated from gallery image.
  model_note: Outline and bore sizes are photo estimates, not manufacturing measurements.
  pinout_note: Confirm logic voltage and mode straps on the actual board.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Top header contacts
    location_only: true
    location_basis: Assumed 2.54 mm pitch and positions estimated from gallery 1; verify measurements.
    face: front
    pad1_mm:
    - 9.3
    - 1.2
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - PS0
    - PS1
    - INT
    - ADR
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Bottom header contacts
    location_only: true
    location_basis: Assumed 2.54 mm pitch and positions estimated from gallery 1; verify measurements.
    face: front
    pad1_mm:
    - 6.8
    - 19.2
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
    - V3O
    - GND
    - SDA
    - SCL
    - RST
    label_edge: bottom
  pin_names:
    PS0: PS0
    PS1: PS1
    INT: INT
    ADR: ADR
    VIN: Vin
    V3O: 3vo
    GND: GND
    SDA: SDA
    SCL: SCL
    RST: RST
  pin_descriptions:
    PS0: Protocol selection pin; default unverified.
    PS1: Protocol selection pin; default unverified.
    INT: Interrupt signal.
    ADR: Address selection; default unverified.
    VIN: Supply input; seller claims 3–5 V.
    V3O: 3 V output label; limits unverified.
    GND: Ground return.
    SDA: I2C data.
    SCL: I2C clock.
    RST: Reset control; polarity and pull-up unverified.
  survey:
  - - Sensor
    - BNO055
  - - Outputs
    - Fused orientation per seller
  - - Interface
    - I2C plus mode pins
  - - Geometry
    - Photo estimate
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
| Top header contacts · PS0 PS1 INT ADR | unmatched |
| Bottom header contacts · Vin 3vo GND SDA SCL RST | unmatched |
| Orientation sensor · BNO055 | unmatched |
| Support ICs · Unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
