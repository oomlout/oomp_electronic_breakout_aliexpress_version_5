<!-- oomp:readme:start -->
# MAX7219 eight-digit serial LED display

AI-generated CAD images and instructions. Errors possible.

## Summary

8 digital tube

Display bodies and driver envelope not modelled; headers supplied loose.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/seven_segment/max7219/8_digit/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010254471499.html)

## Details

[oom.lt/9181d3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_seven_segment_max7219_8_digit_blue_pcb_aliexpress) · BIP39 **muscle attend square unveil** · MD5-6 `9181D3`

PCB outline · 83 × 15 mm<br>
[Part folder](./) · `electronic_breakout_output_display_seven_segment_max7219_8_digit_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: seven_segment
taxonomy_6: max7219
taxonomy_7: 8_digit
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N079
webpage_aliexpress: https://www.aliexpress.com/item/1005010254471499.html
part_number_aliexpress: '1005010254471499'
sources:
  listing: https://www.aliexpress.com/item/1005010254471499.html
title: MAX7219 eight-digit serial LED display
description: Blue numeric display carrier with two four-digit blocks, a rear driver and separate input
  and cascade rows.
variant: 8 digital tube
identity_evidence: 8 digital tube selected, galleries 2 and 4 show eight seven-segment positions with
  decimal points. Distinct from the four-module MAX7219 matrix.
listing_review:
  checked: '2026-12-29'
  item: '1005010254471499'
  store: Shenzhen Hongtai Technology Co. Store Store
  selected_variant: 8 digital tube
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 1 shows two white display bodies with faint HS420361K-32-like marks. Seller describes 0.36
    inch common cathode blocks. Gallery 3 shows a 24-lead package, R1, C1 and D1.
  - Four corner holes and two loose five-pin strips pictured. Emission colour unknown.
  conflicts:
  - Seller mentions fitted studs and removable display sockets but photos do not establish that hardware.
    Confirm LOAD and CS mapping.
breakout_pcb_width: 83
breakout_pcb_height: 15
geometry_evidence: Gallery 2 explicitly approximates both dimensions with digits upright. Tolerance unspecified.
  Hole centres and 2.4 mm bore estimated from seller image scaled against approximate 83 mm width; verify
  before CAD fit. Thickness and square corners illustrative. Header pitch and positions estimated.
observed_interface:
  reference: Gallery 2 front left and gallery 3 reverse left viewed from their respective faces, top down.
  input: VCC GND DIN CS CLK
  cascade: VCC GND DOUT LOAD CLK
  signals:
    VCC: Supply
    GND: Return
    DIN: Serial data in
    CS: Chip select
    CLK: Serial clock
    DOUT: Cascade data output
    LOAD: Load strobe
open_questions:
- Check driver marking, display suffix and colour, header pitch, mounting offsets and diameters, stack
  height and cascade wiring.
study_review:
  checked: '2026-12-29'
  option: 8 digital tube
  evidence: Live Shenzhen Hongtai listing has 8 digital tube selected; image shows two four-digit blocks,
    corner holes, two five-contact rows and approximately 83 × 15 mm PCB.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -38.4
  - 5.1
- - 38.4
  - 5.1
- - -38.4
  - -5.1
- - 38.4
  - -5.1
hole_diameter_mm: 2.4
coordinate_system: Digits upright, input left, cascade right; contact positions top-left origin, holes
  centre-origin X right Y up.
electronics:
  function: Serial eight-digit seven-segment LED display.
  matching_notes: Seller identifies MAX7219, two four-digit common-cathode blocks.
  unknowns: Emission colour, controller marking, voltage and cascade control continuity unverified.
components:
- item: Input header contacts
  quantity: 5
  marking: VCC GND DIN CS CLK
  status: unmatched
- item: Cascade header contacts
  quantity: 5
  marking: VCC GND DOUT LOAD CLK
  status: unmatched
- item: Four-digit display blocks
  quantity: 2
  marking: HS420361K-32-like, unverified
  status: unmatched
- item: Display driver
  quantity: 1
  marking: MAX7219 per seller
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Digits upright, input left, cascade right.
  numbering: Rows top to bottom; cascade order reflected from rear view.
  row_order: Input, cascade.
  placement: Location markers only.
  mounting_note: Four hole centres and diameter estimated from photo, not measured.
  model_note: Display bodies and driver envelope not modelled; headers supplied loose.
  pinout_note: Confirm CS and LOAD continuity and supply range before cascading.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Input header contacts
    location_only: true
    location_basis: Estimated from seller image and provisional 2.54 mm pitch; confirm spacing and orientation.
    face: front
    pad1_mm:
    - 8
    - 2.42
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC_I
    - GND_I
    - DIN
    - CS
    - CLK_I
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_5
    inventory_item: Cascade header contacts
    location_only: true
    location_basis: Estimated from seller image and provisional 2.54 mm pitch; confirm spacing and orientation.
    face: front
    pad1_mm:
    - 75
    - 2.42
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC_O
    - GND_O
    - DOUT
    - LOAD
    - CLK_O
    label_edge: right
  pin_names:
    VCC_I: VCC
    GND_I: GND
    DIN: DIN
    CS: CS
    CLK_I: CLK
    VCC_O: VCC
    GND_O: GND
    DOUT: DOUT
    LOAD: LOAD
    CLK_O: CLK
  pin_descriptions:
    VCC_I: Input supply; verify operating voltage.
    GND_I: Input ground.
    DIN: Serial data input.
    CS: Chip-select label; verify relation to LOAD.
    CLK_I: Serial clock input.
    VCC_O: Cascade supply label; continuity unverified.
    GND_O: Cascade ground label; continuity unverified.
    DOUT: Cascade serial data output.
    LOAD: Cascade load label; verify relation to CS.
    CLK_O: Cascade clock label; continuity unverified.
  survey:
  - - Display
    - Eight digits
  - - Driver
    - MAX7219 per seller
  - - Interface
    - Input and cascade
  - - Colour
    - Unverified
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
| Input header contacts · VCC GND DIN CS CLK | unmatched |
| Cascade header contacts · VCC GND DOUT LOAD CLK | unmatched |
| Four-digit display blocks · HS420361K-32-like, unverified | unmatched |
| Display driver · MAX7219 per seller | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
