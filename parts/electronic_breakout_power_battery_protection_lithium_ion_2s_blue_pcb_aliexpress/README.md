<!-- oomp:readme:start -->
# Two-cell lithium protection board

AI-generated CAD images and instructions. Errors possible.

## Summary

3.7V Lithium, 1PCS

MOSFET and land markers illustrative only.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_protection/lithium_ion/2s/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005005825869227.html)

## Details

[oom.lt/defe18](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress) · BIP39 **ten valid all ill** · MD5-6 `DEFE18`

PCB outline · 40.5 × 15.7 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_protection
taxonomy_5: lithium_ion
taxonomy_6: 2s
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N138
webpage_aliexpress: https://www.aliexpress.com/item/1005005825869227.html
part_number_aliexpress: '1005005825869227'
sources:
  listing: https://www.aliexpress.com/item/1005005825869227.html
title: Two-cell lithium protection board
description: Two-series cell protection carrier with a separate midpoint contact.
variant: 3.7V Lithium, 1PCS
identity_evidence: 3.7V Lithium and 1PCS selected. Gallery 1 and description 10 tie blue PCB to 2S 7.4
  V lithium, green to LiFePO4. BM pad and five contacts distinguish this from the one-cell board.
listing_review:
  checked: '2026-12-29'
  item: '1005005825869227'
  store: DIYTZT Official Store
  selected_variant: 3.7V Lithium, 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Description 6 blue board has two power packages Q1 Q2, six-lead U1 and components R1–R3 and C1–C3.
    Panel 10 shows both faces. Only P pads appear drilled.
  conflicts:
  - Seller diagrams contain contradictory polarity annotations and inconsistent descriptions of the P
    terminals. Preserve physical legends only. No validated wiring or current rating.
breakout_pcb_width: 40.5
breakout_pcb_height: 15.7
geometry_evidence:
  basis: Seller dimensioned gallery shows 40.5 x 15.7 mm blue PCB. Five contact centres estimated from
    photo; marker outlines do not represent the irregular copper or P-pad drill geometry. Thickness and
    component heights illustrative.
  uncertainty: Check contact positions, actual copper, drilled holes and fit on physical board.
observed_interface:
  reference: Description 10 blue board with Q1 left, lettering upright on components. Each group from
    top.
  left: B+ B−
  right: BM P+ P−
  midpoint: BM shown as centre tap in seller panel 5, verify independently.
open_questions:
- Verify actual net continuity, controller and MOSFET markings, cell limits, pad geometry, drill sizes
  and thermal clearances.
study_review:
  checked: '2026-12-30'
  option: 3.7V Lithium, 1PCS
  evidence: Selected 3.7V Lithium, 1PCS. Blue board in dimensioned gallery has 40.5 x 15.7 mm outline
    and B+, B−, BM, P+, P− contacts, distinct from green LiFePO4 variant.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, Q1 left, B+ above B− on left, BM above P+ and P− on right; X right
  Y down from upper-left.
electronics:
  function: Two-cell lithium protection carrier with battery midpoint contact.
  conflict: Seller P terminal descriptions and polarity drawings disagree; preserve silk labels only and
    verify wiring independently.
  unknowns: Protection thresholds, current ratings, device markings, continuity and thermal limits unverified.
components:
- item: Solder lands
  quantity: 5
  marking: B+ B− BM P+ P−
  status: unmatched
- item: Power packages
  quantity: 2
  marking: Q1 Q2; part unread
  status: unmatched
- item: Controller
  quantity: 1
  marking: U1 six-lead, unread
  status: unmatched
- item: Passives
  marking: R1–R3 and C1–C3
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, Q1 left, battery contacts left, BM/P contacts right.
  numbering: Two left contacts top to bottom, then three right contacts top to bottom.
  row_order: B+ B−; BM P+ P−.
  placement: Contact centres estimated; markers do not represent copper or holes.
  mounting_note: No dedicated mounting holes identified; P contact holes are not counted as mechanical
    holes.
  land_location_note: Five individually marked contacts but irregular copper and drilled construction
    remain unmeasured. Location-only markers.
  model_note: MOSFET and land markers illustrative only.
  pinout_note: Seller terminal descriptions conflict; independently verify wiring and continuity.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 2
    - 2.5
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - B_POS
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 2
    - 13.2
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - B_NEG
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 38.5
    - 2.5
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - BM
    label_edge: right
  - ref: J4
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 38.5
    - 7.8
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - P_POS
    label_edge: right
  - ref: J5
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 38.5
    - 13.2
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - P_NEG
    label_edge: right
  pin_names:
    B_POS: B+
    B_NEG: B−
    BM: BM
    P_POS: P+
    P_NEG: P−
  pin_descriptions:
    B_POS: Battery positive marking; verify continuity.
    B_NEG: Battery negative marking; verify continuity.
    BM: Battery midpoint marking according to seller; verify.
    P_POS: P+ marking; seller wiring descriptions conflict, verify.
    P_NEG: P− marking; seller wiring descriptions conflict, verify.
  survey:
  - - Function
    - Two-cell battery protection
  - - Contacts
    - Five separately marked solder lands
  - - Geometry
    - Dimensioned outline; contact centres estimated
  - - Limits
    - Electrical and thermal limits unverified
study_geometry:
  basis: Two approximate component envelopes; contact relief is illustrative.
  contact_relief_mm: 0.05
  boxes:
  - - Q1
    - charcoal
    - 13.5
    - 10.5
    - 0
    - 6
    - 5
    - 2
  - - Q2
    - charcoal
    - 27
    - 10.5
    - 0
    - 6
    - 5
    - 2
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
| Solder lands · B+ B− BM P+ P− | unmatched |
| Power packages · Q1 Q2; part unread | unmatched |
| Controller · U1 six-lead, unread | unmatched |
| Passives · R1–R3 and C1–C3 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
