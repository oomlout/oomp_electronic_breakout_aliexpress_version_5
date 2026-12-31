<!-- oomp:readme:start -->
# DS1302 three-wire clock module

AI-generated CAD images and instructions. Errors possible.

## Summary

1pc DS1302

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/timekeeping/rtc/ds1302/mh_real_time_clock_modules_2/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006627321251.html)

## Details

[oom.lt/0f5ef3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_timekeeping_rtc_ds1302_mh_real_time_clock_modules_2_green_pcb_aliexpress) · BIP39 **aunt wasp sister bitter** · MD5-6 `0F5EF3`

PCB outline · 43 × 23 mm<br>
[Part folder](./) · `electronic_breakout_interface_timekeeping_rtc_ds1302_mh_real_time_clock_modules_2_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: timekeeping
taxonomy_5: rtc
taxonomy_6: ds1302
taxonomy_7: mh_real_time_clock_modules_2
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N224
webpage_aliexpress: https://www.aliexpress.com/item/1005006627321251.html
part_number_aliexpress: '1005006627321251'
sources:
  listing: https://www.aliexpress.com/item/1005006627321251.html
title: DS1302 three-wire clock module
description: Green MH-Real-Time Clock Modules - 2 carrier with an eight-pin socket, backup cell holder and
  single five-pin row.
variant: 1pc DS1302
identity_evidence: 1pc DS1302 read back. G7 explicitly identifies the rectangular green board. G2 and D2 show
  the rear. Exclude blue Tiny RTC DS1307 and multipacks. Unlike DS3231 and HW-689 this has CLK DAT RST.
listing_review:
  checked: '2026-12-29'
  item: '1005006627321251'
  store: TENSTAR ROBOT Store
  selected_variant: 1pc DS1302
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G7 shows empty holder at right, horizontal crystal, four bores and socketed eight-lead device. Seller describes
    a three-wire interface.
  - G6 in-hand image has same MH legend. Title says without battery.
  conflicts:
  - G7 and G9 arrows give approximately 43 by 23 mm. Prose gives 42 by 24 by 12 mm maximum and mentions CR2032.
    Prefer option arrows pending measurement. DS1307 I2C text is for another design.
open_questions:
- Check PCB size against bore and header spans, holder clearance, exact chip and battery circuitry.
breakout_pcb_width: 43
breakout_pcb_height: 23
hole_diameter_mm: 3.1
geometry_evidence: G7 selected arrows preferred. 390 by 204 px. Prose 42 by 24, four 3.1 bores agree with 28
  px. G2 lower green rear confirms offsets. 114 px over four gaps at 491 wide suggests 2.50 pitch. Corners
  about 18 px. Assume 1.6 thickness.
observed_interface:
  reference: G7 component side, left header from top
  row:
  - VCC
  - GND
  - CLK
  - DAT
  - RST
study_review:
  checked: '2026-12-31'
  option: 1pc DS1302
  evidence:
  - TENSTAR ROBOT Store 1pc DS1302 selected G7 Se554d63647c. MH-Real-Time Clock Modules - 2. G2 Hd59a01002ee
    lower rear only. D2 Hc4cd1ba8fb8. Description socket DIP8, CLK DAT RST and crystal. Ignore SMD regulator
    fields and separate Tiny RTC section.
components:
- item: Header
  marking: Straight five fitted
  quantity: 1
  status: unmatched
- item: Clock
  marking: DS1302 per seller
  quantity: 1
  status: unmatched
- item: Socket
  marking: DIP8
  quantity: 1
  status: unmatched
- item: Crystal
  marking: Horizontal can
  quantity: 1
  status: unmatched
- item: Holder
  marking: Empty coin cell clip
  quantity: 1
  status: unmatched
corner_radius_mm: 2
thickness_mm: 1.6
mounting_holes:
- - -19.1
  - 9
- - 19.0
  - 9
- - -19.1
  - -9
- - 19
  - -9
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Green MH-Real-Time Clock Modules - 2 carrier with an eight-pin socket, backup cell holder and single
    five-pin row.
  placement_assumption: Holder right. VCC upper left. Posts on front.
  matching_notes: Three wire clock. Fitted J1 x from rear joints. 12 mm claimed overall.
  unknowns: Check holder, charge path and exact IC before use.
interface:
  kind: mixed
  mask: Green
  orientation: Holder right. VCC upper left. Posts on front.
  numbering: Local positions in physical order.
  row_order: Left bank down from VCC.
  placement: Holder right. VCC upper left. Posts on front.
  mounting_note: Four corner mounts. Check holder and standoff clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check holder, charge path and exact IC before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G2 lower rear solder row, G7 front text
    face: front
    pad1_mm:
    - 1.04
    - 6.42
    pitch_mm: 2.54
    marker_mm: 1.25
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC
    - GND
    - CLK
    - DAT
    - RST
    label_edge: left
  pin_descriptions:
    VCC: Supply input
    GND: Common return
    CLK: Serial clock input
    DAT: Two way serial data
    RST: Clock chip enable
  survey:
  - - Clock
    - DS1302
  - - Package
    - Socketed DIP
  - - Bus
    - Three wire
  - - Cell
    - Not included
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Socket
    - charcoal
    - 11.9
    - 11.5
    - 0
    - 10
    - 10.5
    - 4.5
  - - Clock
    - charcoal
    - 11.9
    - 11.5
    - 4.5
    - 6.3
    - 10
    - 4
  - - Crystal
    - silver
    - 15.5
    - 2.3
    - 0
    - 7.7
    - 2.3
    - 2.3
  - - Clip
    - silver
    - 31
    - 11.5
    - 3
    - 19
    - 3
    - 1
  cylinders:
  - - Holder
    - charcoal
    - 29
    - 11.5
    - 0
    - 11.1
    - 3
photo_metrology:
  views:
  - image: G2 scaled 650 wide
    source: Lower green PCB only. Reflect X. G7 arrows.
    option: 1pc DS1302
    face: rear
    straight_on: true
    bounds_px:
    - 83
    - 365
    - 574
    - 621
    error_px: 4
    points_px:
      H1:
      - 547
      - 391
      H2:
      - 112
      - 392
      H3:
      - 548
      - 594
      H4:
      - 112
      - 594
      J1.1:
      - 562
      - 433
      J1.2:
      - 562
      - 463
      J1.3:
      - 562
      - 491
      J1.4:
      - 562
      - 520
      J1.5:
      - 562
      - 549
    size_mm:
    - 43
    - 23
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
| Header · Straight five fitted | unmatched |
| Clock · DS1302 per seller | unmatched |
| Socket · DIP8 | unmatched |
| Crystal · Horizontal can | unmatched |
| Holder · Empty coin cell clip | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
