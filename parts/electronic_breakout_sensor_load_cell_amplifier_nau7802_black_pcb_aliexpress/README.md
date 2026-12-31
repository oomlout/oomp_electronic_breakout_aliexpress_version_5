<!-- oomp:readme:start -->
# NAU7802 I²C bridge ADC

AI-generated CAD images and instructions. Errors possible.

## Summary

NAU7802 ADC with loose terminals

Socket envelopes approximate; contact markers do not establish mating pinout.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/load_cell/amplifier/nau7802/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005011531954896.html)

## Details

[oom.lt/e2703d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress) · BIP39 **tiny limit farm second** · MD5-6 `E2703D`

PCB outline · 25.5 × 22.8 mm<br>
[Part folder](./) · `electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: load_cell
taxonomy_5: amplifier
taxonomy_6: nau7802
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N133
webpage_aliexpress: https://www.aliexpress.com/item/1005011531954896.html
part_number_aliexpress: '1005011531954896'
sources:
  listing: https://www.aliexpress.com/item/1005011531954896.html
title: NAU7802 I²C bridge ADC
description: 24-bit bridge sensor converter with programmable gain and two side I²C sockets.
variant: NAU7802 ADC with loose terminals
identity_evidence: Sole option. Gallery 4 shows Nuvoton NAU7802 marking, two loose two-pole terminals
  and six-pin strip. Gallery 3 confirms NAU7802 and 0x2A. Different from HX711.
listing_review:
  checked: '2026-12-29'
  item: '1005011531954896'
  store: Shenzhen Module Studio Co., Ltd Store
  selected_variant: NAU7802 ADC with loose terminals
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Four corner holes and two side receptacles. Rear labels Red Black White Green across bridge row in
    reverse view. Seller drawing states approximately 4.3 g.
  conflicts:
  - Two ADC channels claimed, only one bridge terminal group visible. Rear says 3–5 V logic while text
    gives 2.7–5.5 V. Five mm listed height excludes or may exclude loose hardware.
breakout_pcb_width: 25.5
breakout_pcb_height: 22.8
geometry_evidence:
  basis: Gallery 5 gives 25.5 x 22.8 mm. Hole centres approximately x 2.45,23.05 y 2.5,20.3 and bores
    about 3 mm; bridge row x 7 y 3.8 with approximately 3.5 mm spacing; header x 6.4 y 20.4 with 2.54
    mm assumed pitch. Side socket solder contacts estimated x 4 and 21.5, first y 9.3, 1 mm pitch.
  uncertainty: All positions, hole diameter, pitch and socket dimensions are photo estimates; measure
    hardware. Thickness and corner radii illustrative.
observed_interface:
  reference: Galleries 4 and 7 component face from left
  top: A+ A− E− E+
  bottom: VIN AV GND SCL SDA DRDY
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S73c460f000ba42c89ff350dd19c016deG.pdf
  status: Unverified listing link.
open_questions:
- Check terminal and header pitch, AV function, polarity, second channel access, corner hole offsets,
  connector heights and cable clearance.
study_review:
  checked: '2026-12-29'
  option: NAU7802 ADC with loose terminals
  evidence: Single NAU7802 option with loose two-pole terminal blocks and six-pin strip. Dimensioned gallery
    5 shows 25.5 x 22.8 mm PCB, four corner holes, bridge and header rows, and two side I2C sockets.
thickness_mm: 1.6
corner_radius_mm: 1.5
mounting_holes:
- - -10.3
  - 8.9
- - 10.3
  - 8.9
- - -10.3
  - -8.9
- - 10.3
  - -8.9
hole_diameter_mm: 3.0
coordinate_system: Component face bridge terminals at top, header bottom. Contacts use top-left origin
  X right Y down; mounting holes use centre origin X right Y up.
electronics:
  function: NAU7802 24-bit bridge ADC with I2C host interface.
  unknowns: AV function, signal polarity, side-socket contact order and supply limits need confirmation;
    seller claims 2.7–5.5 V but rear says 3–5 V logic.
components:
- item: Bridge contacts
  quantity: 4
  marking: A+ A− E− E+
  status: unmatched
- item: Host contacts
  quantity: 6
  marking: VIN AV GND SCL SDA DRDY
  status: unmatched
- item: Left socket contacts
  quantity: 4
  marking: I2C socket; order unverified
  status: unmatched
- item: Right socket contacts
  quantity: 4
  marking: I2C socket; order unverified
  status: unmatched
- item: I2C sockets
  quantity: 2
  marking: Qwiic compatible per seller
  status: unmatched
- item: ADC IC
  quantity: 1
  marking: NAU7802
  status: unmatched
- item: Mounting holes
  quantity: 4
  marking: At corners
  status: unmatched
- item: Loose connectors
  marking: Two 2-way terminal blocks and 6-pin strip
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face, bridge row top, host row bottom.
  numbering: Both rows left to right; side contacts top to bottom.
  row_order: Bridge A+ A− E− E+; host VIN AV GND SCL SDA DRDY; side socket assignments unverified.
  placement: Approximate contact markers only; loose terminal blocks and header omitted.
  mounting_note: Four photo-estimated mounting bores.
  model_note: Socket envelopes approximate; contact markers do not establish mating pinout.
  pinout_note: Verify bridge polarity, AV and both socket contact orders before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Bridge contacts
    location_only: true
    location_basis: Gallery dimension and photo-estimated centres; pitch approximate.
    face: front
    pad1_mm:
    - 7
    - 3.8
    pitch_mm: 3.5
    marker_mm: 0.5
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - A_POS
    - A_NEG
    - E_NEG
    - E_POS
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Host contacts
    location_only: true
    location_basis: Gallery dimension and photo-estimated centres; pitch approximate.
    face: front
    pad1_mm:
    - 6.4
    - 20.4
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
    signals:
    - VIN
    - AV
    - GND
    - SCL
    - SDA
    - DRDY
    label_edge: bottom
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Left socket contacts
    location_only: true
    location_basis: Gallery dimension and photo-estimated centres; pitch approximate.
    face: front
    pad1_mm:
    - 4
    - 9.3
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
    - L1
    - L2
    - L3
    - L4
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Right socket contacts
    location_only: true
    location_basis: Gallery dimension and photo-estimated centres; pitch approximate.
    face: front
    pad1_mm:
    - 21.5
    - 9.3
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
    - R1
    - R2
    - R3
    - R4
    label_edge: right
  pin_names:
    A_POS: A+
    A_NEG: A−
    E_NEG: E−
    E_POS: E+
    VIN: VIN
    AV: AV
    GND: GND
    SCL: SCL
    SDA: SDA
    DRDY: DRDY
    L1: L1
    L2: L2
    L3: L3
    L4: L4
    R1: R1
    R2: R2
    R3: R3
    R4: R4
  pin_descriptions:
    A_POS: Bridge positive signal per marking.
    A_NEG: Bridge negative signal per marking.
    E_NEG: Bridge excitation negative per marking.
    E_POS: Bridge excitation positive per marking.
    VIN: Module supply; limits unverified.
    AV: Analogue-voltage label; function and direction unverified.
    GND: Ground reference.
    SCL: I2C clock.
    SDA: I2C data.
    DRDY: Data-ready signal; mode unverified.
    L1: Socket contact location only; verify physical pin and signal order.
    L2: Socket contact location only; verify physical pin and signal order.
    L3: Socket contact location only; verify physical pin and signal order.
    L4: Socket contact location only; verify physical pin and signal order.
    R1: Socket contact location only; verify physical pin and signal order.
    R2: Socket contact location only; verify physical pin and signal order.
    R3: Socket contact location only; verify physical pin and signal order.
    R4: Socket contact location only; verify physical pin and signal order.
  survey:
  - - ADC
    - NAU7802
  - - Bridge
    - Four contacts
  - - Host
    - I2C and DRDY
  - - Sockets
    - Two; individual signals unverified
  - - Geometry
    - Seller outline; positions estimated
study_geometry:
  basis: Two approximate side socket envelopes from gallery; openings and true pin placement unverified.
  boxes:
  - - SocketLeft
    - white
    - 2.2
    - 10.8
    - 0
    - 4.4
    - 6
    - 3
  - - SocketRight
    - white
    - 23.3
    - 10.8
    - 0
    - 4.4
    - 6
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
| Bridge contacts · A+ A− E− E+ | unmatched |
| Host contacts · VIN AV GND SCL SDA DRDY | unmatched |
| Left socket contacts · I2C socket; order unverified | unmatched |
| Right socket contacts · I2C socket; order unverified | unmatched |
| I2C sockets · Qwiic compatible per seller | unmatched |
| ADC IC · NAU7802 | unmatched |
| Mounting holes · At corners | unmatched |
| Loose connectors · Two 2-way terminal blocks and 6-pin strip | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
