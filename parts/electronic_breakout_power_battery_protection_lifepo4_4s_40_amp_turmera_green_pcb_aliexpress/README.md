<!-- oomp:readme:start -->
# Turmera 4S LiFePO4 protection board, 40 A seller option

AI-generated CAD images and instructions. Errors possible.

## Summary

4S 12.8V 40A BMS

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_protection/lifepo4/4s/40_amp/turmera/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005004409373463.html)

## Details

[oom.lt/575338](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_protection_lifepo4_4s_40_amp_turmera_green_pcb_aliexpress) · BIP39 **firm oil craft matter** · MD5-6 `575338`

PCB outline · 67 × 45 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_protection_lifepo4_4s_40_amp_turmera_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_protection
taxonomy_5: lifepo4
taxonomy_6: 4s
taxonomy_7: 40_amp
taxonomy_8: turmera
taxonomy_9: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N248
webpage_aliexpress: https://www.aliexpress.com/item/1005004409373463.html
part_number_aliexpress: '1005004409373463'
sources:
  listing: https://www.aliexpress.com/item/1005004409373463.html
title: Turmera 4S LiFePO4 protection board, 40 A seller option
description: Green four-cell protection carrier with balance circuitry, a five-way harness and large P− and
  B− pads.
variant: 4S 12.8V 40A BMS
identity_evidence: Shop911349052 Store 4S 12.8V 40A BMS. Selected G5 and D4 show ten large switching packages,
  four 101 resistors and GNE-3/4S-T-45x67 silkscreen. Four populated groups and LiFePO4 option distinguish
  the existing 1S and 2S lithium-ion boards.
listing_review:
  checked: '2026-12-29'
  item: '1005004409373463'
  store: Shop911349052 Store
  selected_variant: 4S 12.8V 40A BMS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - D4 viewed with socket to left gives NC, B3, B2, B1, B− down the connector. Large P− above and B− below
    at right. No separate mounting holes apparent.
  - D1 table gives 45 × 67 × 7 mm assembly. Current and chemistry are seller option identifiers only. No operating
    rating or connection sequence validated.
  conflicts:
  - G6 draws a connection at the NC end. The top cell connection and actual socket circuit are unresolved.
    Do not use that diagram for wiring.
  - The general battery-included field conflicts with the explicit board-only notice. D8 shows a different
    current rating and is excluded.
open_questions:
- Obtain a revision-specific schematic and verify each balance contact, particularly NC, before any connection.
  Check protection ICs, thresholds, thermal rating, socket pitch and pad locations.
breakout_pcb_width: 67
breakout_pcb_height: 45
geometry_evidence: GNE-3/4S-T-45x67 silk and D1 table. D4 projected socket span 8.42 vs plausible 8 mm. Use
  photo centres only. Large oblong pads represented inside bounding area. Assume 1.6 thickness. Assembly 7
  per seller, no tolerance.
observed_interface:
  reference: D4 as pictured, socket left from top down. Literal markings only. NC conflicts with diagram.
  row:
  - NC
  - B3
  - B2
  - B1
  - B-
  power_pads:
  - P-
  - B-
study_review:
  checked: '2026-12-31'
  option: 4S 12.8V 40A BMS
  evidence:
  - Shop911349052 Store 4S 12.8V 40A BMS selected G5 S451a5d5efac. D1 Sa12b0fe1ec4 dimensions and D4 S50d9b831802
    silk. Board only per notice. NC versus G6 unresolved. No matching GNE-3/4S-T-45x67 schematic found. Physical
    survey only, no wiring or safety ratings.
components:
- item: Socket
  marking: Five way white side entry
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Power, auxiliary, possible test and anchor sites
  quantity: 12
  status: unmatched
- item: Power packages
  marking: Ten tabbed devices
  quantity: 10
  status: unmatched
- item: Shunts
  marking: R003 like markings
  quantity: 5
  status: unmatched
- item: Balance resistors
  marking: '101'
  quantity: 4
  status: unmatched
- item: Control
  marking: Four repeated small IC groups
  quantity: 4
  status: unmatched
