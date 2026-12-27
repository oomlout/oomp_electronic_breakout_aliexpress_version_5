<!-- oomp:readme:start -->
# L9110S dual motor driver module

AI-generated CAD images and instructions. Errors possible.

## Summary

L9110S dual motor driver

10 drawing-only tail centres. No copper, lead drills or component bodies. Heights unknown.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/driver/l9110s/dual_channel/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005011874313792.html)

## Details

[oom.lt/23d243](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress) · BIP39 **cat must south reveal** · MD5-6 `23D243`

PCB outline · 28 × 21 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: driver
taxonomy_7: l9110s
taxonomy_8: dual_channel
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 88
webpage_aliexpress: https://www.aliexpress.com/item/1005011874313792.html
part_number_aliexpress: '1005011874313792'
sources:
  listing: https://www.aliexpress.com/item/1005011874313792.html
title: L9110S dual motor driver module
description: Blue dual H-bridge motor driver board with four screw terminals and a control header.
variant: L9110S dual motor driver
identity_evidence: Seller identifies L9110S dual driver and pictures blue board with two driver ICs.
listing_review:
  checked: '2026-12-22'
  item: '1005011874313792'
  store: Keshy Store
  selected_variant: Single pictured module
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Blue PCB has two dual-position screw terminal blocks along one edge and a header along the opposite
    edge.
  - Seller images show four mounting holes.
  - Seller describes 2.5–12 V, 0.8 A maximum and two motor outputs; electrical ratings are unverified.
  - Seller lists six header signals VCC GND AIA AIB BIA BIB and two two-contact output groups; this list
    does not establish physical order.
  conflicts:
  - Seller signal list begins VCC GND, while photographed silkscreen appears to put A-IA A-IB before VCC
    GND; confirm physical order directly.
open_questions:
- Verify board and hole dimensions, chip markings, signal labels and screw-terminal opening directions.
- Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual terminal
  assignments before fitting or wiring.
breakout_pcb_width: 28
breakout_pcb_height: 21
hole_diameter_mm: 3
geometry_evidence:
  initial: Seller description gives 28 x 21 mm PCB with 3 mm mounting holes; verify actual specimen and
    centres.
  estimate: Four corners in each rear view, checked independently against near bore rims. Residuals 0.39
    mm and 0.24 mm against 0.45 mm reading allowance. Projected estimates can vary by 1.4 mm, excluding
    part tolerances. Header intervals average 2.44 and 2.40 mm. Terminal pair spans 4.69 to 5.04 mm. Round
    representative centres across views, keeping pairs separate. Assume square corners.
  limits: Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual
    terminal assignments before fitting or wiring. Material, stack and tolerances unknown.
  alternative: Rescaling to 29.2 x 23 mm shifts the header X by about 1.15 mm and lower bores Y by about
    1.8 mm. Horizontal bore checks worsen on the larger scale. Nominal minimum bore edge web 0.6 mm is
    below the uncertainty. No fit claim.
photo_metrology:
  views:
  - image: Gallery 5 rear, 514 x 497 viewport
    option: Single pictured module
    source: Seller PCB size 2.8 x 2.1 cm. Independent 3 mm bore at near surface, allow 2 px per endpoint
      at about 0.11 mm/px.
    face: rear
    plane:
      px: &id001
      - - 225
        - 164
      - - 476
        - 246
      - - 397
        - 439
      - - 140
        - 350
      mm:
      - - 0
        - 0
      - - 28
        - 0
      - - 28
        - 21
      - - 0
        - 21
      check_span_px:
      - - 252
        - 192
      - - 282
        - 202
      check_span_mm: 3
      max_error_mm: 0.45
    bounds_px: *id001
    points_px:
      H1:
      - 385
      - 236
      H2:
      - 267
      - 197
      H3:
      - 320
      - 389
      H4:
      - 201
      - 348
      J1.1:
      - 438
      - 258
      J1.2:
      - 418
      - 303
      J2.1:
      - 396
      - 353
      J2.2:
      - 378
      - 398
      J3.1:
      - 220
      - 204
      J3.2:
      - 209
      - 226
      J3.3:
      - 199
      - 247
      J3.4:
      - 189
      - 268
      J3.5:
      - 180
      - 290
      J3.6:
      - 170
      - 312
    error_px: 2
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
      J2:
        axis: y
        points:
        - J2.1
        - J2.2
      J3:
        axis: y
        points:
        - J3.1
        - J3.2
        - J3.3
        - J3.4
        - J3.5
        - J3.6
  - image: Gallery 3 rear, 514 x 497 viewport
    option: Single pictured module
    source: Seller PCB size 2.8 x 2.1 cm. Independent 3 mm bore at near surface, allow 2 px per endpoint
      at about 0.11 mm/px.
    face: rear
    plane:
      px: &id002
      - - 485
        - 341
      - - 215
        - 435
      - - 130
        - 231
      - - 395
        - 144
      mm:
      - - 0
        - 0
      - - 28
        - 0
      - - 28
        - 21
      - - 0
        - 21
      check_span_px:
      - - 211
        - 225
      - - 242
        - 215
      check_span_mm: 3
      max_error_mm: 0.45
    bounds_px: *id002
    points_px:
      H1:
      - 295
      - 380
      H2:
      - 421
      - 338
      H3:
      - 227
      - 220
      H4:
      - 351
      - 179
      J1.1:
      - 233
      - 391
      J1.2:
      - 214
      - 345
      J2.1:
      - 192
      - 291
      J2.2:
      - 171
      - 246
      J3.1:
      - 453
      - 300
      J3.2:
      - 443
      - 278
      J3.3:
      - 432
      - 255
      J3.4:
      - 422
      - 232
      J3.5:
      - 412
      - 210
      J3.6:
      - 400
      - 188
    error_px: 2
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
      J2:
        axis: y
        points:
        - J2.1
        - J2.2
      J3:
        axis: y
        points:
        - J3.1
        - J3.2
        - J3.3
        - J3.4
        - J3.5
        - J3.6
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -4.8
  - 8.3
