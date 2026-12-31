<!-- oomp:readme:start -->
# WAVGAT LIS3DH three-axis accelerometer

AI-generated CAD images and instructions. Errors possible.

## Summary

LIS3DH three-axis accelerometer, single pictured board

Seller size and provisional hole and contact locations.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/accelerometer/lis3dh/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012341609214.html)

## Details

[oom.lt/a0b586](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress) · BIP39 **pass promote marble margin** · MD5-6 `A0B586`

PCB outline · 28 × 8.8 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: accelerometer
taxonomy_6: lis3dh
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N096
webpage_aliexpress: https://www.aliexpress.com/item/1005012341609214.html
part_number_aliexpress: '1005012341609214'
sources:
  listing: https://www.aliexpress.com/item/1005012341609214.html
title: WAVGAT LIS3DH three-axis accelerometer
description: Motion sensor with I²C or SPI, two interrupt outputs and three analogue inputs.
variant: LIS3DH three-axis accelerometer, single pictured board
identity_evidence: Single module. Gallery 1 WAVGAT back and gallery 3 LIS3DH face show eleven pads, two
  mounting holes and an address jumper. Distinct from the eight-pin GY-291.
listing_review:
  checked: '2026-12-29'
  item: '1005012341609214'
  store: WAVGAT authorization Store
  selected_variant: LIS3DH three-axis accelerometer, single pictured board
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - With row above sensor, X points right, Y up and Z out of board. Seller table specifies 3.3 V input
    and 0x18 closed, 0x19 open, leave open for SPI.
  - Gallery 2 loose strip. Description 4 labels weight 1.2 g.
  conflicts:
  - Description 4 gives 9 mm, detailed panel 7 gives 8.8 mm. Panel 7 repeats SCL where photos and signal
    table indicate SDO.
breakout_pcb_width: 28
breakout_pcb_height: 8.8
hole_diameter_mm: 3
geometry_evidence:
  source: Seller description panel 7 gives 28 x 8.8 mm and 22.8 mm hole spacing, diameter 3 mm; another
    panel rounds height to 9 mm.
  estimate: Centres about 2.6 mm from long ends and 6.2 mm below header-side edge by proportion in gallery
    3. Header first centre about 1.3 mm from left and 1.0 mm from top, assumed 2.54 mm pitch. Thickness
    and corner radius illustrative; verify sample.
observed_interface:
  reference: Gallery 3 rotated with header along top, left to right. Description 8 functions.
  row: A3 A2 A1 INT1 INT2 CS SDO SDA SCL GND VCC
  signals: ADC3–1 inputs, FIFO/motion and secondary interrupts, SPI select, SPI MISO, I2C data or MOSI,
    I2C or SPI clock, return, supply.
open_questions:
- Check mounting offsets, actual short dimension, PCB thickness, header pitch and clearances. Verify fitted
  parts and address strap.
study_review:
  checked: '2026-12-29'
  option: LIS3DH three-axis accelerometer, single pictured board
  evidence: WAVGAT single pictured module; enlarged component-face gallery shows LIS3DH label, two holes,
    eleven contacts and an address solder jumper. Front silk reads SDO where one description panel repeats
    SCL.
thickness_mm: 1.6
corner_radius_mm: 0.2
mounting_holes:
- - -11.4
  - -1.8
- - 11.4
  - -1.8
coordinate_system: Component face, header at top, long axis horizontal. Contacts X right and Y down from
  upper left; holes centre-origin X right Y up.
electronics:
  function: LIS3DH three-axis accelerometer with serial interface, interrupt pins and analogue inputs.
  matching_notes: Front marked LIS3DH with address solder jumper. Seller says 3.3 V; GPIO tolerances and
    jumper behaviour need confirmation.
  unknowns: Exact sensor suffix, board supply limits, thickness and hole tolerances.
components:
- item: Header contacts
  quantity: 11
  marking: A3 A2 A1 INT1 INT2 CS SDO SDA SCL GND VCC
  status: unmatched
- item: Accelerometer IC
  quantity: 1
  marking: LIS3DH per front legend
  status: unmatched
- item: Address jumper
  quantity: 1
  marking: 0x18/0x19 on silk
  status: unmatched
- item: Loose header strip
  quantity: 1
  marking: 11 contacts
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Nominal 3 mm
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face, header top, long dimension horizontal.
  numbering: Header left to right.
  row_order: A3 through VCC.
  placement: Location markers only; loose strip omitted.
  mounting_note: Two 3 mm holes; spacing from seller diagram, offsets estimated.
  model_note: Seller size and provisional hole and contact locations.
  pinout_note: Front silkscreen takes priority over repeated SCL in seller dimension graphic.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_11
    inventory_item: Header contacts
    location_only: true
    location_basis: Gallery 3 estimated centres, assumed 2.54 mm pitch.
    face: front
    pad1_mm:
    - 1.3
    - 1.0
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
    - 7
    - 8
    - 9
    - 10
    - 11
    signals:
    - A3
    - A2
    - A1
    - INT1
    - INT2
    - CS
    - SDO
    - SDA
    - SCL
    - GND
    - VCC
    label_edge: top
  pin_names:
    A3: A3
    A2: A2
    A1: A1
    INT1: INT1
    INT2: INT2
    CS: CS
    SDO: SDO
    SDA: SDA
    SCL: SCL
    GND: GND
    VCC: VCC
  pin_descriptions:
    A3: Analogue input 3; permitted range unverified.
    A2: Analogue input 2; permitted range unverified.
    A1: Analogue input 1; permitted range unverified.
    INT1: Accelerometer interrupt 1.
    INT2: Accelerometer interrupt 2.
    CS: SPI chip-select; mode selection details need verification.
    SDO: SPI data output or address selection; verify strap.
    SDA: I2C data or SPI data input.
    SCL: I2C or SPI clock.
    GND: Ground return.
    VCC: Supply input; seller says 3.3 V, limits unverified.
  survey:
  - - Sensor
    - LIS3DH
  - - Interfaces
    - I2C or SPI
  - - Holes
    - Two, nominal 3 mm
  - - Geometry
    - Seller diagram and photo offsets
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
| Header contacts · A3 A2 A1 INT1 INT2 CS SDO SDA SCL GND VCC | unmatched |
| Accelerometer IC · LIS3DH per front legend | unmatched |
| Address jumper · 0x18/0x19 on silk | unmatched |
| Loose header strip · 11 contacts | unmatched |
| Mounting holes · Nominal 3 mm | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
