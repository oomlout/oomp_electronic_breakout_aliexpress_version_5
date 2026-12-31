<!-- oomp:readme:start -->
# TP5100 selectable lithium charger

AI-generated CAD images and instructions. Errors possible.

## Summary

Single TP5100 selectable 4.2V / 8.4V module

Positions and shape of solder contacts are illustrative; no mounting apertures claimed.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_charger/lithium/tp5100/selectable/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013762437255.html)

## Details

[oom.lt/d4fb0a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress) · BIP39 **stay success limb typical** · MD5-6 `D4FB0A`

PCB outline · 25 × 17.2 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_charger
taxonomy_5: lithium
taxonomy_6: tp5100
taxonomy_7: selectable
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N071
webpage_aliexpress: https://www.aliexpress.com/item/1005013762437255.html
part_number_aliexpress: '1005013762437255'
sources:
  listing: https://www.aliexpress.com/item/1005013762437255.html
title: TP5100 selectable lithium charger
description: Green charger module with an open SET link, solder connections and status indicator.
variant: Single TP5100 selectable 4.2V / 8.4V module
identity_evidence: Single TP5100 module. Panel 2 confirms TP5100 1951 and separate unbridged SET pads
  at upper right. Distinct from the CN3065 and TP4056 modules. No factory two-cell configuration confirmed.
listing_review:
  checked: '2026-12-29'
  item: '1005013762437255'
  store: Electronic Components Specialty Store
  selected_variant: Single TP5100 selectable 4.2V / 8.4V module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - 220 inductor, SS34, two R100 components, 1101 marking and three additional contacts. The four plated
    corners are electrical connections.
  - Panel 1 names a 4 × 4 mm QFN16 package and 4.2/8.4 V modes. Actual charging behaviour untested.
  conflicts:
  - Panel 2 prints 4.8 V beside SET, conflicting with 8.4 V in panel 1. Panel 2 indicates 5–18 V input
    while rear reads 5–15 V. Indicator colour descriptions also differ. Do not infer a charging configuration
    from the illustration.
breakout_pcb_width: 25
breakout_pcb_height: 17.2
geometry_evidence: Description panel 2 lower figure, component side with SET top right, tolerance unknown.
  PCB thickness and square outline illustrative; contact centre positions and SET pitch estimated from
  photo.
observed_interface:
  reference: Panel 2 upper figure, inductor at left.
  left_top_down: Input negative, input positive at corners
  right_top_down: Battery negative, battery positive at corners
  set: Visibly open. Function mapping unresolved.
open_questions:
- Verify SET circuit and voltage options with matching controller documentation and board traces. Check
  actual ratings, shunt network, pad spacing and extra contacts.
study_review:
  checked: '2026-12-29'
  option: Single TP5100 selectable 4.2V / 8.4V module
  evidence: Live Electronic Components Specialty listing shows green TP5100 module, 220 inductor, four
    plated corner contacts and open SET pads. Reverse shows 5–15V.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, inductor left and SET top right; X right, Y down.
electronics:
  function: Selectable single or two-cell lithium charger per seller.
  matching_notes: TP5100 marking visible in description and 220 inductor on selected board.
  unknowns: SET mapping, charging current and voltage ranges are disputed or untested.
components:
- item: Input corner contacts
  quantity: 2
  marking: Input minus and plus
  status: unmatched
- item: Battery corner contacts
  quantity: 2
  marking: Battery minus and plus
  status: unmatched
- item: SET link pads
  quantity: 2
  marking: SET open
  status: unmatched
- item: Additional contacts
  quantity: 3
  marking: Unverified
  status: unmatched
- item: Charge controller
  quantity: 1
  marking: TP5100
  status: unmatched
- item: Inductor
  quantity: 1
  marking: '220'
  status: unmatched
interface:
  kind: mixed
  mask: Green
  orientation: Inductor left, SET upper right.
  numbering: Corner and extra rows top to bottom; SET left to right.
  row_order: Input, battery, SET, extra pads.
  placement: Location markers only.
  mounting_note: Four plated corner contacts are electrical, not mounting holes.
  model_note: Positions and shape of solder contacts are illustrative; no mounting apertures claimed.
  pinout_note: Confirm polarity, voltage, current and SET mode on actual board before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Input corner contacts
    location_only: true
    location_basis: Estimated from selected image; pad spacing and connections need verification.
    face: front
    pad1_mm:
    - 1.4
    - 1.3
    pitch_mm: 14.6
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - IN_N
    - IN_P
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Battery corner contacts
    location_only: true
    location_basis: Estimated from selected image; pad spacing and connections need verification.
    face: front
    pad1_mm:
    - 23.6
    - 1.3
    pitch_mm: 14.6
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - BAT_N
    - BAT_P
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: SET link pads
    location_only: true
    location_basis: Estimated from selected image; pad spacing and connections need verification.
    face: front
    pad1_mm:
    - 19
    - 1.5
    pitch_mm: 1.5
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - SET1
    - SET2
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_3
    inventory_item: Additional contacts
    location_only: true
    location_basis: Estimated from selected image; pad spacing and connections need verification.
    face: front
    pad1_mm:
    - 1.8
    - 5.2
    pitch_mm: 2.1
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - X1
    - X2
    - X3
    label_edge: left
  pin_names:
    IN_N: IN−
    IN_P: IN+
    BAT_N: BAT−
    BAT_P: BAT+
    SET1: SET1
    SET2: SET2
    X1: X1
    X2: X2
    X3: X3
  pin_descriptions:
    IN_N: Input negative per seller diagram; confirm physical polarity.
    IN_P: Input positive per seller diagram; input rating disputed.
    BAT_N: Battery negative per seller diagram; confirm physical polarity.
    BAT_P: Battery positive per seller diagram; mode and voltage unverified.
    SET1: First SET solder pad; link function unverified.
    SET2: Second SET solder pad; link function unverified.
    X1: Additional contact; function unverified.
    X2: Additional contact; function unverified.
    X3: Additional contact; function unverified.
  survey:
  - - Controller
    - TP5100
  - - Mode
    - SET link open, mapping unverified
  - - Input
    - Ratings conflict
  - - Contacts
    - Four corner electrical pads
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
| Input corner contacts · Input minus and plus | unmatched |
| Battery corner contacts · Battery minus and plus | unmatched |
| SET link pads · SET open | unmatched |
| Additional contacts · Unverified | unmatched |
| Charge controller · TP5100 | unmatched |
| Inductor · 220 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
