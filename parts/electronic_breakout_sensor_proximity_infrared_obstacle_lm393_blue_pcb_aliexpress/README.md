<!-- oomp:readme:start -->
# Three-pin infrared obstacle sensor, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue three-pin infrared obstacle sensor from the 5pcs option; one board is the catalogued item.

Candidate header is pads-only; bent tails, optical devices and trimmer are estimated clearance bodies. Small parts and optical leads omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/proximity/infrared_obstacle/lm393/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006749168692.html)

## Details

[oom.lt/f722c7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress) · BIP39 **warm bike wage head** · MD5-6 `F722C7`

PCB outline · 15 × 31 mm<br>
[Part folder](./) · `electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: proximity
taxonomy_5: infrared_obstacle
taxonomy_6: lm393
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 22
webpage_aliexpress: https://www.aliexpress.com/item/1005006749168692.html
part_number_aliexpress: '1005006749168692'
sources:
  listing: https://www.aliexpress.com/item/1005006749168692.html
title: Three-pin infrared obstacle sensor, blue PCB
description: Reflective infrared obstacle detector with a forward-facing emitter and receiver, adjustment trimmer
  and three-pin digital interface.
variant: Blue three-pin infrared obstacle sensor from the 5pcs option; one board is the catalogued item.
identity_evidence: Exact listing selected 5pcs; gallery shows blue boards with two optical devices, trimmer, one
  mounting hole and three-pin header.
breakout_pcb_width: 15
breakout_pcb_height: 31
geometry_evidence:
  note: Seller description and gallery state board 31 x 15 mm and 3 mm screw hole. Use as provisional PCB dimensions.
    Thickness 1.6 mm and square corners assumed.
  estimate: 'Expanded description front-on photo with optical ends left: bare board x112..315 y291..382 pixels and
    hole centre roughly (270,338). Separate scales 31/203 and 15/91 mm per pixel; rotate clockwise to optical end
    up. Hole centre approximately [7.25,24.1] from upper left, rounded to [7.4,24.1]. Header row centre near x306,
    equivalent y about 29.6 mm after rotation; 2.54 mm spacing assumed.'
  limits: Measure board, hole centre and diameter, row pitch and edge gap, bent header projection, optical devices
    and component heights on the selected board. Optical overhangs are envelopes only.
listing_review:
  checked: '2026-12-22'
  item: '1005006749168692'
  store: EXinko Electronics Store
  selected_variant: 5pcs
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and expanded
    seller description.
  observations:
  - Gallery shows blue PCB, one mounting hole, three-pin header, blue trimmer, black and clear optical devices.
  - Dimensioned gallery image and seller description claim 31 by 15 mm; description claims 3 mm mounting hole and
    LM393 comparator.
  - Seller description identifies VCC, GND and OUT; zoomed gallery marks OUT GND VCC, physical orientation requires
    confirmation.
  conflicts:
  - Generic specification describes Hall Sensor theory despite optical infrared product description.
open_questions:
- Verify actual outline, mounting-hole centre and diameter, header pitch and physical pin order.
- Confirm comparator marking and emitter, receiver and trimmer clearances on the exact board.
- Check usable supply range and detection behaviour on a physical specimen.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3
mounting_holes:
- - -0.1
  - -8.6
coordinate_system: Component face up, optical devices at top, header bottom. Hole coordinates from board centre,
  +Y up; connectors and bodies from upper left, +Y down, mm.
study_review:
  checked: '2026-12-23'
  option: 'Color: 5pcs'
  evidence:
  - Gallery 1 and 2 show multiple blue MH-B modules; gallery 3 shows front and rear, gallery 4 and 5 show bent header
    and two forward-facing optical components. Gallery 6 labels 3.1 x 1.5 cm.
  - 'Expanded seller description image shows with optical end left the three labels VCC GND OUT from top to bottom.
    Rotate clockwise to optical end up: OUT GND VCC left to right. One hole is near the host row.'
  - Seller description claims LM393, 3 mm screw hole, 3–5 V operation and adjustable detection. Generic specification
    says Hall Sensor despite the optical photographs and description. No physical test performed.
  uncertainty: Check the precise mounting centre, board outline and row pitch, header and optical device clearances,
    fitted comparator, supply and detection behaviour.
electronics:
  function: Infrared obstacle detector with three-pin digital host connection.
  placement_assumption: Component face up, optical devices above board, header at bottom.
  matching_notes: Local 2.54 mm three-pin header footprint is a pitch candidate; photo shows bent projecting tails,
    so footprint is pads-only. Trimmer and optical devices have no confirmed OOMP match.
  unknowns: Measure dimensions, verify actual IC and all operating and sensing claims.
components:
- item: Three-pin header
  quantity: 1
  marking: OUT GND VCC
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
- item: Optical devices
  quantity: 2
  marking: One black and one clear forward-facing package
  status: unmatched
- item: Comparator
  quantity: 1
  marking: LM393 per seller
  status: unmatched
- item: Trimmer
  quantity: 1
  marking: Blue screw-adjustable
  status: unmatched
- item: Indicators and passives
  marking: Small components
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, optical pair at top, header at bottom.
  numbering: Left to right, local pad 1 assigned OUT; physical pad 1 not established.
  row_order: OUT GND VCC left to right.
  placement: Photo-estimated mounting and row positions; 2.54 mm header pitch assumed.
  model_note: Candidate header is pads-only; bent tails, optical devices and trimmer are estimated clearance bodies.
    Small parts and optical leads omitted.
  pinout_note: Confirm pin order, optical clearance, operating range and mounting on a physical board.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 4.96
    - 29.6
    pads:
    - 1
    - 2
    - 3
    signals:
    - OUT
    - GND
    - VCC
    pads_only: true
  pin_descriptions:
    OUT: Digital output; seller describes active-low detection.
    GND: Supply return per legend.
    VCC: Supply input; seller claims 3 to 5 V.
  survey:
  - - Header
    - OUT GND VCC left to right
  - - Mounting
    - One hole; seller claims 3 mm
  - - Optics
    - Forward overhang estimated
  - - Outline
    - Seller 15 x 31 mm
study_geometry:
  basis: Optical pair, trimmer and bent header simplified to clearance boxes estimated from seller photo; leads,
    indicators and small passives omitted.
  boxes:
  - - Emitter
    - ivory
    - 4
    - -1.5
    - 0
    - 5
    - 9
    - 5
  - - Receiver
    - charcoal
    - 11
    - -1.5
    - 0
    - 5
    - 9
    - 5
  - - Trimmer
    - blue
    - 7.5
    - 12
    - 0
    - 7
    - 7
    - 5
  - - HeaderBody
    - charcoal
    - 7.5
    - 29.6
    - 0
    - 7.62
    - 2.54
    - 2.54
  - - Pin1
    - silver
    - 4.96
    - 33
    - 1.1
    - 0.64
    - 6
    - 0.64
  - - Pin2
    - silver
    - 7.5
    - 33
    - 1.1
    - 0.64
    - 6
    - 0.64
  - - Pin3
    - silver
    - 10.04
    - 33
    - 1.1
    - 0.64
    - 6
    - 0.64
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
| [Three-pin header · OUT GND VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J1) | Candidate — unverified |
| Optical devices · One black and one clear forward-facing package | unmatched |
| Comparator · LM393 per seller | unmatched |
| Trimmer · Blue screw-adjustable | unmatched |
| Indicators and passives · Small components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
