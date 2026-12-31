<!-- oomp:readme:start -->
# HC-06 four-pin Bluetooth serial carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

HC-06

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/bluetooth/serial/hc_06/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006483572858.html)

## Details

[oom.lt/e7c3f9](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_bluetooth_serial_hc_06_blue_pcb_aliexpress) · BIP39 **treat cabin law sudden** · MD5-6 `E7C3F9`

PCB outline · 15.58 × 36.84 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_wireless_bluetooth_serial_hc_06_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: bluetooth
taxonomy_5: serial
taxonomy_6: hc_06
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N189
webpage_aliexpress: https://www.aliexpress.com/item/1005006483572858.html
part_number_aliexpress: '1005006483572858'
sources:
  listing: https://www.aliexpress.com/item/1005006483572858.html
title: HC-06 four-pin Bluetooth serial carrier
description: Blue serial adapter carrying a green radio module with a printed antenna and four fitted right-angle
  pins.
variant: HC-06
identity_evidence: HC-06 selected with G2 and G7 explicitly labelled HC-06. Similar base layout to the existing
  HC-05 and G1, but only four centre pins fitted, two open end holes, no push button and a different radio
  assembly.
listing_review:
  checked: '2026-12-29'
  item: '1005006483572858'
  store: Development Board Module Store
  selected_variant: HC-06
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Green castellated radio carries two large ICs, metal can and gold meander. Header close-up shows one empty
    plated site at each end and unpopulated switch pads. Labels and package suffixes indistinct.
  - G3 and G6 show separate radio modules. No usable rear or dimensioned view of selected carrier.
  conflicts:
  - Description panels 1–2 depict an unrelated SR505 PIR. Category says voltage regulator. Neither establishes
    Bluetooth board details. Title mentions RS232 and TTL without defining signal levels.
open_questions:
- Inspect exact HC-06 rear legends, shared PCB revision, optional end pads, radio codes, logic levels and supply,
  outline and antenna clearances.
observed_interface:
  header: Six visible sites in one row, centre four fitted, outer two empty. Do not copy HC-05 assignments.
  switch: Button site empty beside header.
study_review:
  checked: '2026-12-31'
  option: HC-06
  evidence:
  - Development Board Module Store. HC-06 selected G7 repeats G2 S755e4af82f6. Six description IDs match. Voltage
    regulator category and unrelated motion sensor panels give no board ratings. G2 right angle 4P flanked
    by two empty plated sites, empty button footprint, indicator, two large radio packages and meander.
  - Antenna up, header below, empty switch on right. Two small black packages near header. No usable rear in
    seller images.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005006483572858.html
  option: HC-06
  question: Provisional carrier dimensions and serial order
  sources:
  - url: https://www.martyncurrey.com/hc-05-and-hc-06-zs-040-bluetooth-modules-first-look/
    status: matched
    match: Right HC-06 pair in first comparison photo. Blue 6-site base with centre four fitted, same empty
      switch beside end pad, LED opposite, two black power packages, asymmetric radio flash and crystal.
    finding: Rear reads EN VCC GND TXD RXD STATE. Reference warns both outer positions can lack functionality.
      Radio passives and shrink wrap differ.
    use: Use layout and conditional pin order only. No transfer of firmware, pin functions at ends or supply
      limits.
  next_check: Check rear legends, pitch and through continuity on actual unit.
components:
- item: Header
  marking: Right angle 4P centre, two unused outer positions
  quantity: 1
  status: unmatched
- item: Radio
  marking: Green castellated HC-06
  quantity: 1
  status: unmatched
- item: Controller
  marking: Large square IC
  quantity: 1
  status: unmatched
- item: Memory
  marking: Likely flash
  quantity: 1
  status: unmatched
- item: Crystal
  marking: Metal can
  quantity: 1
  status: unmatched
- item: Indicator
  marking: Pale chip
  quantity: 1
  status: unmatched
- item: Power ICs
  marking: Small black packages, likely regulation and switching
  quantity: 2
  status: unmatched
- item: Switch site
  marking: Unstuffed pair of internal component pads
  quantity: 1
  status: unmatched
