<!-- oomp:readme:start -->
# TP5000 selectable chemistry charger

AI-generated CAD images and instructions. Errors possible.

## Summary

Onesize

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_charger/lithium/tp5000/selectable/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012584313116.html)

## Details

[oom.lt/21553c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_charger_lithium_tp5000_selectable_green_pcb_aliexpress) · BIP39 **candy prepare carry boost** · MD5-6 `21553C`

PCB outline · 26 × 19 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_charger_lithium_tp5000_selectable_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_charger
taxonomy_5: lithium
taxonomy_6: tp5000
taxonomy_7: selectable
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N168
webpage_aliexpress: https://www.aliexpress.com/item/1005012584313116.html
part_number_aliexpress: '1005012584313116'
sources:
  listing: https://www.aliexpress.com/item/1005012584313116.html
title: TP5000 selectable chemistry charger
description: Single-cell charger with a solder selector, a separate three-lead indicator and four corner power
  connections.
variant: Onesize
identity_evidence: Onesize selected. Gallery 7 U1 reads TP5000 1914. Gallery 1 identifies selector beside LED1,
  matching the unbridged pair on gallery 7. Differs from N071 TP5100 with 220 and two R100 parts.
listing_review:
  checked: '2026-12-29'
  item: '1005012584313116'
  store: Quickness And Furious Store
  selected_variant: Onesize
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before CAD.
  observations:
  - In gallery 1 with LED1 at top, the two square pads immediately right of LED1 above R2 are labelled by arrow.
    Seller describes open as 3.6 V LiFePO4 and bridged as 4.2 V lithium, with open as default. This is a listing
    claim only.
  - Gallery 7 shows 4R7 inductor, SS34, R1 marked 122, R2 marked 0 and R3 marked R050. Seller advertises 2
    A. Four plated corner holes carry power. No separate fixing holes visible.
  conflicts:
  - Description 11 shows an underside heatsink. Attachment, inclusion and relationship to the seller height
    of 6 mm are unclear.
open_questions:
- Verify selector routing, actual charge limits and heat dissipation independently. Check hole diameters and
  coordinates, indicator polarity, substrate thickness, component heights and heatsink.
breakout_pcb_width: 26
breakout_pcb_height: 19
geometry_evidence: Expanded description size 26 x 19 x 6 mm with stated manual error 0 to 2 mm. Plan view oriented
  as gallery 1. Height describes the product. Estimate rectangle from G6. D11 reverse projected separately,
  reflected X. Square LED joint held out, agrees within 0.1 mm. LED outer span 5.16 vs 5.28 mm. Foreshortening
  differs. Raw G7 aspect about 1.45 vs nominal 1.37. Retain seller error and verify. Rough outer power rings
  2.3 mm and openings 1.5 mm. Assume square corners and 1.6 mm laminate.
observed_interface:
  reference: Gallery 1 component side LED1 along top, top to bottom on each side
  left:
  - IN+
  - IN-
  right:
  - BAT+
  - BAT-
  top: Three LED1 holes with square pad on right, separate two-pad chemistry link to their right.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Aadf941192d6949f8b993a1337cde138er.pdf
  status: 2026-12-31 same PDF linked, in-app browser blocked opening. No data transferred.
study_review:
  checked: '2026-12-31'
  option: Onesize
  evidence:
  - Quickness And Furious Store. Sole Onesize thumbnail S7a21edf66e0 matches registered G7. Current shipping
    restriction leaves Color blank and selection disabled. No alternative shown. Seven gallery and thirteen
    description IDs match. Expanded text retains 26 x 19 x 6 mm.
  - G1 arrows and G7 establish IN, BAT, LED1 and open link. D11 shows matching holes plus underside sink. Nine
    drawing-only contacts. Charge and indicator behaviour unverified.
components:
- item: Input lands
  marking: IN + and -
  quantity: 1
  status: unmatched
- item: Cell lands
  marking: BAT + and -
  quantity: 1
  status: unmatched
- item: Indicator
  marking: Three loose leads, LED1
  quantity: 1
  status: unmatched
- item: Selector
  marking: Pair of open square pads
  quantity: 1
  status: unmatched
- item: Charger
  marking: TP5000 1914
  quantity: 1
  status: unmatched
- item: Inductor
  marking: 4R7
  quantity: 1
  status: unmatched
- item: Diode
  marking: SS34
  quantity: 1
  status: unmatched
- item: Sense resistor
  marking: R3 R050
  quantity: 1
  status: unmatched
- item: Resistors
  marking: R1 122, R2 0
  quantity: 2
  status: unmatched
- item: Capacitors
  marking: C1 to C4
  quantity: 4
  status: unmatched
- item: Heatsink
  marking: D11 only, inclusion unclear
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Single-cell charger with a solder selector, a separate three-lead indicator and four corner power
    connections.
  placement_assumption: LED1 up, input left. Leave rear free for possible sink.
  matching_notes: Loose indicator, selector and wire lands. No local connector pattern established. Markers
    omit drills and square outlines.
  unknowns: Check chemistry, polarity, LED order and thermal limits before use.
