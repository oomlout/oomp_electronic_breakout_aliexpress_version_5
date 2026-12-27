<!-- oomp:readme:start -->
# MCP4725 I2C DAC breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs red PCB option

Contact relief markers only; sensor, passives and loose header omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/digital_to_analog/i2c/mcp4725/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008406382064.html)

## Details

[oom.lt/14549a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress) · BIP39 **begin pill pig oxygen** · MD5-6 `14549A`

PCB outline · 14.9 × 15.0 mm<br>
[Part folder](./) · `electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: digital_to_analog
taxonomy_5: i2c
taxonomy_6: mcp4725
taxonomy_7: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 75
webpage_aliexpress: https://www.aliexpress.com/item/1005008406382064.html
part_number_aliexpress: '1005008406382064'
sources:
  listing: https://www.aliexpress.com/item/1005008406382064.html
title: MCP4725 I2C DAC breakout
description: Compact red MCP4725 digital-to-analog converter board with six header
  pads.
variant: 1pcs red PCB option
identity_evidence: Seller title identifies MCP4725 I2C DAC; selected photo shows red
  board marked MCP4725, two mounting holes and six-pad header.
listing_review:
  checked: '2026-12-22'
  item: '1005008406382064'
  store: Shop1104301412 Store
  selected_variant: 1pcs
  source: Exact AliExpress listing in visible in-app browser and selected product
    image.
  observations:
  - Image labels include OUT, GND, SCL, SDA and VCC; verify full pad order and address
    setting.
  - Loose six-pin header is shown separately.
  - Straight-on selected photograph labels row OUT GND SCL SDA VCC GND; loose six-pin
    header is pictured.
  - Seller expanded description states 2.7-5.5 V supply and 12-bit resolution, and
    names two ground contacts.
  conflicts:
  - Seller description calls the DAC 12-channel in one sentence, while it describes
    a single signal OUT and 12-bit resolution elsewhere; do not infer 12 outputs.
open_questions:
- Measure PCB outline, hole and contact centres, pitch and copper on a sample; confirm
  chip marking and supply limits.
- Verify address jumper and pull-ups, and continuity of the two GND contacts.
breakout_pcb_width: 14.9
breakout_pcb_height: 15.0
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.5
mounting_holes:
- - -5.75
  - 6.0
- - 5.75
  - 6.0
geometry_evidence:
  estimate: Straight-on selected photo outline approximately x236..376 y177..317 pixels;
    contact centres x246..365 span 119 pixels over five intervals. Assuming 2.54 mm
    pitch gives 9.37 px/mm and an outline approximately 14.9 x 15.0 mm. Bore centres
    approximately x252/360 y191 yield x1.7/13.2 y1.5 mm, with 2.5 mm diameter estimated.
    Row centres x1.1..13.8 y13.9 mm.
  limits: Pitch, outline, hole centres and diameter are estimates from seller image
    and require physical measurement. PCB thickness 1.6 mm assumed. One-millimetre
    contact markers are illustrative, not verified copper or drills.
study_review:
  checked: '2026-12-23'
  option: 1pcs red board
  evidence:
  - Selected face and reverse images label OUT GND SCL SDA VCC GND; loose six-pin
    header and two holes are visible.
  - Photo geometry scaled assuming 2.54 mm contact pitch; seller gives 2.7-5.5 V.
  uncertainty: Measure outline, hole/contact positions and copper, confirm actual
    chip, voltage and continuity between both ground pads.
electronics:
  function: I2C digital-to-analog converter breakout with a single labelled output.
  placement_assumption: Component face up, contacts on lower edge, OUT left, second
    GND right.
  matching_notes: Loose header candidate; six independent location-only contacts with
    ground aliases until continuity is verified.
  unknowns: Actual IC marking, address and pull-up configuration, pad geometry and
    ground continuity need verification.
components:
- item: Solder lands
  quantity: 6
  marking: OUT GND SCL SDA VCC GND
  status: unmatched
- item: Loose six-pin header
  quantity: 1
  marking: 2.54 mm pitch assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
- item: DAC
  quantity: 1
  marking: MCP4725 per seller
  status: unmatched
- item: Passive components
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component face up; row at lower edge, OUT left, GND right.
  numbering: Independent contact locations; physical pad numbers unverified.
  row_order: OUT GND1 SCL SDA VCC GND2 left to right; both ground contacts printed
    GND.
  placement: Outline and hole centres photo-estimated using assumed header pitch.
  land_location_note: Six drawing-only locations; copper and drills unverified, header
    loose.
  mounting_note: Two photo-estimated bores; verify diameter and centres.
  model_note: Contact relief markers only; sensor, passives and loose header omitted.
  pinout_note: GND1 and GND2 are independent labels for physical locations; verify
    continuity and address settings.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.1
    - 13.9
    pads:
    - 1
    signals:
    - OUT
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 3.64
    - 13.9
    pads:
    - 1
    signals:
    - GND1
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 6.18
    - 13.9
    pads:
    - 1
    signals:
    - SCL
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 8.72
    - 13.9
    pads:
    - 1
    signals:
    - SDA
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 11.26
    - 13.9
    pads:
    - 1
    signals:
    - VCC
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 13.8
    - 13.9
    pads:
    - 1
    signals:
    - GND2
  pin_descriptions:
    OUT: Analog voltage output.
    GND1: First contact labelled GND; verify continuity with other GND.
    SCL: I2C clock.
    SDA: I2C data.
    VCC: Supply input; seller states 2.7-5.5 V.
    GND2: Second contact labelled GND; verify continuity with first GND.
  survey:
  - - Contacts
    - Six drawing-only locations
  - - Mounting
    - Two photo-estimated bores
  - - Outline
    - Photo estimate
  - - Supply
    - 2.7-5.5 V per seller
study_geometry:
  basis: Six illustrative contact relief markers; DAC, passives and loose header omitted.
  contact_relief_mm: 0.05
coordinate_system: Component face up; row at lower edge, OUT left, GND right. Contacts
  from upper left (+Y down); holes from board centre (+Y up), mm.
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
| Solder lands · OUT GND SCL SDA VCC GND | unmatched |
| [Loose six-pin header · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Candidate — unverified |
| DAC · MCP4725 per seller | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
