<!-- oomp:readme:start -->
# TDWB-ZH100 Doppler module sold as HB100

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/microwave_radar/tdwb_zh100/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012906989933.html)

## Details

[oom.lt/4fe0e1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_microwave_radar_tdwb_zh100_green_pcb_aliexpress) · BIP39 **exit alpha lemon library** · MD5-6 `4FE0E1`

PCB outline · 45 × 37 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_microwave_radar_tdwb_zh100_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: microwave_radar
taxonomy_6: tdwb_zh100
taxonomy_7: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N213
webpage_aliexpress: https://www.aliexpress.com/item/1005012906989933.html
part_number_aliexpress: '1005012906989933'
sources:
  listing: https://www.aliexpress.com/item/1005012906989933.html
title: TDWB-ZH100 Doppler module sold as HB100
description: Shielded green Doppler radar carrier with four printed antenna patches and a labelled IF output.
variant: Single pictured module
identity_evidence: Single pictured module sold as HB100. G1 and D1 read TDWB-ZH100, G2 and D3 read ZH100. Retain
  pictured model separately from seller terminology. Shield and four pad pairs differ from RCWL-0516 and LD-series
  boards.
listing_review:
  checked: '2026-12-29'
  item: '1005012906989933'
  store: Shengtian Technology Co., Ltd. Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 and G3 to G6 show a central shield with a large opening on each side and four corner pad pairs. D3 shows
    side recesses and shield tabs.
  - D3 antenna side, ZH100 end uppermost. Both upper pairs marked GND. Lower left +5V and lower right IF.
  conflicts:
  - Title includes 24G and 10.525 GHz. Specifications list 24 GHz while description lists 10.525 GHz. Neither
    operating frequency nor genuine HB100 equivalence confirmed.
open_questions:
- Confirm TDWB-ZH100 operating frequency and output interface, paired pad connectivity, aperture purpose and
  shield clearances.
breakout_pcb_width: 45
breakout_pcb_height: 37
geometry_evidence: G6 and D4 show 45 x 37 mm arrows along outer edges with shield running vertically. Seller
  states total height 8 mm. Tolerances unknown. G2 projected, two inner openings about 55 px vs 700 px length.
  Pad pair spans 2.52 to 2.59. Nominal 2.54. Edge recess estimates under metal retainers, verify after removing
  cover. Slot about 1.1 x 3.25. Assume 1.6 PCB with remaining 6.4 mm for shield. Corner relief approximated.
observed_interface:
  reference: D3 antenna face ZH100 at top, four pairs of holes. Group markings only.
  upper_left: GND
  upper_right: GND
  lower_left: +5V
  lower_right: IF
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Shengtian Technology single module. G6 S8169d84ea3b TDWB-ZH100, G2 Sc2a92899450 ZH100, D1-D4 repeat gallery.
    Text 37 x 45 x 8, DC 5 V and 10.525 GHz vs 24 GHz specification. Frequency unconfirmed.
  - Antenna side G2 rotated clockwise, ZH100 right. Upper left +5V, lower left IF and both right pairs GND.
    Four retaining tabs at edge recesses and one narrow slot near right side of shield. Two plated side openings
    have no signal labels.
components:
- item: Pad pairs
  marking: Four pairs of pierced squares
  quantity: 4
  status: unmatched
- item: Shield
  marking: Q.C Passed metal cover
  quantity: 1
  status: unmatched
- item: Antenna patches
  marking: Four rectangular printed patches
  quantity: 4
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -18.47
  - 0.01
- - 18.77
  - 0.02
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.5
electronics:
  function: Shielded green Doppler radar carrier with four printed antenna patches and a labelled IF output.
  placement_assumption: Antenna face uppermost, ZH100 on right. Shield on reverse.
  matching_notes: Pad pairs are group markings only. Shield folded clips mechanical. No connector footprint
    assigned.
  unknowns: Verify paired continuity, supply, IF output and frequency.
