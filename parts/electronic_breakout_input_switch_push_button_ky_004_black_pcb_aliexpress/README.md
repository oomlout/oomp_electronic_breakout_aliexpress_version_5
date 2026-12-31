<!-- oomp:readme:start -->
# KY-004 tactile push button

AI-generated CAD images and instructions. Errors possible.

## Summary

KY-004 single tactile button board

Switch envelope illustrative; verify actuator height and hole clearances.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/switch/push_button/ky_004/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012773377383.html)

## Details

[oom.lt/042312](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_switch_push_button_ky_004_black_pcb_aliexpress) · BIP39 **aerobic blush neck tag** · MD5-6 `042312`

PCB outline · 18.7 × 14.7 mm<br>
[Part folder](./) · `electronic_breakout_input_switch_push_button_ky_004_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: switch
taxonomy_5: push_button
taxonomy_6: ky_004
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N113
webpage_aliexpress: https://www.aliexpress.com/item/1005012773377383.html
part_number_aliexpress: '1005012773377383'
sources:
  listing: https://www.aliexpress.com/item/1005012773377383.html
title: KY-004 tactile push button
description: Momentary switch input with a three-pin header and bias resistor.
variant: KY-004 single tactile button board
identity_evidence: Single KY-004 option. Gallery 5 shows S1 tactile switch, R1 marked 103, two large side
  holes and three angled pins. Distinct from endstop and multi-key boards.
listing_review:
  checked: '2026-12-29'
  item: '1005012773377383'
  store: Shop1105357502 Store
  selected_variant: KY-004 single tactile button board
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Seller states 6 × 6 switch, 2.54 mm contact pitch, 3.3 V or 5 V operation and provision for debounce.
    Gallery 2 shows rear pads.
  conflicts:
  - Seller warns pin order varies by batch. Gallery 6 dimension photo reads HW-483 and differs in legends
    from gallery 5. Verify exact carrier.
breakout_pcb_width: 18.7
breakout_pcb_height: 14.7
geometry_evidence: Seller nominal 18.7 x 14.7 mm and 2.54 mm pitch; photo front estimates hole centres
  x 13.8 mm, y 1.4 and 13.3 mm, bore about 2.7 mm; header first centre x 1.5 y 4.8 mm. Switch centre about
  x 10.7 y 7.4 mm. Thickness and component heights illustrative; verify mounting and actuator clearances.
observed_interface:
  reference: Gallery 5 component face, pins left from top
  row: −, unlabelled, S
  pitch_mm: 2.54
open_questions:
- Measure clearance around the two near-edge holes, pitch offsets, actuator height and header overhang.
  Trace switch, bias and centre pin on selected revision.
study_review:
  checked: '2026-12-29'
  option: KY-004 single tactile button board
  evidence: Shop1105357502 single KY-004 option; front image shows HW-483, 6 x 6 tactile switch, R1 103,
    two holes and three right-angle contacts with minus and S labels.
thickness_mm: 1.6
corner_radius_mm: 0.1
mounting_holes:
- - 4.45
  - 5.95
- - 4.45
  - -5.95
hole_diameter_mm: 2.7
coordinate_system: Component face, header left. Contacts upper-left origin X right Y down; holes centre-origin
  X right Y up.
electronics:
  function: Momentary tactile push-button input with 103 resistor.
  matching_notes: Seller notes pin assignments may vary by batch; only minus and S are visible.
  unknowns: Unlabelled middle pin function, contact topology, switch polarity and fit dimensions require
    verification.
components:
- item: Header contacts
  quantity: 3
  marking: Minus, unlabelled, S
  status: unmatched
- item: Tactile switch
  quantity: 1
  marking: S1, seller 6 x 6 mm
  status: unmatched
- item: Resistor
  quantity: 1
  marking: R1 103
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Near right edge
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face, header left, switch right.
  numbering: Header top to bottom.
  row_order: Minus, unlabelled, S.
  placement: Contact locations only.
  mounting_note: Two near-edge holes estimated from photo.
  model_note: Switch envelope illustrative; verify actuator height and hole clearances.
  pinout_note: Seller warns pin order varies; trace switch and centre contact before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header contacts
    location_only: true
    location_basis: Seller 2.54 mm pitch and estimated first centre from front image.
    face: front
    pad1_mm:
    - 1.5
    - 4.8
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND
    - MID
    - S
    label_edge: left
  pin_names:
    GND: −
    MID: '?'
    S: S
  pin_descriptions:
    GND: Minus-labelled contact; verify ground.
    MID: Unlabelled centre contact; function unverified.
    S: Switch signal; active level and bias unverified.
  survey:
  - - Switch
    - 6 x 6 mm tactile
  - - Resistor
    - 103 marked
  - - Holes
    - Two near edge
  - - Geometry
    - Seller nominal and photo estimate
study_geometry:
  basis: Illustrative switch envelope at photo-estimated centre, 6 x 6 mm per seller; height and button
    cap provisional.
  boxes:
  - - Switch
    - silver
    - 10.7
    - 7.4
    - 0
    - 6
    - 6
    - 3.0
  cylinders:
  - - Cap
    - graphite
    - 10.7
    - 7.4
    - 3.0
    - 1.8
    - 1.0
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
| Header contacts · Minus, unlabelled, S | unmatched |
| Tactile switch · S1, seller 6 x 6 mm | unmatched |
| Resistor · R1 103 | unmatched |
| Mounting holes · Near right edge | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
