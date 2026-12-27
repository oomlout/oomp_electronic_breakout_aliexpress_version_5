<!-- oomp:readme:start -->
# TB6612FNG dual motor driver carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

TB6612FNG option, red PCB

Sixteen thin markers indicate locations only, not copper or drilling; loose headers and small passives omitted. Driver envelope approximate.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/driver/tb6612fng/dual_channel/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009106533265.html)

## Details

[oom.lt/f26974](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress) · BIP39 **venue entry chief surface** · MD5-6 `F26974`

PCB outline · 20.32 × 20.32 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: driver
taxonomy_7: tb6612fng
taxonomy_8: dual_channel
taxonomy_9: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 54
webpage_aliexpress: https://www.aliexpress.com/item/1005009106533265.html
part_number_aliexpress: '1005009106533265'
sources:
  listing: https://www.aliexpress.com/item/1005009106533265.html
title: TB6612FNG dual motor driver carrier
description: Red dual DC motor driver carrier with two parallel header rows.
variant: TB6612FNG option, red PCB
identity_evidence: Selected TB6612FNG option is distinct from DRV8833; image shows
  red PCB labelled TB6612FNG and two loose header strips.
listing_review:
  checked: '2026-12-22'
  item: '1005009106533265'
  store: Realpoy Module Wholesale Store
  selected_variant: TB6612FNG
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Carrier has a row of pads along each long edge, with headers shown separately.
  - Product photographs also show a different DRV8833 variant; retain the selected
    TB6612FNG identity.
  conflicts: []
open_questions:
- Compare both header orders with the SparkFun carrier, verify driver chip marking,
  PCB dimensions, electrical limits and header pitch.
- Confirm mirrored row order, PCB and individual contact geometry and all GND continuity
  on the selected carrier.
breakout_pcb_width: 20.32
breakout_pcb_height: 20.32
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, TB6612FNG text along bottom; motor-output row
  left, control row right. Contact coordinates from upper left, +Y down, mm.
geometry_evidence:
  seller: Expanded TB6612 section states 0.8 x 0.8 inch board and two 0.1 inch pitch
    header rows; nominal 20.32 x 20.32 mm.
  estimate: Two rows of eight contacts at opposite edges in selected front and reverse
    images. On assumed 2.54 mm pitch the row span is 17.78 mm; centred along a 20.32
    mm board gives end centres y 1.27 and 19.05 mm. Row x 1.27 and 19.05 mm are approximate
    from angled photographs.
  limits: Actual PCB outline, contact centres, copper extents and drills are not measured.
    Markers 1.2 mm diameter only indicate locations. Square corners and 1.6 mm thickness
    assumed; sample needed.
study_review:
  checked: '2026-12-23'
  option: TB6612FNG, red
  evidence:
  - Selected option image shows red TB6612FNG board and separate header strips. Reverse
    photograph reads VM VCC GND A1 A2 B2 B1 GND and PWMA AIN2 AIN1 STBY BIN1 BIN2
    PWMB GND on the two rows, in their shown top-to-bottom directions.
  - Rear mirrored once to the component view places VM row on left and PWMA row on
    right, with text at bottom.
  - Seller TB6612 description states 0.8 inch square and 0.1 inch row pitch. Other
    dimensions in DRV8833 section apply to a different option.
  uncertainty: Confirm mirrored orientation, actual PCB and contact geometry, connectivity
    of the three GND-labelled contacts, fitted chip and operating limits.
electronics:
  function: Dual DC motor driver breakout with two rows of eight exposed contact locations
    and loose header strips.
  placement_assumption: Component side up, board text at bottom, motor-output row
    left.
  matching_notes: Loose 2.54 mm eight-position headers are candidate accessories,
    not installed. No copper footprint or drill size can be established from the angled
    photographs.
  unknowns: Verify device marking, exact solder lands, continuity of grounds and electrical
    ratings on the physical board.
components:
- item: Solder lands
  quantity: 16
  marking: Two rows of eight; reverse legends
  status: unmatched
- item: Loose eight-pin header strips
  quantity: 2
  marking: 0.1 inch pitch per seller
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
- item: Motor driver IC
  quantity: 1
  marking: TB6612FNG per seller
  status: unmatched
