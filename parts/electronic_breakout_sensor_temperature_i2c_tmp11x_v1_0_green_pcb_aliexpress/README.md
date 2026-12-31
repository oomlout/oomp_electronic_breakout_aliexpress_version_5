<!-- oomp:readme:start -->
# TMP11X V1.0 temperature probe carrier sold as TMP117

AI-generated CAD images and instructions. Errors possible.

## Summary

TMP117

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/temperature/i2c/tmp11x_v1_0/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013683687449.html)

## Details

[oom.lt/f99230](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_i2c_tmp11x_v1_0_green_pcb_aliexpress) · BIP39 **wet muscle begin fragile** · MD5-6 `F99230`

PCB outline · 13 × 32.196 mm<br>
[Part folder](./) · `electronic_breakout_sensor_temperature_i2c_tmp11x_v1_0_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: temperature
taxonomy_5: i2c
taxonomy_6: tmp11x_v1_0
taxonomy_7: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N241
webpage_aliexpress: https://www.aliexpress.com/item/1005013683687449.html
part_number_aliexpress: '1005013683687449'
sources:
  listing: https://www.aliexpress.com/item/1005013683687449.html
title: TMP11X V1.0 temperature probe carrier sold as TMP117
description: Green I2C probe with a narrow sensor tongue and a five-pin right-angle header. Selected TMP117
  package identity unconfirmed.
variant: TMP117
identity_evidence: Enjoying Goods Store TMP117 choice has a small rectangular tip device on a TMP11X V1.0 probe.
  G3 labelled back and dimensioned PCB drawing match the head, angled header and vias. No other probe here
  shares the design.
listing_review:
  store: Enjoying Goods Store
  observations:
  - G6 S3150896f97b selected front shows TMP11X V1.0. G3 S353f81aad5b back reads SDA SCL ALT GND VDD. Description
    drawing shows stepped profile with chamfered tip.
  conflicts:
  - Seller offers TMP117 and TMP119. Small device on TMP117 photo does not look like specified TMP117AIDRVR.
    Preserve seller choice and use visible PCB identifier only. Stated 40 mm includes bent pins.
  checked: '2026-12-31'
  item: '1005013683687449'
  selected_variant: TMP117
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Check device ID, thermal accuracy, address options and pin levels. Confirm pin extension.
study_review:
  checked: '2026-12-31'
  option: TMP117
  evidence:
  - Enjoying Goods Store TMP117 selected. G6 small dark rectangle near chamfer on TMP11X V1.0. G3 rear SDA
    SCL ALT GND VDD read left to right with pins above, mirrored to front. Seller drawing shows five contacts
    and 11 mm head.
  - Prior check of TI product pages https://www.ti.com/product/TMP117 and https://www.ti.com/product/TMP119
    left DRV versus YBG unresolved. Sensor envelope follows G6 only. No accuracy claim.
components:
- item: Header
  marking: Yellow right-angle five pins
  quantity: 1
  status: unmatched
- item: Temperature sensor
  marking: Unmarked rectangular tip IC
  quantity: 1
  status: unmatched
- item: Tip capacitor
  marking: Ceramic
  quantity: 1
  status: unmatched
- item: Indicator candidate
  marking: White LED shape
  quantity: 1
  status: unmatched
- item: Passives
  marking: Resistor arrays, jumpers and capacitors
  quantity: 1
  status: unmatched
breakout_pcb_width: 13
breakout_pcb_height: 32.196
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: Seller drawing native 1004 by 1001, width 13, length 32.196, centred stem 5.126, 11 mm head
  and pitch 2.54. Approximate 1 mm tip chamfers, 1.85 setback. Ignore seller decimal precision for fit. Assume
  thickness 1.6.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Green I2C probe with a narrow sensor tongue and a five-pin right-angle header. Selected TMP117
    package identity unconfirmed.
  placement_assumption: Sensor facing viewer. Pins project above, probe tip below.
  matching_notes: Five bent pins. Approximate projection 8 mm per assembly size. Verify insulator and shoulder.
  unknowns: Verify package, address straps and ALT function.
interface:
  kind: mixed
  mask: Green
  orientation: Sensor facing viewer. Pins project above, probe tip below.
  numbering: Local positions in physical order.
  row_order: Across top from VDD.
  placement: Sensor facing viewer. Pins project above, probe tip below.
  mounting_note: Small circles are vias. No free mount seen.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify package, address straps and ALT function.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: Seller drawing centres and G3 rear labels
    face: front
    pad1_mm:
    - 1.42
    - 1.85
    pitch_mm: 2.54
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VDD
    - GND
    - ALT
    - SCL
    - SDA
    label_edge: top
  pin_descriptions:
    VDD: Sensor supply
    GND: Common return
    ALT: Alert line
    SCL: I2C clock
    SDA: I2C data
  survey:
  - - Board
    - TMP11X V1.0
  - - Option
    - TMP117
  - - Bus
    - I2C
  - - Device ID
    - Unverified
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Tip
    - charcoal
    - 6.5
    - 29.4
    - 0
    - 1.1
    - 1.52
    - 0.55
  - - Cap
    - amber
    - 6.5
    - 25.6
    - 0
    - 1.7
    - 0.9
    - 0.9
  - - LED
    - ivory
    - 1.23
    - 4.9
    - 0
    - 1.4
    - 1.6
    - 0.95
  - - Passives
    - charcoal
    - 7.5
    - 5
    - 0
    - 9.7
    - 2.35
    - 0.7
breakout_outline:
  outer:
  - - 0
    - 0
  - - 13
    - 0
  - - 13
    - 11
  - - 9.063
    - 11
  - - 9.063
    - 31.196
  - - 8.063
    - 32.196
  - - 4.937
    - 32.196
  - - 3.937
    - 31.196
  - - 3.937
    - 11
  - - 0
    - 11
photo_metrology:
  views:
  - image: Seller PCB drawing a0ab69f233b3f4ae.jpeg 1004 by 1001
    source: Dimensioned description image. G3 reverse confirms spacing and key.
    option: TMP117
    face: front
    straight_on: true
    bounds_px:
    - 362
    - 152
    - 638
    - 834
    error_px: 4
    points_px:
      J1.1:
      - 395
      - 191
      J1.2:
      - 449
      - 191
      J1.3:
      - 503
      - 191
      J1.4:
      - 556
      - 191
      J1.5:
      - 610
      - 191
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
    size_mm:
    - 13
    - 32.196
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
| Header · Yellow right-angle five pins | unmatched |
| Temperature sensor · Unmarked rectangular tip IC | unmatched |
| Tip capacitor · Ceramic | unmatched |
| Indicator candidate · White LED shape | unmatched |
| Passives · Resistor arrays, jumpers and capacitors | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
