<!-- oomp:readme:start -->
# MPR121 V12 capacitive touch controller

AI-generated CAD images and instructions. Errors possible.

## Summary

MPR121 Breakout V12 black PCB

Markers illustrative; chip, loose headers and passive components omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/touch/capacitive/controller/mpr121/v12/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/32821362153.html)

## Details

[oom.lt/2bf551](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress) · BIP39 **cloud pride jar diesel** · MD5-6 `2BF551`

PCB outline · 30 × 20 mm<br>
[Part folder](./) · `electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: touch
taxonomy_5: capacitive
taxonomy_6: controller
taxonomy_7: mpr121
taxonomy_8: v12
taxonomy_9: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 68
webpage_aliexpress: https://www.aliexpress.com/item/32821362153.html
part_number_aliexpress: '32821362153'
sources:
  listing: https://www.aliexpress.com/item/32821362153.html
title: MPR121 V12 capacitive touch controller
description: Black I2C capacitive touch controller with twelve electrode connections.
variant: MPR121 Breakout V12 black PCB
identity_evidence: Seller title identifies MPR121 Breakout V12; image shows black
  board with electrode pads numbered 0 through 11 along one edge and a separate interface
  row.
listing_review:
  checked: '2026-12-22'
  item: '32821362153'
  store: WAVGAT Official Store
  selected_variant: Sole pictured black board
  source: Exact AliExpress listing in visible in-app browser and product image.
  observations:
  - Twelve electrode connections form a long row, while power and I2C interface pads
    are grouped on the opposite side.
  - Loose header strips are shown; sensor chip and board supply need physical confirmation.
  - Expanded description gives 30 x 20 mm, unregulated 2.5-3.6 V board supply, default
    address 0x5A and default-closed jumpers.
  - Gallery photo labels the long edge electrodes 0 through 11 and the other edge
    GND ADD SDA SCL IRQ 3.3V; headers are shown loose, and no dedicated mounting holes
    are visible.
  conflicts:
  - Listing specification and AI overview say 1.71-2.75 V; expanded description states
    unmodified board requires 2.5-3.6 V and cannot use the lower-voltage mode. Confirm
    actual circuit on specimen.
open_questions:
- Verify board supply range and conflict between specification and expanded description,
  chip marking and jumper wiring.
- Measure PCB and two contact rows, pitch and drills; verify absence of mounting holes
  on a sample.
breakout_pcb_width: 30
breakout_pcb_height: 20
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
geometry_evidence:
  seller_dimensions: Seller description states 3 cm x 2 cm for the module.
  estimate: Seller photo shows twelve contacts along one long edge, six opposite,
    no mounting holes and loose headers. Assuming 2.54 mm pitch, centre the 12-contact
    row on the 30 mm edge (x1.03..28.97) and estimate its y at 18.8 mm. Six-contact
    row is image-estimated x8.65..21.35, y1.4 mm.
  limits: No image is exactly normal to the PCB; all contact positions and pitch are
    provisional image-based estimates. PCB thickness 1.6 mm is assumed; 1 mm location
    markers are illustrative, not copper or drill measurements.
study_review:
  checked: '2026-12-23'
  option: MPR121 V12 black PCB
  evidence:
  - Seller states 30 x 20 mm and labels twelve electrode contacts and six interface
    contacts in photo.
  - Seller says no regulator, 2.5-3.6 V, default address 0x5A, and four closed jumpers;
    specification field conflicts.
  uncertainty: Verify footprint geometry, two row positions, supply, jumper wiring
    and IC marking on specimen.
electronics:
  function: Twelve-electrode capacitive touch controller with I2C interface.
  placement_assumption: Labelled face up, electrodes along lower edge ascending left
    to right; interface along upper edge GND to 3.3V left to right.
  matching_notes: Headers shown loose; all 18 contact locations drawn individually
    without copper or drill assumptions.
  unknowns: Check chip identity, voltage, jumper wiring and contact dimensions on
    sample.
components:
- item: Solder lands
  quantity: 18
  marking: E0-E11; GND ADD SDA SCL IRQ 3.3V
  status: unmatched
- item: Loose 12-pin header
  quantity: 1
  marking: 2.54 mm pitch assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_12_pin
- item: Loose 6-pin header
  quantity: 1
  marking: 2.54 mm pitch assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
- item: Capacitive touch controller
  quantity: 1
  marking: MPR121 per seller
  status: unmatched
- item: Passive components and jumper traces
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Labelled face up; interface row above, electrode row below.
  numbering: Independent locations, numbering used only by this guide.
  row_order: Upper GND ADD SDA SCL IRQ 3V3; lower E0 through E11, left to right.
  placement: Seller dimensions, assumed pitch and image-estimated rows.
  land_location_note: Eighteen drawing-only locations; copper and drills unverified
    and headers loose.
  mounting_note: No dedicated mounting holes visible in seller photos.
  model_note: Markers illustrative; chip, loose headers and passive components omitted.
  pinout_note: Check supply range, jumpers and actual contact positions on sample.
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
    - 8.65
    - 1.4
    pads:
    - 1
    signals:
    - GND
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
    - 11.19
    - 1.4
    pads:
    - 1
    signals:
    - ADD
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
    - 13.73
    - 1.4
    pads:
    - 1
    signals:
    - SDA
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
    - 16.27
    - 1.4
    pads:
    - 1
    signals:
    - SCL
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
    - 18.81
    - 1.4
    pads:
    - 1
    signals:
    - IRQ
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
    - 21.35
    - 1.4
    pads:
    - 1
    signals:
    - 3V3
  - ref: J7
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
    - 1.03
    - 18.8
    pads:
    - 1
    signals:
    - E0
  - ref: J8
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
    - 3.57
    - 18.8
    pads:
    - 1
    signals:
    - E1
  - ref: J9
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
    - 6.11
    - 18.8
    pads:
    - 1
    signals:
    - E2
  - ref: J10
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
    - 8.65
    - 18.8
    pads:
    - 1
    signals:
    - E3
  - ref: J11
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
    - 11.19
    - 18.8
    pads:
    - 1
    signals:
    - E4
  - ref: J12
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
    - 13.73
    - 18.8
    pads:
    - 1
    signals:
    - E5
  - ref: J13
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
    - 16.27
    - 18.8
    pads:
    - 1
    signals:
    - E6
  - ref: J14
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
    - 18.81
    - 18.8
    pads:
    - 1
    signals:
    - E7
  - ref: J15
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
    - 21.35
    - 18.8
    pads:
    - 1
    signals:
    - E8
  - ref: J16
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
    - 23.89
    - 18.8
    pads:
    - 1
    signals:
    - E9
  - ref: J17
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
    - 26.43
    - 18.8
    pads:
    - 1
    signals:
    - E10
  - ref: J18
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
    - 28.97
    - 18.8
    pads:
    - 1
    signals:
    - E11
  pin_descriptions:
    GND: Power and logic return.
    ADD: I2C address selection; seller says default tied to ground.
    SDA: I2C data.
    SCL: I2C clock.
    IRQ: Interrupt output.
    3V3: Supply input; seller says 2.5-3.6 V unregulated, verify on sample.
    E0: Capacitive electrode 0; selected image label 0.
    E1: Capacitive electrode 1; selected image label 1.
    E2: Capacitive electrode 2; selected image label 2.
    E3: Capacitive electrode 3; selected image label 3.
    E4: Capacitive electrode 4; selected image label 4.
    E5: Capacitive electrode 5; selected image label 5.
    E6: Capacitive electrode 6; selected image label 6.
    E7: Capacitive electrode 7; selected image label 7.
    E8: Capacitive electrode 8; selected image label 8.
    E9: Capacitive electrode 9; selected image label 9.
    E10: Capacitive electrode 10; selected image label 10.
    E11: Capacitive electrode 11; selected image label 11.
  survey:
  - - Contacts
    - 18 drawing-only locations
  - - Mounting
    - No mounting holes visible
  - - Outline
    - Seller 30 x 20 mm
  - - Supply
    - 2.5-3.6 V per description
study_geometry:
  basis: Eighteen illustrative contact relief markers; IC, passives and loose headers
    omitted.
  contact_relief_mm: 0.05
coordinate_system: Labelled face up; interface row above, electrode row below. Contacts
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
| Solder lands · E0-E11; GND ADD SDA SCL IRQ 3.3V | unmatched |
| [Loose 12-pin header · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Candidate — unverified |
| [Loose 6-pin header · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Candidate — unverified |
| Capacitive touch controller · MPR121 per seller | unmatched |
| Passive components and jumper traces | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
