<!-- oomp:readme:start -->
# KY-026 infrared detector on HW-484 carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

5pcs KY-026

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/infrared/flame_detector/ky_026/hw_484/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006910473428.html)

## Details

[oom.lt/fece08](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_infrared_flame_detector_ky_026_hw_484_red_pcb_aliexpress) · BIP39 **yard icon animal dream** · MD5-6 `FECE08`

PCB outline · 34.01 × 14.6 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_infrared_flame_detector_ky_026_hw_484_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: infrared
taxonomy_5: flame_detector
taxonomy_6: ky_026
taxonomy_7: hw_484
taxonomy_8: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N235
webpage_aliexpress: https://www.aliexpress.com/item/1005006910473428.html
part_number_aliexpress: '1005006910473428'
sources:
  listing: https://www.aliexpress.com/item/1005006910473428.html
title: KY-026 infrared detector on HW-484 carrier
description: Forked red board with a two-lead infrared detector, adjustable trimmer and four-pin header.
variant: 5pcs KY-026
identity_evidence: YI-YUE Store selected 5pcs KY-026. G1 shows HW-484 and a black optical package protruding
  between tabs. G2 confirms two leads. KY-024 uses a similar HW-484 carrier with a Hall sensor. KY-038 has
  a microphone. Neither matches this assembly.
listing_review:
  checked: '2026-12-29'
  item: '1005006910473428'
  store: YI-YUE Store
  selected_variant: 5pcs KY-026
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 with detector to right shows AO, G, +, DO top to bottom on the left, VR1 marked W 104, two indicators
    and an eight-lead IC. One large mounting hole near the header.
  - G2 shows the fork profile and a white rectangle masking part of the underside below the trimmer. No dimensions
    are stated.
  conflicts:
  - Seller classifies usage as temperature sensing. Model, selected option and assembly support the infrared
    detector only.
open_questions:
- Confirm fork geometry, aperture, bore and header centres, detector projection and polarity, comparator marking
  and output behaviour.
observed_interface:
  reference: G1 component side, detector right, header from top down
  row:
  - AO
  - G
  - +
  - DO
study_review:
  checked: '2026-12-31'
  option: 5pcs KY-026
  evidence:
  - YI-YUE Store 5pcs KY-026 selected. G1 Sda18b7486aa red HW-484, W104, black two-lead package in fork. G2
    S8959a0b1824 mirrored solder side with obscured patch below VR1. D1 D2 repeat. Generic temperature classification
    rejected.
components:
- item: Header
  marking: Four right angle
  quantity: 1
  status: unmatched
- item: Detector
  marking: Black two lead
  quantity: 1
  status: unmatched
- item: Comparator
  marking: Eight lead unreadable
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: VR1 W104
  quantity: 1
  status: unmatched
- item: Indicators
  marking: Two white chips
  quantity: 2
  status: unmatched
- item: Resistors
  marking: R1 through R5
  quantity: 5
  status: unmatched
- item: Solder lands
  marking: Five additional sites
  quantity: 5
  status: unmatched
breakout_pcb_width: 34.01
breakout_pcb_height: 14.6
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -8.69
  - 0.08
geometry_evidence: G2 near-normal rear 600 wide rotated. About 41 px bore. Fork inset about 53 px with 30 px
  arms. Approximate square inside corners. Optical body projects about 8 mm beyond tips. Assume 1.6 thickness.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.6
electronics:
  function: Forked red board with a two-lead infrared detector, adjustable trimmer and four-pin header.
  placement_assumption: Optical element right, header extends left.
  matching_notes: Drawing only with provisional pitch. Tab sites and spares have no continuity assignment.
  unknowns: Check detector polarity and comparator behaviour.
