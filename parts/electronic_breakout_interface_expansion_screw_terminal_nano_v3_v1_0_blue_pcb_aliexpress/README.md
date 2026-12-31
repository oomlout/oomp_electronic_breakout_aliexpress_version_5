<!-- oomp:readme:start -->
# Nano V3 terminal adapter V1.0

AI-generated CAD images and instructions. Errors possible.

## Summary

NANO IO Shield, 1PCS

All contact centres, pitches, hole positions and Nano clearances provisional; no connector footprints fitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/expansion/screw_terminal/nano_v3/v1_0/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012825100753.html)

## Details

[oom.lt/9664a1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_expansion_screw_terminal_nano_v3_v1_0_blue_pcb_aliexpress) · BIP39 **nose celery issue damp** · MD5-6 `9664A1`

PCB outline · 36.1 × 54.6 mm<br>
[Part folder](./) · `electronic_breakout_interface_expansion_screw_terminal_nano_v3_v1_0_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: expansion
taxonomy_5: screw_terminal
taxonomy_6: nano_v3
taxonomy_7: v1_0
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N068
webpage_aliexpress: https://www.aliexpress.com/item/1005012825100753.html
part_number_aliexpress: '1005012825100753'
sources:
  listing: https://www.aliexpress.com/item/1005012825100753.html
title: Nano V3 terminal adapter V1.0
description: Assembled blue carrier with two empty Nano sockets and two rows of green screw terminals.
variant: NANO IO Shield, 1PCS
identity_evidence: NANO IO Shield, 1PCS. Gallery 9 reads NANO TERMINAL ADAPTER V1.0 and Nano Expansion
  Plate Welding. Distinct from the default green DIY plate, bare Nano host and coloured pin expansion
  boards.
listing_review:
  checked: '2026-12-29'
  item: '1005012825100753'
  store: TZT-Five-Star Store
  selected_variant: NANO IO Shield, 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 9 labels 22.45 g. Panel 11 reverse shows two larger centreline holes, four smaller holes beside
    socket ends and two sets of 15 traces. Panel 7 shows header labels.
  conflicts: []
breakout_pcb_width: 36.1
breakout_pcb_height: 54.6
geometry_evidence: Gallery 9 and panel 15, TX1 at upper left, with sockets vertical. Tolerance unknown.
  Thickness and square corners illustrative; row locations and 3.5 mm terminal and 2.54 mm socket pitches
  are estimates. Confirm actual alignment, hole sizes and outline before fabrication.
observed_interface:
  reference: Gallery 9 selected face with TX1 upper left and panel 7 rotated clockwise, top to bottom.
  left: TX1 RX0 RST GND D2 D3 D4 D5 D6 D7 D8 D9 D10 D11 D12
  right: VIN GND RST 5V A7 A6 A5 A4 A3 A2 A1 A0 AREF 3V3 D13
open_questions:
- Confirm terminal pitch, hole positions and functions, socket separation, terminal group sizes, header
  clearance for Nano and trace continuity.
study_review:
  checked: '2026-12-29'
  option: NANO IO Shield, 1PCS
  evidence: Live TZT-Five-Star listing selected NANO IO Shield, 1PCS, showing blue assembled V1.0 adapter
    with green screw terminals, two Nano sockets and labelled 36.1 × 54.6 mm.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, TX1 upper left, socket rows vertical; X right and Y down.
electronics:
  function: Nano V3 adapter fan-out from two sockets to screw terminals.
  matching_notes: Selected assembled blue carrier; Nano controller excluded.
  unknowns: Terminal-to-socket continuity, exact pitches and power limits unverified.
components:
- item: Terminal contacts
  quantity: 30
  marking: Labels alongside Nano sockets
  status: unmatched
- item: Nano socket contacts
  quantity: 30
  marking: TX1 to D12 and VIN to D13
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: TX1 upper left; terminal rows outside socket rows.
  numbering: Each row top to bottom; labels transcribed from socket side.
  row_order: Left terminal, right terminal, left socket, right socket.
  placement: Approximate location markers.
  mounting_note: Two large centreline holes and four smaller holes visible on reverse; centres and diameters
    unmeasured.
  model_note: All contact centres, pitches, hole positions and Nano clearances provisional; no connector
    footprints fitted.
  pinout_note: Terminal associations are provisional from adjacent labels; verify continuity on the actual
    carrier.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_15
    inventory_item: Terminal contacts
    location_only: true
    location_basis: Estimated from selected photograph; pitch, positions and alignment need measurement.
    face: front
    pad1_mm:
    - 2.5
    - 2.5
    pitch_mm: 3.5
    marker_mm: 0.8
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    signals:
    - LT1
    - LT2
    - LT3
    - LT4
    - LT5
    - LT6
    - LT7
    - LT8
    - LT9
    - LT10
    - LT11
    - LT12
    - LT13
    - LT14
    - LT15
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_15
    inventory_item: Terminal contacts
    location_only: true
    location_basis: Estimated from selected photograph; pitch, positions and alignment need measurement.
    face: front
    pad1_mm:
    - 33.6
    - 2.5
    pitch_mm: 3.5
    marker_mm: 0.8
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    signals:
    - RT1
    - RT2
    - RT3
    - RT4
    - RT5
    - RT6
    - RT7
    - RT8
    - RT9
    - RT10
    - RT11
    - RT12
    - RT13
    - RT14
    - RT15
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_15
    inventory_item: Nano socket contacts
    location_only: true
    location_basis: Estimated from selected photograph; pitch, positions and alignment need measurement.
    face: front
    pad1_mm:
    - 10.4
    - 9.5
    pitch_mm: 2.54
    marker_mm: 0.8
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    signals:
    - LS1
    - LS2
    - LS3
    - LS4
    - LS5
    - LS6
    - LS7
    - LS8
    - LS9
    - LS10
    - LS11
    - LS12
    - LS13
    - LS14
    - LS15
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_15
    inventory_item: Nano socket contacts
    location_only: true
    location_basis: Estimated from selected photograph; pitch, positions and alignment need measurement.
    face: front
    pad1_mm:
    - 25.7
    - 9.5
    pitch_mm: 2.54
    marker_mm: 0.8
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    signals:
    - RS1
    - RS2
    - RS3
    - RS4
    - RS5
    - RS6
    - RS7
    - RS8
    - RS9
    - RS10
    - RS11
    - RS12
    - RS13
    - RS14
    - RS15
    label_edge: right
  pin_names:
    LT1: TX1
    LT2: RX0
    LT3: RST
    LT4: GND
    LT5: D2
    LT6: D3
    LT7: D4
    LT8: D5
    LT9: D6
    LT10: D7
    LT11: D8
    LT12: D9
    LT13: D10
    LT14: D11
    LT15: D12
    RT1: VIN
    RT2: GND
    RT3: RST
    RT4: 5V
    RT5: A7
    RT6: A6
    RT7: A5
    RT8: A4
    RT9: A3
    RT10: A2
    RT11: A1
    RT12: A0
    RT13: AREF
    RT14: 3V3
    RT15: D13
    LS1: TX1
    LS2: RX0
    LS3: RST
    LS4: GND
    LS5: D2
    LS6: D3
    LS7: D4
    LS8: D5
    LS9: D6
    LS10: D7
    LS11: D8
    LS12: D9
    LS13: D10
    LS14: D11
    LS15: D12
    RS1: VIN
    RS2: GND
    RS3: RST
    RS4: 5V
    RS5: A7
    RS6: A6
    RS7: A5
    RS8: A4
    RS9: A3
    RS10: A2
    RS11: A1
    RS12: A0
    RS13: AREF
    RS14: 3V3
    RS15: D13
  pin_descriptions:
    LT1: Terminal adjacent to TX1 socket label; continuity unverified.
    LT2: Terminal adjacent to RX0 socket label; continuity unverified.
    LT3: Terminal adjacent to RST socket label; continuity unverified.
    LT4: Terminal adjacent to GND socket label; continuity unverified.
    LT5: Terminal adjacent to D2 socket label; continuity unverified.
    LT6: Terminal adjacent to D3 socket label; continuity unverified.
    LT7: Terminal adjacent to D4 socket label; continuity unverified.
    LT8: Terminal adjacent to D5 socket label; continuity unverified.
    LT9: Terminal adjacent to D6 socket label; continuity unverified.
    LT10: Terminal adjacent to D7 socket label; continuity unverified.
    LT11: Terminal adjacent to D8 socket label; continuity unverified.
    LT12: Terminal adjacent to D9 socket label; continuity unverified.
    LT13: Terminal adjacent to D10 socket label; continuity unverified.
    LT14: Terminal adjacent to D11 socket label; continuity unverified.
    LT15: Terminal adjacent to D12 socket label; continuity unverified.
    RT1: Terminal adjacent to VIN socket label; continuity unverified.
    RT2: Terminal adjacent to GND socket label; continuity unverified.
    RT3: Terminal adjacent to RST socket label; continuity unverified.
    RT4: Terminal adjacent to 5V socket label; continuity unverified.
    RT5: Terminal adjacent to A7 socket label; continuity unverified.
    RT6: Terminal adjacent to A6 socket label; continuity unverified.
    RT7: Terminal adjacent to A5 socket label; continuity unverified.
    RT8: Terminal adjacent to A4 socket label; continuity unverified.
    RT9: Terminal adjacent to A3 socket label; continuity unverified.
    RT10: Terminal adjacent to A2 socket label; continuity unverified.
    RT11: Terminal adjacent to A1 socket label; continuity unverified.
    RT12: Terminal adjacent to A0 socket label; continuity unverified.
    RT13: Terminal adjacent to AREF socket label; continuity unverified.
    RT14: Terminal adjacent to 3V3 socket label; continuity unverified.
    RT15: Terminal adjacent to D13 socket label; continuity unverified.
    LS1: Socket marked TX1; verify actual routing and function.
    LS2: Socket marked RX0; verify actual routing and function.
    LS3: Socket marked RST; verify actual routing and function.
    LS4: Socket marked GND; verify actual routing and function.
    LS5: Socket marked D2; verify actual routing and function.
    LS6: Socket marked D3; verify actual routing and function.
    LS7: Socket marked D4; verify actual routing and function.
    LS8: Socket marked D5; verify actual routing and function.
    LS9: Socket marked D6; verify actual routing and function.
    LS10: Socket marked D7; verify actual routing and function.
    LS11: Socket marked D8; verify actual routing and function.
    LS12: Socket marked D9; verify actual routing and function.
    LS13: Socket marked D10; verify actual routing and function.
    LS14: Socket marked D11; verify actual routing and function.
    LS15: Socket marked D12; verify actual routing and function.
    RS1: Socket marked VIN; verify actual routing and function.
    RS2: Socket marked GND; verify actual routing and function.
    RS3: Socket marked RST; verify actual routing and function.
    RS4: Socket marked 5V; verify actual routing and function.
    RS5: Socket marked A7; verify actual routing and function.
    RS6: Socket marked A6; verify actual routing and function.
    RS7: Socket marked A5; verify actual routing and function.
    RS8: Socket marked A4; verify actual routing and function.
    RS9: Socket marked A3; verify actual routing and function.
    RS10: Socket marked A2; verify actual routing and function.
    RS11: Socket marked A1; verify actual routing and function.
    RS12: Socket marked A0; verify actual routing and function.
    RS13: Socket marked AREF; verify actual routing and function.
    RS14: Socket marked 3V3; verify actual routing and function.
    RS15: Socket marked D13; verify actual routing and function.
  survey:
  - - Host
    - Nano V3 sockets, host excluded
  - - Rows
    - Two 15-position terminal rows
  - - Routing
    - Continuity unverified
  - - Geometry
    - Provisional estimates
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
| Terminal contacts · Labels alongside Nano sockets | unmatched |
| Nano socket contacts · TX1 to D12 and VIN to D13 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
