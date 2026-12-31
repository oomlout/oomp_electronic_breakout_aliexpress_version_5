<!-- oomp:readme:start -->
# AA124 Tiny RTC I2C carrier sold as DS1307

AI-generated CAD images and instructions. Errors possible.

## Summary

AA124

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/timekeeping/rtc/tiny_rtc/aa124/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013816690556.html)

## Details

[oom.lt/d515f2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress) · BIP39 **steak question march bridge** · MD5-6 `D515F2`

PCB outline · 27 × 28 mm<br>
[Part folder](./) · `electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: timekeeping
taxonomy_5: rtc
taxonomy_6: tiny_rtc
taxonomy_7: aa124
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N120
webpage_aliexpress: https://www.aliexpress.com/item/1005013816690556.html
part_number_aliexpress: '1005013816690556'
sources:
  listing: https://www.aliexpress.com/item/1005013816690556.html
title: AA124 Tiny RTC I2C carrier sold as DS1307
description: Blue Tiny RTC assembly with separate five- and seven-position rows, an empty U1 footprint and
  rear coin cell holder. Clock population unverified.
variant: AA124
identity_evidence: Qianrui AA124, Tiny RTC I2C modules silk, P1 and P2 and X1 by U2. Both header legends agree
  with TinyRTC V1.1 schematic. Distinct from DS3231, DS1302 and PCF8563 carriers.
listing_review:
  store: Qianrui Industrial Machinery Specialized Store Store
  observations:
  - G1 Sde613a2688d9 Tiny RTC front, two mounting holes and unpopulated U1. G3 Sc3d415aad4d rear holder and
    loose cell. Seller nominal 27 x 28 x 8.4 mm.
  conflicts:
  - Both chips appear marked 24C32N with identical codes. DS1307 fit uncertain. Generic KS5019 and motor driver
    attributes unrelated. CR2032 in title conflicts with possibility of a charging path.
  checked: '2026-12-31'
  item: '1005013816690556'
  selected_variant: AA124
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Identify U2 on actual board and verify D1, holder circuit and cell chemistry before any power or battery
  use.
study_review:
  checked: '2026-12-31'
  option: AA124
  evidence:
  - Qianrui AA124. G1 Tiny RTC I2C modules and X1. P1 seven, P2 five, U1 three empty holes with D outline on
    G3. Central two joints match holder. U2 and U3 both read 24C32N. Verify U2 independently before assuming
    any clock function.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005013816690556.html
  option: AA124
  question: Identify P1, P2 and optional U1 roles
  sources:
  - url: https://www.sigmaelectronica.net/manuals/TinyRTC%20V1.1%20sch.pdf
    status: partial
    match: TinyRTC V1.1 diagram has the same P1 and P2 counts and names, U1, U2 at crystal and U3. Resistor
      numbers and jumper layout differ.
    finding: U2 expected DS1307Z and U3 AT24C32. U1 DS18B20. Reference has charging path.
    use: Interpret legends and expected roles only. Do not assign exact circuit or IC.
  next_check: Trace actual holder, U1 and D1. Confirm U2 identity and fitted cell separately.
components:
- item: Header pads
  marking: P1 seven and P2 five
  quantity: 2
  status: unmatched
- item: U1 pads
  marking: Unfilled three-position temperature sensor
  quantity: 1
  status: unmatched
- item: Battery clip
  marking: Rear through joints
  quantity: 1
  status: unmatched
- item: U2
  marking: Apparent 24C32N, clock expected
  quantity: 1
  status: unmatched
- item: U3
  marking: Apparent 24C32N
  quantity: 1
  status: unmatched
- item: Crystal
  marking: X1 can
  quantity: 1
  status: unmatched
- item: Diode
  marking: D1 glass
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: C1 C2
  quantity: 2
  status: unmatched
- item: Resistors
  marking: Includes 332 and 201
  quantity: 1
  status: unmatched
breakout_pcb_width: 27
breakout_pcb_height: 28
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -11.2
  - -11.64
- - 11.17
  - -11.52
geometry_evidence: Seller 27 by 28. G1 bores about 72 px at 21.4 px/mm. About 55 px pitch. Use nominal 2.54
  centred over each span allowing minor image stretch. G3 checks row order. Assume thickness 1.6.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.4
electronics:
  function: Blue Tiny RTC assembly with separate five- and seven-position rows, an empty U1 footprint and rear
    coin cell holder. Clock population unverified.
  placement_assumption: Tiny RTC readable and mounting holes below.
  matching_notes: Allow rear holder around 13.5,14 occupying about 17 by 27. Check depth.
  unknowns: Verify U2, holder circuit and cell type before use.
interface:
  kind: mixed
  mask: Blue
  orientation: Tiny RTC readable and mounting holes below.
  numbering: Local positions in physical order.
  row_order: P1 then P2, U1 and holder downwards.
  placement: Tiny RTC readable and mounting holes below.
  mounting_note: Two bores close to edges. Confirm washer and holder clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify U2, holder circuit and cell type before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_7
    inventory_item: Header pads
    location_only: true
    location_basis: G1 P1 square at BAT
    face: front
    pad1_mm:
    - 25.81
    - 5.06
    pitch_mm: 2.54
    marker_mm: 1.22
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    signals:
    - SQ
    - DS
    - SCL
    - SDA
    - VCC
    - GND
    - BAT
    label_edge: right
  - ref: J2
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header pads
    location_only: true
    location_basis: G1 P2 square at GND
    face: front
    pad1_mm:
    - 0.95
    - 9.08
    pitch_mm: 2.54
    marker_mm: 1.22
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - DS2
    - SCL2
    - SDA2
    - VCC2
    - GND2
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: U1 pads
    location_only: true
    location_basis: G1 and G3 rear outline. Outer polarity unknown.
    face: rear
    pad1_mm:
    - 3.02
    - 1.02
    pitch_mm: 2.54
    marker_mm: 1.15
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - U1A
    - DQ
    - U1C
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Battery clip
    location_only: true
    location_basis: Central G1 pads. G3 holder.
    face: rear
    pad1_mm:
    - 13.44
    - 2.7
    pitch_mm: 20.4
    marker_mm: 1.45
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - BT1
    - BT2
    label_edge: bottom
  pin_descriptions:
    SQ: Square wave candidate
    DS: Sensor data
    SCL: Clock
    SDA: Data
    VCC: Supply
    GND: Return
    BAT: Backup node, verify
    DS2: Sensor data P2
    SCL2: Clock P2
    SDA2: Data P2
    VCC2: Supply P2
    GND2: Return P2
    U1A: Top rail, verify
    DQ: Likely one-wire data
    U1C: Bottom rail, verify
    BT1: Upper holder joint
    BT2: Lower holder joint
  survey:
  - - PCB
    - Tiny RTC
  - - Option
    - AA124
  - - U1
    - Unpopulated
  - - Clock
    - Check U2
  pin_names:
    DS2: DS
    SCL2: SCL
    SDA2: SDA
    VCC2: VCC
    GND2: GND
  guide_layout: indexed_rows
  single_table: true
  key_columns: 1
  key_wrap: 8
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U2
    - charcoal
    - 7.72
    - 19.86
    - 0
    - 5.14
    - 4.2
    - 1.65
  - - U3
    - charcoal
    - 18.3
    - 19.86
    - 0
    - 5.14
    - 4.2
    - 1.65
  - - X1
    - silver
    - 9.28
    - 5.92
    - 0
    - 3
    - 8
    - 3
  - - D1
    - amber
    - 18.13
    - 5.95
    - 0
    - 3.9
    - 1.2
    - 1.25
  - - C1
    - amber
    - 11.79
    - 19.19
    - 0
    - 1.25
    - 2
    - 0.8
  - - C2
    - amber
    - 14.16
    - 19.19
    - 0
    - 1.25
    - 2
    - 0.8
photo_metrology:
  views:
  - image: G1 native 800
    source: AA124 front, 27 by 28 nominal.
    option: AA124
    face: front
    straight_on: true
    bounds_px:
    - 111
    - 101
    - 689
    - 700
    error_px: 5
    points_px:
      H1:
      - 160
      - 649
      H2:
      - 639
      - 647
      J1.1:
      - 663
      - 206
      J1.2:
      - 663
      - 261
      J1.3:
      - 663
      - 317
      J1.4:
      - 663
      - 372
      J1.5:
      - 663
      - 427
      J1.6:
      - 663
      - 483
      J1.7:
      - 663
      - 539
      J2.1:
      - 130
      - 295
      J2.2:
      - 130
      - 350
      J2.3:
      - 130
      - 406
      J2.4:
      - 130
      - 461
      J2.5:
      - 130
      - 517
      J3.1:
      - 176
      - 123
      J3.2:
      - 176
      - 178
      J3.3:
      - 176
      - 233
      J4.1:
      - 398
      - 159
      J4.2:
      - 400
      - 595
    size_mm:
    - 27
    - 28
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
| Header pads · P1 seven and P2 five | unmatched |
| U1 pads · Unfilled three-position temperature sensor | unmatched |
| Battery clip · Rear through joints | unmatched |
| U2 · Apparent 24C32N, clock expected | unmatched |
| U3 · Apparent 24C32N | unmatched |
| Crystal · X1 can | unmatched |
| Diode · D1 glass | unmatched |
| Capacitors · C1 C2 | unmatched |
| Resistors · Includes 332 and 201 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
