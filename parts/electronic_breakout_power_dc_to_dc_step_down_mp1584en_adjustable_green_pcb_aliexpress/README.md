<!-- oomp:readme:start -->
# MP1584EN adjustable mini buck converter

AI-generated CAD images and instructions. Errors possible.

## Summary

3A adjustable option

Eight drawing-only positions; no copper, drills or physical connector. Inductor and trimmer approximated as clearance volumes.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/dc_to_dc/step_down/mp1584en/adjustable/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009628453769.html)

## Details

[oom.lt/b6d46c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress) · BIP39 **replace pet cousin mass** · MD5-6 `B6D46C`

PCB outline · 22 × 17 mm<br>
[Part folder](./) · `electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: dc_to_dc
taxonomy_5: step_down
taxonomy_6: mp1584en
taxonomy_7: adjustable
taxonomy_8: green_pcb
taxonomy_14: aliexpress
shortlist_rank: 83
webpage_aliexpress: https://www.aliexpress.com/item/1005009628453769.html
part_number_aliexpress: '1005009628453769'
sources:
  listing: https://www.aliexpress.com/item/1005009628453769.html
title: MP1584EN adjustable mini buck converter
description: Green adjustable step-down converter with four corner input and output pads.
variant: 3A adjustable option
identity_evidence: Seller identifies MP1584EN adjustable buck module; adjustable option image and diagram
  show green board, inductor, trimmer and four corner connection pads.
listing_review:
  checked: '2026-12-22'
  item: '1005009628453769'
  store: Shop1104829149 Store
  selected_variant: 3A adjustable
  source: Exact AliExpress listing in visible in-app browser and adjustable option diagram.
  observations:
  - Seller diagram places input minus and plus at the left corners and output minus and plus at the right
    corners.
  - Adjustable option is currently sold out; images remain visible.
  - Mini-360 at rank 082 also has four corner pads; precise envelope comparison remains open.
  - Expanded seller description claims 4.5–28 V input, 0.8–20 V output and 3 A maximum, unverified.
  - Dimensioned image shows two adjacent holes at each of the four corner connection regions, rather than
    one hole per corner; continuity of each pair is not confirmed.
  conflicts: []
open_questions:
- Measure the four corner pad positions and board envelope, verify controller marking, voltage range and
  thermal limits, and compare with rank 082.
- Confirm whether both holes at each of the four corner contact regions are connected and measure their
  positions and sizes.
breakout_pcb_width: 22
breakout_pcb_height: 17
geometry_evidence:
  seller: Selected adjustable gallery dimension image states PCB 22 x 17 mm; sample verification needed.
    Nominal thickness 1.6 mm and square corners assumed.
  photo_estimate: 'Face-on gallery 2: approximate PCB bounds x166..362, y212..358 pixels; contacts at
    x181 and 348, y223, 245, 317, 341. Separate scales 22/196 and 17/146 mm per pixel yield centres [1.7,1.3],
    [1.7,3.8], [1.7,12.2], [1.7,15.0], [20.4,1.3], [20.4,3.8], [20.4,12.2], [20.4,15.0]. Approximately
    1 pixel reading error excludes image distortion and seller tolerances.'
  limits: Hole diameters and copper shapes are not established; all eight marks are drawing-only. Pair
    continuity and dimensions need a sample.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, input at left, output at right, trimmer at bottom; X right and Y
  down from PCB upper left, mm.
study_review:
  checked: '2026-12-23'
  option: 'Color: 3A adjustable'
  evidence:
  - Gallery 2 shows seller 22 x 17 mm face-on carrier with eight visible circular centres, two in each
    corner.
  - Gallery 5 identifies upper left input minus, lower left input plus, upper right output minus, lower
    right output plus. Two holes per region are recorded separately, with no assumed internal continuity.
  - Adjustable option selected; currently sold out. Electrical ranges and controller marking are seller
    claims.
  uncertainty: Measure all eight centres, copper and drills and test pair continuity and operating limits.
electronics:
  function: Adjustable step-down converter with four paired corner contact regions.
  placement_assumption: Component face with input left, output right and trimmer lower right. Eight positions
    remain electrically distinct.
  matching_notes: Eight exposed through-hole-like positions; copper shape and drill sizes not established.
    No fitted connector body or accepted OOMP match inferred.
  unknowns: Contact copper, drills, pair continuity, controller marking, thermal limits and PCB thickness.
components:
- item: Solder lands
  quantity: 8
  marking: Four input/output corner regions; two locations each
  status: unmatched
- item: Inductor
  quantity: 1
  marking: 4R7
  status: unmatched
- item: Adjustment trimmer
  quantity: 1
  marking: Top adjustable; value unclear
  status: unmatched
- item: Converter IC and passives
  marking: Seller calls MP1584EN; physical marking unverified
  status: unmatched
interface:
  kind: mixed
  mask: Green
  orientation: Component face up; input left, output right, trimmer lower right.
  numbering: One local reference per visible hole; numbers 1 then 2 progress top to bottom within each
    pair.
  row_order: Left upper IN-, left lower IN+; right upper OUT-, right lower OUT+.
  placement: Eight centres estimated from face-on seller dimension image, subject to pixel and seller
    uncertainty.
  mounting_note: No separate mounting holes visible; eight corner holes are electrical contact locations.
  land_location_note: Eight visible centres only; real copper and drilling unknown. Markers are illustrative,
    no fabrication pads.
  model_note: Eight drawing-only positions; no copper, drills or physical connector. Inductor and trimmer
    approximated as clearance volumes.
  pinout_note: Eight contact locations only. Polarity is seller-labelled by corner; continuity within
    each pair is unverified.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 1.3
    pads:
    - 1
    signals:
    - IM1
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 3.8
    pads:
    - 1
    signals:
    - IM2
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 12.2
    pads:
    - 1
    signals:
    - IP1
    label_edge: left
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 15.0
    pads:
    - 1
    signals:
    - IP2
    label_edge: left
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 20.4
    - 1.3
    pads:
    - 1
    signals:
    - OM1
    label_edge: right
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 20.4
    - 3.8
    pads:
    - 1
    signals:
    - OM2
    label_edge: right
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 20.4
    - 12.2
    pads:
    - 1
    signals:
    - OP1
    label_edge: right
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.9
    - 0.9
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 20.4
    - 15.0
    pads:
    - 1
    signals:
    - OP2
    label_edge: right
  pin_descriptions:
    IM1: Seller-labelled input negative region, position 1; continuity with adjacent contact unverified.
    IM2: Seller-labelled input negative region, position 2; continuity with adjacent contact unverified.
    IP1: Seller-labelled input positive region, position 1; continuity with adjacent contact unverified.
    IP2: Seller-labelled input positive region, position 2; continuity with adjacent contact unverified.
    OM1: Seller-labelled output negative region, position 1; continuity with adjacent contact unverified.
    OM2: Seller-labelled output negative region, position 2; continuity with adjacent contact unverified.
    OP1: Seller-labelled output positive region, position 1; continuity with adjacent contact unverified.
    OP2: Seller-labelled output positive region, position 2; continuity with adjacent contact unverified.
  survey:
  - - Input
    - Two minus and two plus locations
  - - Output
    - Two minus and two plus locations
  - - Outline
    - Seller 22 x 17 mm; verify
  - - Contacts
    - Eight locations only; continuity unknown
study_geometry:
  contact_relief_mm: 0.04
  basis: Contact circles and 0.04 mm relief are illustrative location markers, not copper or drilled dimensions.
    Inductor and trimmer volumes are rough visual estimates requiring sample measurement.
  boxes:
  - - Inductor
    - charcoal
    - 12.4
    - 3.0
    - 0
    - 7
    - 7
    - 4
  - - Trimmer
    - silver
    - 12.8
    - 12.4
    - 0
    - 5
    - 3.5
    - 2.5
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
| Solder lands · Four input/output corner regions; two locations each | unmatched |
| Inductor · 4R7 | unmatched |
| Adjustment trimmer · Top adjustable; value unclear | unmatched |
| Converter IC and passives · Seller calls MP1584EN; physical marking unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
