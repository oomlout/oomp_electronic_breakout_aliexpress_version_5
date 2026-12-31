<!-- oomp:readme:start -->
# PCA9555 16-channel I²C GPIO expander

AI-generated CAD images and instructions. Errors possible.

## Summary

PCA9555

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/gpio_expander/i2c/pca9555/16_channel/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012952698485.html)

## Details

[oom.lt/09c06a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_gpio_expander_i2c_pca9555_16_channel_green_pcb_aliexpress) · BIP39 **antenna addict napkin achieve** · MD5-6 `09C06A`

PCB outline · 32.5 × 23.5 mm<br>
[Part folder](./) · `electronic_breakout_interface_gpio_expander_i2c_pca9555_16_channel_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: gpio_expander
taxonomy_5: i2c
taxonomy_6: pca9555
taxonomy_7: 16_channel
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N238
webpage_aliexpress: https://www.aliexpress.com/item/1005012952698485.html
part_number_aliexpress: '1005012952698485'
sources:
  listing: https://www.aliexpress.com/item/1005012952698485.html
title: PCA9555 16-channel I²C GPIO expander
description: Green carrier with two fitted twelve-pin headers, address links and two banks of eight indicators.
variant: PCA9555
identity_evidence: Shop1105568004 Store. Changed TCA9555 to PCA9555. Selected G7 caption and enlarged U1 both
  read PCA9555. G2 and G4 show a matching carrier with yellow insulators and mirrored endpoint legends. Different
  chip and layout from the blue MCP23017 and PCF8574 assemblies.
listing_review:
  checked: '2026-12-29'
  item: '1005012952698485'
  store: Shop1105568004 Store
  selected_variant: PCA9555
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Back silkscreen G2 and G4 marks PCB Size 32.5×23.5, 800mil row spacing and I2C to GPIO. G7 shows square
    nINT and supply lands. No additional mounting holes visible.
  - Component side in landscape with U1 at left, J2 above J1. VDD is legible on the reverse. Port 1 runs in
    descending order and port 0 in ascending order from the address end.
  conflicts:
  - Seller title uses PCA9555A. Exact selected option and IC read PCA9555. Do not transfer the A suffix or
    TCA specifications.
open_questions:
- Verify carrier revision against shared back photos, end margins, pin pitch, drill sizes, thickness, link
  defaults and indicator wiring.
breakout_pcb_width: 32.5
breakout_pcb_height: 23.5
geometry_evidence: Shared rear 32.5 by 23.5 and 800 mil spacing. G7 solder feet check 11 intervals near 27.94.
  Slight raised solder parallax. Assume 1.6 thickness. No tolerance.
observed_interface:
  reference: G7 top face with U1 left, rows left to right. G2 and G4 for reverse legends.
  row_spacing_mm: 20.32
  J2: &id002
  - VDD
  - SDA
  - SCL
  - A0
  - P17
  - P16
  - P15
  - P14
  - P13
  - P12
  - P11
  - P10
  J1: &id001
  - nINT
  - A1
  - A2
  - P00
  - P01
  - P02
  - P03
  - P04
  - P05
  - P06
  - P07
  - GND
study_review:
  checked: '2026-12-31'
  option: PCA9555
  evidence:
  - Shop1105568004 Store changed TCA9555 to PCA9555. Selected G7 S85362ee8a91 PCA9555 on U1 and caption. G2
    S57db0e716b2 and G4 S47cec777a38 rear PCB size and 800mil, D2 and D4 repeats. Reject text suffix A. White
    1811 bars appear printed, verify on sample.
components:
- item: Header
  marking: Two twelve way rear strips
  quantity: 2
  status: unmatched
- item: Expander
  marking: PCA9555
  quantity: 1
  status: unmatched
- item: GPIO indicators
  marking: Two banks of eight
  quantity: 16
  status: unmatched
- item: Resistors
  marking: Chip array around indicators and address straps
  quantity: 1
  status: unmatched
- item: Capacitor
  marking: Near VDD
  quantity: 1
  status: unmatched
- item: Indicator
  marking: Near SDA
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Green carrier with two fitted twelve-pin headers, address links and two banks of eight indicators.
  placement_assumption: U1 left, J2 above J1. Posts underneath.
  matching_notes: Resistor links by A0 A1 A2. Verify factory straps and indicator polarity.
  unknowns: Check suffix, address straps and row offsets.
interface:
  kind: mixed
  mask: Green
  orientation: U1 left, J2 above J1. Posts underneath.
  numbering: Local positions in physical order.
  row_order: J1 lower then J2 upper. Both left to right.
  placement: U1 left, J2 above J1. Posts underneath.
  mounting_note: No separate mounts apparent.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check suffix, address straps and row offsets.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_12
    inventory_item: Header
    location_only: true
    location_basis: G7 solder feet and G2 rear legends
    face: rear
    pad1_mm:
    - 2.8
    - 21.82
    pitch_mm: 2.54
    marker_mm: 1.35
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
    - 11
    - 12
    signals: *id001
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_12
    inventory_item: Header
    location_only: true
    location_basis: G7 solder feet and G2 rear legends
    face: rear
    pad1_mm:
    - 2.8
    - 1.5
    pitch_mm: 2.54
    marker_mm: 1.35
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
    - 11
    - 12
    signals: *id002
    label_edge: top
  pin_descriptions:
    VDD: Supply input
    GND: Supply return
    SCL: I2C clock
    SDA: I2C data
    nINT: Active low interrupt
    A0: Address bit 0
    A1: Address bit 1
    A2: Address bit 2
    P00: Port 0 bit 0
    P01: Port 0 bit 1
    P02: Port 0 bit 2
    P03: Port 0 bit 3
    P04: Port 0 bit 4
    P05: Port 0 bit 5
    P06: Port 0 bit 6
    P07: Port 0 bit 7
    P10: Port 1 bit 0
    P11: Port 1 bit 1
    P12: Port 1 bit 2
    P13: Port 1 bit 3
    P14: Port 1 bit 4
    P15: Port 1 bit 5
    P16: Port 1 bit 6
    P17: Port 1 bit 7
  survey:
  - - Expander
    - PCA9555
  - - I2C
    - 16 GPIO
  - - Spacing
    - 800 mil
  - - Header
    - 2 x 12
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U1
    - charcoal
    - 12.5
    - 11.3
    - 0
    - 7.8
    - 4.6
    - 1.3
  - - C1
    - amber
    - 2.9
    - 4.9
    - 0
    - 1.4
    - 2.3
    - 1
  - - LED
    - ivory
    - 4.7
    - 6.4
    - 0
    - 1
    - 1.8
    - 0.7
  - - L00
    - ivory
    - 18.5
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L01
    - ivory
    - 20.36
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L02
    - ivory
    - 22.22
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L03
    - ivory
    - 24.08
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L04
    - ivory
    - 25.94
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L05
    - ivory
    - 27.8
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L06
    - ivory
    - 29.66
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L07
    - ivory
    - 31.520000000000003
    - 16.2
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L10
    - ivory
    - 18.5
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L11
    - ivory
    - 20.36
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L12
    - ivory
    - 22.22
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L13
    - ivory
    - 24.08
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L14
    - ivory
    - 25.94
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L15
    - ivory
    - 27.8
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L16
    - ivory
    - 29.66
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - L17
    - ivory
    - 31.520000000000003
    - 6.8
    - 0
    - 1.1
    - 1.8
    - 0.7
  - - R0
    - charcoal
    - 2.8
    - 10
    - 0
    - 1.6
    - 0.85
    - 0.5
  - - R1
    - charcoal
    - 2.8
    - 12.7
    - 0
    - 1.6
    - 0.85
    - 0.5
  - - R2
    - charcoal
    - 2.8
    - 15.5
    - 0
    - 1.6
    - 0.85
    - 0.5
photo_metrology:
  views:
  - image: G7 scaled 700
    source: Solder bases read near lower edges of joints. Rear size and upper span check.
    face: front
    option: PCA9555
    error_px: 5
    bounds_px: &id003
    - - 111
      - 318
    - - 405
      - 113
    - - 606
      - 248
    - - 306
      - 480
    plane:
      px: *id003
      mm:
      - - 0
        - 0
      - - 32.5
        - 0
      - - 32.5
        - 23.5
      - - 0
        - 23.5
      check_span_px:
      - - 145
        - 311
      - - 401
        - 129
      check_span_mm: 27.94
      max_error_mm: 0.65
    points_px:
      J1.1:
      - 318
      - 448
      J1.2:
      - 343
      - 428
      J1.3:
      - 368
      - 409
      J1.4:
      - 393
      - 390
      J1.5:
      - 417
      - 372
      J1.6:
      - 441
      - 352
      J1.7:
      - 464
      - 335
      J1.8:
      - 488
      - 317
      J1.9:
      - 511
      - 300
      J1.10:
      - 534
      - 281
      J1.11:
      - 556
      - 265
      J1.12:
      - 578
      - 248
      J2.1:
      - 145
      - 311
      J2.2:
      - 170
      - 292
      J2.3:
      - 195
      - 274
      J2.4:
      - 219
      - 258
      J2.5:
      - 244
      - 240
      J2.6:
      - 268
      - 223
      J2.7:
      - 291
      - 206
      J2.8:
      - 314
      - 190
      J2.9:
      - 336
      - 174
      J2.10:
      - 359
      - 158
      J2.11:
      - 381
      - 143
      J2.12:
      - 401
      - 129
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
| Header · Two twelve way rear strips | unmatched |
| Expander · PCA9555 | unmatched |
| GPIO indicators · Two banks of eight | unmatched |
| Resistors · Chip array around indicators and address straps | unmatched |
| Capacitor · Near VDD | unmatched |
| Indicator · Near SDA | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
