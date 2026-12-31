<!-- oomp:readme:start -->
# TTP229 sixteen-key capacitive touch panel

AI-generated CAD images and instructions. Errors possible.

## Summary

Single TTP229 16-channel touch panel

Key shapes, option pad positions and hole geometry not yet modelled.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/touch/capacitive/ttp229/16_key/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/32764970884.html)

## Details

[oom.lt/655b9f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_touch_capacitive_ttp229_16_key_blue_pcb_aliexpress) · BIP39 **grab table sure father** · MD5-6 `655B9F`

PCB outline · 49.3 × 64.5 mm<br>
[Part folder](./) · `electronic_breakout_input_touch_capacitive_ttp229_16_key_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: touch
taxonomy_5: capacitive
taxonomy_6: ttp229
taxonomy_7: 16_key
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N072
webpage_aliexpress: https://www.aliexpress.com/item/32764970884.html
part_number_aliexpress: '32764970884'
sources:
  listing: https://www.aliexpress.com/item/32764970884.html
title: TTP229 sixteen-key capacitive touch panel
description: Four-by-four numbered touch keypad with serial signals, eight additional outputs and two
  option pad banks.
variant: Single TTP229 16-channel touch panel
identity_evidence: Single TTP229 panel. Gallery 1 shows keys 1 through 16, two holes by the 12-pin header
  and a wide controller package. Distinct from single-key TTP223.
listing_review:
  checked: '2026-12-29'
  item: '32764970884'
  store: WAVGAT Official Store
  selected_variant: Single TTP229 16-channel touch panel
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 6 zoom shows U1 with faint 229BSF-like marking and two groups of eight unpopulated pads. Reverse
    in gallery 4. Seller describes selectable operating modes and power indicator.
  conflicts:
  - Supplier repeats 2.4 V as both limits. Supply range and factory key mode are unresolved.
breakout_pcb_width: 49.3
breakout_pcb_height: 64.5
geometry_evidence: Seller PCB size, portrait as gallery 1, keys upright. No tolerance provided. Thickness
  and square corners illustrative; header 2.54 mm pitch and centre estimated from photograph, not measured.
observed_interface:
  reference: Galleries 1 and 6, keys upright, header at top. Check fourth legend before wiring.
  left_to_right: VCC GND SCL SDO OUT1 OUT2 OUT3 OUT4 OUT5 OUT6 OUT7 OUT8
open_questions:
- Confirm full controller marking, serial protocol, 16-key selection, jumper roles, header pitch, key
  centres and mounting geometry.
study_review:
  checked: '2026-12-29'
  option: Single TTP229 16-channel touch panel
  evidence: Live WAVGAT single listing shows blue 4×4 numbered touch keypad, 12-position header, two nearby
    mounting holes and TTP229-style controller.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Keypad upright, header along top; X right and Y down.
electronics:
  function: Sixteen-key capacitive touch panel with serial and individual outputs.
  matching_notes: Seller calls controller TTP229; marking faint.
  unknowns: Supply limits, serial mode, factory mode and option pad roles unverified.
components:
- item: Header contacts
  quantity: 12
  marking: VCC GND SCL SDO OUT1–OUT8
  status: unmatched
- item: Touch electrodes
  quantity: 16
  marking: 1 to 16
  status: unmatched
- item: Touch controller
  quantity: 1
  marking: TTP229 per seller
  status: unmatched
- item: Option pad banks
  quantity: 2
  marking: Functions unverified
  status: unmatched
- item: Status indicator
  quantity: 1
  marking: Unverified
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Keys upright, header top.
  numbering: Header left to right as visible; fourth legend uncertain.
  row_order: 12-position header.
  placement: Approximate location markers.
  mounting_note: Two holes near header visible; positions and diameters unmeasured and omitted.
  model_note: Key shapes, option pad positions and hole geometry not yet modelled.
  pinout_note: Confirm supply range, fourth header label, option jumper functions and mode before wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_12
    inventory_item: Header contacts
    location_only: true
    location_basis: Estimated from selected image; 2.54 mm pitch and row centre need confirmation.
    face: front
    pad1_mm:
    - 10.68
    - 3.5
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
    signals:
    - VCC
    - GND
    - SCL
    - SDO
    - OUT1
    - OUT2
    - OUT3
    - OUT4
    - OUT5
    - OUT6
    - OUT7
    - OUT8
    label_edge: top
  pin_names:
    VCC: VCC
    GND: GND
    SCL: SCL
    SDO: SDO
    OUT1: OUT1
    OUT2: OUT2
    OUT3: OUT3
    OUT4: OUT4
    OUT5: OUT5
    OUT6: OUT6
    OUT7: OUT7
    OUT8: OUT8
  pin_descriptions:
    VCC: Supply input; range unverified.
    GND: Ground return.
    SCL: Clock label; protocol and levels unverified.
    SDO: Serial data label; fourth legend needs confirmation.
    OUT1: Individual output label; mode and polarity unverified.
    OUT2: Individual output label; mode and polarity unverified.
    OUT3: Individual output label; mode and polarity unverified.
    OUT4: Individual output label; mode and polarity unverified.
    OUT5: Individual output label; mode and polarity unverified.
    OUT6: Individual output label; mode and polarity unverified.
    OUT7: Individual output label; mode and polarity unverified.
    OUT8: Individual output label; mode and polarity unverified.
  survey:
  - - Keys
    - 16, arranged 4 × 4
  - - Output
    - Serial plus eight labelled outputs
  - - Options
    - Two pad banks
  - - Mode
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
| Header contacts · VCC GND SCL SDO OUT1–OUT8 | unmatched |
| Touch electrodes · 1 to 16 | unmatched |
| Touch controller · TTP229 per seller | unmatched |
| Option pad banks · Functions unverified | unmatched |
| Status indicator · Unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
