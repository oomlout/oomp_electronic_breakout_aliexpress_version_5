<!-- oomp:readme:start -->
# WeAct STM32F411CEU6 Black Pill V3.1

AI-generated CAD images and instructions. Errors possible.

## Summary

F411 25M HSE

Positions estimated from listing diagram; measure before fit.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/stm32/black_pill/stm32f411ceu6/25mhz/usb_c/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009581155973.html)

## Details

[oom.lt/6949c2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_stm32_black_pill_stm32f411ceu6_25mhz_usb_c_black_pcb_aliexpress) · BIP39 **harsh evoke ring hello** · MD5-6 `6949C2`

PCB outline · 52.81 × 20.78 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_stm32_black_pill_stm32f411ceu6_25mhz_usb_c_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: stm32
taxonomy_5: black_pill
taxonomy_6: stm32f411ceu6
taxonomy_7: 25mhz
taxonomy_8: usb_c
taxonomy_9: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N090
webpage_aliexpress: https://www.aliexpress.com/item/1005009581155973.html
part_number_aliexpress: '1005009581155973'
sources:
  listing: https://www.aliexpress.com/item/1005009581155973.html
title: WeAct STM32F411CEU6 Black Pill V3.1
description: USB-C microcontroller board with two long header rows and a separate SWD connector.
variant: F411 25M HSE
identity_evidence: F411 25M HSE selected, excluding 8M HSE and extra flash options. Gallery 3 reverse
  marked WeAct Studio V3.1 with vacant SOIC-8 footprint. Distinct from STM32F103 Blue Pill.
listing_review:
  checked: '2026-12-29'
  item: '1005009581155973'
  store: WeAct Studio One Store
  selected_variant: F411 25M HSE
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 1 and 5 show two loose straight strips and right-angle four-pin strip. Gallery 2 labels the
    oscillator position for both versions.
  - Gallery 4 shows NRST, BOOT0 and KEY buttons, C13 and PWR indicators. No separate mounting holes evident.
  conflicts: []
breakout_pcb_width: 52.81
breakout_pcb_height: 20.78
geometry_evidence: 'WeAct gallery 4 dimensioned diagram, 52.81 x 20.78 mm, 15.22 mm row spacing. Positions
  estimated from diagram: first row centres x about 1.4 mm, top y 2.78 mm, bottom y 18.0 mm, SWD x 45.8
  mm y 6.4 mm. 2.54 mm pitch assumed from loose headers and checked against 19 intervals. 1.6 mm thickness
  and corner radius illustrative. Confirm actual dimensions and SWD placement before fit.'
observed_interface:
  reference: Gallery 4 USB-C left. Read rows from left, debug from top.
  row_spacing_mm: 15.22
  top: 5V G 3V3 B10 B2 B1 B0 A7 A6 A5 A4 A3 A2 A1 A0 R C15 C14 C13 VB
  bottom: B12 B13 B14 B15 A8 A9 A10 A11 A12 A15 B3 B4 B5 B6 B7 B8 B9 5V G 3V3
  debug: GND SCK DIO 3V3
open_questions:
- Verify exact oscillator and fitted MCU markings, pin pitch, hole diameters and edge offsets. Confirm
  USB-C overhang, board thickness and assembly heights.
study_review:
  checked: '2026-12-29'
  option: F411 25M HSE
  evidence: WeAct Studio One Store selected F411 25M HSE; product gallery 4 has dimensioned diagram and
    labelled two 20-contact edge rows plus 4-contact SWD. Gallery 1 shows loose headers.
thickness_mm: 1.6
corner_radius_mm: 0.5
mounting_holes: []
coordinate_system: Component face, USB-C left; X right and Y down from top left in mm.
electronics:
  function: WeAct STM32F411CEU6 Black Pill USB-C microcontroller development board.
  matching_notes: Selected 25 MHz HSE, not the 8MFlash option; loose two 20-way strips and four-way right-angle
    header pictured.
  unknowns: Supply path, electrical limits, fitted oscillator marking, USB-C projection, board thickness
    and contact dimensions need confirmation.
components:
- item: Top edge contacts
  quantity: 20
  marking: 5V through VB
  status: unmatched
- item: Bottom edge contacts
  quantity: 20
  marking: B12 through 3V3
  status: unmatched
- item: SWD contacts
  quantity: 4
  marking: GND SCK DIO 3V3
  status: unmatched
- item: STM32 microcontroller
  quantity: 1
  marking: STM32F411CEU6 per listing
  status: unmatched
- item: USB-C connector
  quantity: 1
  marking: USB-C
  status: unmatched
- item: Push buttons
  quantity: 3
  marking: NRST BOOT0 KEY
  status: unmatched
