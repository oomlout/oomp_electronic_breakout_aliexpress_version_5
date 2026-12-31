<!-- oomp:readme:start -->
# GUVA-S12SD UV sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

GUVA-S12SD module and three-pin strip

Optical package envelope is approximate; preserve optical clearance.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/ultraviolet/analog/guva_s12sd/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010022028049.html)

## Details

[oom.lt/a11679](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress) · BIP39 **patient record dust dog** · MD5-6 `A11679`

PCB outline · 27 × 11 mm<br>
[Part folder](./) · `electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: ultraviolet
taxonomy_5: analog
taxonomy_6: guva_s12sd
taxonomy_7: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N127
webpage_aliexpress: https://www.aliexpress.com/item/1005010022028049.html
part_number_aliexpress: '1005010022028049'
sources:
  listing: https://www.aliexpress.com/item/1005010022028049.html
title: GUVA-S12SD UV sensor
description: Analogue ultraviolet detector with an amplifier and three-pin interface.
variant: GUVA-S12SD module and three-pin strip
identity_evidence: Sole GUVA-S12SD listing. Gallery 1 shows white optical package between two mounting
  holes and eight-lead amplifier, with a loose header. Different carrier and optical package from TEMT6000.
listing_review:
  checked: '2026-12-29'
  item: '1005010022028049'
  store: Yi Chuang Xin Cheng Store
  selected_variant: GUVA-S12SD module and three-pin strip
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 1 amplifier marking appears LM358. Gallery 3 reverse shows CJMCU. Seller specifies 240–370
    nm and 2.5–5 V.
  conflicts: []
breakout_pcb_width: 27
breakout_pcb_height: 11
geometry_evidence: Seller states 27 x 11 mm. Approximate hole centres x=2.5 y=2.5 and 8.5 mm, hole diameter
  3 mm, and contact row x=25 y=2.96 mm against listing photographs; 2.54 mm pitch assumed. Optical package
  near x=7 y=5.5 mm. Thickness, hole dimensions, locations and package height estimated; measure actual
  item.
observed_interface:
  reference: Gallery 1 component face with contacts at right, top to bottom
  row: VCC GND SIG
open_questions:
- Verify sensor identity, amplifier suffix and scaling. Measure holes, contacts, sensor window location
  and optical clearance.
study_review:
  checked: '2026-12-29'
  option: GUVA-S12SD module and three-pin strip
  evidence: Single GUVA-S12SD listing; gallery shows purple rectangular board, white optical detector
    between two holes, LM358 amplifier and loose three-pin strip. Seller states 27 x 11 mm and 240–370
    nm.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -11.0
  - 3.0
- - -11.0
  - -3.0
hole_diameter_mm: 3.0
coordinate_system: Component face, detector and holes left, contacts right. Contacts use upper-left origin
  X right Y down; holes use board-centre origin X right Y up.
electronics:
  function: Analogue UV detection module with photodiode and amplifier.
  matching_notes: GUVA-S12SD seller identification; amplifier appears marked LM358.
  unknowns: Spectral response, calibration, exact amplifier suffix and safe supply range need independent
    verification.
components:
- item: Header contacts
  quantity: 3
  marking: VCC GND SIG
  status: unmatched
- item: UV detector
  quantity: 1
  marking: GUVA-S12SD per seller; white optical package
  status: unmatched
- item: Amplifier
  quantity: 1
  marking: LM358 appears on package
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Adjacent to detector
  status: unmatched
- item: Small passives
  marking: Values unread
  status: unmatched
- item: Loose pin strip
  quantity: 1
  marking: Three pins
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Component face, detector left and header right.
  numbering: Header top to bottom.
  row_order: VCC GND SIG.
  placement: Contact locations only; loose header omitted.
  mounting_note: Two holes estimated from photograph, actual dimensions unverified.
  model_note: Optical package envelope is approximate; preserve optical clearance.
  pinout_note: Verify supply and analogue scale before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header contacts
    location_only: true
    location_basis: Photograph estimate; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 25
    - 2.96
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - VCC
    - GND
    - SIG
    label_edge: right
  pin_names:
    VCC: VCC
    GND: GND
    SIG: SIG
  pin_descriptions:
    VCC: Supply input; operating limits unverified.
    GND: Ground reference.
    SIG: Analogue sensor output; calibration and direction need verification.
  survey:
  - - Sensor
    - GUVA-S12SD per seller
  - - Interface
    - Three contacts, analogue signal
  - - Holes
    - Two beside optical detector
  - - Geometry
    - Seller outline; positions estimated
study_geometry:
  basis: White detector package approximate envelope from photograph; actual optical window and height
    unmeasured.
  boxes:
  - - Detector
    - white
    - 7
    - 5.5
    - 0
    - 3
    - 3
    - 2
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
| Header contacts · VCC GND SIG | unmatched |
| UV detector · GUVA-S12SD per seller; white optical package | unmatched |
| Amplifier · LM358 appears on package | unmatched |
| Mounting holes · Adjacent to detector | unmatched |
| Small passives · Values unread | unmatched |
| Loose pin strip · Three pins | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