- - 8.3
  - 8.4
- - -4.8
  - -8.4
- - 8.3
  - -8.4
coordinate_system: Component face, terminals left, control header right. Origin upper left, mm, X right,
  Y down. Bore offsets from centre, Y up.
study_review:
  checked: '2026-12-23'
  option: Single pictured module
  evidence:
  - Exact Keshy Store single module. Gallery 1-6, specifications and expanded description. Two L9110S
    markings, two green screw blocks and black six-pin header. Front 2 and 4 read A-1B A-1A VCC GND B-1B
    B-1A from top. Use silk order, not seller list. Motor A appears above B, check before use.
  - Gallery 4 arrows span the fitted assembly and indicate 29.2 x 23 mm. Prose explicitly specifies PCB
    2.8 x 2.1 cm and bores 3 mm. Front 2 visible aspect about 324/238 is closer to 28/21. Use smaller
    PCB as provisional only.
  - Rear 5 header left, with two through joints on each block. Rotate gallery 3 by 180 degrees via corner
    order, matching short bent trace near lower side. Mirror each once to front. Two tiny vias between
    the terminal pins are excluded.
  uncertainty: Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual
    terminal assignments before fitting or wiring.
electronics:
  function: L9110S dual motor driver module per seller.
  placement_assumption: Component face, terminals left, control header right.
  matching_notes: OOMP screw_terminal_1x02_p5_mm and 2.54 mm six-pin single header each have model, footprint
    and symbol. Pitch estimates, drilled holes and body shape cannot confirm either. Retain both fitted
    families as surveyed joints.
  unknowns: Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual
    terminal assignments before fitting or wiring.
components:
- item: Screw blocks
  marking: Green, two poles per block
  status: unmatched
  quantity: 2
- item: Control header
  marking: Black, six pins
  status: unmatched
  quantity: 1
- item: Driver IC
  marking: L9110S
  status: unmatched
  quantity: 2
- item: LED
  marking: D1
  status: unmatched
  quantity: 1
- item: Passives
  marking: 103 resistors, capacitors
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, terminals left, control header right.
  numbering: Horizontal rows left to right, vertical rows top to bottom.
  row_order: J1 and J2 motor pairs, J3 silk order. Verify polarity and orientation.
  placement: Four corners in each rear view, checked independently against near bore rims. Residuals 0.39
    mm and 0.24 mm against 0.45 mm reading allowance. Projected estimates can vary by 1.4 mm, excluding
    part tolerances. Header intervals average 2.44 and 2.40 mm. Terminal pair spans 4.69 to 5.04 mm. Round
    representative centres across views, keeping pairs separate. Assume square corners.
  mounting_note: Four 3 mm bores. Small edge margins require measurement.
  model_note: 10 drawing-only tail centres. No copper, lead drills or component bodies. Heights unknown.
  pinout_note: J1 and J2 motor pairs, J3 silk order. Verify polarity and orientation.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw blocks
    location_only: true
    location_basis: Exposed solder joints in rear images 3 and 5. Terminal identity and lead diameters
      unknown.
    pad1_mm:
    - 3.25
    - 2.9
    pitch_mm: 4.85
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - J1_1
    - J1_2
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw blocks
    location_only: true
    location_basis: Exposed solder joints in rear images 3 and 5. Terminal identity and lead diameters
      unknown.
    pad1_mm:
    - 3.3
    - 13.3
    pitch_mm: 4.8
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - J2_1
    - J2_2
  - ref: J3
    family: contact_row
    id: study_contact_row_6
    inventory_item: Control header
    location_only: true
    location_basis: Six rear joints and front silk. Tail centres estimated.
    pad1_mm:
    - 26.75
    - 4.45
    pitch_mm: 2.42
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J3_1
    - J3_2
    - J3_3
    - J3_4
    - J3_5
    - J3_6
  pin_names:
    J1_1: T1
    J1_2: T2
    J2_1: T3
    J2_2: T4
    J3_1: A1B
    J3_2: A1A
    J3_3: VCC
    J3_4: GND
    J3_5: B1B
    J3_6: B1A
  pin_descriptions:
    J1_1: Upper motor pair, top. Polarity unknown.
    J1_2: Upper motor pair, bottom. Polarity unknown.
    J2_1: Lower motor pair, top. Polarity unknown.
    J2_2: Lower motor pair, bottom. Polarity unknown.
    J3_1: A input B marking. Verify logic.
    J3_2: A input A marking. Verify logic.
    J3_3: Supply marking. Verify voltage.
    J3_4: Ground marking. Check continuity.
    J3_5: B input B marking. Verify logic.
    J3_6: B input A marking. Verify logic.
  survey:
  - - Terminals
    - Two pairs, polarity unknown
  - - Control
    - Six joints, A1B to B1A
  - - Scale
    - 28 x 21 PCB, check 29.2 x 23 claim
  - - Model
    - 10 markers, bodies omitted
study_geometry:
  contact_relief_mm: 0.04
  basis: Marker diameter and 0.04 mm relief are illustrative. Assume 1.6 mm thickness. 10 drawing-only
    tail centres. No copper, lead drills or component bodies. Heights unknown.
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
| Screw blocks · Green, two poles per block | unmatched |
| Control header · Black, six pins | unmatched |
| Driver IC · L9110S | unmatched |
| LED · D1 | unmatched |
| Passives · 103 resistors, capacitors | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
