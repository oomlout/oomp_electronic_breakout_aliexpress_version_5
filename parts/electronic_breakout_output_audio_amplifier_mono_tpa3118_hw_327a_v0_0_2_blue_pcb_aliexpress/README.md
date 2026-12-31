<!-- oomp:readme:start -->
# TPA3118 mono amplifier · HW-327A V0.0.2

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/amplifier/mono/tpa3118/hw_327a_v0_0_2/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009582364647.html)

## Details

[oom.lt/51c202](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_mono_tpa3118_hw_327a_v0_0_2_blue_pcb_aliexpress) · BIP39 **fade avoid myth lift** · MD5-6 `51C202`

PCB outline · 46.6 × 35.3 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_amplifier_mono_tpa3118_hw_327a_v0_0_2_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: amplifier
taxonomy_6: mono
taxonomy_7: tpa3118
taxonomy_8: hw_327a_v0_0_2
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N192
webpage_aliexpress: https://www.aliexpress.com/item/1005009582364647.html
part_number_aliexpress: '1005009582364647'
sources:
  listing: https://www.aliexpress.com/item/1005009582364647.html
title: TPA3118 mono amplifier · HW-327A V0.0.2
description: Mono amplifier board with paired audio input, mute, speaker and supply connections, two inductors
  and four corner bores.
variant: Single pictured module
identity_evidence: Single item. G4 reads HW-327A V0.0.2. TPA3118 visible on U4 in gallery 1. Separate mono
  PCB with four unpopulated two-position groups, unlike the stereo XY-502 or the small PAM8302A.
listing_review:
  checked: '2026-12-29'
  item: '1005009582364647'
  store: HongWeiWei Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1–4 show four 330 25V cans and two inductors marked 100. Description 1 provides dimensions. Description
    2 annotates input, mute, output and power.
  - Gallery 4 shows both faces. Reflect the lower image vertically with left and right edges retained. Rear
    confirms paired polarities. Small round lands near MUTE and output need separate inspection.
  conflicts:
  - Title states 12–24 V but prose gives 8–24 V. Seller mono PBTL statement includes inconsistent stereo speaker
    wording. No verified power or performance rating.
open_questions:
- Confirm contact pitch, mounting positions and radii, small land function, mute link and board limits.
breakout_pcb_width: 46.6
breakout_pcb_height: 35.3
geometry_evidence: D1 arrows span long 46.6 mm and short 35.3 mm edges. Landscape G4 orientation. Seller nominal,
  tolerance unknown. G4 four inner openings 31 px or 3.28 mm. Estimate 2.8 corner radius, 1.6 nominal thickness.
  Small rows 24-25 px and large 37 px consistent with 2.54 and about 3.81. Check 4 mm alternative.
observed_interface:
  orientation: G4 upper photo, component side, inductors right. Read down each edge. MUTE numbers indicate
    position only.
  left:
  - IN+
  - IN-
  - MUTE1
  - MUTE2
  right:
  - OUT+
  - OUT-
  - POWER-
  - POWER+
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Single TPA3118. G1 Sc9de6683149 U4 reads TPA3118. G4 S9f26d80d057 HW-327A V0.0.2 both faces. D1 Scb125421921
    size, D2 S8a28ded8c66 short pair to mute, plus signs at upper input and output and lower supply. Expanded
    description mono PBTL. Power, load and supply limits remain claims.
  - G4 lower rear reflected vertically confirms polarity and pad shape. Two solid round dots near MUTE and
    OUT have no rear holes or labels, probably alignment targets at G4 (216,301) and (552,85). Underside thermal
    vias excluded.
components:
- item: Signal pairs
  marking: IN and MUTE empty 2P
  quantity: 2
  status: unmatched
- item: Power pairs
  marking: OUT and POWER empty 2P
  quantity: 2
  status: unmatched
- item: Amplifier
  marking: U4 TPA3118
  quantity: 1
  status: unmatched
- item: Inductors
  marking: '100'
  quantity: 2
  status: unmatched
- item: Electrolytics
  marking: 330 25V VT
  quantity: 4
  status: unmatched
- item: Diode
  marking: D3 large package
  quantity: 1
  status: unmatched
- item: Indicator
  marking: D4 likely LED
  quantity: 1
  status: unmatched
- item: Passives
  marking: Chip arrays by U4
  quantity: 1
  status: unmatched
corner_radius_mm: 2.8
thickness_mm: 1.6
mounting_holes:
- - -20.25
  - 14.9
- - 20.25
  - 14.9
- - -20.25
  - -14.9
