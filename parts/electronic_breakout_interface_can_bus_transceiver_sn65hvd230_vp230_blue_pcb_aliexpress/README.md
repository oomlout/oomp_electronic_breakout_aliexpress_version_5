<!-- oomp:readme:start -->
# SN65HVD230 CAN transceiver

AI-generated CAD images and instructions. Errors possible.

## Summary

Single SN65HVD230 CAN transceiver

Listing only. Board dimensions, pin assignments and component matches are still open.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/can_bus/transceiver/sn65hvd230/vp230/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012588695876.html)

## Details

[oom.lt/7ffb4c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_can_bus_transceiver_sn65hvd230_vp230_blue_pcb_aliexpress) · BIP39 **lend surprise deny coconut** · MD5-6 `7FFB4C`

PCB outline · 23.24 × 8.7 mm<br>
[Part folder](./) · `electronic_breakout_interface_can_bus_transceiver_sn65hvd230_vp230_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: can_bus
taxonomy_5: transceiver
taxonomy_6: sn65hvd230
taxonomy_7: vp230
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N043
webpage_aliexpress: https://www.aliexpress.com/item/1005012588695876.html
part_number_aliexpress: '1005012588695876'
sources:
  listing: https://www.aliexpress.com/item/1005012588695876.html
title: SN65HVD230 CAN transceiver
description: Blue CAN transceiver breakout with a right-angle logic header, two upright bus pins and a
  two-position screw terminal.
variant: Single SN65HVD230 CAN transceiver
identity_evidence: Single item. Gallery 2 shows VP230 and plain CAN reverse legend. Four host contacts
  and one eight-lead IC distinguish it from the SPI MCP2515 controller module.
listing_review:
  checked: '2026-12-29'
  item: '1005012588695876'
  store: EGBO Store
  selected_variant: Single SN65HVD230 CAN transceiver
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 2 has a 121 resistor and no separate mounting holes. Gallery 3 quotes 4 g. Gallery 4 confirms
    bent header and vertical yellow pins.
  conflicts:
  - Gallery 6 adds 120R text and gallery 7 has a boxed CAN mark and 000 legend. Keep these alternative
    views separate from the plain CAN reverse. The height dimension may include the overhanging terminal.
breakout_pcb_width: 23.24
geometry_evidence:
  registration: Gallery 3 dimension arrows with host left and screw terminal right. Width 23.24 mm excludes
    protruding host pins. Height 10.24 mm appears to extend below PCB to terminal and cannot yet define
    board height. No tolerance.
  estimate: 23.24 mm seller overall width is used as a provisional PCB width. Short edge estimated at
    8.7 mm using the rear image aspect ratio with host at left. Contact positions and pitch estimated
    from the same view, without confirmed connector models. Actual board edge, terminal overhang, thickness
    and drill sizes require verification. Thickness 1.6 mm and square corners are illustrative.
observed_interface:
  reference: Gallery 2 component side, screw terminal at right.
  left_top_down: 3.3V GND RX TX
  right_top_down: CANH CANL
open_questions:
- Establish board-only short edge and tolerance, terminal pitch, yellow pair connectivity, termination
  network and host signal direction.
study_review:
  checked: '2026-12-29'
  option: Single SN65HVD230 CAN transceiver
  evidence: Live EGBO listing shows the single blue VP230 board, right-angle host header, yellow upright
    pair and blue two-position terminal. The front image labels host pins 3.3V GND RX TX and bus contacts
    CANH CANL.
breakout_pcb_height: 8.7
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, host header left and terminal right; +X right and +Y down.
electronics:
  function: CAN bus transceiver breakout, without a CAN controller.
  placement_assumption: Right angle host header, upright yellow pins and terminal present.
  matching_notes: Listing identifies SN65HVD230 and photographs VP230 marking and 121 resistor.
  unknowns: Terminal pitch, termination circuitry, yellow-pin continuity and actual supply limits unverified.
components:
- item: Host contacts
  quantity: 4
  marking: 3.3V GND RX TX
  status: unmatched
- item: Terminal contacts
  quantity: 2
  marking: CANH CANL
  status: unmatched
- item: Yellow pin pair
  quantity: 2
  marking: Yellow upright contacts
  status: unmatched
- item: Transceiver
  quantity: 1
  marking: VP230
  status: unmatched
- item: Resistor
  quantity: 1
  marking: '121'
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Host header left, terminal right, component side.
  numbering: Each row top to bottom.
  row_order: Host, terminal, yellow pair.
  placement: Location markers only.
  mounting_note: No separate mounting holes observed.
  model_note: Provisional outline and contact locations. No fitted footprint, electrical connection or
    drill sizes established.
  pinout_note: Confirm yellow pins, CAN termination and contact pitch before wiring or fabrication.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Host contacts
    location_only: true
    location_basis: Estimated from selected listing photograph and provisional outline; verify actual
      centre positions and pitch.
    face: front
    pad1_mm:
    - 1.2
    - 1.3
    pitch_mm: 2.0
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - V33
    - GND
    - RX
    - TX
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Terminal contacts
    location_only: true
    location_basis: Estimated from selected listing photograph and provisional outline; verify actual
      centre positions and pitch.
    face: front
    pad1_mm:
    - 20.7
    - 2.4
    pitch_mm: 4.1
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - CANH
    - CANL
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Yellow pin pair
    location_only: true
    location_basis: Estimated from selected listing photograph and provisional outline; verify actual
      centre positions and pitch.
    face: front
    pad1_mm:
    - 15.0
    - 3.3
    pitch_mm: 2.0
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - Y1
    - Y2
    label_edge: bottom
  pin_names:
    V33: 3.3V
    GND: GND
    RX: RX
    TX: TX
    CANH: CANH
    CANL: CANL
    Y1: Y1
    Y2: Y2
  pin_descriptions:
    V33: 3.3 V supply label; verify voltage range.
    GND: Ground return label.
    RX: Receive label; confirm host direction.
    TX: Transmit label; confirm host direction.
    CANH: CAN high label; verify terminal position.
    CANL: CAN low label; verify terminal position.
    Y1: Upper yellow pin; continuity unverified.
    Y2: Lower yellow pin; continuity unverified.
  survey:
  - - Orientation
    - Host left
  - - Terminal
    - CANH and CANL
  - - Yellow pins
    - Connectivity unverified
  - - Scope
    - Provisional contacts
```
</details>

## Parts

No component survey is available yet.

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. No assembly instructions have been verified.
<!-- oomp:readme:end -->
