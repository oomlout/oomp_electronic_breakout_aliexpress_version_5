<!-- oomp:readme:start -->
# XD-204 V1.0 Uno data logging shield

AI-generated CAD images and instructions. Errors possible.

## Summary

Single XD-204 data logger shield

Bounding outline and header positions are estimates. Prototyping field, actual copper and connector bodies omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/expansion/data_logger/uno_shield/xd_204/v1_0/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012641224402.html)

## Details

[oom.lt/e60672](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_expansion_data_logger_uno_shield_xd_204_v1_0_blue_pcb_aliexpress) · BIP39 **toward crime light bench** · MD5-6 `E60672`

PCB outline · 68.6 × 53.5 mm<br>
[Part folder](./) · `electronic_breakout_interface_expansion_data_logger_uno_shield_xd_204_v1_0_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: expansion
taxonomy_5: data_logger
taxonomy_6: uno_shield
taxonomy_7: xd_204
taxonomy_8: v1_0
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N047
webpage_aliexpress: https://www.aliexpress.com/item/1005012641224402.html
part_number_aliexpress: '1005012641224402'
sources:
  listing: https://www.aliexpress.com/item/1005012641224402.html
title: XD-204 V1.0 Uno data logging shield
description: Stackable board with full-size SD socket, clock circuitry, coin-cell holder and plated prototyping
  area.
variant: Single XD-204 data logger shield
identity_evidence: Single XD-204 listing. Reverse in gallery 2 and panel 3 reads Data logging shield V1.0.
  The SD slot, crystal and empty holder together distinguish this from standalone storage or RTC modules.
listing_review:
  checked: '2026-12-29'
  item: '1005012641224402'
  store: JIE XIN Co.,LTD
  selected_variant: Single XD-204 data logger shield
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Panel 1 shows four stacking headers, a pink reset switch and a large pad field. Gallery 1 shows an
    apparent 74HC125 marking and separate eight-lead device.
  - Seller describes a level converter and 3.3 V regulator, RTC backup, FAT16 and FAT32 support.
  conflicts:
  - Face carries an additional apparent V1208 mark. Confirm before using revision-specific drawings. Clock
    IC suffix and battery inclusion unverified.
breakout_pcb_width: 68.6
breakout_pcb_height: 53.5
geometry_evidence:
  registration: Gallery 5 and description 1, SD slot right and prototyping area left. Nominal board dimensions,
    no tolerance.
  estimate: Seller nominal 68.6 by 53.5 mm. Header positions are approximate from the selected listing
    photograph and candidate 2.54 mm pitch. Rectangular boundary omits chamfers and Uno-shaped steps.
    Thickness 1.6 mm and square corners are illustrative. Verify mounting holes and exact header offset
    on the actual shield.
observed_interface:
  reference: Seller panel 1, left to right, SD socket on right.
  upper_header_counts:
  - 6
  - 8
  lower_header_counts:
  - 8
  - 10
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sf4c3c6a5ee7c477eb7e2be453b4fe311W.pdf
  status: Unverified listing link.
open_questions:
- Confirm RTC and logic IC identities, header offsets and order including SPI and chip select, nonrectangular
  outline, card and battery clearances and reverse hole purposes.
study_review:
  checked: '2026-12-29'
  option: Single XD-204 data logger shield
  evidence: Live JIE XIN listing shows the blue Uno-format shield, SD socket, empty coin-cell holder,
    reset switch, stacking headers and central prototyping field. The listing describes XD-204 V1.0 as
    a single product.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side up, SD socket right, prototyping field left; +X right and +Y down.
electronics:
  function: Uno-format shield with SD storage and real-time-clock circuitry.
  placement_assumption: Stacking headers mounted, SD socket at right and battery holder at upper right.
  matching_notes: Seller describes RTC, regulator and level converter; individual device markings remain
    unconfirmed.
  unknowns: RTC and logic identifiers, chip select, internal connections, battery inclusion and clearances
    unverified.
components:
- item: Stacking headers
  quantity: 4
  marking: Uno-format rows
  status: unmatched
- item: SD socket
  quantity: 1
  marking: Full-size SD
  status: unmatched
- item: Coin cell holder
  quantity: 1
  marking: Battery not established
  status: unmatched
- item: Reset switch
  quantity: 1
  marking: Pink actuator
  status: unmatched
- item: Prototyping area
  quantity: 1
  marking: Plated hole grid
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, SD socket right.
  numbering: Each row left to right.
  row_order: Top J1 J2, bottom J3 J4.
  placement: Stacking headers represented by contact markers.
  mounting_note: Mounting holes and functions not yet established. Omitted from model.
  model_note: Bounding outline and header positions are estimates. Prototyping field, actual copper and
    connector bodies omitted.
  pinout_note: Physical positions only. Verify all pin functions, interconnections, chip select and dimensions
    before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Stacking headers
    location_only: true
    location_basis: Approximate from selected shield photograph and candidate 2.54 mm pitch. Confirm exact
      connector layout on sample.
    face: front
    pad1_mm:
    - 6
    - 2
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J1P1
    - J1P2
    - J1P3
    - J1P4
    - J1P5
    - J1P6
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_8
    inventory_item: Stacking headers
    location_only: true
    location_basis: Approximate from selected shield photograph and candidate 2.54 mm pitch. Confirm exact
      connector layout on sample.
    face: front
    pad1_mm:
    - 23
    - 2
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    signals:
    - J2P1
    - J2P2
    - J2P3
    - J2P4
    - J2P5
    - J2P6
    - J2P7
    - J2P8
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_8
    inventory_item: Stacking headers
    location_only: true
    location_basis: Approximate from selected shield photograph and candidate 2.54 mm pitch. Confirm exact
      connector layout on sample.
    face: front
    pad1_mm:
    - 4
    - 51.5
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    signals:
    - J3P1
    - J3P2
    - J3P3
    - J3P4
    - J3P5
    - J3P6
    - J3P7
    - J3P8
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_10
    inventory_item: Stacking headers
    location_only: true
    location_basis: Approximate from selected shield photograph and candidate 2.54 mm pitch. Confirm exact
      connector layout on sample.
    face: front
    pad1_mm:
    - 25
    - 51.5
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    - 9
    - 10
    signals:
    - J4P1
    - J4P2
    - J4P3
    - J4P4
    - J4P5
    - J4P6
    - J4P7
    - J4P8
    - J4P9
    - J4P10
    label_edge: bottom
  pin_names:
    J1P1: J1P1
    J1P2: J1P2
    J1P3: J1P3
    J1P4: J1P4
    J1P5: J1P5
    J1P6: J1P6
    J2P1: J2P1
    J2P2: J2P2
    J2P3: J2P3
    J2P4: J2P4
    J2P5: J2P5
    J2P6: J2P6
    J2P7: J2P7
    J2P8: J2P8
    J3P1: J3P1
    J3P2: J3P2
    J3P3: J3P3
    J3P4: J3P4
    J3P5: J3P5
    J3P6: J3P6
    J3P7: J3P7
    J3P8: J3P8
    J4P1: J4P1
    J4P2: J4P2
    J4P3: J4P3
    J4P4: J4P4
    J4P5: J4P5
    J4P6: J4P6
    J4P7: J4P7
    J4P8: J4P8
    J4P9: J4P9
    J4P10: J4P10
  pin_descriptions:
    J1P1: J1 physical position 1, left to right. Function and internal connection unverified.
    J1P2: J1 physical position 2, left to right. Function and internal connection unverified.
    J1P3: J1 physical position 3, left to right. Function and internal connection unverified.
    J1P4: J1 physical position 4, left to right. Function and internal connection unverified.
    J1P5: J1 physical position 5, left to right. Function and internal connection unverified.
    J1P6: J1 physical position 6, left to right. Function and internal connection unverified.
    J2P1: J2 physical position 1, left to right. Function and internal connection unverified.
    J2P2: J2 physical position 2, left to right. Function and internal connection unverified.
    J2P3: J2 physical position 3, left to right. Function and internal connection unverified.
    J2P4: J2 physical position 4, left to right. Function and internal connection unverified.
    J2P5: J2 physical position 5, left to right. Function and internal connection unverified.
    J2P6: J2 physical position 6, left to right. Function and internal connection unverified.
    J2P7: J2 physical position 7, left to right. Function and internal connection unverified.
    J2P8: J2 physical position 8, left to right. Function and internal connection unverified.
    J3P1: J3 physical position 1, left to right. Function and internal connection unverified.
    J3P2: J3 physical position 2, left to right. Function and internal connection unverified.
    J3P3: J3 physical position 3, left to right. Function and internal connection unverified.
    J3P4: J3 physical position 4, left to right. Function and internal connection unverified.
    J3P5: J3 physical position 5, left to right. Function and internal connection unverified.
    J3P6: J3 physical position 6, left to right. Function and internal connection unverified.
    J3P7: J3 physical position 7, left to right. Function and internal connection unverified.
    J3P8: J3 physical position 8, left to right. Function and internal connection unverified.
    J4P1: J4 physical position 1, left to right. Function and internal connection unverified.
    J4P2: J4 physical position 2, left to right. Function and internal connection unverified.
    J4P3: J4 physical position 3, left to right. Function and internal connection unverified.
    J4P4: J4 physical position 4, left to right. Function and internal connection unverified.
    J4P5: J4 physical position 5, left to right. Function and internal connection unverified.
    J4P6: J4 physical position 6, left to right. Function and internal connection unverified.
    J4P7: J4 physical position 7, left to right. Function and internal connection unverified.
    J4P8: J4 physical position 8, left to right. Function and internal connection unverified.
    J4P9: J4 physical position 9, left to right. Function and internal connection unverified.
    J4P10: J4 physical position 10, left to right. Function and internal connection unverified.
  survey:
  - - Orientation
    - SD socket right
  - - Headers
    - Four groups
  - - Prototype
    - Plated pad field
  - - Scope
    - Unverified contacts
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
| Stacking headers · Uno-format rows | unmatched |
| SD socket · Full-size SD | unmatched |
| Coin cell holder · Battery not established | unmatched |
| Reset switch · Pink actuator | unmatched |
| Prototyping area · Plated hole grid | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
