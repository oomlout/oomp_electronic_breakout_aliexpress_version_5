<!-- oomp:readme:start -->
# ADS1115 HW-198 I2C ADC carrier, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue HW-198 board from ADS1115 module option with a loose straight header.

Ten illustrated contact locations are not copper or drill geometry; loose header and small passive parts omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/adc/i2c/ads1115/hw_198/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007729494779.html)

## Details

[oom.lt/4b252b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress) · BIP39 **enroll citizen stool photo** · MD5-6 `4B252B`

PCB outline · 17.9 × 28.2 mm<br>
[Part folder](./) · `electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: adc
taxonomy_5: i2c
taxonomy_6: ads1115
taxonomy_7: hw_198
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 29
webpage_aliexpress: https://www.aliexpress.com/item/1005007729494779.html
part_number_aliexpress: '1005007729494779'
sources:
  listing: https://www.aliexpress.com/item/1005007729494779.html
title: ADS1115 HW-198 I2C ADC carrier, blue PCB
description: Four-channel ADC breakout with a single straight header row and two mounting
  holes.
variant: Blue HW-198 board from ADS1115 module option with a loose straight header.
identity_evidence: Selected ADS1115 module option shows the blue HW-198 carrier, single
  row of labelled pins and separate straight header.
breakout_pcb_width: 17.9
breakout_pcb_height: 28.2
geometry_evidence:
  seller: Selected option image claims 17.9 mm wide by 28.2 mm tall.
  estimate: Dimensioned photograph shows ten equally spaced contacts along the left
    and two right-side mounting holes. Using the stated outline, estimate contacts
    x=2.6, y=2.67 through 25.53 on an assumed 2.54 mm pitch; right hole centers x=15.1,
    y=3.0 and 25.2; hole diameter about 3.0 mm. Actual edge locations and drilling
    need measurement.
  assumptions: Board 1.6 mm thick and corners square assumed. Contact circles 1.5
    mm diameter are graphical location markers, not measured copper or drill sizes.
listing_review:
  checked: '2026-12-22'
  item: '1005007729494779'
  store: HONGWEIWEI Factory Store
  selected_variant: ADS1115 module
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Blue carrier has two mounting holes and a single row of ten labelled pads with
    a loose straight header.
  - Seller selected image labels HW-198 and dimensions 28.2 by 17.9 mm.
  - Gallery legends show VDD, GND, SCL, SDA, ADDR, ALRT and A0 through A3; seller
    claims ADS1115 and I2C operation.
  - Purple carrier is a different listing option and is excluded.
  conflicts: []
open_questions:
- Verify board dimensions, mounting-hole centres, header pitch and installed height.
- Confirm actual converter marking and pin order and electrical limits on the physical
  selected carrier.
- Confirm whether header arrives loose and clearances for wired analog inputs.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.0
mounting_holes:
- - 6.15
  - 11.1
- - 6.15
  - -11.1
coordinate_system: Component face up, row at left, VDD uppermost. Hole coordinates
  from board centre (+Y up); contacts and bodies from upper left (+Y down), millimetres.
study_review:
  checked: '2026-12-23'
  option: ADS1115 module
  evidence:
  - Selected blue HW-198 option image states 28.2 x 17.9 mm and shows loose header.
  - Component-side image labels the ten left-hand contacts top to bottom VDD GND SCL
    SDA ADDR ALRT A0 A1 A2 A3; two mounting holes are on the right.
  - Seller claims 16-bit ADS1115, four analog inputs and I2C. The chip marking and
    electrical limits require verification.
  uncertainty: Check the outline, mounting holes, exact positions and dimensions of
    each contact, header pitch, fitted part marking and analog voltage limits on the
    actual board.
electronics:
  function: I2C four-channel analog-to-digital converter breakout.
  placement_assumption: Blue component face up, VDD contact upper left, mounting holes
    at right.
  matching_notes: Loose ten-pin 2.54 mm header is a candidate accessory, not a fitted
    connector. Contact copper and drill sizes cannot be established from the photo.
  unknowns: Actual chip marking, individual solder land and drill geometry, and all
    operating limits require verification.
components:
- item: Solder lands
  quantity: 10
  marking: VDD GND SCL SDA ADDR ALRT A0 A1 A2 A3
  status: unmatched
- item: Loose ten-pin header accessory
  quantity: 1
  marking: Straight male header
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_10_pin
- item: ADC
  quantity: 1
  marking: ADS1115 per seller
  status: unmatched
- item: Passive components
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up; contact row at left, VDD uppermost.
  numbering: Ten independent contact drawings numbered from top to bottom; physical
    pad numbers not established.
  row_order: VDD GND SCL SDA ADDR ALRT A0 A1 A2 A3
  placement: Seller outline with approximate photo-estimated contacts and hole centers;
    2.54 mm pitch assumed.
  land_location_note: 'Ten drawing-only locations: contact centers estimated from
    seller photo; copper extents and drills unverified. Loose header is not installed.'
  model_note: Ten illustrated contact locations are not copper or drill geometry;
    loose header and small passive parts omitted.
  pinout_note: Confirm physical locations, contact construction, pitch and signal
    legends on specimen.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 2.67
    pads:
    - 1
    signals:
    - VDD
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 5.21
    pads:
    - 1
    signals:
    - GND
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 7.75
    pads:
    - 1
    signals:
    - SCL
    label_edge: left
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 10.29
    pads:
    - 1
    signals:
    - SDA
    label_edge: left
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 12.83
    pads:
    - 1
    signals:
    - ADDR
    label_edge: left
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 15.37
    pads:
    - 1
    signals:
    - ALRT
    label_edge: left
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 17.91
    pads:
    - 1
    signals:
    - A0
    label_edge: left
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 20.45
    pads:
    - 1
    signals:
    - A1
    label_edge: left
  - ref: J9
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 22.99
    pads:
    - 1
    signals:
    - A2
    label_edge: left
  - ref: J10
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.6
    - 25.53
    pads:
    - 1
    signals:
    - A3
    label_edge: left
  pin_descriptions:
    VDD: Power input; seller claims 2.0 to 5.5 V.
    GND: Power return.
    SCL: I2C clock.
    SDA: I2C data.
    ADDR: Address select input.
    ALRT: Alert/comparator output, per marking.
    A0: Analog input 0.
    A1: Analog input 1.
    A2: Analog input 2.
    A3: Analog input 3.
  survey:
  - - Contacts
    - Ten drawing-only locations
  - - Header
    - Loose accessory, not fitted
  - - Mounting
    - Two holes, estimated
  - - Outline
    - Seller 17.9 x 28.2 mm
study_geometry:
  basis: ADC body simplified to a photo-estimated clearance box; loose header and
    small passives omitted. Contact reliefs are illustrative markers, not physical
    copper.
  contact_relief_mm: 0.05
  boxes:
  - - ADC
    - charcoal
    - 10
    - 21
    - 0
    - 3.5
    - 3.5
    - 1.2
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
| Solder lands · VDD GND SCL SDA ADDR ALRT A0 A1 A2 A3 | unmatched |
| [Loose ten-pin header accessory · Straight male header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Candidate — unverified |
| ADC · ADS1115 per seller | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
