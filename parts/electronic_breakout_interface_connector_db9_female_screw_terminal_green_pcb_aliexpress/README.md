<!-- oomp:readme:start -->
# Female DB9 screw-terminal breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

Female, 1PCS

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/connector/db9/female/screw_terminal/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009453226850.html)

## Details

[oom.lt/1ca679](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_connector_db9_female_screw_terminal_green_pcb_aliexpress) · BIP39 **bronze critic hurry derive** · MD5-6 `1CA679`

PCB outline · 33.5 × 26 mm<br>
[Part folder](./) · `electronic_breakout_interface_connector_db9_female_screw_terminal_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: connector
taxonomy_5: db9
taxonomy_6: female
taxonomy_7: screw_terminal
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N198
webpage_aliexpress: https://www.aliexpress.com/item/1005009453226850.html
part_number_aliexpress: '1005009453226850'
sources:
  listing: https://www.aliexpress.com/item/1005009453226850.html
title: Female DB9 screw-terminal breakout
description: Passive nine-contact D-sub adapter with a screw bank and a separate row of plated breakout holes.
variant: Female, 1PCS
identity_evidence: Female and 1PCS readback. Gallery 7 shows the socket with nine recesses and twin threaded
  fixings. G6 confirms the green board with no transceiver and nine screws, unlike the blue MAX3232 TTL carrier.
  G8 male excluded.
listing_review:
  checked: '2026-12-29'
  item: '1005009453226850'
  store: CXL88888888 Store Store
  selected_variant: Female, 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G3 lower female arrows show separate board and assembly spans. G6 both faces show a centre row numbered
    9 through 1, two openings flanking that row, two larger solder anchors and nine terminal joints.
  - Legends beside screws are RI CTS RTS DSR GND DTR TXD RXD CD with D-sub above. Socket face numbering and
    PCB numbering need distinct views.
  conflicts: []
open_questions:
- Verify continuity between connector, numbered holes and screws. Measure pitch, anchor footprint, side holes
  and cable/backshell clearance.
breakout_pcb_width: 33.5
breakout_pcb_height: 26
geometry_evidence: G3 female lower view. Width 33.5 mm and PCB depth 26 mm. Overall 35 mm with socket. Seller
  cautions 1–3 mm manual measurement variation, not a production tolerance. G6 rear joint spans about 8.23,
  11.1, 20.5 and 28.15 mm. Nominal pitches 2.77, 2.54 and 3.5 estimated. Two openings about 30 px. Square corners
  and 1.6 mm assumed. Socket extends about 9 mm beyond PCB before mating cable.
observed_interface:
  orientation: G6 component face, DB9 up. Read from left to right.
  plated_row:
  - '9'
  - '8'
  - '7'
  - '6'
  - '5'
  - '4'
  - '3'
  - '2'
  - '1'
  terminal_legends:
  - RI
  - CTS
  - RTS
  - DSR
  - GND
  - DTR
  - TXD
  - RXD
  - CD
study_review:
  checked: '2026-12-31'
  option: Female, 1PCS
  evidence:
  - CXL88888888 Store Store. Female and 1PCS selected. G7 Scec9d8d128a nine recesses, G3 Scac81fe066c lower
    female sizes. G6 S86510a3b1d6 and D7 both faces, D8 same dimensions. Seller manual measurement warning
    retained.
  - G6 rear square socket joint routes toward square end of numbered row. Square 1 at rear right. Front terminal
    labels and position row match after reflecting rear once. No verified continuity. No active devices.
components:
- item: Socket
  marking: Female right-angle DE9
  quantity: 1
  status: unmatched
- item: Header
  marking: Nine empty plated sites
  quantity: 1
  status: unmatched
- item: Terminals
  marking: Green 9 screws
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Two shell fixings
  quantity: 2
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -14.1
  - -0.35
- - 14.1
  - -0.35
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3
electronics:
  function: Passive nine-contact D-sub adapter with a screw bank and a separate row of plated breakout holes.
  placement_assumption: D-sub above, screws below. Read solder positions projected through front.
  matching_notes: electronic_connector_terminal_block_3_5_mm_pitch_through_hole_9_pin_green_screw_terminal_1x09_p3_5_mm_green
    candidate lacks model. No exact DB9 match.
  unknowns: Verify routing and pin one at the mating face.
interface:
  kind: mixed
  mask: Green
  orientation: D-sub above, screws below. Read solder positions projected through front.
  numbering: Local positions in physical order.
  row_order: Read all four banks left to right, then shell anchors.
  placement: D-sub above, screws below. Read solder positions projected through front.
  mounting_note: Side openings about 3 mm. Check screw clearance against housings.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify routing and pin one at the mating face.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Socket
    location_only: true
    location_basis: Upper four tails on mirrored G6 rear.
    face: front
    pad1_mm:
    - 12.56
    - 5.08
    pitch_mm: 2.77
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - S6
    - S7
    - S8
    - S9
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_5
    inventory_item: Socket
    location_only: true
    location_basis: Lower five tails, square left after reflection.
    face: front
    pad1_mm:
    - 11.25
    - 7.97
    pitch_mm: 2.77
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - S1
    - S2
    - S3
    - S4
    - S5
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_9
    inventory_item: Header
    location_only: true
    location_basis: G6 printed 9 to 1, both ends square.
    face: front
    pad1_mm:
    - 6.59
    - 13.45
    pitch_mm: 2.54
    marker_mm: 1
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
    signals:
    - P9
    - P8
    - P7
    - P6
    - P5
    - P4
    - P3
    - P2
    - P1
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_9
    inventory_item: Terminals
    location_only: true
    location_basis: Green block exits lower edge. G6 terminal legends.
    face: front
    pad1_mm:
    - 2.75
    - 22
    pitch_mm: 3.5
    marker_mm: 1.5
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
    signals:
    - RI
    - CTS
    - RTS
    - DSR
    - GND
    - DTR
    - TXD
    - RXD
    - CD
    label_edge: bottom
  - ref: J5
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 3.9
    size_mm:
    - 3.9
    - 3.9
    angle: 0
    direction: 1
    pad1_mm:
    - 4.16
    - 6.47
    pads:
    - 1
    signals:
    - SHL
    label_edge: left
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 3.9
    size_mm:
    - 3.9
    - 3.9
    angle: 0
    direction: 1
    pad1_mm:
    - 29.34
    - 6.47
    pads:
    - 1
    signals:
    - SHR
    label_edge: right
  pin_descriptions:
    RI: Ring indicator
    CTS: Clear to send
    RTS: Request to send
    DSR: Data set ready
    GND: Signal ground
    DTR: Data terminal ready
    TXD: Transmit data
    RXD: Receive data
    CD: Carrier detect
    SHL: Shell anchor left
    SHR: Shell anchor right
    S1: Tail, likely CD
    P1: Pad 1, likely CD
    S2: Tail, likely RXD
    P2: Pad 2, likely RXD
    S3: Tail, likely TXD
    P3: Pad 3, likely TXD
    S4: Tail, likely DTR
    P4: Pad 4, likely DTR
    S5: Tail, likely GND
    P5: Pad 5, likely GND
    S6: Tail, likely DSR
    P6: Pad 6, likely DSR
    S7: Tail, likely RTS
    P7: Pad 7, likely RTS
    S8: Tail, likely CTS
    P8: Pad 8, likely CTS
    S9: Tail, likely RI
    P9: Pad 9, likely RI
  survey:
  - - Socket
    - DE9 female
  - - Breakout
    - 9 to 1
  - - Terminals
    - RI to CD
  - - Routing
    - Check continuity
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  land_location_note: Two large shell attachment joints. Marker diameter estimates solder extent only. Check
    actual post geometry and grounding.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Socket
    - charcoal
    - 16.75
    - 4.7
    - 0
    - 31.4
    - 9.4
    - 12.5
  - - Shell
    - silver
    - 16.75
    - -4.5
    - 0
    - 17.4
    - 9
    - 10
  - - Terminal
    - charcoal
    - 16.75
    - 22.25
    - 0
    - 32.4
    - 7.3
    - 9
photo_metrology:
  views:
  - image: G6 left 800 square
    source: G3 lower dimensions. Rear oriented socket above.
    option: Female, 1PCS
    face: rear
    straight_on: true
    bounds_px:
    - 47
    - 434
    - 385
    - 695
    error_px: 2
    points_px:
      H1:
      - 358
      - 568
      H2:
      - 74
      - 568
      J1.1:
      - 258
      - 485
      J1.2:
      - 230
      - 485
      J1.3:
      - 202
      - 485
      J1.4:
      - 175
      - 485
      J2.1:
      - 272
      - 514
      J2.2:
      - 244
      - 514
      J2.3:
      - 216
      - 514
      J2.4:
      - 188
      - 514
      J2.5:
      - 161
      - 514
      J3.1:
      - 319
      - 569
      J3.2:
      - 293
      - 569
      J3.3:
      - 267
      - 569
      J3.4:
      - 241
      - 569
      J3.5:
      - 215
      - 569
      J3.6:
      - 190
      - 569
      J3.7:
      - 164
      - 569
      J3.8:
      - 138
      - 569
      J3.9:
      - 112
      - 569
      J4.1:
      - 357
      - 655
      J4.2:
      - 322
      - 655
      J4.3:
      - 286
      - 655
      J4.4:
      - 250
      - 655
      J4.5:
      - 215
      - 655
      J4.6:
      - 179
      - 655
      J4.7:
      - 144
      - 655
      J4.8:
      - 109
      - 655
      J4.9:
      - 73
      - 655
      J5.1:
      - 343
      - 499
      J6.1:
      - 89
      - 499
    size_mm:
    - 33.5
    - 26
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
| Socket · Female right-angle DE9 | unmatched |
| Header · Nine empty plated sites | unmatched |
| Terminals · Green 9 screws | unmatched |
| Solder lands · Two shell fixings | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
