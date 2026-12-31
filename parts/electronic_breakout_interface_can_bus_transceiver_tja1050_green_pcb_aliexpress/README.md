<!-- oomp:readme:start -->
# TJA1050 standalone CAN transceiver

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/can_bus/transceiver/tja1050/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012979326190.html)

## Details

[oom.lt/d70996](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress) · BIP39 **strike erosion near eager** · MD5-6 `D70996`

PCB outline · 29.1 × 11.1 mm<br>
[Part folder](./) · `electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: can_bus
taxonomy_5: transceiver
taxonomy_6: tja1050
taxonomy_7: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N240
webpage_aliexpress: https://www.aliexpress.com/item/1005012979326190.html
part_number_aliexpress: '1005012979326190'
sources:
  listing: https://www.aliexpress.com/item/1005012979326190.html
title: TJA1050 standalone CAN transceiver
description: Narrow green CAN transceiver with a fitted blue terminal block and right-angle four-pin logic
  header.
variant: Single pictured module
identity_evidence: Xinchengbei Store single module. G5 shows one NXP device with a 1050-family marking. No
  crystal, MCP2515 or SPI connector. G6 has only six solder joints. The blue VP230 module has additional bus
  pins.
listing_review:
  checked: '2026-12-29'
  item: '1005012979326190'
  store: Xinchengbei Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G6 reverse with terminal at left reads CHAN and CANL down the left, TXD, GND, VCC, RXD down the right.
    TXD has a square pad. No mounting bores. G5 R1 reads 121.
  - Description specifies fitted 2.54 mm logic pins, a 301 terminal block and 4.75–5.25 V supply. Treat claimed
    3.3 V compatibility as unverified.
  conflicts:
  - CHAN is the actual first terminal legend. CANH is a plausible interpretation pending continuity. Generic
    regulator category conflicts with chip and connector markings.
  - Description rounds the module to 29 × 11 mm. Use the more precise G3 dimension lines provisionally.
open_questions:
- Verify CHAN, terminal pitch and offsets, termination and logic levels. Confirm dimensions, thickness and
  drills on a sample.
breakout_pcb_width: 29.1
breakout_pcb_height: 11.1
geometry_evidence: G3 arrows. G6 rear solder spans about 7.76 for host and 5.24 for terminal support stated
  2.54 and likely 5.08 pitches. G5 pin projection about 6.6 and terminal overhang about 1.2 mm. Assume thickness
  1.6. No tolerance.
observed_interface:
  reference: G6 solder side, blue terminal left, both rows top down
  terminal:
  - CHAN
  - CANL
  host:
  - TXD
  - GND
  - VCC
  - RXD
  host_pitch_mm: 2.54
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Xinchengbei Store sole green module. G3 S2fac8f86410 arrows. G5 S02a1bd82545 NXP 1050 family and 121 resistor.
    G6 Sd96f08771e1 rear CHAN literal label and TXD square. D1 S4c3b06edc1a. Supply 4.75-5.25 stated, regulator
    classification inconsistent.
components:
- item: Header
  marking: Four bent posts
  quantity: 1
  status: unmatched
- item: Terminal
  marking: Blue 301 type two way
  quantity: 1
  status: unmatched
- item: Transceiver
  marking: NXP 1050 family
  quantity: 1
  status: unmatched
- item: Resistors
  marking: R1 121, R2 R3 100
  quantity: 3
  status: unmatched
- item: Capacitors
  marking: C1 C2 C3
  quantity: 3
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Narrow green CAN transceiver with a fitted blue terminal block and right-angle four-pin logic header.
  placement_assumption: G5 rotated clockwise. Host left, blue block right.
  matching_notes: 301 type body estimate, terminal could be 5.0. CHAN likely CANH only. R1 may terminate bus.
  unknowns: Check CHAN, R1 and logic compatibility.
interface:
  kind: mixed
  mask: Green
  orientation: G5 rotated clockwise. Host left, blue block right.
  numbering: Local positions in physical order.
  row_order: Host down then terminal down.
  placement: G5 rotated clockwise. Host left, blue block right.
  mounting_note: No mounting holes on either face.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check CHAN, R1 and logic compatibility.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: G6 four solder joints
    face: front
    pad1_mm:
    - 1.52
    - 1.72
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - TXD
    - GND
    - VCC
    - RXD
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Terminal
    location_only: true
    location_basis: G6 two solder joints
    face: front
    pad1_mm:
    - 26.15
    - 2.82
    pitch_mm: 5.08
    marker_mm: 2
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - CHAN
    - CANL
    label_edge: right
  pin_descriptions:
    TXD: Logic transmit input
    GND: Ground
    VCC: Supply input
    RXD: Logic receive output
    CHAN: Likely CAN high
    CANL: CAN low
  survey:
  - - Device
    - 1050 family
  - - Host
    - Right angle
  - - Bus
    - Two way
  - - R1
    - '121'
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Terminal
    - blue
    - 26.1
    - 5.56
    - 0
    - 8.4
    - 10.3
    - 10
  - - U1
    - charcoal
    - 9.5
    - 5.6
    - 0
    - 4
    - 5
    - 1.6
  - - R1
    - charcoal
    - 20.3
    - 5.65
    - 0
    - 1.4
    - 3.2
    - 0.8
  - - C1
    - amber
    - 4
    - 5.6
    - 0
    - 1.4
    - 3.2
    - 0.8
  - - C3
    - amber
    - 16.5
    - 1.8
    - 0
    - 3.2
    - 1.4
    - 0.8
  - - R2
    - charcoal
    - 16.5
    - 4.3
    - 0
    - 3.2
    - 1.4
    - 0.8
  - - R3
    - charcoal
    - 16.5
    - 6.9
    - 0
    - 3.2
    - 1.4
    - 0.8
  - - C2
    - amber
    - 16.5
    - 9.4
    - 0
    - 3.2
    - 1.4
    - 0.8
photo_metrology:
  views:
  - image: G6 scaled 530
    source: G3 dimensions, reflected X. Host outer span.
    face: rear
    option: Single pictured module
    error_px: 3
    bounds_px: &id001
    - - 130
      - 94
    - - 441
      - 282
    - - 375
      - 388
    - - 55
      - 194
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 29.1
        - 0
      - - 29.1
        - 11.1
      - - 0
        - 11.1
      check_span_px:
      - - 416
        - 288
      - - 368
        - 361
      check_span_mm: 7.62
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 416
      - 288
      J1.2:
      - 400
      - 312
      J1.3:
      - 384
      - 336
      J1.4:
      - 368
      - 361
      J2.1:
      - 143
      - 137
      J2.2:
      - 109
      - 185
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
| Header · Four bent posts | unmatched |
| Terminal · Blue 301 type two way | unmatched |
| Transceiver · NXP 1050 family | unmatched |
| Resistors · R1 121, R2 R3 100 | unmatched |
| Capacitors · C1 C2 C3 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
