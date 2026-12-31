<!-- oomp:readme:start -->
# HW-532 optocoupler and MOSFET carrier, LR7843 option

AI-generated CAD images and instructions. Errors possible.

## Summary

LR7843

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/switch/mosfet/pwm/hw_532/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009178927930.html)

## Details

[oom.lt/9c906f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_switch_mosfet_pwm_hw_532_black_pcb_aliexpress) · BIP39 **orient lock virus capital** · MD5-6 `9C906F`

PCB outline · 32.5 × 16.15 mm<br>
[Part folder](./) · `electronic_breakout_output_switch_mosfet_pwm_hw_532_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: switch
taxonomy_5: mosfet
taxonomy_6: pwm
taxonomy_7: hw_532
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N180
webpage_aliexpress: https://www.aliexpress.com/item/1005009178927930.html
part_number_aliexpress: '1005009178927930'
sources:
  listing: https://www.aliexpress.com/item/1005009178927930.html
title: HW-532 optocoupler and MOSFET carrier, LR7843 option
description: Black HW-532 switch PCB with two input patterns and two output patterns for alternative terminals.
  LR7843 selected, FR120N shown. No device, isolation or current rating confirmed.
variant: LR7843
identity_evidence: YXD WISH Official Store Length LR7843 selected. Description identifies transistor choices
  for one board. HW-532 front, corresponding rear and dual terminal patterns agree with HESTORE three-model
  layout. Distinct from XY-MOS and IRF520. Only the shared physical carrier is identified.
listing_review:
  store: YXD WISH Official Store
  observations:
  - D2 S0d8885f92352 HW-532, D4 S1b57922f48e4 rear with PWM GND and + LOAD - labels, two holes by control end.
    Loose two and three way terminals and header strip.
  conflicts:
  - FR120N example in gallery. No LR7843-specific photo in selector or matching reviews. Verify on delivery.
    Seller 23 x 16 and 8 mm centres inconsistent with pad spacings and shape.
  checked: '2026-12-31'
  item: '1005009178927930'
  selected_variant: LR7843
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Confirm power transistor and circuit, isolation, block pitch and bore geometry. No load ratings accepted.
study_review:
  checked: '2026-12-31'
  option: LR7843
  evidence:
  - YXD WISH Official Store, Length LR7843. Gallery FR120N is a family example only. D2 HW-532. D4 mirrored
    in X confirms two adjacent holes per position and shared metal. D2 left large holes 136 px across both
    intervals. Inner 95 px. Control near edge 35 px and inboard 46 px. Loose parts excluded.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005009178927930.html
  option: LR7843
  question: Can the options share one PCB and what is the pitch?
  sources:
  - url: https://www.hestore.hu/prod_getfile.php?id=17126
    status: matched
    match: HESTORE LR7843-M D4184-M FR120N-M page 2 groups three, same opto, PWM GND and + LOAD - with alternate
      contacts.
    finding: 33 x 16 and 2.2 bores. 5.08 or 3.5 outputs, 2.54 or 3.5 inputs. All four intervals fit D2.
    use: Use pitch and approximate scale, no transfer of device code or electrical ratings.
  next_check: Confirm sample dimensions and suffix.
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005009178927930.html
  option: LR7843
  question: Check HW-532 name for selected option
  sources:
  - url: https://www.vistronica.com/modulos/modulo-mosfet-aislado-lr7843-pc817-hw-532-control-pwm-dc-detail.html
    status: partial
    match: Vistronica identifies an HW-532 PC817 LR7843.
    finding: Supports family name only.
    use: No geometry or IC confirmation for this seller.
  next_check: Read actual transistor.
components:
- item: Terminal sites
  marking: Two load and two input alternatives
  quantity: 4
  status: unmatched
- item: Switch
  marking: FR120N illustrated. LR7843 selected.
  quantity: 1
  status: unmatched
- item: Optocoupler
  marking: 817 type
  quantity: 1
  status: unmatched
- item: Diode
  marking: Glass cylindrical
  quantity: 1
  status: unmatched
- item: LED
  marking: White chip
  quantity: 1
  status: unmatched
- item: Resistors
  marking: Chip group
  quantity: 1
  status: unmatched
- item: Loose terminals
  marking: Two and three way
  quantity: 2
  status: unmatched
- item: Loose header
  marking: 3 pins shown
  quantity: 1
  status: unmatched
breakout_pcb_width: 32.5
breakout_pcb_height: 16.15
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - 14.46
  - 6.0
- - 14.46
  - -6.05
geometry_evidence: HESTORE nominal 33 by 16. D2 spans 439 by 218 px at about 13.5 px/mm from 136/10.16 and
  95/7 and 163/12. Use 32.5 by 16.15. Seller 23 by 16 would give 7.1 across 5.08 pair intervals. Bores 29 px,
  about 2.15. Assume 1.6 thickness.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.15
electronics:
  function: Black HW-532 switch PCB with two input patterns and two output patterns for alternative terminals.
    LR7843 selected, FR120N shown. No device, isolation or current rating confirmed.
  placement_assumption: HW-532 readable, switch left and control right.
  matching_notes: Alternate terminal positions, not simultaneous. Verify copper, circuit and part.
  unknowns: FR120N shown. Check delivered part and limits.
interface:
  kind: mixed
  mask: Black
  orientation: HW-532 readable, switch left and control right.
  numbering: Local positions in physical order.
  row_order: Down each column from left, including alternate holes.
  placement: HW-532 readable, switch left and control right.
  mounting_note: Two holes flank PWM and GND. Confirm webs.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: FR120N shown. Check delivered part and limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Terminal sites
    location_only: true
    location_basis: D2 dual centres and D4 common pad shapes
    face: front
    pad1_mm:
    - 2.01
    - 2.94
    pitch_mm: 5.08
    marker_mm: 1.02
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - P
    - L
    - M
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Terminal sites
    location_only: true
    location_basis: D2 dual centres and D4 common pad shapes
    face: front
    pad1_mm:
    - 3.71
    - 4.53
    pitch_mm: 3.5
    marker_mm: 1.02
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - P2
    - L2
    - M2
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Terminal sites
    location_only: true
    location_basis: D2 dual centres and D4 common pad shapes
    face: front
    pad1_mm:
    - 29.5
    - 6.31
    pitch_mm: 3.5
    marker_mm: 1.02
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - PWM
    - GND
    label_edge: right
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Terminal sites
    location_only: true
    location_basis: D2 dual centres and D4 common pad shapes
    face: front
    pad1_mm:
    - 31.23
    - 6.85
    pitch_mm: 2.54
    marker_mm: 1.02
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - PW2
    - GN2
    label_edge: right
  pin_descriptions:
    P: Positive label
    L: Load terminal
    M: Negative label
    P2: Alternate positive
    L2: Alternate load
    M2: Alternate negative
    PWM: Control input
    GND: Control return
    PW2: Alternate control
    GN2: Alternate return
  survey:
  - - PCB
    - HW-532
  - - Supply
    - Unverified
  - - Control
    - PWM
  - - Load
    - Three nodes
  guide_layout: indexed_rows
  single_table: true
  key_columns: 1
  key_wrap: 10
  pin_names:
    P: +
    P2: +
    M: '-'
    M2: '-'
    L: LOAD
    L2: LOAD
    PW2: PWM
    GN2: GND
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - FET
    - charcoal
    - 11.19
    - 6.15
    - 0
    - 6.25
    - 7.25
    - 2.45
  - - Opto
    - charcoal
    - 23.37
    - 8.09
    - 0
    - 4.7
    - 6.6
    - 3.5
  - - D
    - amber
    - 17.53
    - 13.05
    - 0
    - 3.8
    - 1.2
    - 1.4
  - - LED
    - ivory
    - 15.91
    - 5
    - 0
    - 1
    - 2.1
    - 1
photo_metrology:
  views:
  - image: D2 S0d8885f92352 800 square
    source: HW-532 exposed holes. HESTORE pitch comparison.
    option: LR7843
    face: front
    straight_on: true
    bounds_px:
    - 153
    - 322
    - 592
    - 540
    error_px: 3
    points_px:
      H1:
      - 568
      - 350
      H2:
      - 568
      - 513
      J1.1:
      - 181
      - 362
      J1.2:
      - 181
      - 430
      J1.3:
      - 181
      - 499
      J2.1:
      - 203
      - 383
      J2.2:
      - 204
      - 430
      J2.3:
      - 203
      - 478
      J3.1:
      - 552
      - 409
      J3.2:
      - 552
      - 455
      J4.1:
      - 575
      - 415
      J4.2:
      - 575
      - 450
    size_mm:
    - 32.5
    - 16.15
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
| Terminal sites · Two load and two input alternatives | unmatched |
| Switch · FR120N illustrated. LR7843 selected. | unmatched |
| Optocoupler · 817 type | unmatched |
| Diode · Glass cylindrical | unmatched |
| LED · White chip | unmatched |
| Resistors · Chip group | unmatched |
| Loose terminals · Two and three way | unmatched |
| Loose header · 3 pins shown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
