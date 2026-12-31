<!-- oomp:readme:start -->
# SH1106 1.3 inch blue OLED display

AI-generated CAD images and instructions. Errors possible.

## Summary

1.3 inch Blue OLED

Bottom recess and OLED stack are not modelled in this draft; verify before fit.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/oled/sh1106/i2c/blue_screen/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006099414855.html)

## Details

[oom.lt/d07a92](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress) · BIP39 **spare stand sausage syrup** · MD5-6 `D07A92`

PCB outline · 35.4 × 33.5 mm<br>
[Part folder](./) · `electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: oled
taxonomy_6: sh1106
taxonomy_7: i2c
taxonomy_8: blue_screen
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N074
webpage_aliexpress: https://www.aliexpress.com/item/1005006099414855.html
part_number_aliexpress: '1005006099414855'
sources:
  listing: https://www.aliexpress.com/item/1005006099414855.html
title: SH1106 1.3 inch blue OLED display
description: Monochrome 128×64 I²C display with four mounting holes, rear address selector and recessed
  flex connection.
variant: 1.3 inch Blue OLED
identity_evidence: 1.3 inch Blue OLED, gallery 8. SH1106 named in specifications and panel 2. VCC first
  on the front photo and larger carrier distinguish this from the existing 0.96 inch SSD1306.
listing_review:
  checked: '2026-12-29'
  item: '1005006099414855'
  store: Funkeydo Store
  selected_variant: 1.3 inch Blue OLED
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Rear reads 1.3 OLED IIC V1.0, with 0x78 and 0x7A selection labels. Confirm address notation. Panel
    2 lists MC130VW/MC130VB and 29.42 × 14.7 mm active area.
  conflicts:
  - Panel 8 drawing swaps VCC and GND compared with selected photo and interface table. Use the photo
    order. Mechanical drawing may represent a related revision.
breakout_pcb_width: 35.4
breakout_pcb_height: 33.5
geometry_evidence: Panel 8 dimension drawing, consistent with panel 2 size after orientation. Display
  face up, pins along top. Provisional pending revision match. No carrier tolerances. Four holes and 3
  mm diameter from related drawing, provisionally applied; compare selected carrier before fabrication.
  Thickness and square corners illustrative; lower flex recess remains an open geometry check.
outline_observations:
  reference: Panel 8 in mm, top-left origin, +x right +y down. Mechanical reference only.
  holes_xy_mm:
  - - 2.5
    - 2.5
  - - 32.9
    - 2.5
  - - 2.5
    - 31
  - - 32.9
    - 31
  hole_diameter_mm: 3
  ring_diameter_mm: 4.5
  header_pitch_mm: 2.54
  header_inset_mm: 2
  lower_recess_width_mm: 14
  lower_recess_depth_mm: 3
  panel_mm:
  - 34.5
  - 23
  panel_side_inset_mm: 0.45
observed_interface:
  reference: Gallery 8 and panels 3 and 7 front, left to right.
  pins: VCC GND SCL SDA
  signals:
    VCC: Supply
    GND: Ground
    SCL: I²C clock
    SDA: I²C data
open_questions:
- Confirm mechanical drawing matches selected board, actual address, power polarity, thickness, pin projection,
  OLED stack and flex clearances.
study_review:
  checked: '2026-12-29'
  option: 1.3 inch Blue OLED
  evidence: Live Funkeydo listing has 1.3 inch Blue OLED selected. Front image shows VCC GND SCL SDA,
    four corner holes and bottom flex recess.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -15.2
  - 14.25
- - 15.2
  - 14.25
- - -15.2
  - -14.25
- - 15.2
  - -14.25
hole_diameter_mm: 3.0
coordinate_system: Display side, header at top; contact coordinates top-left origin, holes centre-origin
  X right Y up.
electronics:
  function: 128 × 64 monochrome OLED display with I2C interface.
  matching_notes: Selected blue variant; seller identifies SH1106.
  unknowns: Voltage range, 7-bit address and rear selector mapping unverified.
components:
- item: Header contacts
  quantity: 4
  marking: VCC GND SCL SDA
  status: unmatched
- item: OLED panel
  quantity: 1
  marking: 1.3 inch blue
  status: unmatched
- item: OLED controller
  quantity: 1
  marking: SH1106 per seller
  status: unmatched
- item: Address selector
  quantity: 1
  marking: 0x78 and 0x7A
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Display face up, header top.
  numbering: Header left to right per selected photo.
  row_order: Four-contact header.
  placement: Location markers only.
  mounting_note: Four 3 mm holes positioned from seller drawing, revision match provisional.
  model_note: Bottom recess and OLED stack are not modelled in this draft; verify before fit.
  pinout_note: Selected photo VCC first; related dimension drawing swaps power pins. Verify actual module.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header contacts
    location_only: true
    location_basis: Drawing states 2.54 mm pitch and 2 mm top inset; row centred provisionally.
    face: front
    pad1_mm:
    - 13.89
    - 2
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
    - VCC
    - GND
    - SCL
    - SDA
    label_edge: top
  pin_names:
    VCC: VCC
    GND: GND
    SCL: SCL
    SDA: SDA
  pin_descriptions:
    VCC: Supply input; polarity and voltage range require checking.
    GND: Ground return; selected photo order differs from a related drawing.
    SCL: I2C clock.
    SDA: I2C data.
  survey:
  - - Display
    - 1.3 inch blue 128 × 64
  - - Controller
    - SH1106 per seller
  - - Address
    - Rear selector; notation unverified
  - - Outline
    - Bottom recess not yet modelled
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
| Header contacts · VCC GND SCL SDA | unmatched |
| OLED panel · 1.3 inch blue | unmatched |
| OLED controller · SH1106 per seller | unmatched |
| Address selector · 0x78 and 0x7A | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