- item: Loose header strips
  quantity: 3
  marking: Two 20-way and one right-angle 4-way
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component side, USB-C left and SWD right.
  numbering: Both long rows left to right; SWD top to bottom.
  row_order: Top 20, bottom 20, SWD 4.
  placement: Location markers only; loose strips omitted.
  mounting_note: No separate mounting holes observed.
  model_note: Positions estimated from listing diagram; measure before fit.
  pinout_note: Labels transcribed from gallery 4; verify power path and debug polarity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_20
    inventory_item: Top edge contacts
    location_only: true
    location_basis: Gallery 4 estimated centres; 2.54 mm pitch assumed. Verify physical board.
    face: front
    pad1_mm:
    - 1.4
    - 2.78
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
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    - 19
    - 20
    signals:
    - J1_1
    - J1_2
    - J1_3
    - J1_4
    - J1_5
    - J1_6
    - J1_7
    - J1_8
    - J1_9
    - J1_10
    - J1_11
    - J1_12
    - J1_13
    - J1_14
    - J1_15
    - J1_16
    - J1_17
    - J1_18
    - J1_19
    - J1_20
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_20
    inventory_item: Bottom edge contacts
    location_only: true
    location_basis: Gallery 4 estimated centres; 2.54 mm pitch assumed. Verify physical board.
    face: front
    pad1_mm:
    - 1.4
    - 18.0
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
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    - 19
    - 20
    signals:
    - J2_1
    - J2_2
    - J2_3
    - J2_4
    - J2_5
    - J2_6
    - J2_7
    - J2_8
    - J2_9
    - J2_10
    - J2_11
    - J2_12
    - J2_13
    - J2_14
    - J2_15
    - J2_16
    - J2_17
    - J2_18
    - J2_19
    - J2_20
    label_edge: bottom
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: SWD contacts
    location_only: true
    location_basis: Gallery 4 estimated centres; 2.54 mm pitch assumed. Verify physical board.
    face: front
    pad1_mm:
    - 45.8
    - 6.4
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - J3_1
    - J3_2
    - J3_3
    - J3_4
    label_edge: right
  pin_names:
    J1_1: 5V
    J1_2: G
    J1_3: 3V3
    J1_4: B10
    J1_5: B2
    J1_6: B1
    J1_7: B0
    J1_8: A7
    J1_9: A6
    J1_10: A5
    J1_11: A4
    J1_12: A3
    J1_13: A2
    J1_14: A1
    J1_15: A0
    J1_16: R
    J1_17: C15
    J1_18: C14
    J1_19: C13
    J1_20: VB
    J2_1: B12
    J2_2: B13
    J2_3: B14
    J2_4: B15
    J2_5: A8
    J2_6: A9
    J2_7: A10
    J2_8: A11
    J2_9: A12
    J2_10: A15
    J2_11: B3
    J2_12: B4
    J2_13: B5
    J2_14: B6
    J2_15: B7
    J2_16: B8
    J2_17: B9
    J2_18: 5V
    J2_19: G
    J2_20: 3V3
    J3_1: GND
    J3_2: SCK
    J3_3: DIO
    J3_4: 3V3
  pin_descriptions:
    J1_1: 5V power rail label; direction and limits unverified.
    J1_2: Ground label; verify continuity.
    J1_3: 3V3 power rail label; direction and limits unverified.
    J1_4: STM32 port B10 label; alternate functions depend on firmware.
    J1_5: STM32 port B2 label; alternate functions depend on firmware.
    J1_6: STM32 port B1 label; alternate functions depend on firmware.
    J1_7: STM32 port B0 label; alternate functions depend on firmware.
    J1_8: STM32 port A7 label; alternate functions depend on firmware.
    J1_9: STM32 port A6 label; alternate functions depend on firmware.
    J1_10: STM32 port A5 label; alternate functions depend on firmware.
    J1_11: STM32 port A4 label; alternate functions depend on firmware.
    J1_12: STM32 port A3 label; alternate functions depend on firmware.
    J1_13: STM32 port A2 label; alternate functions depend on firmware.
    J1_14: STM32 port A1 label; alternate functions depend on firmware.
    J1_15: STM32 port A0 label; alternate functions depend on firmware.
    J1_16: Reset label; electrical behaviour unverified.
    J1_17: STM32 port C15 label; alternate functions depend on firmware.
    J1_18: STM32 port C14 label; alternate functions depend on firmware.
    J1_19: STM32 port C13 label; alternate functions depend on firmware.
    J1_20: VB power rail label; direction and limits unverified.
    J2_1: STM32 port B12 label; alternate functions depend on firmware.
    J2_2: STM32 port B13 label; alternate functions depend on firmware.
    J2_3: STM32 port B14 label; alternate functions depend on firmware.
    J2_4: STM32 port B15 label; alternate functions depend on firmware.
    J2_5: STM32 port A8 label; alternate functions depend on firmware.
    J2_6: STM32 port A9 label; alternate functions depend on firmware.
    J2_7: STM32 port A10 label; alternate functions depend on firmware.
    J2_8: STM32 port A11 label; alternate functions depend on firmware.
    J2_9: STM32 port A12 label; alternate functions depend on firmware.
    J2_10: STM32 port A15 label; alternate functions depend on firmware.
    J2_11: STM32 port B3 label; alternate functions depend on firmware.
    J2_12: STM32 port B4 label; alternate functions depend on firmware.
    J2_13: STM32 port B5 label; alternate functions depend on firmware.
    J2_14: STM32 port B6 label; alternate functions depend on firmware.
    J2_15: STM32 port B7 label; alternate functions depend on firmware.
    J2_16: STM32 port B8 label; alternate functions depend on firmware.
    J2_17: STM32 port B9 label; alternate functions depend on firmware.
    J2_18: 5V power rail label; direction and limits unverified.
    J2_19: Ground label; verify continuity.
    J2_20: 3V3 power rail label; direction and limits unverified.
    J3_1: Ground label; verify continuity.
    J3_2: SWD SCK signal label; verify connection.
    J3_3: SWD DIO signal label; verify connection.
    J3_4: 3V3 power rail label; direction and limits unverified.
  survey:
  - - Controller
    - STM32F411CEU6 per listing
  - - Clock
    - 25 MHz HSE selected
  - - Rows
    - Two 20-way plus 4-way SWD
  - - Geometry
    - Seller diagram and estimated offsets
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
| Top edge contacts · 5V through VB | unmatched |
| Bottom edge contacts · B12 through 3V3 | unmatched |
| SWD contacts · GND SCK DIO 3V3 | unmatched |
| STM32 microcontroller · STM32F411CEU6 per listing | unmatched |
| USB-C connector · USB-C | unmatched |
| Push buttons · NRST BOOT0 KEY | unmatched |
| Loose header strips · Two 20-way and one right-angle 4-way | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
