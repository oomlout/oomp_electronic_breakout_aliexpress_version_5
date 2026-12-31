<!-- oomp:readme:start -->
# TPS61088 step-up board, 9 V option

AI-generated CAD images and instructions. Errors possible.

## Summary

9V

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/dc_to_dc/step_up/tps61088/9_volt/v1_10/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012956781508.html)

## Details

[oom.lt/fc5ac8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress) · BIP39 **wisdom stone dismiss village** · MD5-6 `FC5AC8`

PCB outline · 40 × 22 mm<br>
[Part folder](./) · `electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: dc_to_dc
taxonomy_5: step_up
taxonomy_6: tps61088
taxonomy_7: 9_volt
taxonomy_8: v1_10
taxonomy_9: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N249
webpage_aliexpress: https://www.aliexpress.com/item/1005012956781508.html
part_number_aliexpress: '1005012956781508'
sources:
  listing: https://www.aliexpress.com/item/1005012956781508.html
title: TPS61088 step-up board, 9 V option
description: Black boost converter with a 1R0 inductor, solder-selectable output and four corner power pads.
variant: 9V
identity_evidence: Make you surprise Store 9V selection. G7 shows a solder bridge at 9V between the open 5V
  and 12V pairs. D5 reads V1.10 and DC-DC. Preset bank and pad arrangement distinguish the trimmer-based MT3608,
  SX1308 and XL6019 boards.
listing_review:
  checked: '2026-12-29'
  item: '1005012956781508'
  store: Make you surprise Store
  selected_variant: 9V
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing. Enlarged gallery photographs saved individually via browser.
  observations:
  - G7 with 1R0 at left and presets along top. VIN and GND left, VOUT and GND right. PWM pair near output,
    ADJ pair near presets. No separate mounting bores visible.
  - Seller specifies FR-4. Rear VIN markings and performance claims remain unverified. Main IC identified by
    listing, package code indistinct.
  conflicts:
  - D1 and recovered D2 are shared images showing the 5V bridge. Preserve the selected G7 9V link state.
open_questions:
- Check controller code and preset continuity, feedback and PWM functions, pads, board thickness and inductor
  clearance.
breakout_pcb_width: 40
breakout_pcb_height: 22
geometry_evidence: D1 nominal arrows. G2 lower 9V geometry checked against VIN to VOUT span projected from
  G7 at 600 square, corners 77 341 / 389 140 / 516 273 / 202 477. Centres 95 340 and 387 153. FR4 assumed 1.6
  thick. No tolerance.
observed_interface:
  reference: G7 top face with preset row at top
  left:
  - VIN
  - GND
  right:
  - VOUT
  - GND
  presets:
  - 5V
  - 9V
  - 12V
  bridged: 9V
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sc19474eb1e5446289ec60276580eb375y.pdf
  status: Generic single page mentioning preset selection. No model, mechanical data or validated pinout.
study_review:
  checked: '2026-12-31'
  option: 9V
  evidence:
  - Make you surprise Store 9V selected G7 S148e3a3a4b3. Centre bridge also G2 Sd9138c3a8fd bottom board. D1
    S887e71299ee same outline but 5V. D5 Sf628232f735 V1.10. FR-4 per seller. Generic PDF excluded.
components:
- item: Solder lands
  marking: Four power, six preset, ADJ and PWM pairs
  quantity: 14
  status: unmatched
- item: Inductor
  marking: 1R0
  quantity: 1
  status: unmatched
- item: Converter
  marking: TPS61088 per seller
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: Two groups of four large chips
  quantity: 8
  status: unmatched
- item: Passives
  marking: Feedback network
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Black boost converter with a 1R0 inductor, solder-selectable output and four corner power pads.
  placement_assumption: 1R0 left, preset pairs at top.
  matching_notes: 9V solder obscures gap. Infer paired centres from adjacent rows. No threshold or rating asserted.
  unknowns: Verify bridge state, PWM, limits and pad sizes.
interface:
  kind: mixed
  mask: Black
  orientation: 1R0 left, preset pairs at top.
  numbering: Local positions in physical order.
  row_order: Left and right down then ADJ PWM and presets.
  placement: 1R0 left, preset pairs at top.
  mounting_note: Corner holes are electrical. No clear mounts.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify bridge state, PWM, limits and pad sizes.
  connectors:
  - ref: J1
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.3
    size_mm:
    - 2.3
    - 2.05
    angle: 0
    direction: 1
    pad1_mm:
    - 1.44
    - 1.17
    pads:
    - 1
    signals:
    - VIN
    label_edge: left
  - ref: J2
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.3
    size_mm:
    - 2.3
    - 2.05
    angle: 0
    direction: 1
    pad1_mm:
    - 1.26
    - 20.79
    pads:
    - 1
    signals:
    - GI
    label_edge: left
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.3
    size_mm:
    - 2.3
    - 2.05
    angle: 0
    direction: 1
    pad1_mm:
    - 38.6
    - 1.36
    pads:
    - 1
    signals:
    - VO
    label_edge: right
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.3
    size_mm:
    - 2.3
    - 2.05
    angle: 0
    direction: 1
    pad1_mm:
    - 38.65
    - 20.76
    pads:
    - 1
    signals:
    - GO
    label_edge: right
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.4
    size_mm:
    - 1.4
    - 1.8
    angle: 0
    direction: 1
    pad1_mm:
    - 28.41
    - 5.86
    pads:
    - 1
    signals:
    - A1
    label_edge: top
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.4
    size_mm:
    - 1.4
    - 1.8
    angle: 0
    direction: 1
    pad1_mm:
    - 30.83
    - 5.92
    pads:
    - 1
    signals:
    - A2
    label_edge: top
  - ref: J7
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.8
    angle: 0
    direction: 1
    pad1_mm:
    - 37.58
    - 13.11
    pads:
    - 1
    signals:
    - W1
    label_edge: right
  - ref: J8
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.8
    angle: 0
    direction: 1
    pad1_mm:
    - 39.41
    - 13.14
    pads:
    - 1
    signals:
    - W2
    label_edge: right
  - ref: J9
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.44
    size_mm:
    - 1.44
    - 0.58
    angle: 0
    direction: 1
    pad1_mm:
    - 21.89
    - 0.39
    pads:
    - 1
    signals:
    - V5A
    label_edge: top
  - ref: J10
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.44
    size_mm:
    - 1.44
    - 0.58
    angle: 0
    direction: 1
    pad1_mm:
    - 21.89
    - 1.38
    pads:
    - 1
    signals:
    - V5B
    label_edge: top
  - ref: J11
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.44
    size_mm:
    - 1.44
    - 0.58
    angle: 0
    direction: 1
    pad1_mm:
    - 24.34
    - 0.46
    pads:
    - 1
    signals:
    - V9A
    label_edge: top
  - ref: J12
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.44
    size_mm:
    - 1.44
    - 0.58
    angle: 0
    direction: 1
    pad1_mm:
    - 24.34
    - 1.45
    pads:
    - 1
    signals:
    - V9B
    label_edge: top
  - ref: J13
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.44
    size_mm:
    - 1.44
    - 0.58
    angle: 0
    direction: 1
    pad1_mm:
    - 26.78
    - 0.37
    pads:
    - 1
    signals:
    - V12A
    label_edge: top
  - ref: J14
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.44
    size_mm:
    - 1.44
    - 0.58
    angle: 0
    direction: 1
    pad1_mm:
    - 26.78
    - 1.36
    pads:
    - 1
    signals:
    - V12B
    label_edge: top
  pin_descriptions:
    VIN: Supply input
    GI: Input ground
    VO: Boost output
    GO: Output ground
    A1: ADJ left site
    A2: ADJ right site
    W1: PWM inner site
    W2: PWM outer site
    V5A: 5V upper open
    V5B: 5V lower open
    V9A: 9V upper linked
    V9B: 9V lower linked
    V12A: 12V upper open
    V12B: 12V lower open
  survey:
  - - Board
    - V1.10
  - - Bridge
    - 9V shown
  - - Coil
    - 1R0
  - - Mask
    - Black
  pin_names:
    GI: GND
    GO: GND
    VO: VOUT
  land_location_note: G2 lower and G7 front copper centres. Approximate exposed sizes. 9V sites estimated under
    solder.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - 1R0
    - charcoal
    - 12.46
    - 6
    - 0
    - 10.4
    - 10.3
    - 4.5
  - - Controller
    - charcoal
    - 23.91
    - 16.4
    - 0
    - 4
    - 4.5
    - 1
  - - C0
    - amber
    - 6.8
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
  - - C1
    - amber
    - 9.27
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
  - - C2
    - amber
    - 11.74
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
  - - C3
    - amber
    - 14.22
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
  - - C4
    - amber
    - 28.28
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
  - - C5
    - amber
    - 30.72
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
  - - C6
    - amber
    - 33.15
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
  - - C7
    - amber
    - 35.59
    - 18.6
    - 0
    - 1.9
    - 4.1
    - 1.9
photo_metrology:
  views:
  - image: G2 native 800 lower
    source: D1 size. G7 cross-view power pad span check.
    face: front
    option: 9V
    error_px: 2
    bounds_px: &id001
    - - 247
      - 479
    - - 589
      - 472
    - - 591
      - 632
    - - 243
      - 637
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 40
        - 0
      - - 40
        - 22
      - - 0
        - 22
      check_span_px:
      - - 259
        - 487
      - - 577
        - 482
      check_span_mm: 37.34
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 259
      - 487
      J2.1:
      - 254
      - 628
      J3.1:
      - 577
      - 482
      J4.1:
      - 579
      - 623
      J5.1:
      - 489
      - 516
      J6.1:
      - 510
      - 516
      J7.1:
      - 569
      - 567
      J8.1:
      - 585
      - 567
      J9.1:
      - 433
      - 478
      J10.1:
      - 433
      - 485
      J11.1:
      - 454
      - 478
      J12.1:
      - 454
      - 485
      J13.1:
      - 475
      - 477
      J14.1:
      - 475
      - 484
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
| Solder lands · Four power, six preset, ADJ and PWM pairs | unmatched |
| Inductor · 1R0 | unmatched |
| Converter · TPS61088 per seller | unmatched |
| Capacitors · Two groups of four large chips | unmatched |
| Passives · Feedback network | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
