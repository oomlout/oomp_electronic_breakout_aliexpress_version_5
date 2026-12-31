<!-- oomp:readme:start -->
# KY-028 thermistor comparator

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/temperature/thermistor_comparator/ky_028/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012201589791.html)

## Details

[oom.lt/1b789b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_thermistor_comparator_ky_028_red_pcb_aliexpress) · BIP39 **bread shadow slice innocent** · MD5-6 `1B789B`

PCB outline · 36 × 15 mm<br>
[Part folder](./) · `electronic_breakout_sensor_temperature_thermistor_comparator_ky_028_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: temperature
taxonomy_5: thermistor_comparator
taxonomy_6: ky_028
taxonomy_7: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N236
webpage_aliexpress: https://www.aliexpress.com/item/1005012201589791.html
part_number_aliexpress: '1005012201589791'
sources:
  listing: https://www.aliexpress.com/item/1005012201589791.html
title: KY-028 thermistor comparator
description: Red forked board with a black bead thermistor, threshold trimmer, two indicators and four header
  contacts.
variant: Single pictured module
identity_evidence: S+S+S+ Store sole pictured module. Title and expanded text both name KY-028. G1 and G2 show
  a bead on two upright leads. G3 confirms fork and single mounting hole. The bead, annular ring and rear traces
  distinguish this from the KY-026 optical assembly and KY-024 Hall board.
listing_review:
  checked: '2026-12-29'
  item: '1005012201589791'
  store: S+S+S+ Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G2 shows VR1, LED1, LED2, an eight-lead IC and bent header with AO and DO at opposite ends. Middle legends
    are partially obscured. G3 shows a single bore near the four solder joints.
  - Digital input example is for the host. Pin 3 and pin 13 in that example are not PCB contact numbers.
  conflicts:
  - Generic voltage regulator category conflicts with the title, sensor photograph and seller description.
open_questions:
- Confirm middle contacts and polarity, thermistor value, comparator marking and threshold response, fork depth,
  hole and header geometry.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - S+S+S+ Store sole KY-028. G1 S4d2ac161826, G2 Sca053d445c3 bead and AO DO ends. G3 S5300a230b1d rear four
    header joints and fork, repeated D3. Seller code refers to host IO. Voltage regulator field excluded.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012201589791.html
  option: Single pictured module
  question: Bare size and middle contacts
  sources:
  - url: https://ecelabs.njit.edu/fed101/resources/appendix_b.pdf
    status: matched
    match: NJIT Appendix B p1 KY-028 red board, bead, left trimmer when upright, right comparator and matching
      AO DO ends.
    finding: 36 by 15 mm and AO G + DO. LM393 and NTC reported.
    use: Use nominal size and pin order checked by primary trimmer and header spans. Package details provisional.
  next_check: Confirm LM393 and thermistor resistance.
components:
- item: Header
  marking: Four bent pins
  quantity: 1
  status: unmatched
- item: Thermistor
  marking: Black likely NTC bead
  quantity: 1
  status: unmatched
- item: Comparator
  marking: Likely LM393
  quantity: 1
  status: unmatched
- item: Trim
  marking: VR1
  quantity: 1
  status: unmatched
- item: LED
  marking: LED1 LED2
  quantity: 2
  status: unmatched
- item: Resistor
  marking: Six chips
  quantity: 6
  status: unmatched
- item: Solder lands
  marking: Four apparent sites near fork
  quantity: 4
  status: unmatched
breakout_pcb_width: 36
breakout_pcb_height: 15
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -9.05
  - 0.04
geometry_evidence: NJIT nominal size. G3 690 rear projection gives 7.82 mm header and 5.21 mm trimmer span.
  64 px bore roughly 4 mm. Fork 4.3 deep, corners approximated. Assume 1.6 thickness. No quoted tolerance.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 4
electronics:
  function: Red forked board with a black bead thermistor, threshold trimmer, two indicators and four header
    contacts.
  placement_assumption: Bead to right. Header exits left.
  matching_notes: No package grade established. VR1 centre follows rear row.
  unknowns: Check polarity and bead characteristic.
interface:
  kind: mixed
  mask: Red
  orientation: Bead to right. Header exits left.
  numbering: Local positions in physical order.
  row_order: Header down, outer then inner sites.
  placement: Bead to right. Header exits left.
  mounting_note: One ringed mount near header. Check head clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check polarity and bead characteristic.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G3 rear square at AO, G2 ends and NJIT
    face: front
    pad1_mm:
    - 2.75
    - 3.7
    pitch_mm: 2.54
    marker_mm: 1.3
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - AO
    - G
    - +
    - DO
    label_edge: left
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
    - 33.55
    - 1.15
    pads:
    - 1
    signals:
    - P1
    label_edge: right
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
    - 33.56
    - 13.55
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
    - 29.66
    - 1.15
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
    - 29.48
    - 13.58
    pads:
    - 1
    signals:
    - P4
    label_edge: right
  pin_descriptions:
    AO: Analogue signal
    G: Likely ground
    +: Likely supply
    DO: Threshold output
    P1: Fork site 1 unknown
    P2: Fork site 2 unknown
    P3: Fork site 3 unknown
    P4: Fork site 4 unknown
  survey:
  - - Sensor
    - KY-028
  - - Adjustment
    - VR1
  - - Outputs
    - AO DO
  - - Pin pitch
    - Nominal 2.54
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  land_location_note: G3 four bright spots. May be tinned vias. Verify function. Exclude two bead joints.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Trim
    - blue
    - 18.26
    - 2.9
    - 0
    - 9.4
    - 4.6
    - 10
  - - IC
    - charcoal
    - 18.6
    - 11
    - 0
    - 5
    - 4
    - 1.6
  - - NTC
    - charcoal
    - 29
    - 7.4
    - 0
    - 2.3
    - 2.3
    - 7
  - - LED1
    - ivory
    - 10.8
    - 13.75
    - 0
    - 2
    - 1.1
    - 0.8
  - - LED2
    - ivory
    - 11.4
    - 1.22
    - 0
    - 2
    - 1.1
    - 0.8
breakout_outline:
  outer:
  - - 0
    - 0
  - - 36
    - 0
  - - 36
    - 2.73
  - - 31.73
    - 2.73
  - - 31.73
    - 12.15
  - - 36
    - 12.15
  - - 36
    - 15
  - - 0
    - 15
photo_metrology:
  views:
  - image: G3 scaled 690
    source: Rear mirrored X. NJIT size, header check.
    face: rear
    option: Single pictured module
    error_px: 4
    bounds_px: &id001
    - - 51
      - 384
    - - 517
      - 81
    - - 640
      - 300
    - - 181
      - 612
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 36
        - 0
      - - 36
        - 15
      - - 0
        - 15
      check_span_px:
      - - 513
        - 156
      - - 578
        - 270
      check_span_mm: 7.62
      max_error_mm: 0.55
    points_px:
      H1:
      - 467
      - 264
      J1.1:
      - 513
      - 156
      J1.2:
      - 534
      - 195
      J1.3:
      - 554
      - 232
      J1.4:
      - 578
      - 270
      J2.1:
      - 94
      - 380
      J3.1:
      - 201
      - 568
      J4.1:
      - 146
      - 346
      J5.1:
      - 255
      - 532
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
| Header · Four bent pins | unmatched |
| Thermistor · Black likely NTC bead | unmatched |
| Comparator · Likely LM393 | unmatched |
| Trim · VR1 | unmatched |
| LED · LED1 LED2 | unmatched |
| Resistor · Six chips | unmatched |
| Solder lands · Four apparent sites near fork | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
