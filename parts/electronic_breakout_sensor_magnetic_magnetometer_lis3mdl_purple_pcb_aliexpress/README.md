<!-- oomp:readme:start -->
# LIS3MDL three-axis magnetometer

AI-generated CAD images and instructions. Errors possible.

## Summary

welded

Socket body approximate; verify socket orientation and shell clearances.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/magnetic/magnetometer/lis3mdl/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010279889278.html)

## Details

[oom.lt/6a7e14](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress) · BIP39 **heavy vague appear horse** · MD5-6 `6A7E14`

PCB outline · 25.4 × 17.8 mm<br>
[Part folder](./) · `electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: magnetic
taxonomy_5: magnetometer
taxonomy_6: lis3mdl
taxonomy_7: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N130
webpage_aliexpress: https://www.aliexpress.com/item/1005010279889278.html
part_number_aliexpress: '1005010279889278'
sources:
  listing: https://www.aliexpress.com/item/1005010279889278.html
title: LIS3MDL three-axis magnetometer
description: Digital compass board with fitted eight-pin header and four-way I²C socket.
variant: welded
identity_evidence: Welded option gallery 8 shows LIS3MDL label, two holes, protruding pins and side connector.
  Distinct from LIS3DH accelerometer and integrated orientation units.
listing_review:
  checked: '2026-12-29'
  item: '1005010279889278'
  store: KAIH Chip Store
  selected_variant: welded
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Panel 3 shows 0x1C default and 0x1E alternate. From front with header below, X points up and Y left.
    Panel 4 specifies sensor centred on PCB.
  conflicts:
  - Unwelded option also appears soldered. Panel 1 pin map viewed from reverse. Claimed Adafruit 4479
    equivalence does not establish identical geometry.
breakout_pcb_width: 25.4
breakout_pcb_height: 17.8
hole_diameter_mm: 2.5
mounting_holes:
- - -10.16
  - 6.36
- - 10.16
  - 6.36
coordinate_system: Centre of PCB in mm, +X right +Y up. Front view with header below.
geometry_evidence:
  source: Seller description 4 YRTEK-LIS3MDL V1.3 dimension view. Hole centres inset 2.54 mm on adjacent
    edges, symmetric. Header omitted from height.
  height_without_header_mm: 4.1
  height_tolerance_mm: 0.1
  estimated_placement: Header first contact x 3.81 y 16 mm, 2.54 mm pitch. Side socket solder contacts
    x 22.8 y 6.3 through 9.3 mm at 1 mm pitch, estimated from photo; socket shell and header envelope
    illustrative. Thickness and corner radius estimated. Confirm against sample.
observed_interface:
  reference: Description 4 component side, from left and from top. Panel 1 opposite view.
  row: DRDY INT CS SDO SDA SCL GND VCC
  pitch_mm: 2.54
  right: SCL SDA VCC GND
  socket: SH1.0-4P
  socket_pitch_mm: 1
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S1281b0c75e3842c7a58f696d359d5885s.pdf
  status: Unverified listing link.
open_questions:
- Verify connector placement, PCB thickness, corner arcs, solder protrusions, strap state, sensor marking
  and device axes.
study_review:
  checked: '2026-12-29'
  option: welded
  evidence: Welded option selected; seller YRTEK-LIS3MDL V1.3 drawing supplies PCB and hole dimensions
    and connector pinout. Front photo shows eight fitted pins at lower edge and four-way socket on right;
    reverse diagram is mirrored.
thickness_mm: 1.6
corner_radius_mm: 2.5
electronics:
  function: Three-axis LIS3MDL magnetic sensor with I2C/SPI interface and I2C socket.
  axes: Seller indicates X up and Y left with contacts below.
  unknowns: Verify sensor marking, I2C strap setting, supply limits, axes and connector mating orientation.
components:
- item: Header contacts
  quantity: 8
  marking: DRDY INT CS SDO SDA SCL GND VCC
  status: unmatched
- item: I2C socket contacts
  quantity: 4
  marking: SCL SDA VCC GND per seller
  status: unmatched
- item: Side socket
  quantity: 1
  marking: SH1.0-4P per seller
  status: unmatched
- item: Magnetometer
  quantity: 1
  marking: LIS3MDL per listing
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Upper corners
  status: unmatched
- item: Passives and regulator
  marking: Unverified
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Component face, mounting holes above, header below, socket right.
  numbering: Header left to right; socket top to bottom as viewed from component face.
  row_order: DRDY INT CS SDO SDA SCL GND VCC; socket SCL SDA VCC GND.
  placement: Contact centres estimated; marker rows only, socket mating footprint not modelled.
  mounting_note: Two 2.5 mm holes at seller-dimensioned centres.
  model_note: Socket body approximate; verify socket orientation and shell clearances.
  pinout_note: Seller drawing is reverse view; check contact order and continuity on hardware.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    inventory_item: Header contacts
    location_only: true
    location_basis: Photo-estimated centres; pitch per seller.
    face: front
    pad1_mm:
    - 3.81
    - 16
    pitch_mm: 2.54
    marker_mm: 0.5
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
    signals:
    - DRDY
    - INT
    - CS
    - SDO
    - SDA
    - SCL
    - GND
    - VCC
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: I2C socket contacts
    location_only: true
    location_basis: Photo-estimated centres; pitch per seller.
    face: front
    pad1_mm:
    - 22.8
    - 6.3
    pitch_mm: 1
    marker_mm: 0.5
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - SCL2
    - SDA2
    - VCC2
    - GND2
    label_edge: right
  pin_names:
    DRDY: DRDY
    INT: INT
    CS: CS
    SDO: SDO
    SDA: SDA
    SCL: SCL
    GND: GND
    VCC: VCC
    SCL2: SCL
    SDA2: SDA
    VCC2: VCC
    GND2: GND
  pin_descriptions:
    DRDY: Data-ready output; configuration unverified.
    INT: Interrupt output; configuration unverified.
    CS: SPI chip select or interface selection; verify straps.
    SDO: SPI data output or I2C address select; verify straps.
    SDA: I2C data or SPI data input.
    SCL: I2C clock or SPI clock.
    GND: Ground reference.
    VCC: Module supply; verify allowed range.
    SCL2: Side socket clock per seller; verify continuity.
    SDA2: Side socket data per seller; verify continuity.
    VCC2: Side socket supply per seller; verify continuity.
    GND2: Side socket ground per seller; verify continuity.
  survey:
  - - Sensor
    - LIS3MDL per seller
  - - Host
    - I2C or SPI header
  - - Socket
    - Four-contact side connector
  - - Geometry
    - Seller drawing and estimated contact positions
study_geometry:
  basis: Side socket envelope estimated from gallery; actual height and mating opening unverified.
  boxes:
  - - Socket
    - white
    - 24.2
    - 7.8
    - 0
    - 3.4
    - 5
    - 3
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
| Header contacts · DRDY INT CS SDO SDA SCL GND VCC | unmatched |
| I2C socket contacts · SCL SDA VCC GND per seller | unmatched |
| Side socket · SH1.0-4P per seller | unmatched |
| Magnetometer · LIS3MDL per listing | unmatched |
| Mounting holes · Upper corners | unmatched |
| Passives and regulator · Unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
