<!-- oomp:readme:start -->
# KY-010 slotted optical interrupter

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS

Optical fork envelope and slot approximate, verify gap and clearance.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/optical/slotted_interrupter/ky_010/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012350597018.html)

## Details

[oom.lt/64aac0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress) · BIP39 **gorilla figure collect mercy** · MD5-6 `64AAC0`

PCB outline · 18.9 × 15.5 mm<br>
[Part folder](./) · `electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: optical
taxonomy_5: slotted_interrupter
taxonomy_6: ky_010
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N143
webpage_aliexpress: https://www.aliexpress.com/item/1005012350597018.html
part_number_aliexpress: '1005012350597018'
sources:
  listing: https://www.aliexpress.com/item/1005012350597018.html
title: KY-010 slotted optical interrupter
description: A fork sensor on a black PCB detects a flag or wheel passing through the slot.
variant: 1PCS
identity_evidence: 1PCS. KY-010 in heading and specifications, galleries 5 and 6 show the same three-pin
  fork layout and two end holes. Distinct from reflective sensors and KY-040.
listing_review:
  checked: '2026-12-29'
  item: '1005012350597018'
  store: WAVGAT authorization Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller specifies 3.3 to 5 V DC. Its example treats high as interrupted.
  - Gallery 6 underside R2 reads 331, R1 reads 103, with S and minus at opposite ends of header.
  conflicts: []
observed_interface:
  reference: Gallery 6, underside with pins pointing right
  top_to_bottom:
  - '-'
  - unmarked
  - S
  style: Three right-angle male pins
open_questions:
- Verify centre pin, logic polarity and optical package. Determine slot axis, gap and height, board dimensions,
  hole geometry and pin offsets.
study_review:
  checked: '2026-12-30'
  option: 1PCS
  evidence: 1PCS selected. Gallery 5 front and 6 rear show three-pin right-angle header, optical fork
    and two mounting holes on opposite edge. Rear marks − and S on opposite contacts, centre unmarked.
breakout_pcb_width: 18.9
breakout_pcb_height: 15.5
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -7.25
  - 5.15
- - -7.25
  - -5.15
hole_diameter_mm: 2.5
coordinate_system: Component face, pins right and fork left. Contacts X right Y down from upper-left;
  holes X right Y up from centre.
geometry_evidence:
  basis: Gallery 6 nearly square-on rear image has roughly 30 pixels per assumed 2.54 mm pin pitch and
    PCB spans about 223 x 183 pixels, giving approximately 18.9 x 15.5 mm. Holes about x 2.2, y 2.6 and
    12.9 mm; bore about 2.5 mm. Front and rear have pins right, so rear top/bottom labels are reversed
    when projected to front.
  uncertainty: Pitch, photo scaling, hole size and offset, slot geometry, component height and board thickness
    provisional; measure sample.
electronics:
  function: Optical interrupter detects a flag in its slot.
  unknowns: Centre contact is unmarked; supply, output polarity and sensor package require independent
    verification.
components:
- item: Header contacts
  quantity: 3
  marking: S unmarked − projected to component face
  status: unmatched
- item: Optical fork
  quantity: 1
  marking: Black, marking unread
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Opposite header edge
  status: unmatched
- item: Resistors
  quantity: 2
  marking: 331 and 103
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face with header right, two holes left.
  numbering: Header top to bottom, rear labels projected to front.
  row_order: S, unmarked, −.
  placement: Approximate contact centres; right-angle pins omitted.
  mounting_note: Two bores estimated from rear image.
  model_note: Optical fork envelope and slot approximate, verify gap and clearance.
  pinout_note: Centre contact and signal logic unverified.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header contacts
    location_only: true
    location_basis: Square-on photo scale with assumed 2.54 mm pitch; rear labels projected to front.
    face: front
    pad1_mm:
    - 16.4
    - 5.2
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - S
    - MID
    - NEG
    label_edge: right
  pin_names:
    S: S
    MID: '?'
    NEG: −
  pin_descriptions:
    S: Signal output per marking; active level unverified.
    MID: Unmarked centre contact; verify function before use.
    NEG: Negative or ground marking; verify continuity.
  survey:
  - - Sensor
    - Slotted optical interrupter
  - - Contacts
    - Three, centre unmarked
  - - Mounting
    - Two holes
  - - Geometry
    - Rear photo-scaled estimate
study_geometry:
  basis: Fork legs and base estimated from photograph; slot width and height illustrative.
  boxes:
  - - ForkBase
    - charcoal
    - 7.4
    - 7.75
    - 0
    - 6
    - 7
    - 2
  - - ForkLeg1
    - charcoal
    - 5.4
    - 7.75
    - 2
    - 2
    - 7
    - 5
  - - ForkLeg2
    - charcoal
    - 9.4
    - 7.75
    - 2
    - 2
    - 7
    - 5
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
| Header contacts · S unmarked − projected to component face | unmatched |
| Optical fork · Black, marking unread | unmatched |
| Mounting holes · Opposite header edge | unmatched |
| Resistors · 331 and 103 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
