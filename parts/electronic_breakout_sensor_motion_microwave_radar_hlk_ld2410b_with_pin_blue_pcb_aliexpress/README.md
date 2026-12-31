<!-- oomp:readme:start -->
# HLK-LD2410B radar with header

AI-generated CAD images and instructions. Errors possible.

## Summary

with Pin

Listing only. Board dimensions, pin assignments and component matches are still open.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/microwave_radar/hlk_ld2410b/with_pin/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010525480177.html)

## Details

[oom.lt/ca7817](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410b_with_pin_blue_pcb_aliexpress) · BIP39 **skill scheme sleep miss** · MD5-6 `CA7817`

PCB outline · 35 × 7 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410b_with_pin_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: microwave_radar
taxonomy_6: hlk_ld2410b
taxonomy_7: with_pin
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N225
webpage_aliexpress: https://www.aliexpress.com/item/1005010525480177.html
part_number_aliexpress: '1005010525480177'
sources:
  listing: https://www.aliexpress.com/item/1005010525480177.html
title: HLK-LD2410B radar with header
description: Narrow blue presence radar carrier with two patch antennas and a fitted five-position header on
  the short edge.
variant: with Pin
identity_evidence: Changed without Pin to with Pin. G3 and G9 show five soldered joints and black strip below.
  The narrow board and short-edge header distinguish it from the wider N007 LD2410C V1.1.
listing_review:
  checked: '2026-12-29'
  item: '1005010525480177'
  store: Shop1104077326 Store
  selected_variant: with Pin
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Selected face has a 1 by the square contact. G4 and G6 show the unpopulated row. G5, G7 and D2 rear read
    HLK-LD2410B V1.3 with four lands at opposite end.
  - Description calls out 24 GHz, UART and GPIO. No mounting bores apparent.
  conflicts:
  - The rear views show empty holes. Verify the revision and auxiliary contact layout on the fitted option.
    No transfer of C-series header pitch or order.
open_questions:
- Verify fitted rear, actual pitch, header direction, test pad roles and assembly profile.
breakout_pcb_width: 35
breakout_pcb_height: 7
geometry_evidence: Hi-Link manual p7 and seller dimensions. G3 bare corners, held out OUT to VCC. Rear open-header
  version projected in G5. No free mounts. Assume 1.0 thickness from edge, no tolerance.
observed_interface:
  reference: G3 fitted antenna side, header right, pin 1 at lower end. No signal names confirmed.
  header_positions: 5
study_review:
  checked: '2026-12-31'
  option: with Pin
  evidence:
  - Shop1104077326 Store changed without Pin to with Pin. G3 Seec06dbc6e9 selected five solder tails, reverse
    black strip, 1 at bottom. 24 GHz usage. G5 Sa7c6d12560c and G7 S99a0d30b0a1 rear V1.3 without pins. Same
    narrow board and antenna pattern. D2 S84f1cfcc0a9. Rear features provisional on fitted assembly.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005010525480177.html
  option: with Pin
  question: Header order and size
  sources:
  - url: https://make.net.za/wp-content/datasheets/HLK%20LD2410B%20User%20Manual%20v1.04.pdf
    status: matched
    match: Hi-Link B manual page 7 same patch pair, LED and square pin 1. Figure 5 V1.1 differs from V1.3 rear
      silk.
    finding: 35 by 7, pitch 1.27, nominal 0.60 drills. Figure 6 shows OUT at bottom and VCC at top.
    use: Pin table, scale and header only.
  next_check: Check rear test lands on supplied version.
components:
- item: Header
  marking: Rear 1.27 five
  quantity: 1
  status: unmatched
- item: Radar
  marking: Front QFN
  quantity: 1
  status: unmatched
- item: Antennas
  marking: PCB patches
  quantity: 2
  status: unmatched
- item: LED
  marking: Front indicator
  quantity: 1
  status: unmatched
- item: Controller
  marking: Rear QFN
  quantity: 1
  status: unmatched
- item: Regulator
  marking: Rear tab package
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Rear four edge and six round
  quantity: 10
  status: unmatched
- item: Passives
  marking: Rear magnetics, cans and chips
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Narrow blue presence radar carrier with two patch antennas and a fitted five-position header on
    the short edge.
  placement_assumption: Antenna face up, pins right projecting below.
  matching_notes: Position markers only. Auxiliary sites assumed common to V1.3 based on G5 and G7.
  unknowns: Confirm rear pads, supply and header height.
