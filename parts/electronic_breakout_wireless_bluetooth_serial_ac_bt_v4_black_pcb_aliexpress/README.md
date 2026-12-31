<!-- oomp:readme:start -->
# AC-BT-V4 Bluetooth serial carrier sold as HM-10

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/bluetooth/serial/ac_bt_v4/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008852247588.html)

## Details

[oom.lt/4e25a9](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_bluetooth_serial_ac_bt_v4_black_pcb_aliexpress) · BIP39 **evolve coil draw under** · MD5-6 `4E25A9`

PCB outline · 36.03 × 15.94 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_wireless_bluetooth_serial_ac_bt_v4_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: bluetooth
taxonomy_5: serial
taxonomy_6: ac_bt_v4
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N010
webpage_aliexpress: https://www.aliexpress.com/item/1005008852247588.html
part_number_aliexpress: '1005008852247588'
sources:
  listing: https://www.aliexpress.com/item/1005008852247588.html
title: AC-BT-V4 Bluetooth serial carrier sold as HM-10
description: Black six-pin AC-BT-V4 carrier with a blue antenna module and no visible push button.
variant: Single pictured module
identity_evidence: Super Electric modules Market single HM-10 item. AC-BT-V4 AIO Module and STATE to BRK reverse
  match SunFounder HM-10 carrier images on page 1. HC-05 has a button and HC-06 four pins. Firmware and exact
  radio untested.
listing_review:
  store: Super Electric modules Market
  observations:
  - G2 Sc9487a78d41e rear reads STATE VCC GND TXD RXD BRK. G3 Sa4464d53c169 shows six bent pins, sleeved assembly
    and a blue printed antenna. Carrier appears black.
  - Observed full gallery images saved under web_aliexpress/recovery_photos. SunFounder guide resolves the
    carrier naming conflict.
  conflicts:
  - Generic magnetic sensor specifications and no usable description photographs. No chip code or firmware
    verification.
  checked: '2026-12-31'
  item: '1005008852247588'
  selected_variant: Single pictured module
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Check installed module, firmware, logic levels, sleeve and pitch before use.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Super Electric modules Market HM-10 Bluetooth 4.0 single item. Rear Sc9487a78d41e AC-BT-V4 and six labels.
    Front Sa4464d53c169 six pins with sleeved blue radio, meander and central QFN. Generic seller sections
    excluded. Radio package unreadable.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005008852247588.html
  option: Single pictured module
  question: Identify AC-BT-V4 and get normal solder view
  sources:
  - url: https://images-na.ssl-images-amazon.com/images/I/A1A-DbGVPqL.pdf
    status: matched
    match: SunFounder Bluetooth 4.0 HM-10 Master Slave Module page 1 matches reverse name, AIO label, QR placement,
      STATE to BRK, six right angle pins and blue radio. Minor passives may differ.
    finding: Front 732 x 250 and rear 752 x 278. Printed 27 x 13 appears to describe radio only. Reference
      identifies CC2541, STATE and BRK.
    use: Use reference carrier as provisional size and pin guide only. No firmware claim.
  next_check: Measure black PCB and confirm fitted IC and firmware.
components:
- item: Header
  marking: Six bent pins
  quantity: 1
  status: unmatched
- item: Radio module
  marking: Blue castellated assembly
  quantity: 1
  status: unmatched
- item: Radio
  marking: CC2541 candidate only
  quantity: 1
  status: unmatched
- item: Regulator
  marking: Three lead package
  quantity: 1
  status: unmatched
- item: LED
  marking: SYS area
  quantity: 1
  status: unmatched
- item: Crystal
  marking: Metal can
  quantity: 1
  status: unmatched
- item: Sleeve
  marking: Clear wrap
  quantity: 1
  status: unmatched
breakout_pcb_width: 36.03
breakout_pcb_height: 15.94
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: SunFounder p1 paired carrier images, rear span 186 px over five pitch intervals. Exclude
  antenna projection about 6.7 mm and pin ends about 6.5. Front rotated 180 to put header left. Carrier edge
  reading allows sleeve blur and slight skew. Assume thickness 1.6. No tolerance.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Black six-pin AC-BT-V4 carrier with a blue antenna module and no visible push button.
  placement_assumption: Header exits left, radio above, antenna to right.
  matching_notes: Treat fitted radio as one assembly. Candidate bent header, unknown pin length. No HC-05 button.
  unknowns: Check spacing, firmware and signal levels.
interface:
  kind: mixed
  mask: Black
  orientation: Header exits left, radio above, antenna to right.
  numbering: Local positions in physical order.
  row_order: Top to bottom from STATE.
  placement: Header exits left, radio above, antenna to right.
  mounting_note: No visible free mounts.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check spacing, firmware and signal levels.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: AC-BT-V4 normal rear joints and primary rear legends
    face: front
    pad1_mm:
    - 1.53
    - 1.36
    pitch_mm: 2.54
    marker_mm: 1.38
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - STATE
    - VCC
    - GND
    - TXD
    - RXD
    - BRK
    label_edge: left
  pin_descriptions:
    STATE: Status indication
    VCC: Supply input
    GND: Supply return
    TXD: Serial transmit
    RXD: Serial receive
    BRK: Likely disconnect
  survey:
  - - Carrier
    - AC-BT-V4
  - - Label
    - AIO Module
  - - Serial
    - Six pins
  - - Pitch
    - Assumed 2.54
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Radio PCB
    - blue
    - 29
    - 8
    - 0.1
    - 27.8
    - 13
    - 0.9
  - - Radio
    - charcoal
    - 24
    - 8.5
    - 1
    - 6.8
    - 6.8
    - 1.1
  - - Crystal
    - silver
    - 31.5
    - 12.2
    - 1
    - 3.3
    - 2.8
    - 1
  - - Reg
    - charcoal
    - 9.2
    - 4
    - 0
    - 3
    - 1.65
    - 1
  - - LED
    - ivory
    - 11.2
    - 12.6
    - 0
    - 1.2
    - 2
    - 0.85
photo_metrology:
  views:
  - image: SunFounder p1 Back 752 by 278
    source: AC-BT-V4 solder row, outer black carrier. Approximate boundaries within sleeve. Reflect X.
    option: Single pictured module
    face: rear
    straight_on: true
    error_px: 4.5
    points_px:
      J1.1:
      - 624
      - 35
      J1.2:
      - 624
      - 71
      J1.3:
      - 624
      - 110
      J1.4:
      - 624
      - 146
      J1.5:
      - 624
      - 184
      J1.6:
      - 624
      - 221
    corners_px:
    - - 121
      - 24
    - - 646
      - 15
    - - 647
      - 250
    - - 117
      - 256
    axis: y
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
    - J1.5
    - J1.6
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
    pitch_mm: 2.54
    basis: Six bent header positions. 2.54 candidate gives about 27 by 13 mm for the radio module. 2 mm gives
      a smaller 21 by 10 assembly inconsistent with the reference.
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
| Header · Six bent pins | unmatched |
| Radio module · Blue castellated assembly | unmatched |
| Radio · CC2541 candidate only | unmatched |
| Regulator · Three lead package | unmatched |
| LED · SYS area | unmatched |
| Crystal · Metal can | unmatched |
| Sleeve · Clear wrap | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
