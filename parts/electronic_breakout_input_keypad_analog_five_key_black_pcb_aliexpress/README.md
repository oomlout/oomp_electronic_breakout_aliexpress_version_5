<!-- oomp:readme:start -->
# Five-button analogue keypad

AI-generated CAD images and instructions. Errors possible.

## Summary

3P Wire w o Housing

Photo-estimated dimensions and connector pitch require physical confirmation.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/keypad/analog/five_key/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010181873599.html)

## Details

[oom.lt/554294](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_keypad_analog_five_key_black_pcb_aliexpress) · BIP39 **fetch believe crane super** · MD5-6 `554294`

PCB outline · 22.9 × 45.9 mm<br>
[Part folder](./) · `electronic_breakout_input_keypad_analog_five_key_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: keypad
taxonomy_5: analog
taxonomy_6: five_key
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N094
webpage_aliexpress: https://www.aliexpress.com/item/1005010181873599.html
part_number_aliexpress: '1005010181873599'
sources:
  listing: https://www.aliexpress.com/item/1005010181873599.html
title: Five-button analogue keypad
description: Five tactile switches share one analogue signal on a three-wire cable.
variant: 3P Wire w o Housing
identity_evidence: Selected 3P Wire w o Housing. Gallery 8 shows the AD Key marking, cross of four switches
  with a fifth alongside, green three-way connector and loose cable. Unlike the 4×4 matrix and LCD keypad
  shields.
listing_review:
  checked: '2026-12-29'
  item: '1005010181873599'
  store: SNVI Snvi Store Official Store
  selected_variant: 3P Wire w o Housing
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Two plated mounting holes flank the connector. Gallery 5 compares the same face with and without the
    housing.
  - Seller lists 5 V, 20 mA and PH2.5-3P. The cable has red, black and yellow conductors.
  conflicts: []
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S84297191279a45038364307bb7d079189.pdf
  status: Unverified listing link.
open_questions:
- Check connector family, pitch and ground, supply and signal order. Establish resistor values and key
  voltage thresholds. Verify outline, hole centres, switch travel and actuator locations.
study_review:
  checked: '2026-12-29'
  option: 3P Wire w o Housing
  evidence: SNVI selected 3P Wire w o Housing; enlarged gallery 5 bare black board shows five switches,
    AD Key marking, two holes and green connector labelled G V S left to right.
breakout_pcb_width: 22.9
breakout_pcb_height: 45.9
thickness_mm: 1.6
corner_radius_mm: 2.5
mounting_holes:
- - -7.8
  - -10.3
- - 7.7
  - -10.3
hole_diameter_mm: 4.5
coordinate_system: Component face, connector bottom; contacts use upper-left origin X right Y down, holes
  centre-origin X right Y up.
geometry_evidence: 'Provisional gallery 5 estimate: PCB approximately 206 x 413 pixels; connector contacts
  approximately 22.5 pixels apart, assumed seller 2.5 mm pitch, yielding approximately 22.9 x 45.9 mm.
  Hole centres and diameter estimated from same view; raised contacts, cropping and perspective introduce
  uncertainty. Thickness and corner radius illustrative. Measure sample before fit.'
electronics:
  function: Five tactile buttons share an analogue output via resistor network.
  matching_notes: Selected bare-board option includes 3-wire cable; connector labels G V S visible in
    front image.
  unknowns: Resistor values, ADC thresholds, supply limits, connector series and actual 2.5 mm pitch need
    confirmation.
components:
- item: Three-way connector contacts
  quantity: 3
  marking: G V S
  status: unmatched
- item: Tactile switches
  quantity: 5
  marking: Five buttons
  status: unmatched
- item: Resistors
  quantity: 5
  marking: Values unread
  status: unmatched
- item: Three-conductor cable
  quantity: 1
  marking: Loose, red black yellow
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Plated
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face, connector bottom.
  numbering: Connector left to right.
  row_order: G V S.
  placement: Location markers only; cable omitted.
  mounting_note: Two hole centres estimated from gallery image.
  model_note: Photo-estimated dimensions and connector pitch require physical confirmation.
  pinout_note: G V S read from silk; confirm supply voltage and resistor thresholds.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Three-way connector contacts
    location_only: true
    location_basis: Gallery 5 contact centres, 2.5 mm pitch assumed from seller connector description.
    face: front
    pad1_mm:
    - 8.8
    - 39.4
    pitch_mm: 2.5
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - G
    - V
    - S
    label_edge: bottom
  pin_names:
    G: G
    V: V
    S: S
  pin_descriptions:
    G: Ground return label; verify wiring.
    V: Supply label; seller claims 5 V, verify limits.
    S: Analogue key signal; resistor thresholds unverified.
  survey:
  - - Switches
    - Five tactile keys
  - - Connector
    - Three positions G V S
  - - Scale
    - Assumed 2.5 mm connector pitch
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
| Three-way connector contacts · G V S | unmatched |
| Tactile switches · Five buttons | unmatched |
| Resistors · Values unread | unmatched |
| Three-conductor cable · Loose, red black yellow | unmatched |
| Mounting holes · Plated | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