photo_metrology:
  views:
  - image: Martyn Currey HC-05-HC-06-ZS-040-1600-1024x609.jpg rightmost HC-06 rear
    source: Same header arrangement as G2. Reflect X. Lower joints between empty rings. Exclude projecting
      pins and sleeve.
    option: HC-06
    face: rear
    straight_on: true
    bounds_px:
    - 795
    - 32
    - 981
    - 472
    error_px: 3
    points_px:
      J1.1:
      - 961
      - 451
      J1.2:
      - 931
      - 451
      J1.3:
      - 900
      - 450
      J1.4:
      - 870
      - 450
      J1.5:
      - 840
      - 450
      J1.6:
      - 810
      - 450
    axis: x
    pitch_points:
    - J1.2
    - J1.3
    - J1.4
    - J1.5
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin
    pitch_mm: 2.54
    basis: G2 fitted bent four-way, same gaps to end holes. Reference 91 px for three spaces and 151 px for
      five supports common row. 2 mm would reduce width to 12.26 mm, less than comparison radio width of 13
      mm.
    limits: Drawing only. Check revision, pitch, bent post length and both dimensions on sample.
breakout_pcb_width: 15.58
breakout_pcb_height: 36.84
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: Provisional Currey rightmost HC-06 carrier, 186 by 440 px on assumed 91 px per 7.62 mm.
  G2 bare rectangle with same antenna end, visually compatible header and switch placement. Exclude pin extension.
  Square corners and 1.6 thickness assumed.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Blue serial adapter carrying a green radio module with a printed antenna and four fitted right-angle
    pins.
  placement_assumption: Antenna above. Four male pins exit downward. Empty button site at right.
  matching_notes: Right-angle header candidate for pitch only. Outer two unfilled. No validated part number
    or firmware.
  unknowns: Check serial order, logic levels and supply before connection.
  switch_site: Unfitted internal component at right, not a fitted user control. G2 and Currey front show two
    lands. Front comparison at (723,375) and (723,429) on bounds (558,33)..(744,473), about (13.8,28.6) and
    (13.8,33.2) mm. No routing assumed. Keep meander clear at upper end.
interface:
  kind: mixed
  mask: Blue
  orientation: Antenna above. Four male pins exit downward. Empty button site at right.
  numbering: Local positions in physical order.
  row_order: Six sites left to right. Centre four fitted.
  placement: Antenna above. Four male pins exit downward. Empty button site at right.
  mounting_note: No separate mounts. End holes are part of header row.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check serial order, logic levels and supply before connection.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G2 and Currey HC-06 rear shared layout.
    face: front
    pad1_mm:
    - 1.68
    - 35.04
    pitch_mm: 2.54
    marker_mm: 1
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
    - E1
    - RXD
    - TXD
    - GND
    - VCC
    - E6
    label_edge: bottom
  pin_descriptions:
    E1: Open site, STATE on ref
    RXD: Likely UART receive
    TXD: Likely UART transmit
    GND: Likely ground
    VCC: Likely module supply
    E6: Open site, EN on ref
  survey:
  - - Radio
    - HC-06
  - - Interface
    - Serial
  - - Pin order
    - Conditional
  - - Switch
    - Unfitted
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Radio
    - charcoal
    - 7.78
    - 13.4
    - 0
    - 13.4
    - 26.7
    - 1
  - - Controller
    - charcoal
    - 9.2
    - 14.2
    - 1
    - 8.2
    - 8.2
    - 1.3
  - - Memory
    - charcoal
    - 9.3
    - 22.6
    - 1
    - 8
    - 6.3
    - 1.3
  - - Crystal
    - silver
    - 3.75
    - 11.9
    - 1
    - 2.5
    - 3.1
    - 0.9
  - - LED
    - ivory
    - 1.1
    - 29.2
    - 0
    - 1
    - 2
    - 0.75
  - - U1
    - charcoal
    - 5.98
    - 32.5
    - 0
    - 3
    - 1.6
    - 1
  - - U2
    - charcoal
    - 11.35
    - 32.5
    - 0
    - 2.2
    - 1.4
    - 1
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
| Header · Right angle 4P centre, two unused outer positions | unmatched |
| Radio · Green castellated HC-06 | unmatched |
| Controller · Large square IC | unmatched |
| Memory · Likely flash | unmatched |
| Crystal · Metal can | unmatched |
| Indicator · Pale chip | unmatched |
| Power ICs · Small black packages, likely regulation and switching | unmatched |
| Switch site · Unstuffed pair of internal component pads | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