interface:
  kind: mixed
  mask: Green
  orientation: LED1 up, input left. Leave rear free for possible sink.
  numbering: Local positions in physical order.
  row_order: Power pairs downward, indicator and selector from left.
  placement: LED1 up, input left. Leave rear free for possible sink.
  mounting_note: All four large corner holes are electrical contacts. No dedicated fixings visible.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check chemistry, polarity, LED order and thermal limits before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Input lands
    location_only: true
    location_basis: G6 input holes
    face: front
    pad1_mm:
    - 1.71
    - 2.56
    pitch_mm: 14.09
    marker_mm: 2.15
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
    inventory_item: Cell lands
    location_only: true
    location_basis: G6 cell holes
    face: front
    pad1_mm:
    - 24.31
    - 2.7
    pitch_mm: 13.8
    marker_mm: 2.15
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - BAT+
    - BAT-
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Indicator
    location_only: true
    location_basis: LED1, right pad square
    face: front
    pad1_mm:
    - 10.69
    - 2.56
    pitch_mm: 2.58
    marker_mm: 1.5
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - LED_L
    - LED_M
    - LED_R
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Selector
    location_only: true
    location_basis: Open link above R2, two square lands
    face: front
    pad1_mm:
    - 19.09
    - 2.56
    pitch_mm: 2.56
    marker_mm: 1.55
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - SEL_L
    - SEL_R
    label_edge: top
  pin_descriptions:
    IN+: Positive input land
    IN-: Input return land
    BAT+: Cell positive land
    BAT-: Cell negative land
    LED_L: Left indicator lead, polarity unknown
    LED_M: Centre indicator lead, role unknown
    LED_R: Square indicator land, role unknown
    SEL_L: Left chemistry selector land
    SEL_R: Right chemistry selector land
  survey:
  - - Controller
    - TP5000
  - - Selector
    - Photographed open
  - - LED
    - Loose, order unknown
  - - Thermal
    - Check underside sink
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U1
    - charcoal
    - 14.6
    - 7.45
    - 0
    - 4.1
    - 4
    - 1
  - - L1
    - charcoal
    - 6.3
    - 10.8
    - 0
    - 7
    - 7
    - 4
  - - D1
    - charcoal
    - 11.2
    - 12.45
    - 0
    - 2.5
    - 4.5
    - 2
  - - R3
    - charcoal
    - 19.7
    - 12.2
    - 0
    - 3.3
    - 1.65
    - 0.7
  - - R1
    - charcoal
    - 8.1
    - 3.4
    - 0
    - 1.2
    - 2.4
    - 0.6
  - - R2
    - charcoal
    - 20.4
    - 5.2
    - 0
    - 2.1
    - 1.2
    - 0.6
  - - C1
    - amber
    - 20.4
    - 7.65
    - 0
    - 2.2
    - 1.25
    - 1
  - - C2
    - amber
    - 4.7
    - 3.1
    - 0
    - 2
    - 3.2
    - 1.5
  - - C3
    - amber
    - 19.7
    - 16.1
    - 0
    - 3.4
    - 2
    - 1.5
  - - C4
    - amber
    - 14.5
    - 14.3
    - 0
    - 2
    - 3.25
    - 1.5
photo_metrology:
  views:
  - image: G6 Sec477489a8d 800 square
    source: Seller nominal edges, independent D11 rear square LED joint projected from corners [[463, 716],
      [23, 319], [343, 104], [773, 477]] at raw (333,524), X reflected. Reading 4 px.
    face: front
    option: Onesize
    error_px: 4
    bounds_px: &id001
    - - 139
      - 329
    - - 667
      - 332
    - - 671
      - 661
    - - 135
      - 658
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 26
        - 0
      - - 26
        - 19
      - - 0
        - 19
      check_px:
      - 461
      - 375
      check_mm:
      - 15.804
      - 2.664
      max_error_mm: 0.45
    points_px:
      J1.1:
      - 173
      - 373
      J1.2:
      - 171
      - 617
      J2.1:
      - 632
      - 378
      J2.2:
      - 637
      - 617
      J3.1:
      - 356
      - 374
      J3.2:
      - 409
      - 374
      J3.3:
      - 461
      - 375
      J4.1:
      - 527
      - 375
      J4.2:
      - 579
      - 375
    rows:
      J3:
        axis: x
        points:
        - J3.1
        - J3.2
        - J3.3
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
| Input lands · IN + and - | unmatched |
| Cell lands · BAT + and - | unmatched |
| Indicator · Three loose leads, LED1 | unmatched |
| Selector · Pair of open square pads | unmatched |
| Charger · TP5000 1914 | unmatched |
| Inductor · 4R7 | unmatched |
| Diode · SS34 | unmatched |
| Sense resistor · R3 R050 | unmatched |
| Resistors · R1 122, R2 0 | unmatched |
| Capacitors · C1 to C4 | unmatched |
| Heatsink · D11 only, inclusion unclear | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
