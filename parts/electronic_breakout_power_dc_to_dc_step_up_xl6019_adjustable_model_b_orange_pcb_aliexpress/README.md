<!-- oomp:readme:start -->
# XL6019 adjustable boost converter · Model B

AI-generated CAD images and instructions. Errors possible.

## Summary

Model B, 3-40V

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/dc_to_dc/step_up/xl6019/adjustable/model_b/orange_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009476437304.html)

## Details

[oom.lt/b85674](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress) · BIP39 **reunion recipe artwork rescue** · MD5-6 `B85674`

PCB outline · 50 × 28 mm<br>
[Part folder](./) · `electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: dc_to_dc
taxonomy_5: step_up
taxonomy_6: xl6019
taxonomy_7: adjustable
taxonomy_8: model_b
taxonomy_9: orange_pcb
taxonomy_14: aliexpress
intake_queue_id: N193
webpage_aliexpress: https://www.aliexpress.com/item/1005009476437304.html
part_number_aliexpress: '1005009476437304'
sources:
  listing: https://www.aliexpress.com/item/1005009476437304.html
title: XL6019 adjustable boost converter · Model B
description: Adjustable step-up converter with two blue screw terminals, a single 330-marked inductor and a
  multi-turn trimmer.
variant: Model B, 3-40V
identity_evidence: Model B and 3-40V readback, selected G7. XL6019E1 case, orange board, four bores and one
  inductor match D3–5 and rear D7 DC-DC STEP-UP. Distinct from the smaller MT3608 and two-inductor buck-boost
  board.
listing_review:
  checked: '2026-12-29'
  item: '1005009476437304'
  store: Motor Star Store
  selected_variant: Model B, 3-40V
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - D4 shows M7 and SS34 markings, M 103 trimmer, 220 35V and 100 50V cans. D7 rear shows terminal joints and
    separate small square edge lands near IN+, IN−, OUT+ and OUT−.
  - Description explicitly identifies Model B as asynchronous non-isolated boost. Model A enable function and
    dimensions excluded.
  conflicts:
  - G3 reverses A and B captions versus selected image, G2, G4, D3–4 and D7. G7 writes V for recommended current.
    No operating limits verified.
open_questions:
- Verify mounting offsets and thickness, exposed edge lands, actual terminal pitch and polarity, operating
  and thermal limits.
breakout_pcb_width: 50
breakout_pcb_height: 28
hole_diameter_mm: 3
geometry_evidence: D5 upper diagram alone applies. 50 × 28 mm with four 3 mm bores on 43 × 21 mm centres. Edges
  appear roughly symmetric, offsets require confirmation. No tolerances stated. D7 supports approximately symmetric
  3.5 mm insets. Bores appear close to 3 mm. Housing corner estimate R2.5 on PCB. Terminal spans 41 px or about
  5 mm, 5.08 possible. Assume 1.6 mm laminate.
observed_interface:
  orientation: D5 upper component side with trimmer up, left and right rows top down. D7 rear mirrored horizontally.
  left:
  - OUT+
  - OUT-
  right:
  - IN+
  - IN-
  mounting_span_mm:
  - 43
  - 21
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sf8bc50b52bd2486d8f58bdc3aa850b21N.pdf
  status: Generic power supply sheet, no Model B detail.
study_review:
  checked: '2026-12-31'
  option: Model B, 3-40V
  evidence:
  - Motor Star Store. Model B and 3-40V confirmed. Sfe78e548191 selected and D3. Model B text calls non-isolated
    asynchronous boost, multi-turn control. D4 Sbd54d9963ec, D5 Sff84bfcacd3 and D7 Sde27629b54f match. Ignore
    reversed G3 captions and two-inductor option.
  - D7 top DC-DC STEP-UP rear, IN on left. Reflect horizontally to D5 top, corroborated by rotating D4. Four
    square edge pads separate from four terminal joints. Three upper internal joints align to trimmer. Thermal
    via grids excluded.
components:
- item: Terminals
  marking: Blue two-position outward entry
  quantity: 2
  status: unmatched
- item: Solder lands
  marking: Square edge sites
  quantity: 4
  status: unmatched
- item: Converter
  marking: XL6019E1
  quantity: 1
  status: unmatched
- item: Diodes
  marking: M7 and SS34
  quantity: 2
  status: unmatched
- item: Electrolytic input
  marking: 220 35V VT
  quantity: 1
  status: unmatched
- item: Electrolytic output
  marking: 100 50V VT
  quantity: 1
  status: unmatched
- item: Inductor
  marking: '330'
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: M 103
  quantity: 1
  status: unmatched
- item: Indicator
  marking: Pale chip between 102 and SS34
  quantity: 1
  status: unmatched
corner_radius_mm: 2.5
thickness_mm: 1.6
mounting_holes:
- - -21.5
  - 10.5
- - 21.5
  - 10.5
- - -21.5
  - -10.5
- - 21.5
  - -10.5
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Adjustable step-up converter with two blue screw terminals, a single 330-marked inductor and a
    multi-turn trimmer.
  placement_assumption: Trimmer upper edge. OUT left, IN right. Wire access outward.
  matching_notes: No confirmed terminal footprint. No 5.08 mm 2P candidate returned. Edge pads show circular
    centres, drills unknown.
  unknowns: Check pad continuity, terminal pitch, polarity and thermal limits.
interface:
  kind: mixed
  mask: Orange
  orientation: Trimmer upper edge. OUT left, IN right. Wire access outward.
  numbering: Local positions in physical order.
  row_order: J1 output, J2 input down. J3 to J6 projected rear lands.
  placement: Trimmer upper edge. OUT left, IN right. Wire access outward.
  mounting_note: Four 3 mm holes at nominal 43 by 21 mm centres.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check pad continuity, terminal pitch, polarity and thermal limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Terminals
    location_only: true
    location_basis: D7 rear right, reflected. Left entry.
    face: front
    pad1_mm:
    - 4.15
    - 11.65
    pitch_mm: 5
    marker_mm: 1.6
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - OUT+
    - OUT-
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Terminals
    location_only: true
    location_basis: D7 rear left. Right entry.
    face: front
    pad1_mm:
    - 45.9
    - 11.35
    pitch_mm: 5
    marker_mm: 1.6
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - IN+
    - IN-
    label_edge: right
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.7
    size_mm:
    - 1.7
    - 1.7
    angle: 0
    direction: 1
    pad1_mm:
    - 1.2
    - 7.6
    pads:
    - 1
    signals:
    - P3
    label_edge: left
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.7
    size_mm:
    - 1.7
    - 1.7
    angle: 0
    direction: 1
    pad1_mm:
    - 1.2
    - 20.5
    pads:
    - 1
    signals:
    - P4
    label_edge: left
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.7
    size_mm:
    - 1.7
    - 1.7
    angle: 0
    direction: 1
    pad1_mm:
    - 48.92
    - 7.2
    pads:
    - 1
    signals:
    - P5
    label_edge: right
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.7
    size_mm:
    - 1.7
    - 1.7
    angle: 0
    direction: 1
    pad1_mm:
    - 48.92
    - 20.1
    pads:
    - 1
    signals:
    - P6
    label_edge: right
  pin_descriptions:
    OUT+: Boost output positive
    OUT-: Boost output return
    IN+: Supply positive
    IN-: Supply return
    P3: OUT+ edge, check continuity
    P4: OUT- edge, check continuity
    P5: IN+ edge, check continuity
    P6: IN- edge, check continuity
  survey:
  - - Device
    - XL6019E1
  - - Mode
    - Boost, non-isolated
  - - Option
    - Model B
  - - Adjust
    - M 103
  guide_layout: indexed_rows
  land_location_note: D7 rear squares around 17 px across including reflection. Conservative 1.7 mm marker.
    No copper or drill inferred.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - OUT
    - charcoal
    - 4
    - 14
    - 0
    - 8
    - 11.5
    - 10
  - - IN
    - charcoal
    - 46
    - 14
    - 0
    - 8
    - 11.5
    - 10
  - - XL6019
    - charcoal
    - 14.8
    - 22
    - 0
    - 11
    - 10.5
    - 4.6
  - - L
    - charcoal
    - 35.6
    - 21.2
    - 0
    - 12.4
    - 12.3
    - 6
  - - M 103
    - charcoal
    - 22.4
    - 6.1
    - 0
    - 5
    - 10.4
    - 10
  - - M7
    - charcoal
    - 28.9
    - 6.25
    - 0
    - 2.7
    - 4.7
    - 2.3
  - - SS34
    - charcoal
    - 20.4
    - 13
    - 0
    - 4.4
    - 2.8
    - 2.2
  - - LED
    - ivory
    - 14.3
    - 13
    - 0
    - 1.6
    - 3
    - 1
  cylinders:
  - - 100 50V
    - silver
    - 13.1
    - 5.6
    - 0
    - 4.65
    - 10
  - - 220 35V
    - silver
    - 37.75
    - 5.55
    - 0
    - 4.65
    - 10
photo_metrology:
  views:
  - image: D7 top 800 square
    source: D5 upper nominal. D7 rear X reflected by calculator. Allow slight skew.
    option: Model B, 3-40V
    face: rear
    straight_on: true
    bounds_px:
    - 175
    - 140
    - 583
    - 368
    error_px: 4
    points_px:
      H1:
      - 554
      - 171
      H2:
      - 202
      - 165
      H3:
      - 555
      - 339
      H4:
      - 201
      - 335
      J1.1:
      - 549
      - 236
      J1.2:
      - 549
      - 277
      J2.1:
      - 210
      - 232
      J2.2:
      - 210
      - 273
      J3.1:
      - 573
      - 203
      J4.1:
      - 573
      - 308
      J5.1:
      - 184
      - 199
      J6.1:
      - 184
      - 304
    size_mm:
    - 50
    - 28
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
| Terminals · Blue two-position outward entry | unmatched |
| Solder lands · Square edge sites | unmatched |
| Converter · XL6019E1 | unmatched |
| Diodes · M7 and SS34 | unmatched |
| Electrolytic input · 220 35V VT | unmatched |
| Electrolytic output · 100 50V VT | unmatched |
| Inductor · 330 | unmatched |
| Trimmer · M 103 | unmatched |
| Indicator · Pale chip between 102 and SS34 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
