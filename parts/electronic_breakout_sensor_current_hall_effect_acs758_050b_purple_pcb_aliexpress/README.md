<!-- oomp:readme:start -->
# ACS758 050B Hall current sensor carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

50A

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/current/hall_effect/acs758/050b/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010429092255.html)

## Details

[oom.lt/18def7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress) · BIP39 **boat waste solve usual** · MD5-6 `18DEF7`

PCB outline · 18.03 × 38.22 mm<br>
[Part folder](./) · `electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: current
taxonomy_5: hall_effect
taxonomy_6: acs758
taxonomy_7: 050b
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N178
webpage_aliexpress: https://www.aliexpress.com/item/1005010429092255.html
part_number_aliexpress: '1005010429092255'
sources:
  listing: https://www.aliexpress.com/item/1005010429092255.html
title: ACS758 050B Hall current sensor carrier
description: Purple Hall sensor carrier with a pair of large current pads, two output legends and a loose four-pin
  strip.
variant: 50A
identity_evidence: Changed 100A to 50A and verified readback. Gallery 1 shows ACS758 with a faint 050B suffix,
  two large metal conductor legs and an eight-lead device on reverse in gallery 2. Distinct from the blue ACS712
  screw-terminal module.
listing_review:
  checked: '2026-12-29'
  item: '1005010429092255'
  store: Simple Robot Store
  selected_variant: 50A
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 1 and description 2 with heavy pads at top show IP− and IP+, two large bores near signal end, VCC
    GND OU1 OU2. Reverse in G2 and description 3 confirms the reflected order and a device marked 2272C.
  - Description item 15 gives board size. Item 16 and description 1 show a typical application for the IC only.
    The two carrier outputs are not explained.
  conflicts:
  - Specifications classify the part as a voltage regulator. Seller title, technical text and case photo support
    a Hall current sensor. No separate option image for 100A.
open_questions:
- Verify full device suffix and range, OU1 versus OU2 functions, eight-lead component, pad and bore centres,
  pitch, thickness, electrical limits and isolation.
breakout_pcb_width: 18.03
breakout_pcb_height: 38.22
geometry_evidence: Description item 15 states 38.22 × 18.03 mm. Long axis vertical with IP pair at top. Nominal
  board dimensions, tolerances unknown. Project G1 and G2 independently. G2 IP- predicts G1 at 6.49,4.37. G1
  right bore predicts G2 at 2.14,32.35 before rear reflection. Allow 0.6 mm joint discrepancy for about 4 px
  per face on angled 13 px/mm images. Largest discrepancy about 0.45 mm. Use G1. Four-way span 7.81 vs G2 7.68,
  choose nominal 7.62 with centred row. Projected upper rim span at left bore about 3.36, estimate 3.25. Left
  edge web about 0.31, comparable to reading error. Heavy connection rings approximately 4.3 mm OD and 2.2
  mm opening. Assume 1.6 laminate, square corners.
observed_interface:
  orientation: G1 component face, primary current pads up, read each row left to right.
  primary:
  - IP-
  - IP+
  header:
  - VCC
  - GND
  - OU1
  - OU2
  assembly: Four-pin strip loose. Two separate larger holes flank the signal area.
study_review:
  checked: '2026-12-31'
  option: 50A
  evidence:
  - Simple Robot Store. Changed 100A to 50A and confirmed readback. Both live gallery and all three description
    IDs match. G1 ACS758 faint 050B, IP- left and IP+ right, loose four-way strip. G2 2272C package. D1 is
    a chip circuit, item 15 states bare board size.
  - Six drawing positions only. Shared photography for ranges. Verify actual device marking, limits and isolation
    separately.
components:
- item: Primary pair
  marking: Large plated ring pair
  quantity: 1
  status: unmatched
- item: Header
  marking: Loose straight four pin
  quantity: 1
  status: unmatched
- item: Hall sensor
  marking: ACS758, probable 050B
  quantity: 1
  status: unmatched
- item: Rear IC
  marking: 2272C, eight leads, conditioning candidate
  quantity: 1
  status: unmatched
- item: Rear passives
  marking: Tan capacitors and chip resistors
  quantity: 1
  status: unmatched
- item: Indicator
  marking: Pale rear chip candidate
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -7.08
  - -13.37
- - 6.88
  - -13.24
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.25
electronics:
  function: Purple Hall sensor carrier with a pair of large current pads, two output legends and a loose four-pin
    strip.
  placement_assumption: Current lands up, ACS758 front, four signal positions below.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin candidate. Loose hardware, no
    verified drill or current land footprint.
  unknowns: Check OU1 and OU2 roles, ratings, isolation and edge web.
interface:
  kind: mixed
  mask: Purple
  orientation: Current lands up, ACS758 front, four signal positions below.
  numbering: Local positions in physical order.
  row_order: Current pair then signal row left to right.
  placement: Current lands up, ACS758 front, four signal positions below.
  mounting_note: Two lower bores near edges. Check web and isolation before using hardware.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check OU1 and OU2 roles, ratings, isolation and edge web.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Primary pair
    location_only: true
    location_basis: Large front annuli, G2 reflected.
    face: front
    pad1_mm:
    - 6.5
    - 4.08
    pitch_mm: 5.11
    marker_mm: 4.1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - IP-
    - IP+
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: Loose strip and four G1 solder sites.
    face: front
    pad1_mm:
    - 5.03
    - 36.91
    pitch_mm: 2.54
    marker_mm: 1.55
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VCC
    - GND
    - OU1
    - OU2
    label_edge: bottom
  pin_descriptions:
    IP-: Primary negative terminal
    IP+: Primary positive terminal
    VCC: Signal supply input
    GND: Signal return
    OU1: Output one, transfer unknown
    OU2: Output two, transfer unknown
  survey:
  - - Sensor
    - ACS758
  - - Option
    - 50A seller label
  - - Outputs
    - OU1 and OU2
  - - Isolation
    - Unverified
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Hall body
    - charcoal
    - 9
    - 22.5
    - 0
    - 10.5
    - 13.5
    - 4
  - - Rear IC
    - charcoal
    - 9.15
    - 26.53
    - -3.2
    - 4.9
    - 3.9
    - 1.6
photo_metrology:
  views:
  - image: G1 S902f7a2de3d 1000
    source: Seller item 15. IP- held out from G2.
    face: front
    option: 50A
    error_px: 4
    bounds_px: &id001
    - - 245
      - 342
    - - 437
      - 186
    - - 846
      - 529
    - - 659
      - 705
    plane:
      px: *id001
      mm: &id004
      - - 0
        - 0
      - - 18.03
        - 0
      - - 18.03
        - 38.22
      - - 0
        - 38.22
      check_px: &id002
      - 358
      - 321
      check_mm:
      - 6.487
      - 4.374
      max_error_mm: 0.6
    points_px:
      J1.1: *id002
      J1.2:
      - 412
      - 276
      J2.1:
      - 697
      - 643
      J2.2:
      - 724
      - 617
      J2.3:
      - 751
      - 591
      J2.4:
      - 778
      - 567
      H1:
      - 615
      - 629
      H2:
      - 759
      - 494
  - image: G2 S2b353a13bc5 1000
    source: Seller item 15. Hold out right bore from G1, reflect once.
    face: rear
    option: 50A
    error_px: 4
    bounds_px: &id003
    - - 831
      - 598
    - - 612
      - 765
    - - 205
      - 324
    - - 428
      - 186
    plane:
      px: *id003
      mm: *id004
      check_px: &id005
      - 458
      - 257
      check_mm:
      - 2.137
      - 32.346
      max_error_mm: 0.6
    points_px:
      J1.1:
      - 644
      - 651
      J1.2:
      - 705
      - 606
      J2.1:
      - 286
      - 295
      J2.2:
      - 316
      - 275
      J2.3:
      - 348
      - 255
      J2.4:
      - 380
      - 235
      H1:
      - 289
      - 365
      H2: *id005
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
| Primary pair · Large plated ring pair | unmatched |
| Header · Loose straight four pin | unmatched |
| Hall sensor · ACS758, probable 050B | unmatched |
| Rear IC · 2272C, eight leads, conditioning candidate | unmatched |
| Rear passives · Tan capacitors and chip resistors | unmatched |
| Indicator · Pale rear chip candidate | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
