<!-- oomp:readme:start -->
# TTP223 capacitive touch button module

AI-generated CAD images and instructions. Errors possible.

## Summary

One red HW-763 module from the selected 10pcs pack

Simplified controller envelope and nine contact markers; electrode, traces and small parts omitted. No copper or drills are modelled. Confirm geometry before fabrication.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/touch/capacitive/ttp223/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006246380749.html)

## Details

[oom.lt/d5b884](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress) · BIP39 **stick service deny kidney** · MD5-6 `D5B884`

PCB outline · 11 × 14 mm<br>
[Part folder](./) · `electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: touch
taxonomy_5: capacitive
taxonomy_6: ttp223
taxonomy_7: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 8
webpage_aliexpress: https://www.aliexpress.com/item/1005006246380749.html
part_number_aliexpress: '1005006246380749'
sources:
  listing: https://www.aliexpress.com/item/1005006246380749.html
title: TTP223 capacitive touch button module
description: Single-channel capacitive touch key module with three connection pads and mode selection pads.
variant: One red HW-763 module from the selected 10pcs pack
identity_evidence: Seller gallery shows red HW-763 boards with a circular TOUCH electrode, three connection holes
  and A/B pads; listing identifies TTP223.
breakout_pcb_width: 11
breakout_pcb_height: 14
thickness_mm: 1
geometry_evidence:
  note: Gallery 3 claims 11 mm across three-hole edge, 14 mm perpendicular and 1 mm thick. Verify whether outline
    includes panel breakaway.
  estimate: 'Gallery 5 near-normal image rotated clockwise: apparent board x=128..470 and y=180..379 pixels, header
    centres x=442 and y=325,280,235. Separate scaling by 14/342 and 11/199 gives header centres approximately [2.99,12.85],
    [5.47,12.85], [7.96,12.85]. Model 2.54 mm candidate pitch centred on 5.5 mm. Two unlabelled edge solder areas
    are estimated at [1.3,2.1] and [1.3,4.1]. A/B bridge positions estimated from the same image. These estimates
    are not measurements.'
  limits: Square corners, contact extents and component heights are assumed. The photos do not establish copper
    dimensions, drill sizes, internal traces or edge clearances.
  contact_review: The candidate header has 1.7 mm copper and 1 mm drills; its assumed footprint at estimated 1.15
    mm inset failed three 0.30 mm edge clearances against a 0.50 mm rule. The photo shows connection holes but does
    not establish copper or drill sizes. Preserve their centres as illustrative locations, not copper or drill geometry.
listing_review:
  checked: '2026-12-22'
  item: '1005006246380749'
  store: YouKeyi Store
  selected_variant: 'Color: 10pcs'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and seller description.
  observations:
  - The selected pack image shows a panel of red boards; the gallery shows an individual HW-763 board with circular
    TOUCH area, A/B pads and three connection holes.
  - Gallery dimension illustration labels 11 x 14 x 1 mm for an individual board.
  - The product title identifies TTP223 single-channel capacitive touch; generic specification fields include unrelated
    diode parameters.
  conflicts: []
open_questions:
- Confirm physical board and electrode dimensions, header pin order and A/B mode-pad configuration.
- Verify the default output mode and operating voltage on the supplied revision.
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, three-hole row at bottom, GND at left; positions from upper left, X right
  and Y down in mm.
study_review:
  checked: '2026-12-23'
  option: 'Color: 10pcs'
  evidence:
  - Gallery 1 shows red component and TOUCH faces in a panel, 2 an individual module, 3 dimensions 11 by 14 by 1
    mm, 4 oblique component face, and 5 straight component face.
  - Gallery 5 shows HW-763, a device marked 223, A and B mode bridges, and three holes labelled GND I/O VCC with
    square GND pad. Two unlabelled exposed solder areas appear near another edge.
  uncertainty: Confirm the panel breakaway boundary, actual header pitch and drilling, A/B bridge wiring, identity
    and purpose of the two unlabelled solder areas, electrode geometry and safe electrical limits. Reverse traces
    and small parts are omitted from the model.
electronics:
  function: Single capacitive touch button; listing claims TTP223.
  placement_assumption: Component face up, external three-hole row along bottom, GND at left.
  matching_notes: Local 1x03 header is a pitch candidate only; no fitted header appears, and its drill and copper
    are unverified. Three header locations and six other solder areas are schematic and drawing-only contacts.
  unknowns: Verify device marking, board perimeter, pad construction, contact functions, supply and mode settings.
components:
- item: Three-hole connection row
  quantity: 1
  marking: GND I/O VCC
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
- item: Solder lands
  quantity: 9
  marking: Three connection holes, A and B bridges and two unlabelled edge areas
  status: unmatched
- item: Touch controller
  quantity: 1
  marking: '223'
  status: unmatched
- item: Indicator and chip passives
  marking: resistor marked 121 and other values unverified
  status: unmatched
- item: Capacitive touch electrode
  quantity: 1
  marking: TOUCH on reverse
  status: unmatched
interface:
  kind: mixed
  mask: Red
  mounting_note: No separate mounting bores established; visible three-hole row is an interface.
  orientation: Component face towards viewer, header row below, GND at left.
  numbering: GND I/O VCC left to right; individual configuration and unlabelled locations follow independently.
  row_order: GND I/O VCC, then individual observed solder areas.
  placement: Header pitch candidate 2.54 mm, centred on outline; other contact centres scaled from photograph.
  land_location_note: Nine exposed positions are drawing-only; actual copper, drill and electrical continuity unknown.
    Photo shows holes in the three-row positions, but their dimensions are unconfirmed.
  model_note: Simplified controller envelope and nine contact markers; electrode, traces and small parts omitted.
    No copper or drills are modelled. Confirm geometry before fabrication.
  pinout_note: Three-hole row reads GND I/O VCC. A/B contacts and two unlabelled edge areas are independent; check
    continuity and construction.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: rect
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 2.96
    - 12.85
    pads:
    - 1
    signals:
    - GND
    label_edge: bottom
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 5.5
    - 12.85
    pads:
    - 1
    signals:
    - IO
    label_edge: bottom
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 8.04
    - 12.85
    pads:
    - 1
    signals:
    - VCC
    label_edge: bottom
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: rect
    pitch_mm: 1
    size_mm:
    - 0.8
    - 0.8
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 2.1
    pads:
    - 1
    signals:
    - EDGE_A
    label_edge: top
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: rect
    pitch_mm: 1
    size_mm:
    - 0.8
    - 0.8
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 4.1
    pads:
    - 1
    signals:
    - EDGE_B
    label_edge: bottom
    ref_side: left
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: rect
    pitch_mm: 0.8
    size_mm:
    - 0.6
    - 0.6
    angle: 0
    direction: 1
    pad1_mm:
    - 3.92
    - 8.06
    pads:
    - 1
    signals:
    - A1
    label_edge: top
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: rect
    pitch_mm: 0.8
    size_mm:
    - 0.6
    - 0.6
    angle: 0
    direction: 1
    pad1_mm:
    - 4.86
    - 8.06
    pads:
    - 1
    signals:
    - A2
    label_edge: top
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: rect
    pitch_mm: 0.8
    size_mm:
    - 0.6
    - 0.6
    angle: 0
    direction: 1
    pad1_mm:
    - 6.3
    - 8.06
    pads:
    - 1
    signals:
    - B1
    label_edge: top
  - ref: J9
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: rect
    pitch_mm: 0.8
    size_mm:
    - 0.6
    - 0.6
    angle: 0
    direction: 1
    pad1_mm:
    - 7.24
    - 8.06
    pads:
    - 1
    signals:
    - B2
    label_edge: top
  pin_names:
    IO: I/O
  pin_descriptions:
    GND: Ground connection; square pad.
    IO: Touch output connection per printed I/O legend.
    VCC: Positive supply connection.
    EDGE_A: Unlabelled exposed solder area; function unknown.
    EDGE_B: Second unlabelled exposed solder area; function unknown.
    A1: First contact at A configuration bridge; wiring unknown.
    A2: Second contact at A configuration bridge; wiring unknown.
    B1: First contact at B configuration bridge; wiring unknown.
    B2: Second contact at B configuration bridge; wiring unknown.
  survey:
  - - Row
    - GND I/O VCC with component face up
  - - Mode
    - A and B contact pairs need continuity check
  - - Outline
    - Seller claims 11 by 14 mm; verify
  - - Model
    - Nine contact locations only; no copper or drills
study_geometry:
  contact_relief_mm: 0.04
  basis: Controller clearance envelope estimated from gallery; nine marker reliefs are illustrative only. Electrode,
    traces and small components omitted.
  boxes:
  - - Controller
    - charcoal
    - 5.5
    - 4.5
    - 0
    - 3.5
    - 3
    - 1.2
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
| [Three-hole connection row · GND I/O VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Candidate — unverified |
| Solder lands · Three connection holes, A and B bridges and two unlabelled edge areas | unmatched |
| Touch controller · 223 | unmatched |
| Indicator and chip passives · resistor marked 121 and other values unverified | unmatched |
| Capacitive touch electrode · TOUCH on reverse | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
