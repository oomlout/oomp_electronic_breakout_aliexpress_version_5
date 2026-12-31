<!-- oomp:readme:start -->
# CN3065 Solar Charger V1.0

AI-generated CAD images and instructions. Errors possible.

## Summary

Single CN3065 Solar LiPo Charger

Micro USB is listed in inventory but its contacts and outline are not modelled. Contact positions are estimates, not footprints.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_charger/lithium/solar/cn3065/micro_usb/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013139397007.html)

## Details

[oom.lt/b141dc](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_charger_lithium_solar_cn3065_micro_usb_blue_pcb_aliexpress) · BIP39 **rally auction air person** · MD5-6 `B141DC`

PCB outline · 39.8 × 20 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_charger_lithium_solar_cn3065_micro_usb_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_charger
taxonomy_5: lithium
taxonomy_6: solar
taxonomy_7: cn3065
taxonomy_8: micro_usb
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N053
webpage_aliexpress: https://www.aliexpress.com/item/1005013139397007.html
part_number_aliexpress: '1005013139397007'
sources:
  listing: https://www.aliexpress.com/item/1005013139397007.html
title: CN3065 Solar Charger V1.0
description: Blue single-cell solar charging board with Micro-USB, three two-pin sockets and two pairs
  of solder pads.
variant: Single CN3065 Solar LiPo Charger
identity_evidence: Single module. Description photos 1–2 read Solar Charger v1.0 and TB:IOTMCU. SOLAR,
  SYS OUT and BATT IN connectors distinguish this from the TP4056 USB-C board.
listing_review:
  checked: '2026-12-29'
  item: '1005013139397007'
  store: Estardyn Flagship Store
  selected_variant: Single CN3065 Solar LiPo Charger
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller claims CN3065, 4.4–6 V solar input, 500 mA maximum charging and PH2.0 connectors. OK and CH
    indicator legends and two SS14 markings visible. No dedicated mounting holes apparent.
  conflicts:
  - U1 short top mark does not independently identify the IC. MPPT wording and short-circuit protection
    remain seller claims.
breakout_pcb_width: 39.8
breakout_pcb_height: 20
geometry_evidence: Gallery 2 back view gives 39.8 × 20 mm. Long side horizontal. Tolerance unknown. Thickness
  and square corners are illustrative; connector positions and 2 mm pitch estimated from listing image
  and should be checked.
observed_interface:
  reference: Panel 1 components up, USB at upper left. Socket order top to bottom as printed, pads left
    to right.
  lower_left: SOLAR + -
  upper_right: SYS OUT - +
  lower_right: BATT IN - +
  bottom_pads: + - | - +
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sc1864e48ac744cf0a4e9657452563b06f.pdf
  status: Unverified listing link.
open_questions:
- Check IC marking and charge network, connector pitch, pin-one numbering, pad functions, USB tabs and
  projection. Verify manual revision.
study_review:
  checked: '2026-12-29'
  option: Single CN3065 Solar LiPo Charger
  evidence: Live Estardyn listing shows blue Solar Charger v1.0, Micro USB, SOLAR, SYS OUT, BATT IN and
    two pairs of pads. The photographed panel states 4.4–6 V input and 1S 3.7 V battery.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side up, Micro USB upper left; X right, Y down.
electronics:
  function: Solar and USB single-cell lithium charger and system output.
  matching_notes: Seller identifies CN3065 and 500 mA maximum; chip top marking not independently confirmed.
  unknowns: Charge regulation, current, protection and system output behaviour require checking.
components:
- item: Micro USB connector
  quantity: 1
  marking: USB
  status: unmatched
- item: Two-pin sockets
  quantity: 3
  marking: SOLAR, SYS OUT, BATT IN
  status: unmatched
- item: Solder contacts
  quantity: 4
  marking: Two pad pairs
  status: unmatched
- item: Charger IC
  quantity: 1
  marking: CN3065 per seller
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: USB upper left, battery lower right.
  numbering: Socket contacts top to bottom; auxiliary pads left to right.
  row_order: Solar, system, battery, auxiliary pads.
  placement: Approximate connector locations only.
  mounting_note: No dedicated mounting holes apparent in seller pictures.
  model_note: Micro USB is listed in inventory but its contacts and outline are not modelled. Contact
    positions are estimates, not footprints.
  pinout_note: Verify polarity on actual unit, auxiliary pad connections and output behaviour before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Two-pin sockets
    location_only: true
    location_basis: Estimated from seller photograph; confirm centres, pitch, pad roles and socket part.
    face: front
    pad1_mm:
    - 5
    - 12
    pitch_mm: 2
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - SOLAR_P
    - SOLAR_N
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Two-pin sockets
    location_only: true
    location_basis: Estimated from seller photograph; confirm centres, pitch, pad roles and socket part.
    face: front
    pad1_mm:
    - 35
    - 5
    pitch_mm: 2
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - SYS_N
    - SYS_P
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Two-pin sockets
    location_only: true
    location_basis: Estimated from seller photograph; confirm centres, pitch, pad roles and socket part.
    face: front
    pad1_mm:
    - 35
    - 13
    pitch_mm: 2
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
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Solder contacts
    location_only: true
    location_basis: Estimated from seller photograph; confirm centres, pitch, pad roles and socket part.
    face: front
    pad1_mm:
    - 17
    - 18
    pitch_mm: 2
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - PAD1
    - PAD2
    - PAD3
    - PAD4
    label_edge: bottom
  pin_names:
    SOLAR_P: SOLAR +
    SOLAR_N: SOLAR -
    SYS_N: SYS -
    SYS_P: SYS +
    BAT_N: BATT -
    BAT_P: BATT +
    PAD1: PAD1
    PAD2: PAD2
    PAD3: PAD3
    PAD4: PAD4
  pin_descriptions:
    SOLAR_P: Solar input positive per silkscreen.
    SOLAR_N: Solar input negative per silkscreen.
    SYS_N: System output negative per silkscreen.
    SYS_P: System output positive per silkscreen; verify load sharing.
    BAT_N: Battery negative per silkscreen.
    BAT_P: Single-cell lithium battery positive per silkscreen.
    PAD1: Auxiliary pad, connection unverified.
    PAD2: Auxiliary pad, connection unverified.
    PAD3: Auxiliary pad, connection unverified.
    PAD4: Auxiliary pad, connection unverified.
  survey:
  - - Input
    - Solar 4.4–6 V or Micro USB
  - - Battery
    - 1S lithium
  - - Sockets
    - Three two-pin
  - - Pads
    - Connections unverified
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
| Micro USB connector · USB | unmatched |
| Two-pin sockets · SOLAR, SYS OUT, BATT IN | unmatched |
| Solder contacts · Two pad pairs | unmatched |
| Charger IC · CN3065 per seller | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