interface:
  kind: mixed
  mask: Blue
  orientation: Antenna face up, pins right projecting below.
  numbering: Local positions in physical order.
  row_order: Down 5 to 1. Rear lands projected through PCB.
  placement: Antenna face up, pins right projecting below.
  mounting_note: No mount bores visible. Keep antenna area free.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Confirm rear pads, supply and header height.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G3 square lower pad and Hi-Link Fig 6
    face: rear
    pad1_mm:
    - 34.09
    - 0.88
    pitch_mm: 1.27
    marker_mm: 0.78
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC
    - GND
    - RX
    - TX
    - OUT
    label_edge: right
  - ref: J2
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.1
    size_mm:
    - 1.1
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 0.66
    - 0.47
    pads:
    - 1
    signals:
    - E1
    label_edge: left
    face: rear
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.1
    size_mm:
    - 1.1
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 0.69
    - 2.5
    pads:
    - 1
    signals:
    - E2
    label_edge: left
    face: rear
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.1
    size_mm:
    - 1.1
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 0.58
    - 4.56
    pads:
    - 1
    signals:
    - E3
    label_edge: left
    face: rear
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.1
    size_mm:
    - 1.1
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 0.6
    - 6.6
    pads:
    - 1
    signals:
    - E4
    label_edge: left
    face: rear
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 15.55
    - 3.53
    pads:
    - 1
    signals:
    - T1
    label_edge: top
    face: rear
  - ref: J7
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 15.82
    - 4.66
    pads:
    - 1
    signals:
    - T2
    label_edge: bottom
    face: rear
  - ref: J8
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 14.68
    - 4.93
    pads:
    - 1
    signals:
    - T3
    label_edge: bottom
    face: rear
  - ref: J9
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 25.44
    - 3.61
    pads:
    - 1
    signals:
    - T4
    label_edge: top
    face: rear
  - ref: J10
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 24.47
    - 4.26
    pads:
    - 1
    signals:
    - T5
    label_edge: bottom
    face: rear
  - ref: J11
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 0.8
    size_mm:
    - 0.8
    - 0.83
    angle: 0
    direction: 1
    pad1_mm:
    - 25.82
    - 6.28
    pads:
    - 1
    signals:
    - T6
    label_edge: bottom
    face: rear
  pin_descriptions:
    OUT: Presence output high
    TX: UART transmit
    RX: UART receive
    GND: Ground
    VCC: Supply per manual
    E1: Edge pad 1 unknown
    E2: Edge pad 2 unknown
    E3: Edge pad 3 unknown
    E4: Edge pad 4 unknown
    T1: Test pad 1 unknown
    T2: Test pad 2 unknown
    T3: Test pad 3 unknown
    T4: Test pad 4 unknown
    T5: Test pad 5 unknown
    T6: Test pad 6 unknown
  survey:
  - - Model
    - LD2410B
  - - Band
    - 24 GHz
  - - Host
    - UART and OUT
  - - Pitch
    - 1.27 mm
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  single_table: true
  land_location_note: G5 670 square, corners 84 514 / 535 253 / 597 318 / 140 585. Reflect Y. Outer four roughly
    2 mm apart, six round gold lands in two triangles. Approximate to 0.3 mm. Check sample.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Radar
    - charcoal
    - 12.27
    - 3.1
    - 0
    - 4.2
    - 4.2
    - 0.9
  - - LED
    - ivory
    - 21.52
    - 5.81
    - 0
    - 2.25
    - 1.3
    - 0.8
  - - Chip
    - charcoal
    - 21.8
    - 0.6
    - 0
    - 2
    - 1
    - 0.8
  - - CPU
    - charcoal
    - 21.25
    - 4.69
    - -1.9
    - 3
    - 3
    - 0.9
  - - Reg
    - charcoal
    - 30.5
    - 3.65
    - -2.6
    - 2.5
    - 4.5
    - 1.6
  - - Patch1
    - amber
    - 3.5
    - 3.4
    - 0
    - 4.4
    - 3.3
    - 0.04
  - - Patch2
    - amber
    - 29.45
    - 3.47
    - 0
    - 4.4
    - 3.3
    - 0.04
photo_metrology:
  views:
  - image: G3 670 square
    source: Selected solder side, Hi-Link 35 x 7.
    face: front
    option: with Pin
    error_px: 3
    bounds_px: &id001
    - - 67
      - 524
    - - 541
      - 205
    - - 608
      - 277
    - - 125
      - 600
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 35
        - 0
      - - 35
        - 7
      - - 0
        - 7
      check_span_px:
      - - 538
        - 220
      - - 583
        - 275
      check_span_mm: 5.08
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 538
      - 220
      J1.2:
      - 550
      - 234
      J1.3:
      - 560
      - 248
      J1.4:
      - 571
      - 262
      J1.5:
      - 583
      - 275
```
</details>

## Parts

No component survey is available yet.

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. No assembly instructions have been verified.
<!-- oomp:readme:end -->