- item: Capacitors and other passives
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component side up, TB6612FNG text along bottom; motor output row at
    left.
  numbering: Each displayed contact is independently numbered; physical pad numbering
    not established.
  row_order: Left VM VCC GND A1 A2 B2 B1 GND; right PWMA AIN2 AIN1 STBY BIN1 BIN2
    PWMB GND, top to bottom.
  placement: Seller 20.32 mm square and 2.54 mm pitch; positions estimated and centred.
  land_location_note: Sixteen drawing-only locations; photo does not establish copper
    dimensions, drill or header installation.
  mounting_note: No separate mounting bores visible.
  model_note: Sixteen thin markers indicate locations only, not copper or drilling;
    loose headers and small passives omitted. Driver envelope approximate.
  pinout_note: Verify orientation and all contact geometry; identically marked GND
    contacts kept independent.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 1.27
    pads:
    - 1
    signals:
    - VM
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 3.81
    pads:
    - 1
    signals:
    - VCC
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 6.35
    pads:
    - 1
    signals:
    - GND_L1
    label_edge: left
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 8.89
    pads:
    - 1
    signals:
    - A1
    label_edge: left
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 11.43
    pads:
    - 1
    signals:
    - A2
    label_edge: left
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 13.97
    pads:
    - 1
    signals:
    - B2
    label_edge: left
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 16.51
    pads:
    - 1
    signals:
    - B1
    label_edge: left
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.27
    - 19.05
    pads:
    - 1
    signals:
    - GND_L2
    label_edge: left
  - ref: J9
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 1.27
    pads:
    - 1
    signals:
    - PWMA
    label_edge: right
  - ref: J10
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 3.81
    pads:
    - 1
    signals:
    - AIN2
    label_edge: right
  - ref: J11
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 6.35
    pads:
    - 1
    signals:
    - AIN1
    label_edge: right
  - ref: J12
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 8.89
    pads:
    - 1
    signals:
    - STBY
    label_edge: right
  - ref: J13
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 11.43
    pads:
    - 1
    signals:
    - BIN1
    label_edge: right
  - ref: J14
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 13.97
    pads:
    - 1
    signals:
    - BIN2
    label_edge: right
  - ref: J15
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 16.51
    pads:
    - 1
    signals:
    - PWMB
    label_edge: right
  - ref: J16
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 19.05
    - 19.05
    pads:
    - 1
    signals:
    - GND_R
    label_edge: right
  pin_descriptions:
    VM: Motor supply input; verify limits.
    VCC: Logic supply input; verify limits.
    GND_L1: Ground-marked contact near VCC; continuity unverified.
    A1: Motor A output 1 per board legend.
    A2: Motor A output 2 per board legend.
    B2: Motor B output 2 per board legend.
    B1: Motor B output 1 per board legend.
    GND_L2: Ground-marked contact at end of motor row; continuity unverified.
    PWMA: Motor A PWM control input.
    AIN2: Motor A control input 2.
    AIN1: Motor A control input 1.
    STBY: Standby control; seller says pull high to enable.
    BIN1: Motor B control input 1.
    BIN2: Motor B control input 2.
    PWMB: Motor B PWM control input.
    GND_R: Ground-marked contact on control row; continuity unverified.
  survey:
  - - Contacts
    - Sixteen drawing-only locations
  - - Headers
    - Two loose 8-pin strips
  - - PCB
    - Seller 0.8 inch square
  - - Grounds
    - Continuity unverified
  pin_names:
    GND_L1: GND
    GND_L2: GND
    GND_R: GND
study_geometry:
  basis: Approximate driver clearance box; 16 contact relief markers are illustrative
    and not physical copper. Capacitors and loose headers omitted.
  contact_relief_mm: 0.05
  boxes:
  - - Driver
    - charcoal
    - 10.16
    - 10.16
    - 0
    - 6
    - 6
    - 1.5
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
| Solder lands · Two rows of eight; reverse legends | unmatched |
| [Loose eight-pin header strips · 0.1 inch pitch per seller](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Motor driver IC · TB6612FNG per seller | unmatched |
| Capacitors and other passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
