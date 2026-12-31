<!-- oomp:readme:start -->
# KY-005 infrared emitter

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs KY-005 3pin

LED projection and PCB apertures omitted. Header position and pitch estimated.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/infrared/emitter/ky_005/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012641724829.html)

## Details

[oom.lt/11327c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_infrared_emitter_ky_005_black_pcb_aliexpress) · BIP39 **bachelor negative curve bid** · MD5-6 `11327C`

PCB outline · 14.6 × 18.2 mm<br>
[Part folder](./) · `electronic_breakout_output_infrared_emitter_ky_005_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: infrared
taxonomy_5: emitter
taxonomy_6: ky_005
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N055
webpage_aliexpress: https://www.aliexpress.com/item/1005012641724829.html
part_number_aliexpress: '1005012641724829'
sources:
  listing: https://www.aliexpress.com/item/1005012641724829.html
title: KY-005 infrared emitter
description: Three-pin infrared transmitter with a clear forward-facing LED on extended leads.
variant: 1pcs KY-005 3pin
identity_evidence: Single 1pcs KY-005 3pin item. Gallery 1 and 2 show a clear emitter, R1 position and
  three bent pins. This is distinct from the black KY-022 receiver package.
listing_review:
  checked: '2026-12-29'
  item: '1005012641724829'
  store: JIE XIN Co.,LTD
  selected_variant: 1pcs KY-005 3pin
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Component face with LED up has minus on the left and S on the right. Centre pin has no visible function
    label. R1 pads appear bare. Two open holes and additional round pads are visible.
  conflicts:
  - Description covers many emitter diameters, angles and currents without assigning one to this board.
breakout_pcb_width: 14.6
breakout_pcb_height: 18.2
geometry_evidence: Gallery 4 and description 1 dimension arrows, LED above PCB and pins below. Excludes
  projections. No tolerance given. Thickness, square corners and 2.54 mm contact pitch are illustrative
  estimates; header centre and hole positions unmeasured.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S63894aec4e5247b281ac69d59951a0ebK.pdf
  status: Unverified listing link.
open_questions:
- Verify centre pin and resistor population on both faces, header pitch, LED polarity and overhang, aperture
  sizes, hole offsets and matched optical data.
study_review:
  checked: '2026-12-29'
  option: 1pcs KY-005 3pin
  evidence: Live JIE XIN listing shows a black three-pin KY-005 board and clear emitter on extended leads,
    with S and minus legends.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, LED up, header down; X right and Y down.
electronics:
  function: Infrared LED emitter module.
  matching_notes: KY-005 seller identity; visible clear LED, S and minus legends.
  unknowns: Centre pin, resistor population, current limiting and diode characteristics are unverified.
components:
- item: Host contacts
  quantity: 3
  marking: Minus, unlabelled, S
  status: unmatched
- item: Infrared emitter LED
  quantity: 1
  marking: Clear body
  status: unmatched
- item: R1 position
  quantity: 1
  marking: R1, population unverified
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: LED up, header down.
  numbering: Header left to right.
  row_order: Single host row.
  placement: Approximate contact locations.
  mounting_note: Two open holes visible; locations and diameters not established and omitted.
  model_note: LED projection and PCB apertures omitted. Header position and pitch estimated.
  pinout_note: Centre connection and current limiting unverified; check before driving emitter.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Host contacts
    location_only: true
    location_basis: Estimated from seller photo, provisional 2.54 mm spacing.
    face: front
    pad1_mm:
    - 4.76
    - 16.8
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - MINUS
    - MID
    - S
    label_edge: bottom
  pin_names:
    MINUS: −
    MID: MID
    S: S
  pin_descriptions:
    MINUS: Minus-labelled contact; verify circuit return.
    MID: Centre contact, no visible label and connection unverified.
    S: Signal-labelled contact; verify LED current limiting.
  survey:
  - - Device
    - IR emitter
  - - Header
    - Minus, unknown, S
  - - Resistor
    - Population unverified
  - - Geometry
    - Provisional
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
| Host contacts · Minus, unlabelled, S | unmatched |
| Infrared emitter LED · Clear body | unmatched |
| R1 position · R1, population unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
