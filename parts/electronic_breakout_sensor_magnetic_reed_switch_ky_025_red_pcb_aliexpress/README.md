<!-- oomp:readme:start -->
# KY-025 reed switch comparator

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/magnetic/reed_switch/ky_025/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005005240752465.html)

## Details

[oom.lt/e6ca97](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress) · BIP39 **traffic feed shadow treat** · MD5-6 `E6CA97`

PCB outline · 15 × 36 mm<br>
[Part folder](./) · `electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: magnetic
taxonomy_5: reed_switch
taxonomy_6: ky_025
taxonomy_7: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N184
webpage_aliexpress: https://www.aliexpress.com/item/1005005240752465.html
part_number_aliexpress: '1005005240752465'
sources:
  listing: https://www.aliexpress.com/item/1005005240752465.html
title: KY-025 reed switch comparator
description: Magnetic switch module with a glass reed capsule spanning a forked red PCB, trimmer and four-pin
  right-angle header.
variant: 1PCS
identity_evidence: 1PCS selected. Gallery 2–4 show two wire leads on the fork tips and a glass switch across
  the notch. Similar carrier to KY-024 but a different sensing assembly and mounting at the fork. No Hall package
  fitted.
listing_review:
  checked: '2026-12-29'
  item: '1005005240752465'
  store: HESAI 3C Electronic components Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G2 and G6 show VR1, U1, LED1, LED2 and resistors. Seller calls U1 LM393 and states 3.3–5 V operation. No
    confirmed IC suffix.
  - G3 shows AO and DO at opposite ends of the header. G4 rear has four solder joints, a square end pad, one
    central mounting opening near header and two narrow PCB arms.
  conflicts:
  - Category says voltage regulator. Actual seller description and gallery show a reed comparator. Prose describes
    digital output only despite AO marking. Seller warns shape or colour may vary.
open_questions:
- Confirm middle header legends and analog function, comparator marking, PCB dimensions, notch radii, mounting
  bore, pitch and glass capsule clearance.
observed_interface:
  orientation: Front with reed at top, trimmer at left and pins down. AO left and DO right. Middle positions
    partly obscured.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S783e2eb446c9459b985bbd40c7c764cfW.pdf
  status: Excluded after review. One page on unrelated 3D printer accessories.
study_review:
  checked: '2026-12-31'
  option: 1PCS
  evidence:
  - HESAI 3C Electronic components Store. 1PCS selected. G3, G6 and D3 show the glass reed, two indicator chips
    and AO and DO endpoints. D4 S80a70b154d6 shows fork, square first joint and centre bore. Same unrelated
    PDF. Expanded text names LM393 and warns of batch changes.
  - Four header locations plus two reed ends and four exposed round features around the notch. These six extra
    locations are not additional header pins. No electrical assignment for unused positions.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005005240752465.html
  option: 1PCS
  question: Test fork carrier dimensions
  sources:
  - url: https://www.manualslib.com/manual/3631679/Az-Delivery-Ky-025.html?page=6
    status: candidate
    match: AZ-Delivery KY-025 family, exact vendor revision unknown.
    finding: Page 6 gives 15 x 36 mm, endpoints not illustrated there.
    use: Provisional outline hypothesis tested against two orthogonal spans in D4. Do not transfer component
      ratings.
  next_check: Measure aperture, pitch and fork on selected batch.
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005005240752465.html
  option: 1PCS
  question: Middle contact names
  sources:
  - url: https://www.fabian.com.mt/viewer/39731/pdf.pdf
    status: matched
    match: KY-025, adjustable reed and LM393, same AO and DO endpoints.
    finding: Lists AO GND VCC DO. Supply range differs.
    use: Supports partly obscured G and plus in G6. No voltage transfer.
  next_check: Confirm middle polarities on hardware.
components:
- item: Header
  marking: Fitted bent four-way strip
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Two reed ends and four additional round features
  quantity: 6
  status: unmatched
- item: Reed
  marking: Glass capsule, two formed leads
  quantity: 1
  status: unmatched
- item: Comparator
  marking: U1 LM393 per listing
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: VR1 blue, W type candidate
  quantity: 1
  status: unmatched
- item: LED
  marking: LED1 LED2
  quantity: 2
  status: unmatched
- item: Resistors
  marking: 103, 104, 102 and other codes
  quantity: 1
  status: unmatched
breakout_pcb_width: 15
breakout_pcb_height: 36
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -0.15
  - -9.21
geometry_evidence: Provisional 15 x 36 from AZ-Delivery comparison. D4 upper surface rear corners in fork-up
  orientation. Header spans 7.80 vs 7.62 mm, VR1 outer joints (461,374) to (545,315) about 5.37 vs 5.08 mm
  candidate 3296-style. Allow 0.55 mm from 4 px per point at about 19 px/mm and nominal rounding. Fork inner
  tips (219,551) and (349,729) give X 2.71 and 12.18. Inner turns near (308,508) and (416,674). Estimate 4.9
  depth and 0.65 radius. Bore span (666,321) to (747,337) 4.05 mm, estimate 3.9. Outer corners square, 1.6
  mm thickness assumed. Glass projects about 5 mm past tips, allow extra for wires.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.9
electronics:
  function: Magnetic switch module with a glass reed capsule spanning a forked red PCB, trimmer and four-pin
    right-angle header.
  placement_assumption: Reed above fork, VR1 left. Right-angle posts below.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin candidate
    only. Pin reach, leads and aperture uncertain.
  unknowns: Check supply, contact behaviour and glass overhang.
interface:
  kind: mixed
  mask: Red
  orientation: Reed above fork, VR1 left. Right-angle posts below.
  numbering: Local positions in physical order.
  row_order: J1 left to right, then reed pair, arm pair and centre pair.
  placement: Reed above fork, VR1 left. Right-angle posts below.
  mounting_note: Single near-header bore. Verify fastener clearance near LEDs.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check supply, contact behaviour and glass overhang.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: D4 square AO end, G3 and G6 silk.
    face: front
    pad1_mm:
    - 3.48
    - 33.52
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - AO
    - GND
    - VCC
    - DO
    label_edge: bottom
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 1.25
    angle: 0
    direction: 1
    pad1_mm:
    - 1.01
    - 2.54
    pads:
    - 1
    signals:
    - REED_L
    label_edge: left
  - ref: J3
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 1.25
    angle: 0
    direction: 1
    pad1_mm:
    - 13.51
    - 2.52
    pads:
    - 1
    signals:
    - REED_R
    label_edge: right
  - ref: J4
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 1.25
    angle: 0
    direction: 1
    pad1_mm:
    - 1.03
    - 6.49
    pads:
    - 1
    signals:
    - ARM_L
    label_edge: left
  - ref: J5
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 1.25
    angle: 0
    direction: 1
    pad1_mm:
    - 13.53
    - 6.63
    pads:
    - 1
    signals:
    - ARM_R
    label_edge: right
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 1.25
    angle: 0
    direction: 1
    pad1_mm:
    - 5.93
    - 7
    pads:
    - 1
    signals:
    - MID_L
    label_edge: left
  - ref: J7
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.25
    size_mm:
    - 1.25
    - 1.25
    angle: 0
    direction: 1
    pad1_mm:
    - 8.57
    - 7.07
    pads:
    - 1
    signals:
    - MID_R
    label_edge: right
  pin_descriptions:
    AO: Switch sense output, verify
    GND: Likely ground return
    VCC: Likely positive supply
    DO: Comparator output
    REED_L: Left switch wire
    REED_R: Right switch wire
    ARM_L: Left arm spot, unknown
    ARM_R: Right arm spot, unknown
    MID_L: Left centre spot, unknown
    MID_R: Right centre spot, unknown
  survey:
  - - Sensor
    - Glass reed
  - - Threshold
    - VR1
  - - Board
    - Conditional size
  - - Power
    - Verify batch
  land_location_note: Approximate D4 exposed centres projected from rear. Copper size and connectivity unknown.
  guide_layout: indexed_rows
  pin_names:
    GND: G
    VCC: +
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Reed envelope
    - ivory
    - 7.5
    - -4
    - 0
    - 13
    - 2
    - 2
  - - VR1
    - charcoal
    - 2.7
    - 17.9
    - 0
    - 4.45
    - 9.5
    - 10
  - - U1
    - charcoal
    - 10.85
    - 18
    - 0
    - 4
    - 4.9
    - 1.55
  - - LED1
    - ivory
    - 12.9
    - 25.1
    - 0
    - 1.3
    - 2.2
    - 0.85
  - - LED2
    - ivory
    - 1.9
    - 25.1
    - 0
    - 1.3
    - 2.2
    - 0.85
breakout_outline:
  outer:
  - - 0
    - 0
  - - 2.7
    - 0
  - - 2.7
    - 4.25
  - via:
    - 2.89
    - 4.71
    to:
    - 3.35
    - 4.9
  - - 11.53
    - 4.9
  - via:
    - 11.99
    - 4.71
    to:
    - 12.18
    - 4.25
  - - 12.18
    - 0
  - - 15
    - 0
  - - 15
    - 36
  - - 0
    - 36
photo_metrology:
  views:
  - image: D4 S80a70b154d6 1000 square
    source: KY-025 provisional rectangle with separate header grid check, no sensor projection.
    face: rear
    option: 1PCS
    error_px: 4
    bounds_px: &id001
    - - 385
      - 784
    - - 185
      - 498
    - - 743
      - 96
    - - 937
      - 372
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 15
        - 0
      - - 15
        - 36
      - - 0
        - 36
      check_span_px:
      - &id002
        - 750
        - 185
      - &id003
        - 851
        - 329
      check_span_mm: 7.62
      max_error_mm: 0.55
    points_px:
      J1.1: *id002
      J1.2:
      - 783
      - 233
      J1.3:
      - 816
      - 281
      J1.4: *id003
      H1:
      - 706
      - 328
      J2.1:
      - 239
      - 488
      J3.1:
      - 405
      - 726
      J4.1:
      - 302
      - 443
      J5.1:
      - 470
      - 678
      J6.1:
      - 375
      - 530
      J7.1:
      - 411
      - 579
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
| Header · Fitted bent four-way strip | unmatched |
| Solder lands · Two reed ends and four additional round features | unmatched |
| Reed · Glass capsule, two formed leads | unmatched |
| Comparator · U1 LM393 per listing | unmatched |
| Trimmer · VR1 blue, W type candidate | unmatched |
| LED · LED1 LED2 | unmatched |
| Resistors · 103, 104, 102 and other codes | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
