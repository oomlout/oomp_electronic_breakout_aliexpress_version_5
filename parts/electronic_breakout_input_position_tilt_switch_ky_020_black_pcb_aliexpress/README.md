<!-- oomp:readme:start -->
# KY-020 tilt switch

AI-generated CAD images and instructions. Errors possible.

## Summary

Black

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/position/tilt_switch/ky_020/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013524111289.html)

## Details

[oom.lt/690033](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_position_tilt_switch_ky_020_black_pcb_aliexpress) · BIP39 **harbor account sponsor increase** · MD5-6 `690033`

PCB outline · 15 × 18.5 mm<br>
[Part folder](./) · `electronic_breakout_input_position_tilt_switch_ky_020_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: position
taxonomy_5: tilt_switch
taxonomy_6: ky_020
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N234
webpage_aliexpress: https://www.aliexpress.com/item/1005013524111289.html
part_number_aliexpress: '1005013524111289'
sources:
  listing: https://www.aliexpress.com/item/1005013524111289.html
title: KY-020 tilt switch
description: Black tilt input with a diagonal blue switch, R1 and three right-angle pins.
variant: Black
identity_evidence: Black option, G4 matches G1 and the expanded KY-020 title and model details. The blue switch
  with red ends distinguishes this design from the KY-004 button and KY-003 Hall board on similar carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005013524111289'
  store: Shop1105738266 Store
  selected_variant: Black
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 with header below shows S at left, no clear centre legend, minus at right. A is printed on the opposite
    edge. R1 appears marked 103.
  - Seller gives hand-measured 24 × 15 × 7 mm size without identifying PCB boundaries. Pins extend well beyond
    the board. Two large lateral holes and several smaller pads are visible.
  conflicts: []
open_questions:
- Separate bare outline from assembled size, identify mounting versus electrical holes, measure pitch and confirm
  centre pin, contact state and resistor connections.
observed_interface:
  reference: G1 switch side, pins down, left to right
  row:
  - S
  - null
  - '-'
study_review:
  checked: '2026-12-31'
  option: Black
  evidence:
  - Shop1105738266 Store Black, KY-020 listing and model confirmed. G1 Sfafea1d3dcc, G2 Sfc7b27aa89b and G3
    S02f007712b2 repeated D1-D3. Red ends, R1, S and minus with right angle pins. Hand size includes projecting
    pins.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005013524111289.html
  option: Black
  question: Bare size and grid
  sources:
  - url: https://quagmirerepair.com/products/ky-020-3-pin-tilt-switch-module
    status: matched
    match: Blue diagonal switch and right-angle pins, R1, A and unused grid. White end pieces and pad plating
      differ.
    finding: 0.625 by 0.750 inch board, 0.062 inch thick. Photo 11 rear shows three solder joints and four
      lateral openings.
    use: Aspect and thickness check only. Use primary width and G1 for outline.
  next_check: Confirm actual joint pitch and circuit.
components:
- item: Header
  marking: Right angle 3
  quantity: 1
  status: unmatched
- item: Switch
  marking: Diagonal blue red ends
  quantity: 1
  status: unmatched
- item: Resistor
  marking: R1 likely 103
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Six apparent spare plated sites
  quantity: 6
  status: unmatched
breakout_pcb_width: 15
breakout_pcb_height: 18.5
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -5.79
  - 4.65
- - 5.79
  - 4.7
geometry_evidence: Seller 15 mm width. G1 near normal, aspect 241 by 299 px gives 18.6. Board to pin end about
  25 vs 24 stated. Comparison 15.875 by 19.05. Adopt 15 x 18.5 approximate, no tolerance. Outer bores about
  36 px. Thickness 1.6 assumed.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.25
electronics:
  function: Black tilt input with a diagonal blue switch, R1 and three right-angle pins.
  placement_assumption: A up, right angle header exits bottom on front.
  matching_notes: Approximate switch envelope. Two actual switch legs excluded from spare sites. Do not assume
    extra sites connected.
  unknowns: Check centre pin and bias, verify switch state.
interface:
  kind: mixed
  mask: Black
  orientation: A up, right angle header exits bottom on front.
  numbering: Local positions in physical order.
  row_order: Header across then spares by height.
  placement: A up, right angle header exits bottom on front.
  mounting_note: Outer holes likely mechanical. Inner pair unused openings. Check plating.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check centre pin and bias, verify switch state.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header
    location_only: true
    location_basis: G1 plastic base midpoint. Pitch nominal, hidden joints.
    face: front
    pad1_mm:
    - 4.96
    - 16.54
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - S
    - MID
    - GND
    label_edge: bottom
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.18
    size_mm:
    - 1.18
    - 1.18
    angle: 0
    direction: 1
    pad1_mm:
    - 3.6
    - 0.78
    pads:
    - 1
    signals:
    - P1
    label_edge: left
  - ref: J3
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.18
    size_mm:
    - 1.18
    - 1.18
    angle: 0
    direction: 1
    pad1_mm:
    - 11.26
    - 0.76
    pads:
    - 1
    signals:
    - P2
    label_edge: right
  - ref: J4
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.18
    size_mm:
    - 1.18
    - 1.18
    angle: 0
    direction: 1
    pad1_mm:
    - 9.82
    - 4.4
    pads:
    - 1
    signals:
    - P3
    label_edge: right
  - ref: J5
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.18
    size_mm:
    - 1.18
    - 1.18
    angle: 0
    direction: 1
    pad1_mm:
    - 5.15
    - 11.07
    pads:
    - 1
    signals:
    - P4
    label_edge: left
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.18
    size_mm:
    - 1.18
    - 1.18
    angle: 0
    direction: 1
    pad1_mm:
    - 3.55
    - 13.8
    pads:
    - 1
    signals:
    - P5
    label_edge: left
  - ref: J7
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.18
    size_mm:
    - 1.18
    - 1.18
    angle: 0
    direction: 1
    pad1_mm:
    - 11.4
    - 13.79
    pads:
    - 1
    signals:
    - P6
    label_edge: right
  pin_descriptions:
    S: Tilt signal
    MID: Likely supply, check
    GND: Minus return
    P1: Spare site 1 unknown
    P2: Spare site 2 unknown
    P3: Spare site 3 unknown
    P4: Spare site 4 unknown
    P5: Spare site 5 unknown
    P6: Spare site 6 unknown
  survey:
  - - Type
    - KY-020
  - - Switch
    - Tilt
  - - R1
    - 103 likely
  - - Pitch
    - Assumed 2.54
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  land_location_note: G1 six shiny spare positions. Round markers including incomplete rings near A. Verify
    continuity and occupancy on reverse.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Switch
    - blue
    - 7.66
    - 7.27
    - 0
    - 7.1
    - 8.7
    - 5
  - - R1
    - charcoal
    - 7.05
    - 13.93
    - 0
    - 2.7
    - 1.2
    - 0.85
breakout_outline:
  outer:
  - - 0
    - 0
  - - 15
    - 0
  - - 15
    - 18.5
  - - 0
    - 18.5
  cutouts:
  - center:
    - 3.52
    - 7.97
    diameter: 2.45
  - center:
    - 11.61
    - 8
    diameter: 2.45
photo_metrology:
  views:
  - image: G1 scaled 520
    source: Seller width, aspect-derived height. Connector origin estimated at plastic centre.
    option: Black
    face: front
    straight_on: true
    error_px: 3
    points_px:
      H1:
      - 158
      - 145
      H2:
      - 344
      - 136
      C1:
      - 189
      - 198
      C2:
      - 319
      - 193
      J2.1:
      - 186
      - 82
      J3.1:
      - 309
      - 76
      J4.1:
      - 288
      - 136
      J5.1:
      - 217
      - 247
      J6.1:
      - 193
      - 292
      J7.1:
      - 319
      - 287
    corners_px:
    - - 128
      - 72
    - - 369
      - 61
    - - 380
      - 361
    - - 139
      - 370
    size_mm:
    - 15
    - 18.5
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
| Header · Right angle 3 | unmatched |
| Switch · Diagonal blue red ends | unmatched |
| Resistor · R1 likely 103 | unmatched |
| Solder lands · Six apparent spare plated sites | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