- item: Harness
  marking: Loose five lead
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Green four-cell protection carrier with balance circuitry, a five-way harness and large P− and
    B− pads.
  placement_assumption: Socket left, 101 group below.
  matching_notes: Physical legends only. Seller rating not verified. Do not wire from drawing.
  unknowns: NC conflicts with diagram. No wiring guidance.
interface:
  kind: mixed
  mask: Green
  orientation: Socket left, 101 group below.
  numbering: Local positions in physical order.
  row_order: Socket down, power, then auxiliary sites.
  placement: Socket left, 101 group below.
  mounting_note: No mounting bores apparent. No reverse inferred.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: NC conflicts with diagram. No wiring guidance.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Socket
    location_only: true
    location_basis: D4 projected feet. Photo pitch, likely nominal 2.0.
    face: front
    pad1_mm:
    - 8.54
    - 25
    pitch_mm: 2.09
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - NC
    - B3
    - B2
    - B1
    - BN
    label_edge: left
  - ref: J2
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 7.5
    size_mm:
    - 7.5
    - 4.5
    angle: 0
    direction: 1
    pad1_mm:
    - 48.96
    - 2.71
    pads:
    - 1
    signals:
    - PN
    label_edge: top
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 7.5
    size_mm:
    - 7.5
    - 4.5
    angle: 0
    direction: 1
    pad1_mm:
    - 48.51
    - 42.28
    pads:
    - 1
    signals:
    - BP
    label_edge: bottom
  - ref: J4
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 2.75
    angle: 0
    direction: 1
    pad1_mm:
    - 1.86
    - 40.5
    pads:
    - 1
    signals:
    - T1
    label_edge: bottom
  - ref: J5
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 2.75
    angle: 0
    direction: 1
    pad1_mm:
    - 7.4
    - 38.77
    pads:
    - 1
    signals:
    - T2
    label_edge: bottom
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 2.75
    angle: 0
    direction: 1
    pad1_mm:
    - 7.47
    - 43.07
    pads:
    - 1
    signals:
    - T3
    label_edge: bottom
  - ref: J7
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 2.75
    angle: 0
    direction: 1
    pad1_mm:
    - 29.57
    - 37.92
    pads:
    - 1
    signals:
    - T4
    label_edge: bottom
  - ref: J8
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 2.75
    angle: 0
    direction: 1
    pad1_mm:
    - 29.64
    - 43.23
    pads:
    - 1
    signals:
    - T5
    label_edge: bottom
  - ref: J9
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.85
    size_mm:
    - 0.85
    - 0.85
    angle: 0
    direction: 1
    pad1_mm:
    - 3.57
    - 43.31
    pads:
    - 1
    signals:
    - X1
    label_edge: bottom
  - ref: J10
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.85
    size_mm:
    - 0.85
    - 0.85
    angle: 0
    direction: 1
    pad1_mm:
    - 11.18
    - 22.04
    pads:
    - 1
    signals:
    - X2
    label_edge: top
  - ref: J11
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 1.05
    angle: 0
    direction: 1
    pad1_mm:
    - 4
    - 15.29
    pads:
    - 1
    signals:
    - X3
    label_edge: top
  - ref: J12
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 1.05
    angle: 0
    direction: 1
    pad1_mm:
    - 4.11
    - 16.93
    pads:
    - 1
    signals:
    - M1
    label_edge: top
  - ref: J13
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.75
    size_mm:
    - 2.75
    - 1.05
    angle: 0
    direction: 1
    pad1_mm:
    - 2.05
    - 36.28
    pads:
    - 1
    signals:
    - M2
    label_edge: bottom
  pin_descriptions:
    NC: NC diagram conflict
    B3: B3 marked tap
    B2: B2 marked tap
    B1: B1 marked tap
    BN: B- marked end
    PN: P- large land
    BP: B- large land
    T1: B2 region pad
    T2: Upper round pad
    T3: B1 region pad
    T4: B3 region pad
    T5: B4 region pad
    X1: Gold dot lower
    X2: Gold dot upper
    X3: Bare oblong site
    M1: Upper metal site
    M2: Lower metal site
  survey:
  - - Model
    - GNE 3/4S
  - - Option
    - 4S
  - - Conflict
    - NC
  - - Scope
    - Locations only
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  single_table: true
  land_location_note: D4 front apparent metal sites only. Gold dots could be fiducials. Confirm tab shapes
    and hidden connections.
  pin_names:
    BN: B-
    BP: B-
    PN: P-
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Q00
    - charcoal
    - 34.1
    - 13.2
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q01
    - charcoal
    - 34.1
    - 22.5
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q10
    - charcoal
    - 41.480000000000004
    - 13.2
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q11
    - charcoal
    - 41.480000000000004
    - 22.5
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q20
    - charcoal
    - 48.86
    - 13.2
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q21
    - charcoal
    - 48.86
    - 22.5
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q30
    - charcoal
    - 56.24
    - 13.2
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q31
    - charcoal
    - 56.24
    - 22.5
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q40
    - charcoal
    - 63.620000000000005
    - 13.2
    - 0
    - 6.45
    - 6
    - 2.4
  - - Q41
    - charcoal
    - 63.620000000000005
    - 22.5
    - 0
    - 6.45
    - 6
    - 2.4
  - - R0
    - charcoal
    - 36.65
    - 34.45
    - 0
    - 3.3
    - 6.2
    - 1.2
  - - R1
    - charcoal
    - 43.53
    - 34.45
    - 0
    - 3.3
    - 6.2
    - 1.2
  - - R2
    - charcoal
    - 50.41
    - 34.45
    - 0
    - 3.3
    - 6.2
    - 1.2
  - - R3
    - charcoal
    - 57.29
    - 34.45
    - 0
    - 3.3
    - 6.2
    - 1.2
  - - R4
    - charcoal
    - 64.17
    - 34.45
    - 0
    - 3.3
    - 6.2
    - 1.2
  - - Balance0
    - charcoal
    - 12.3
    - 40.1
    - 0
    - 3.2
    - 6.1
    - 1
  - - Balance1
    - charcoal
    - 16.66
    - 40.1
    - 0
    - 3.2
    - 6.1
    - 1
  - - Balance2
    - charcoal
    - 21.020000000000003
    - 40.1
    - 0
    - 3.2
    - 6.1
    - 1
  - - Balance3
    - charcoal
    - 25.380000000000003
    - 40.1
    - 0
    - 3.2
    - 6.1
    - 1
  - - Socket
    - ivory
    - 3.8
    - 27
    - 0
    - 7.3
    - 15
    - 5