interface:
  kind: mixed
  mask: Red
  orientation: Optical element right, header extends left.
  numbering: Local positions in physical order.
  row_order: Down header, tab sites then inner sites.
  placement: Optical element right, header extends left.
  mounting_note: Single bore near header. Check clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check detector polarity and comparator behaviour.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G2 square top solder joint and G1 legends
    face: front
    pad1_mm:
    - 2.22
    - 3.42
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
    pitch_mm: 1.22
    size_mm:
    - 1.22
    - 1.22
    angle: 0
    direction: 1
    pad1_mm:
    - 31.59
    - 1.24
    pads:
    - 1
    signals:
    - TS
    label_edge: right
  - ref: J3
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.22
    size_mm:
    - 1.22
    - 1.22
    angle: 0
    direction: 1
    pad1_mm:
    - 31.86
    - 13.36
    pads:
    - 1
    signals:
    - TG
    label_edge: right
  - ref: J4
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.22
    size_mm:
    - 1.22
    - 1.22
    angle: 0
    direction: 1
    pad1_mm:
    - 26.66
    - 3.52
    pads:
    - 1
    signals:
    - U
    label_edge: right
  - ref: J5
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.22
    size_mm:
    - 1.22
    - 1.22
    angle: 0
    direction: 1
    pad1_mm:
    - 25.53
    - 7.29
    pads:
    - 1
    signals:
    - M
    label_edge: right
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.22
    size_mm:
    - 1.22
    - 1.22
    angle: 0
    direction: 1
    pad1_mm:
    - 27.13
    - 11.23
    pads:
    - 1
    signals:
    - L
    label_edge: right
  pin_descriptions:
    AO: Analogue signal
    G: Supply return
    +: Supply input
    DO: Threshold output
    TS: Upper tab near S
    TG: Lower tab near G
    U: Upper spare site
    M: Middle plus site
    L: Lower spare site
  survey:
  - - Carrier
    - HW-484
  - - Option
    - KY-026
  - - Trimmer
    - W104
  - - Pitch
    - Assumed 2.54
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  land_location_note: G2 five unoccupied sites. Round markers only. Detector joints at 215 330 and 224 362
    separate.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - VR1
    - blue
    - 17
    - 3
    - 0
    - 9.4
    - 4.7
    - 9
  - - IC
    - charcoal
    - 17
    - 10.65
    - 0
    - 4.6
    - 5.2
    - 1.6
  - - IR
    - charcoal
    - 37.7
    - 7.3
    - 0
    - 8.8
    - 5.2
    - 5.2
  - - L1
    - ivory
    - 10
    - 13.6
    - 0
    - 2.1
    - 1.1
    - 0.8
  - - L2
    - ivory
    - 10
    - 0.95
    - 0
    - 2.1
    - 1.1
    - 0.8
breakout_outline:
  outer:
  - - 0
    - 0
  - - 34.01
    - 0
  - - 34.01
    - 2.7
  - - 29.25
    - 2.7
  - - 29.25
    - 11.9
  - - 34.01
    - 11.9
  - - 34.01
    - 14.6
  - - 0
    - 14.6
photo_metrology:
  views:
  - image: G2 scaled 600
    source: G2 rear joints. Slight residual edge skew within four pixel reading uncertainty.
    option: 5pcs KY-026
    face: rear
    straight_on: true
    error_px: 4
    points_px:
      H1:
      - 422
      - 278
      J1.1:
      - 476
      - 216
      J1.2:
      - 484
      - 244
      J1.3:
      - 492
      - 271
      J1.4:
      - 500
      - 299
      J2.1:
      - 150
      - 292
      J3.1:
      - 188
      - 424
      J4.1:
      - 211
      - 300
      J5.1:
      - 236
      - 337
      J6.1:
      - 232
      - 385
    corners_px:
    - - 122
      - 286
    - - 490
      - 171
    - - 534
      - 329
    - - 167
      - 447
    axis: y
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    basis: Four tails on right angle strip. 2.54 gives 9.4 mm trimmer body and 5 mm detector. At 2 mm these
      would be about 7.4 and 4. Verify pitch.
    limits: Drawing only. Check pitch, edge offsets and outline on a sample. Lengths scale with actual pitch
      divided by assumed pitch.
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
| Header · Four right angle | unmatched |
| Detector · Black two lead | unmatched |
| Comparator · Eight lead unreadable | unmatched |
| Trimmer · VR1 W104 | unmatched |
| Indicators · Two white chips | unmatched |
| Resistors · R1 through R5 | unmatched |
| Solder lands · Five additional sites | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
