<!-- oomp:readme:start -->
# KY-031 mechanical knock switch

AI-generated CAD images and instructions. Errors possible.

## Summary

1pc

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/vibration/knock_switch/ky_031/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005001688030454.html)

## Details

[oom.lt/52f152](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_vibration_knock_switch_ky_031_black_pcb_aliexpress) · BIP39 **fancy melody mimic sorry** · MD5-6 `52F152`

PCB outline · 18 × 14 mm<br>
[Part folder](./) · `electronic_breakout_sensor_vibration_knock_switch_ky_031_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: vibration
taxonomy_5: knock_switch
taxonomy_6: ky_031
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N247
webpage_aliexpress: https://www.aliexpress.com/item/1005001688030454.html
part_number_aliexpress: '1005001688030454'
sources:
  listing: https://www.aliexpress.com/item/1005001688030454.html
title: KY-031 mechanical knock switch
description: Black three-pin board with a diagonal spring switch in a clear housing and a resistor marked 103.
variant: 1pc
identity_evidence: Your Cee 1pc option. Seller PDF identifies KY-031 and the same item number. G4–G7 show the
  transparent spring, unlike the blue KY-020 tilt switch or SW-420 comparator board. G1 illustrates the five-piece
  quantity.
listing_review:
  checked: '2026-12-29'
  item: '1005001688030454'
  store: Your Cee
  selected_variant: 1pc
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G6 with header to right shows minus at top, S at bottom and R1 marked 103. G7 rear has a square pad at
    the minus end, a vacant resistor footprint and several unused holes.
  - Seller claims 5 V operation and a low signal on impact. G4 shows a bent header and a housing projecting
    beyond PCB edges.
  conflicts:
  - Seller text states PCB 19 × 15 mm. G6 and D1 explicitly dimension PCB edges 18 × 14 mm. TQFP category unsupported
    by photos.
open_questions:
- Check outline and drill locations, distinguish optional pads from mounting holes, measure spring housing
  clearance, confirm header pitch, centre contact and output polarity.
breakout_pcb_width: 18
breakout_pcb_height: 14
geometry_evidence: G6 dimensions chosen over 19 x 15 text. G7 285 by 229, solder span 84 px gives 5.14 rather
  than 5.50, closer to nominal 5.08. Large bores about 37 px. Assume 1.6 thickness. G6 clear body projects
  about 3 mm above and 1 mm past left.
observed_interface:
  reference: G6 spring facing viewer, header at right from top down
  row:
  - '-'
  - null
  - S
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S000b7264513846919e8d2b0261730115O.pdf
  status: Page 1 confirms KY-031 and item number 1005001688030454. No dimension reconciliation.
study_review:
  checked: '2026-12-31'
  option: 1pc
  evidence:
  - Your Cee 1pc, G6 H02459767d4b and D1 Hc877cbf119e PCB arrows. G7 H4d7bf037f24 spring joints and spare holes.
    G4 H5ee2f46dfe0 overhang. Seller 5 V and low on tap untested. KY-031 manual retained. No TQFP claim used.
components:
- item: Header
  marking: Bent three pins
  quantity: 1
  status: unmatched
- item: Sensor
  marking: Clear diagonal spring
  quantity: 1
  status: unmatched
- item: Resistor
  marking: R1 103
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Eight spare holes and R1 rear pads
  quantity: 10
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -4.33
  - 5.65
- - -4.33
  - -5.78
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.3
electronics:
  function: Black three-pin board with a diagonal spring switch in a clear housing and a resistor marked 103.
  placement_assumption: Header to right, minus uppermost.
  matching_notes: Spring bounding box includes diagonal clearance. Rear R1 sites near spare holes, verify nets.
  unknowns: Verify centre pin, contact state and screw space.
interface:
  kind: mixed
  mask: Black
  orientation: Header to right, minus uppermost.
  numbering: Local positions in physical order.
  row_order: J1 down, spare pairs down from left, rear R1.
  placement: Header to right, minus uppermost.
  mounting_note: Outer pair potential mounting only. Inner openings under spring. Check access before use.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify centre pin, contact state and screw space.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header
    location_only: true
    location_basis: G7 solder row and G6 texts
    face: front
    pad1_mm:
    - 16.5
    - 4.43
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - NEG
    - MID
    - S
    label_edge: right
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 0.69
    - 3.12
    pads:
    - 1
    signals:
    - P1
    label_edge: top
  - ref: J3
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 0.76
    - 10.82
    pads:
    - 1
    signals:
    - P2
    label_edge: bottom
  - ref: J4
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 7.96
    - 5.14
    pads:
    - 1
    signals:
    - P3
    label_edge: top
  - ref: J5
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 7.96
    - 8.68
    pads:
    - 1
    signals:
    - P4
    label_edge: bottom
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 11.31
    - 4.71
    pads:
    - 1
    signals:
    - P5
    label_edge: top
  - ref: J7
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 11.31
    - 9.29
    pads:
    - 1
    signals:
    - P6
    label_edge: bottom
  - ref: J8
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 13.89
    - 3.12
    pads:
    - 1
    signals:
    - P7
    label_edge: top
  - ref: J9
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.07
    size_mm:
    - 1.07
    - 1.07
    angle: 0
    direction: 1
    pad1_mm:
    - 13.89
    - 10.82
    pads:
    - 1
    signals:
    - P8
    label_edge: bottom
  - ref: J10
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.45
    size_mm:
    - 1.45
    - 1.45
    angle: 0
    direction: 1
    pad1_mm:
    - 13.64
    - 5.07
    pads:
    - 1
    signals:
    - P9
    label_edge: top
    face: rear
  - ref: J11
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.45
    size_mm:
    - 1.45
    - 1.45
    angle: 0
    direction: 1
    pad1_mm:
    - 13.64
    - 7.09
    pads:
    - 1
    signals:
    - P10
    label_edge: bottom
    face: rear
  pin_descriptions:
    NEG: Minus return
    MID: Likely supply, check
    S: Knock signal
    P1: Spare hole 1
    P2: Spare hole 2
    P3: Spare hole 3
    P4: Spare hole 4
    P5: Spare hole 5
    P6: Spare hole 6
    P7: Spare hole 7
    P8: Spare hole 8
    P9: Rear R1 end 1
    P10: Rear R1 end 2
  survey:
  - - Sensor
    - KY-031
  - - R1
    - '103'
  - - Supply
    - 5 V claimed
  - - Header
    - Bent
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  land_location_note: G7 rear. Round hole markers approximate. R1 pads projected. Spring joints 419 270 and
    419 347 excluded.
  pin_names:
    NEG: '-'
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Spring
    - ivory
    - 5.5
    - 6.1
    - 0
    - 12.8
    - 18
    - 6
  - - R1
    - charcoal
    - 13.5
    - 6.1
    - 0
    - 1.25
    - 2.8
    - 0.8
breakout_outline:
  outer:
  - - 0
    - 0
  - - 18
    - 0
  - - 18
    - 14
  - - 0
    - 14
  cutouts:
  - center:
    - 7.83
    - 3
    diameter: 2.3
  - center:
    - 7.83
    - 11
    diameter: 2.3
photo_metrology:
  views:
  - image: G7 scaled 640 wide
    source: G6 size. Reflect G7 X.
    option: 1pc
    face: rear
    straight_on: true
    bounds_px:
    - 207
    - 195
    - 492
    - 424
    error_px: 3
    points_px:
      H1:
      - 418
      - 217
      H2:
      - 418
      - 404
      J1.1:
      - 231
      - 266
      J1.2:
      - 231
      - 309
      J1.3:
      - 231
      - 350
      J2.1:
      - 481
      - 246
      J3.1:
      - 480
      - 372
      J4.1:
      - 366
      - 279
      J5.1:
      - 366
      - 337
      J6.1:
      - 313
      - 272
      J7.1:
      - 313
      - 347
      J8.1:
      - 272
      - 246
      J9.1:
      - 272
      - 372
      J10.1:
      - 276
      - 278
      J11.1:
      - 276
      - 311
      C1:
      - 368
      - 244
      C2:
      - 368
      - 375
    size_mm:
    - 18
    - 14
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
| Header · Bent three pins | unmatched |
| Sensor · Clear diagonal spring | unmatched |
| Resistor · R1 103 | unmatched |
| Solder lands · Eight spare holes and R1 rear pads | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