photo_metrology:
  views:
  - image: D4 native 1000
    source: Silk size. Compare to candidate socket 2 mm pitch as consistency check only.
    face: front
    option: 4S 12.8V 40A BMS
    error_px: 4
    bounds_px: &id001
    - - 222
      - 306
    - - 826
      - 308
    - - 854
      - 644
    - - 189
      - 645
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 67
        - 0
      - - 67
        - 45
      - - 0
        - 45
      check_span_px:
      - - 286
        - 486
      - - 281
        - 551
      check_span_mm: 8
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 286
      - 486
      J1.2:
      - 285
      - 502
      J1.3:
      - 284
      - 519
      J1.4:
      - 283
      - 535
      J1.5:
      - 281
      - 551
      J2.1:
      - 665
      - 326
      J3.1:
      - 671
      - 622
      J4.1:
      - 211
      - 608
      J5.1:
      - 267
      - 594
      J6.1:
      - 265
      - 629
      J7.1:
      - 485
      - 587
      J8.1:
      - 485
      - 630
      J9.1:
      - 226
      - 631
      J10.1:
      - 313
      - 464
      J11.1:
      - 249
      - 414
      J12.1:
      - 249
      - 426
      J13.1:
      - 216
      - 574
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
| Socket · Five way white side entry | unmatched |
| Solder lands · Power, auxiliary, possible test and anchor sites | unmatched |
| Power packages · Ten tabbed devices | unmatched |
| Shunts · R003 like markings | unmatched |
| Balance resistors · 101 | unmatched |
| Control · Four repeated small IC groups | unmatched |
| Harness · Loose five lead | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
