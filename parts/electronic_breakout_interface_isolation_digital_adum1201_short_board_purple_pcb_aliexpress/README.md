<!-- oomp:readme:start -->
# ADuM1201 short digital isolator

AI-generated CAD images and instructions. Errors possible.

## Summary

Short Board / 1pc

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/isolation/digital/adum1201/short_board/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009578757783.html)

## Details

[oom.lt/60c8d0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_isolation_digital_adum1201_short_board_purple_pcb_aliexpress) · BIP39 **general educate control critic** · MD5-6 `60C8D0`

PCB outline · 15 × 10 mm<br>
[Part folder](./) · `electronic_breakout_interface_isolation_digital_adum1201_short_board_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: isolation
taxonomy_5: digital
taxonomy_6: adum1201
taxonomy_7: short_board
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N223
webpage_aliexpress: https://www.aliexpress.com/item/1005009578757783.html
part_number_aliexpress: '1005009578757783'
sources:
  listing: https://www.aliexpress.com/item/1005009578757783.html
title: ADuM1201 short digital isolator
description: Purple two-channel isolator module with two four-contact rows and separate supply and return labels
  on each side.
variant: Short Board / 1pc
identity_evidence: Short Board and 1pc read back. G6 and G8 explicitly caption the short version. G3 upper
  board and G6 show 1201ARZ and ADUM1201. Different from ADuM3160 USB and PC817 optocoupler carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005009578757783'
  store: Your Cee
  selected_variant: Short Board / 1pc
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G5 rear spells out supply, ground and channel labels. G6 shows a loose eight-position male strip, two passives
    and an eight-lead IC. No mounting bores visible.
  - G3 upper shows short-board dimensions. G7, G9 and G3 lower are the long design.
  conflicts:
  - Generic TQFP entry does not match eight-lead photo. Do not treat claimed isolation or speed as tested.
    Seller abbreviations for input pins resemble digits.
open_questions:
- Verify pad pitch, signal direction and package grade. Check physical isolation clearances and ratings independently.
breakout_pcb_width: 15
breakout_pcb_height: 10
geometry_evidence: G3 upper arrows nominal, no tolerance. G5 rear 318 x 209 pixels, 167 px span implies 8.0
  vs likely 7.62. Use centred 2.54 nominal with about 0.2 mm end difference. Assume 1.6 thickness.
observed_interface:
  reference: G5 rear legible with supply at top. Mirror horizontally for G3 upper face.
  left:
  - VDD2
  - VIA
  - VOB
  - GND2
  right:
  - VDD1
  - VOA
  - VIB
  - GND1
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sa6d46cdc6ee2445e973aab53ef13ed34C.pdf
  status: Names the ADUM1201 family, batch number differs from item. No short-board measurement taken.
study_review:
  checked: '2026-12-31'
  option: Short Board / 1pc
  evidence:
  - Your Cee Short Board / 1pc selected, G6 Sd3a75911c85 loose 8 strip and 1201ARZ. G3 S5047af9a6f3 upper only.
    G5 Sd825cbcbc3a mirrored rear. Seller pin descriptions resolve VIA and VIB. Supply and isolation figures
    are claims only. Package field inconsistent.
components:
- item: Header
  marking: Loose eight, split four each side
  quantity: 1
  status: unmatched
- item: Isolator
  marking: 1201ARZ
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: Likely supply bypass
  quantity: 2
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Purple two-channel isolator module with two four-contact rows and separate supply and return labels
    on each side.
  placement_assumption: ADUM1201 along bottom, V1 at upper left.
  matching_notes: Physical labels resolved by rear silk and description. Keep returns distinct.
  unknowns: No module isolation rating established. Check pitch.
interface:
  kind: mixed
  mask: Purple
  orientation: ADUM1201 along bottom, V1 at upper left.
  numbering: Local positions in physical order.
  row_order: Left then right down.
  placement: ADUM1201 along bottom, V1 at upper left.
  mounting_note: No dedicated mounts on either face.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: No module isolation rating established. Check pitch.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G3 upper left V1 AO BI G1
    face: front
    pad1_mm:
    - 0.94
    - 1.19
    pitch_mm: 2.54
    marker_mm: 1.15
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VDD1
    - VOA
    - VIB
    - GND1
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G3 upper right V2 AI BO G2
    face: front
    pad1_mm:
    - 14.1
    - 1.19
    pitch_mm: 2.54
    marker_mm: 1.15
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VDD2
    - VIA
    - VOB
    - GND2
    label_edge: right
  pin_descriptions:
    VDD1: Side 1 supply
    VOA: A logic output
    VIB: B logic input
    GND1: Side 1 return
    VDD2: Side 2 supply
    VIA: A logic input
    VOB: B logic output
    GND2: Side 2 return
  survey:
  - - Device
    - 1201ARZ
  - - Channel A
    - Side 2 to 1
  - - Channel B
    - Side 1 to 2
  - - Supply
    - Independent
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U1
    - charcoal
    - 7.55
    - 5.2
    - 0
    - 3.9
    - 5
    - 1.6
  - - C1
    - amber
    - 4.9
    - 1.12
    - 0
    - 3
    - 1
    - 0.8
  - - C2
    - amber
    - 10.22
    - 1.12
    - 0
    - 3
    - 1
    - 0.8
photo_metrology:
  views:
  - image: G3 scaled 550
    source: Dimensioned short carrier. Approximate bore centre reading including white halos.
    option: Short Board / 1pc
    face: front
    straight_on: true
    bounds_px:
    - 142
    - 92
    - 407
    - 264
    error_px: 4
    points_px:
      J1.1:
      - 159
      - 109
      J1.2:
      - 159
      - 156
      J1.3:
      - 159
      - 202
      J1.4:
      - 159
      - 248
      J2.1:
      - 391
      - 108
      J2.2:
      - 391
      - 154
      J2.3:
      - 391
      - 200
      J2.4:
      - 391
      - 246
    size_mm:
    - 15
    - 10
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
| Header · Loose eight, split four each side | unmatched |
| Isolator · 1201ARZ | unmatched |
| Capacitors · Likely supply bypass | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