interface:
  kind: mixed
  mask: Green
  orientation: Antenna face uppermost, ZH100 on right. Shield on reverse.
  numbering: Local positions in physical order.
  row_order: Upper left then upper right, repeat below. Each pair across.
  placement: Antenna face uppermost, ZH100 on right. Shield on reverse.
  mounting_note: Two side bores on square metal areas. Mounting purpose unknown.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify paired continuity, supply, IF output and frequency.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Pad pairs
    location_only: true
    location_basis: G2 paired squares. Functions by group only.
    face: front
    pad1_mm:
    - 2.35
    - 1.24
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - V1
    - V2
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Pad pairs
    location_only: true
    location_basis: G2 paired squares. Functions by group only.
    face: front
    pad1_mm:
    - 38.01
    - 1.32
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - G1
    - G2
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Pad pairs
    location_only: true
    location_basis: G2 paired squares. Functions by group only.
    face: front
    pad1_mm:
    - 2.05
    - 35.76
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - I1
    - I2
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Pad pairs
    location_only: true
    location_basis: G2 paired squares. Functions by group only.
    face: front
    pad1_mm:
    - 40.52
    - 35.62
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - G3
    - G4
    label_edge: bottom
  pin_descriptions:
    V1: +5V group pad 1
    V2: +5V group pad 2
    I1: IF group pad 1
    I2: IF group pad 2
    G1: Ground group pad 1
    G2: Ground group pad 2
    G3: Ground group pad 3
    G4: Ground group pad 4
  survey:
  - - Mark
    - TDWB-ZH100
  - - Antenna
    - Four patches
  - - Supply
    - +5V silk
  - - Output
    - IF group
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Shield
    - silver
    - 22.6
    - 18.5
    - -8
    - 24
    - 37
    - 6.4
  - - Patch 1
    - silver
    - 4.72
    - 8.37
    - 0
    - 6.1
    - 8
    - 0.04
  - - Patch 2
    - silver
    - 40.16
    - 8.53
    - 0
    - 6.1
    - 8
    - 0.04
  - - Patch 3
    - silver
    - 4.68
    - 28.64
    - 0
    - 6.1
    - 8
    - 0.04
  - - Patch 4
    - silver
    - 40.48
    - 28.28
    - 0
    - 6.1
    - 8
    - 0.04
breakout_outline:
  outer:
  - - 0.85
    - 0
  - - 14.5
    - 0
  - - 14.5
    - 1.55
  - - 17.5
    - 1.55
  - - 17.5
    - 0
  - - 28.3
    - 0
  - - 28.3
    - 1.55
  - - 31.3
    - 1.55
  - - 31.3
    - 0
  - - 44.15
    - 0
  - - 45
    - 0.85
  - - 45
    - 36.15
  - - 44.15
    - 37
  - - 31.3
    - 37
  - - 31.3
    - 35.5
  - - 28.3
    - 35.5
  - - 28.3
    - 37
  - - 17
    - 37
  - - 17
    - 35.5
  - - 14
    - 35.5
  - - 14
    - 37
  - - 0.85
    - 37
  - - 0
    - 36.15
  - - 0
    - 0.85
  cutouts:
  - - - 34.3
      - 5.48
    - via:
      - 34.85
      - 4.93
      to:
      - 35.4
      - 5.48
    - - 35.4
      - 7.65
    - via:
      - 34.85
      - 8.2
      to:
      - 34.3
      - 7.65
photo_metrology:
  views:
  - image: G2 960 rotated clockwise
    source: G6 dimensions, projected corners. Lower right paired pads checked against presumed 2.54 mm.
    face: front
    option: Single pictured module
    error_px: 4
    bounds_px: &id001
    - - 315
      - 15
    - - 901
      - 401
    - - 625
      - 933
    - - 24
      - 555
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 45
        - 0
      - - 45
        - 37
      - - 0
        - 37
      check_span_px:
      - - 577
        - 876
      - - 610
        - 897
      check_span_mm: 2.54
      max_error_mm: 0.55
    points_px:
      H1:
      - 225
      - 318
      H2:
      - 716
      - 634
      J1.1:
      - 337
      - 53
      J1.2:
      - 370
      - 76
      J2.1:
      - 802
      - 361
      J2.2:
      - 835
      - 383
      J3.1:
      - 62
      - 554
      J3.2:
      - 97
      - 577
      J4.1:
      - 577
      - 876
      J4.2:
      - 610
      - 897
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
| Pad pairs · Four pairs of pierced squares | unmatched |
| Shield · Q.C Passed metal cover | unmatched |
| Antenna patches · Four rectangular printed patches | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
