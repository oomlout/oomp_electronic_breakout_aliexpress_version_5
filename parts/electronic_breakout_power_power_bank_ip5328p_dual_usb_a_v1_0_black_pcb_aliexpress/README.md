<!-- oomp:readme:start -->
# IP5328P V1.0 dual USB power bank board

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured IP5328P dual USB module

Land markers and socket envelopes only. No copper, internal contacts or wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/power_bank/ip5328p/dual_usb_a/v1_0/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012847614138.html)

## Details

[oom.lt/06b1d4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress) · BIP39 **allow modify brush rocket** · MD5-6 `06B1D4`

PCB outline · 65 × 32.5 mm<br>
[Part folder](./) · `electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: power_bank
taxonomy_5: ip5328p
taxonomy_6: dual_usb_a
taxonomy_7: v1_0
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N149
webpage_aliexpress: https://www.aliexpress.com/item/1005012847614138.html
part_number_aliexpress: '1005012847614138'
sources:
  listing: https://www.aliexpress.com/item/1005012847614138.html
title: IP5328P V1.0 dual USB power bank board
description: Black charge and boost board with two USB-A sockets flanking a USB-C socket.
variant: Single pictured IP5328P dual USB module
identity_evidence: Only listing photo. IP5328P_V1.0 silkscreen matches model and title. Four sockets, four mounting
  holes and 2R2 inductor distinguish from N111 IP5306 without USB sockets.
listing_review:
  checked: '2026-12-29'
  item: '1005012847614138'
  store: Connector Assemble Store
  selected_variant: Single pictured IP5328P dual USB module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 1 with USB-A sockets toward viewer shows B+ rear left and B- rear right, NTC near inductor, four percentage
    indicators along left, small switch and micro USB style socket along right.
  - Seller claims 3.7 V input and 5/9/12 V fast charging. No supporting port allocation supplied.
  conflicts: []
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S1e7931e61b3e46c8b37572971b0fc74bO.pdf
  status: Checked both pages. Generic electronic component instructions only.
open_questions:
- Check controller top code, connector functions, negotiation and battery protection evidence. Obtain rear view,
  PCB dimensions, hole centres, pad sizes and socket extents.
study_review:
  checked: '2026-12-31'
  option: Single pictured IP5328P dual USB module
  evidence:
  - Connector Assemble Store, single board. G1 shows IP5328P_V1.0, 2R2, NTC, B+ and B-, indicator bank, four ports,
    switch and four bores. Live G1 and D1 match saved IDs. D1 is shipping only, specification confirms IP5328P
    DC.
  - The two-page linked manual is general component guidance. No drawing or port assignments. No reverse shown.
    NTC region partly hidden by choke.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012847614138.html
  option: Single pictured IP5328P dual USB module
  question: Bare size and bore diameter
  sources:
  - url: https://bits.steamschool.eu/node/267
    status: matched
    match: Photo rotated 180 degrees shows same black IP5328P_V1.0, 2R2, NTC, diagonal IC, LED bank, battery pads,
      switch and all four ports and holes.
    finding: 65 x 32.5 mm with 3 mm holes. A ports described as outputs, C bidirectional, Micro input.
    use: Provisional bare outline and holes only. Verify port roles and electrical protection on sample.
  next_check: Measure hole web, PCB thickness, socket overhang and edge recesses. Inspect reverse.
breakout_pcb_width: 65
breakout_pcb_height: 32.5
thickness_mm: 1.6
corner_radius_mm: 2.5
mounting_holes:
- - -29.98
  - 13.69
- - 30.08
  - 13.76
- - 29.88
  - -13.29
- - -30.01
  - -13.37
coordinate_system: Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.
geometry_evidence: Matching BAT-C-IP5328P dimensions interpreted as bare envelope. G1 virtual corners from straight
  edge segments. H1 inner span projects to 3.26 mm vs 3 nominal, within 0.50 mm endpoint budget. Edge and land
  readings about 2 px, plus perspective and revision uncertainty. Round corners estimated from bores. Side switch
  and micro port may hide shallow relief. Retain full bounding edge for clearance. Thickness 1.6 mm and corner
  radius 2.5 mm are study assumptions. Verify on sample.
electronics:
  function: Battery power bank charge and boost controller.
  placement_assumption: USB-A pair down, LEDs left, component face.
  matching_notes: OOMP USB-A and Micro receptacles have multiple tab layouts. Hidden joints and exact controller
    package prevent footprint assignment.
  unknowns: Verify polarity, protection and hidden pads. Land locations only.
components:
- item: Solder lands
  marking: B+ and B-
  status: unmatched
  quantity: 2
- item: Power controller
  marking: IP5328P_V1.0 board legend, IC code obscure
  status: unmatched
  quantity: 1
- item: Inductor
  marking: 2R2
  status: unmatched
  quantity: 1
- item: USB-A sockets
  marking: Front pair
  status: unmatched
  quantity: 2
- item: USB-C socket
  marking: Front centre
  status: unmatched
  quantity: 1
- item: Micro USB style socket
  marking: Right side
  status: unmatched
  quantity: 1
- item: Switch
  marking: Right edge
  status: unmatched
  quantity: 1
- item: Indicators
  marking: Percentage bank
  status: unmatched
  quantity: 4
- item: Chip passives
  marking: Capacitor banks and resistors, values unresolved
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: USB-A pair down, LEDs left, component face.
  numbering: Local positions in physical order.
  row_order: B+ then B- across upper edge.
  placement: USB-A pair down, LEDs left, component face.
  mounting_note: Four 3 mm nominal openings with estimated centres. Check narrow edge web.
  model_note: Land markers and socket envelopes only. No copper, internal contacts or wiring.
  pinout_note: Verify polarity, protection and hidden pads. Land locations only.
  connectors:
  - ref: J1
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.5
    size_mm:
    - 3.8
    - 2.5
    angle: 0
    direction: 1
    pad1_mm:
    - 8.75
    - 1.92
    pads:
    - 1
    signals:
    - B+
    label_edge: top
  - ref: J2
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.5
    size_mm:
    - 3.8
    - 2.5
    angle: 0
    direction: 1
    pad1_mm:
    - 56.35
    - 1.96
    pads:
    - 1
    signals:
    - B-
    label_edge: top
  pin_descriptions:
    B+: Battery positive legend
    B-: Battery negative legend
  survey:
  - - Battery
    - B+ left, B- right
  - - Front
    - USB-A, C, A
  - - Side
    - Micro and switch
  - - Study
    - Two land locations
  land_location_note: Visible land extents are photo estimates. Copper dimensions, plating and drill details unverified.
  port_label: USB-A / C / A
study_geometry:
  contact_relief_mm: 0.04
  basis: G1 placement from projected board joints and edges. Approximate socket and part envelopes only, raised
    surfaces subject to parallax. Heights illustrative. Thin display relief for B pads.
  boxes:
  - - USB_A_Left
    - silver
    - 13.6
    - 28.1
    - 0
    - 14.1
    - 12
    - 7
  - - USB_A_Right
    - silver
    - 51.4
    - 28.1
    - 0
    - 14.1
    - 12
    - 7
  - - USB_C
    - silver
    - 32.5
    - 29.3
    - 0
    - 9
    - 7.5
    - 3.4
  - - Micro
    - silver
    - 62.4
    - 11
    - 0
    - 6
    - 7.8
    - 3
  - - Button
    - charcoal
    - 63
    - 21
    - 0
    - 4
    - 5
    - 3
  - - Choke
    - graphite
    - 21.5
    - 5.6
    - 0
    - 10
    - 10
    - 4.5
  - - LED0
    - ivory
    - 1.6
    - 10
    - 0
    - 1.4
    - 2
    - 1
  - - LED1
    - ivory
    - 1.6
    - 14
    - 0
    - 1.4
    - 2
    - 1
  - - LED2
    - ivory
    - 1.6
    - 18
    - 0
    - 1.4
    - 2
    - 1
  - - LED3
    - ivory
    - 1.6
    - 22
    - 0
    - 1.4
    - 2
    - 1
  rotated_boxes:
  - - Controller
    - charcoal
    - 32
    - 13.2
    - 0
    - 6
    - 6
    - 1
    - 43
photo_metrology:
  views:
  - image: G1 S9e1a0849 800 x 803
    source: STEAM School BAT-C-IP5328P matching V1.0. Check H1 across inner opening, allow 2 px per end at about
      0.12 mm/px.
    option: Single pictured IP5328P dual USB module
    face: front
    error_px: 2
    plane:
      mm:
      - - 0
        - 0
      - - 65
        - 0
      - - 65
        - 32.5
      - - 0
        - 32.5
      edge_samples_px:
        top:
        - - 65
          - 400
        - - 121
          - 376
        - - 400
          - 256
        - - 548
          - 192
        right:
        - - 612
          - 188
        - - 622
          - 198
        - - 680
          - 253
        - - 747
          - 318
        - - 763
          - 333
        bottom:
        - - 210
          - 619
        - - 250
          - 601
        - - 410
          - 526
        - - 550
          - 460
        - - 750
          - 364
        left:
        - - 53
          - 440
        - - 75
          - 470
        - - 107
          - 514
        - - 151
          - 575
        - - 162
          - 590
      check_span_px:
      - - 53
        - 425
      - - 85
        - 414
      check_span_mm: 3
      max_error_mm: 0.5
    points_px:
      J1.1:
      - 124
      - 390
      J2.1:
      - 536
      - 212
      H1:
      - 69
      - 419
      H2:
      - 589
      - 193
      H3:
      - 741
      - 343
      H4:
      - 200
      - 597
hole_diameter_mm: 3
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
| Solder lands · B+ and B- | unmatched |
| Power controller · IP5328P_V1.0 board legend, IC code obscure | unmatched |
| Inductor · 2R2 | unmatched |
| USB-A sockets · Front pair | unmatched |
| USB-C socket · Front centre | unmatched |
| Micro USB style socket · Right side | unmatched |
| Switch · Right edge | unmatched |
| Indicators · Percentage bank | unmatched |
| Chip passives · Capacitor banks and resistors, values unresolved | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
