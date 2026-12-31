<!-- oomp:readme:start -->
# CH376S USB host module

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/storage/usb_host/ch376s/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007582284920.html)

## Details

[oom.lt/886681](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress) · BIP39 **mask cross evidence awesome** · MD5-6 `886681`

PCB outline · 47 × 30 mm<br>
[Part folder](./) · `electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: storage
taxonomy_5: usb_host
taxonomy_6: ch376s
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N210
webpage_aliexpress: https://www.aliexpress.com/item/1005007582284920.html
part_number_aliexpress: '1005007582284920'
sources:
  listing: https://www.aliexpress.com/item/1005007582284920.html
title: CH376S USB host module
description: Blue removable-drive host carrier with a USB Type-A socket, dual-row bus header and mode jumper.
variant: Single pictured module
identity_evidence: Single pictured module. G2 and G3 caption CH376S and match G6 with USB-A opposite a 2 by
  8 header. Distinct from microSD and SPI flash boards.
listing_review:
  checked: '2026-12-29'
  item: '1005007582284920'
  store: Shop5596144 Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G5 underside confirms 16 header joints, four corner bores, three jumper joints, four USB contacts and shell
    tabs. G6 shows yellow shunt and D1.
  - D2 claims serial or parallel selection, 12 MHz oscillator and 3.3 V 1117 regulator. G6, G7 and D3 resolve
    header labels.
  conflicts:
  - Chip top code too faint for independent suffix confirmation. Seller PDF concerns RF connectors.
open_questions:
- Confirm device marking, header pitch, USB overhang, shunt positions, supply limits and mounting dimensions.
observed_interface:
  reference: G6 component face, socket right, header rows top to bottom. D3 and G7 confirm data order.
  outer:
  - A0
  - RD
  - WR
  - RST
  - INT
  - CS
  - GND
  - 5V
  inner:
  - D0
  - D1
  - D2
  - D3
  - D4
  - D5
  - D6
  - D7
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S2753541b07ed463ca1a416c275faa04ah.pdf
  status: RF interconnect manual, excluded.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Shop5596144 Store single pictured CH376S. G5 Scd2dd6128c9 and G6 Sc25704a0b71, G7 Sd22d5e4c49f, all three
    panels match. D2 2x8 bus, serial or parallel by jumper, 12 MHz and 1117 type 3.3 V regulator. Generic SOP
    specification and RF sheet do not establish variant.
  - G5 rear rotate 180 then mirror X to G6. Four USB tails have wider end gaps. Two shell posts flank them.
    G7 yellow shunt covers two pins near crystal, RX at free end.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005007582284920.html
  option: Single pictured module
  question: Bare size and obscured jumper legends
  sources:
  - url: https://roboyol.com/ch376
    status: matched
    match: Roboyol photos 1 and 2. Same dual rows, D1 and R1 above two chips next to 1117, same crystal and
      C1 C2 C3 C8 C7 sequence, four bores. Slight right corner relief difference.
    finding: Arrows on PCB 47 x 30 mm. Header GND TXD RXD from left, 12 MHz crystal.
    use: Use nominal outline and conditional three pin names only. Retain G5 rounded corners.
  next_check: Verify jumper configuration, 1117 suffix and tail order.
components:
- item: Host bus
  marking: Fitted 2 x 8
  quantity: 1
  status: unmatched
- item: Serial
  marking: Three pins and yellow shunt
  quantity: 1
  status: unmatched
- item: USB
  marking: Type A receptacle
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: Four USB joints and two shell posts
  quantity: 6
  status: unmatched
- item: Host IC
  marking: CH376S claimed, SOP28
  quantity: 1
  status: unmatched
- item: Regulator
  marking: 1117 3.3 per D2
  quantity: 1
  status: unmatched
- item: Crystal
  marking: 12 MHz per D2
  quantity: 1
  status: unmatched
- item: Indicator
  marking: D1
  quantity: 1
  status: unmatched
- item: Passives
  marking: R1 and capacitors
  quantity: 1
  status: unmatched
breakout_pcb_width: 47
breakout_pcb_height: 30
corner_radius_mm: 2
thickness_mm: 1.6
mounting_holes:
- - -20.38
  - 12.12
- - 20.07
  - 12.19
- - -20.27
  - -12.71
- - 20.35
  - -11.88
geometry_evidence: Roboyol PCB arrows. G5 rectified outer header 17.57 mm vs 17.78 for seven 2.54 spaces. Inner
  17.59. Bore projection about 2.4 to 2.5. G6 top left bore partly shadowed. Mount offsets estimated individually.
  Round corners R2 and 1.6 thickness assumed. Socket overhang about 1.5 mm.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.45
electronics:
  function: Blue removable-drive host carrier with a USB Type-A socket, dual-row bus header and mode jumper.
  placement_assumption: Header left, crystal above, USB opens right.
  matching_notes: No verified USB footprint. Lead labels follow solder order only. Three-pin group likely shared
    UART and mode pins.
  unknowns: Check USB tail order, supply and jumper before use.
interface:
  kind: mixed
  mask: Blue
  orientation: Header left, crystal above, USB opens right.
  numbering: Local positions in physical order.
  row_order: Two columns down then shunt across. USB joints and shell from top.
  placement: Header left, crystal above, USB opens right.
  mounting_note: Four corner bores. Verify near header and socket.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check USB tail order, supply and jumper before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    inventory_item: Host bus
    location_only: true
    location_basis: G6 outer control column
    face: front
    pad1_mm:
    - 2.82
    - 6.61
    pitch_mm: 2.54
    marker_mm: 1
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
    signals:
    - A0
    - RD
    - WR
    - RST
    - INT
    - CS
    - GND
    - 5V
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_8
    inventory_item: Host bus
    location_only: true
    location_basis: G6 inner column
    face: front
    pad1_mm:
    - 5.4
    - 6.55
    pitch_mm: 2.54
    marker_mm: 1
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
    signals:
    - D0
    - D1
    - D2
    - D3
    - D4
    - D5
    - D6
    - D7
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Serial
    location_only: true
    location_basis: G5 three joints, comparison legends
    face: front
    pad1_mm:
    - 28.34
    - 3.28
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - JG
    - TXD
    - RXD
    label_edge: top
  - ref: J4
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.3
    size_mm:
    - 1.3
    - 1.3
    angle: 0
    direction: 1
    pad1_mm:
    - 32.96
    - 11.37
    pads:
    - 1
    signals:
    - U1
    label_edge: right
  - ref: J5
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.3
    size_mm:
    - 1.3
    - 1.3
    angle: 0
    direction: 1
    pad1_mm:
    - 32.97
    - 13.95
    pads:
    - 1
    signals:
    - U2
    label_edge: right
  - ref: J6
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.3
    size_mm:
    - 1.3
    - 1.3
    angle: 0
    direction: 1
    pad1_mm:
    - 32.88
    - 16.04
    pads:
    - 1
    signals:
    - U3
    label_edge: right
  - ref: J7
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.3
    size_mm:
    - 1.3
    - 1.3
    angle: 0
    direction: 1
    pad1_mm:
    - 32.98
    - 18.67
    pads:
    - 1
    signals:
    - U4
    label_edge: right
  - ref: J8
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 2.6
    size_mm:
    - 2.6
    - 2.6
    angle: 0
    direction: 1
    pad1_mm:
    - 35.77
    - 8.19
    pads:
    - 1
    signals:
    - SH1
    label_edge: right
  - ref: J9
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 2.6
    size_mm:
    - 2.6
    - 2.6
    angle: 0
    direction: 1
    pad1_mm:
    - 35.96
    - 21.69
    pads:
    - 1
    signals:
    - SH2
    label_edge: right
  pin_descriptions:
    A0: Address select
    RD: Read control
    WR: Write control
    RST: Reset line
    INT: Interrupt request
    CS: Chip select
    GND: Supply return
    JG: Likely jumper ground
    TXD: Likely UART transmit
    RXD: Likely UART receive
    5V: 5 V rail per silk
    D0: Bus data bit 0
    D1: Bus data bit 1
    D2: Bus data bit 2
    D3: Bus data bit 3
    D4: Bus data bit 4
    D5: Bus data bit 5
    D6: Bus data bit 6
    D7: Bus data bit 7
    U1: USB upper, check VBUS
    U2: USB data, check sign
    U3: USB data, check sign
    U4: USB lower, check GND
    SH1: Upper shell post
    SH2: Lower shell post
  survey:
  - - Controller
    - CH376S
  - - Bus
    - 8 bit
  - - Serial
    - Mode uncertain
  - - Clock
    - 12 MHz claimed
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  land_location_note: J4-J7 nonuniform Type A tails, J8-J9 shell. G5 marker sizes approximate, drill shape
    unknown.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - USB
    - silver
    - 41.2
    - 15
    - 0
    - 14.5
    - 14
    - 7
  - - Controller
    - charcoal
    - 17.1
    - 15.2
    - 0
    - 7.6
    - 18
    - 2.5
  - - Crystal
    - silver
    - 16.6
    - 2.5
    - 0
    - 11
    - 4.3
    - 3.5
  - - Regulator
    - charcoal
    - 28.5
    - 20.3
    - 0
    - 6.5
    - 5.8
    - 1.8
  - - Shunt
    - amber
    - 29.6
    - 3.3
    - 0
    - 5.1
    - 2.6
    - 8
  - - LED
    - ivory
    - 28
    - 7
    - 0
    - 2
    - 1
    - 0.8
photo_metrology:
  views:
  - image: G5 800 square rotated 180
    source: Roboyol size, G5 outline tangents, compare assumed outer 2.54 pitch. Reflect X after rotation.
    face: rear
    option: Single pictured module
    error_px: 4
    bounds_px: &id001
    - - 199
      - 194
    - - 713
      - 358
    - - 589
      - 615
    - - 89
      - 448
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 47
        - 0
      - - 47
        - 30
      - - 0
        - 30
      check_span_px:
      - - 654
        - 406
      - - 581
        - 556
      check_span_mm: 17.78
      max_error_mm: 0.55
    points_px:
      H1:
      - 666
      - 372
      H2:
      - 225
      - 230
      H3:
      - 563
      - 584
      H4:
      - 133
      - 433
      J1.1:
      - 654
      - 406
      J1.2:
      - 644
      - 427
      J1.3:
      - 633
      - 449
      J1.4:
      - 623
      - 471
      J1.5:
      - 612
      - 493
      J1.6:
      - 602
      - 514
      J1.7:
      - 591
      - 535
      J1.8:
      - 581
      - 556
      J2.1:
      - 626
      - 396
      J2.2:
      - 615
      - 419
      J2.3:
      - 605
      - 440
      J2.4:
      - 595
      - 462
      J2.5:
      - 584
      - 484
      J2.6:
      - 574
      - 505
      J2.7:
      - 563
      - 526
      J2.8:
      - 553
      - 546
      J3.1:
      - 388
      - 287
      J3.2:
      - 360
      - 278
      J3.3:
      - 331
      - 268
      J4.1:
      - 306
      - 340
      J5.1:
      - 296
      - 362
      J6.1:
      - 289
      - 380
      J7.1:
      - 278
      - 402
      J8.1:
      - 288
      - 303
      J9.1:
      - 235
      - 417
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
| Host bus · Fitted 2 x 8 | unmatched |
| Serial · Three pins and yellow shunt | unmatched |
| USB · Type A receptacle | unmatched |
| Solder lands · Four USB joints and two shell posts | unmatched |
| Host IC · CH376S claimed, SOP28 | unmatched |
| Regulator · 1117 3.3 per D2 | unmatched |
| Crystal · 12 MHz per D2 | unmatched |
| Indicator · D1 | unmatched |
| Passives · R1 and capacitors | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