- - 20.25
  - -14.9
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.3
electronics:
  function: Mono amplifier board with paired audio input, mute, speaker and supply connections, two inductors
    and four corner bores.
  placement_assumption: U4 left of inductors, D3 lower right. Components on top.
  matching_notes: No fitted blocks. Location markers only. Check pad and terminal spacing.
  unknowns: Confirm supply, speaker load, mute operation and cooling.
interface:
  kind: mixed
  mask: Blue
  orientation: U4 left of inductors, D3 lower right. Components on top.
  numbering: Local positions in physical order.
  row_order: Read each pair down. Input and mute left, output and DC right.
  placement: U4 left of inductors, D3 lower right. Components on top.
  mounting_note: Four corner holes approximately 40.5 by 29.8 mm apart.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Confirm supply, speaker load, mute operation and cooling.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Signal pairs
    location_only: true
    location_basis: G4 empty pair. Direction per D2.
    face: front
    pad1_mm:
    - 3.6
    - 11
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - IN+
    - IN-
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Signal pairs
    location_only: true
    location_basis: G4 empty pair. Direction per D2.
    face: front
    pad1_mm:
    - 3.6
    - 21.25
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - M1
    - M2
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Power pairs
    location_only: true
    location_basis: G4 empty pair. Direction per D2.
    face: front
    pad1_mm:
    - 43.4
    - 9.5
    pitch_mm: 3.81
    marker_mm: 1.6
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - OUT+
    - OUT-
    label_edge: right
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Power pairs
    location_only: true
    location_basis: G4 empty pair. Direction per D2.
    face: front
    pad1_mm:
    - 43.4
    - 22.8
    pitch_mm: 3.81
    marker_mm: 1.6
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - DC-
    - DC+
    label_edge: right
  pin_descriptions:
    IN+: Audio positive
    IN-: Audio negative
    M1: Mute link, upper square
    M2: Mute link, lower round
    OUT+: Speaker positive
    OUT-: Speaker negative
    DC-: DC supply return
    DC+: DC supply positive
  survey:
  - - Device
    - TPA3118
  - - Revision
    - HW-327A V0.0.2
  - - Mute
    - Link per D2
  - - Mode
    - Mono PBTL claimed
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U4
    - charcoal
    - 16.9
    - 17.7
    - 0
    - 6.4
    - 11.4
    - 1.25
  - - L1
    - charcoal
    - 32.75
    - 9
    - 0
    - 11.15
    - 10.3
    - 4.6
  - - L2
    - charcoal
    - 32.75
    - 23.1
    - 0
    - 11.15
    - 10.3
    - 4.6
  - - D3
    - charcoal
    - 34.1
    - 31
    - 0
    - 4.75
    - 3.7
    - 2
  - - D4
    - ivory
    - 31
    - 34.25
    - 0
    - 2.4
    - 1
    - 0.9
  cylinders:
  - - C37
    - silver
    - 11.2
    - 5.3
    - 0
    - 4.1
    - 10.5
  - - C10
    - silver
    - 21.45
    - 5.3
    - 0
    - 4.1
    - 10.5
  - - C8
    - silver
    - 11.2
    - 29.8
    - 0
    - 4.1
    - 10.5
  - - C36
    - silver
    - 21.45
    - 29.8
    - 0
    - 4.1
    - 10.5
photo_metrology:
  views:
  - image: G4 upper 800 square
    source: D1 dimensions. G4 lower vertically mirrored to verify paired labels.
    option: Single pictured module
    face: front
    straight_on: true
    bounds_px:
    - 186
    - 40
    - 631
    - 375
    error_px: 2
    points_px:
      H1:
      - 215
      - 66
      H2:
      - 602
      - 66
      H3:
      - 215
      - 348
      H4:
      - 602
      - 348
      J1.1:
      - 220
      - 145
      J1.2:
      - 220
      - 169
      J2.1:
      - 220
      - 242
      J2.2:
      - 220
      - 266
      J3.1:
      - 599
      - 130
      J3.2:
      - 599
      - 167
      J4.1:
      - 600
      - 256
      J4.2:
      - 600
      - 293
    size_mm:
    - 46.6
    - 35.3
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
| Signal pairs · IN and MUTE empty 2P | unmatched |
| Power pairs · OUT and POWER empty 2P | unmatched |
| Amplifier · U4 TPA3118 | unmatched |
| Inductors · 100 | unmatched |
| Electrolytics · 330 25V VT | unmatched |
| Diode · D3 large package | unmatched |
| Indicator · D4 likely LED | unmatched |
| Passives · Chip arrays by U4 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
