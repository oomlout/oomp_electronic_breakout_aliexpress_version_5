<!-- oomp:readme:start -->
# DRV8871 single H-bridge motor driver

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS

Terminal contacts shown as locations only; two separate loose blocks in supplied kit.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/driver/drv8871/single_bridge/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010191916956.html)

## Details

[oom.lt/32e9c2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_drv8871_single_bridge_black_pcb_aliexpress) · BIP39 **cream evoke match voice** · MD5-6 `32E9C2`

PCB outline · 21.7 × 25.2 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_driver_drv8871_single_bridge_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: driver
taxonomy_7: drv8871
taxonomy_8: single_bridge
taxonomy_9: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N077
webpage_aliexpress: https://www.aliexpress.com/item/1005010191916956.html
part_number_aliexpress: '1005010191916956'
sources:
  listing: https://www.aliexpress.com/item/1005010191916956.html
title: DRV8871 single H-bridge motor driver
description: Black brushed motor controller supplied with two loose two-pole screw blocks and a four-pin
  header.
variant: 1PCS
identity_evidence: 1PCS in galleries 3 and 9. DRV8871 silk, TI 8871 marking, MOTOR and POWER terminal
  groups, two holes and four control pads. Distinct from existing high-current drivers and stepper carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005010191916956'
  store: Electronic Components Global Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller panel 3 shows reverse net names. Panel 6 indicates 10 mm product height. Component markings
    include 303 and 47 50V. Seller specifies 2.54 mm interface pitch.
  conflicts:
  - Generic TQFP field conflicts with the eight visible leads. Seller advertises no external resistor
    but gallery 4 references a current-setting resistor and 2 A default. Ratings not verified.
breakout_pcb_width: 21.7
breakout_pcb_height: 25.2
geometry_evidence: Panel 6, motor and power terminals at top. Tolerance not stated. PCB thickness and
  square corners are illustrative. Terminal 5.08 mm pitch and row positions estimated; control pitch 2.54
  mm per seller.
observed_interface:
  reference: Gallery 3 and 4 plus panel 3 reverse reflected into component view, left to right.
  top: OUT2 OUT1 VM GND
  bottom: IN2 IN1 VM GND
  signals:
    OUT2: Motor output 2
    OUT1: Motor output 1
    VM: Motor supply
    GND: Supply return
    IN2: Control input 2
    IN1: Control input 1
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S9900c59800834355b7057d6e8d0900eer.pdf
  status: Unverified listing link.
open_questions:
- Confirm current-limit network, repeated VM and ground continuity, terminal pitch, mounting and control
  drill dimensions, assembled height and manual.
study_review:
  checked: '2026-12-29'
  option: 1PCS
  evidence: Live Electronic Components Global 1PCS option shows black DRV8871 carrier with two loose green
    terminal blocks and four-pin header. One customer reports VM and GND terminal-to-header continuity;
    not independently checked.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, motor and power terminals above, four control contacts below; X right
  and Y down.
electronics:
  function: Single brushed DC motor H-bridge driver.
  matching_notes: DRV8871 silk and TI 8871 marking; seller current and voltage claims not independently
    established.
  unknowns: Current limit, thermal performance, repeated VM/GND continuity and rated operating conditions.
components:
- item: Motor and power terminal contacts
  quantity: 4
  marking: OUT2 OUT1 VM GND
  status: unmatched
- item: Control header contacts
  quantity: 4
  marking: IN2 IN1 VM GND
  status: unmatched
- item: Motor driver IC
  quantity: 1
  marking: '8871'
  status: unmatched
- item: Capacitor
  quantity: 1
  marking: 47 50V
  status: unmatched
- item: Terminal blocks
  quantity: 2
  marking: Two-pole green, supplied loose
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Power and motor terminals top, control header bottom.
  numbering: Both rows left to right.
  row_order: Terminal contacts, control header.
  placement: Approximate location markers.
  mounting_note: Two bottom holes visible; diameters and centres unmeasured and omitted.
  model_note: Terminal contacts shown as locations only; two separate loose blocks in supplied kit.
  pinout_note: One customer reports VM and GND are shared between terminal and header. Verify continuity
    and wiring before powering.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Motor and power terminal contacts
    location_only: true
    location_basis: Position estimated from selected photograph; terminal pitch provisional, header 2.54
      mm per seller.
    face: front
    pad1_mm:
    - 3.2
    - 2.5
    pitch_mm: 5.08
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - OUT2
    - OUT1
    - VM_T
    - GND_T
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Control header contacts
    location_only: true
    location_basis: Position estimated from selected photograph; terminal pitch provisional, header 2.54
      mm per seller.
    face: front
    pad1_mm:
    - 7.04
    - 23.5
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - IN2
    - IN1
    - VM_H
    - GND_H
    label_edge: bottom
  pin_names:
    OUT2: OUT2
    OUT1: OUT1
    VM_T: VM
    GND_T: GND
    IN2: IN2
    IN1: IN1
    VM_H: VM
    GND_H: GND
  pin_descriptions:
    OUT2: Motor output 2.
    OUT1: Motor output 1.
    VM_T: Motor supply terminal; verify polarity and rating.
    GND_T: Motor supply ground terminal.
    IN2: Control input 2.
    IN1: Control input 1.
    VM_H: VM-labelled header contact; customer reports common with terminal VM, verify.
    GND_H: GND-labelled header contact; customer reports common with terminal GND, verify.
  survey:
  - - Driver
    - DRV8871 single bridge
  - - Power
    - VM and GND
  - - Control
    - IN1 and IN2
  - - Assembly
    - Terminals supplied loose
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
| Motor and power terminal contacts · OUT2 OUT1 VM GND | unmatched |
| Control header contacts · IN2 IN1 VM GND | unmatched |
| Motor driver IC · 8871 | unmatched |
| Capacitor · 47 50V | unmatched |
| Terminal blocks · Two-pole green, supplied loose | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
