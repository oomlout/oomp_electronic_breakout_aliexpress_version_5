<!-- oomp:readme:start -->
# Raspberry Pi GPIO-T Plus V2.4

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

GPIO Board

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/expansion/gpio/raspberry_pi/t_cobbler/40_pin/v2_4/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005003222353618.html)

## Details

[oom.lt/256878](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress) · BIP39 **century duck august barely** · MD5-6 `256878`

PCB outline · 57.8 × 72.8 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: expansion
taxonomy_5: gpio
taxonomy_6: raspberry_pi
taxonomy_7: t_cobbler
taxonomy_8: 40_pin
taxonomy_9: v2_4
taxonomy_10: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N173
webpage_aliexpress: https://www.aliexpress.com/item/1005003222353618.html
part_number_aliexpress: '1005003222353618'
sources:
  listing: https://www.aliexpress.com/item/1005003222353618.html
title: Raspberry Pi GPIO-T Plus V2.4
description: T-shaped 40-pin GPIO ribbon breakout with a keyed shrouded header and two breadboard rows.
variant: GPIO Board
identity_evidence: GPIO Board selected instead of the default cable. Gallery 9 matches the blue T shape, keyed
  crossbar, J1 and J2 stem rows and four bores. Gallery 8 reads PI GPIO-T Plus V2.4 and rear gallery 4 also
  says V2.4. Distinct from screw terminal and sensor expansion shields.
listing_review:
  checked: '2026-12-29'
  item: '1005003222353618'
  store: Caturda Flagship Store Store
  selected_variant: GPIO Board
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before CAD.
  observations:
  - Galleries 3 and 9 show fitted pins extending to the rear. Gallery 4 shows the two rows of twenty joints
    at the crossbar and rear label Design for RPi 3B+/3B/2B V2.4.
  - Gallery 8 shows J1 from +3.3V to GND and J2 from +5V to P21 with the crossbar up. The description lists
    the board separately as option 2.
  conflicts:
  - 20 cm refers to the cable in other options. Listing compatibility claims span more hosts than the rear
    marking.
open_questions:
- Measure both widths and lengths of T, inside radii, four bores and row offsets. Confirm keyed pin 1, fitted
  heights, routing and signal names.
observed_interface:
  orientation: Shrouded 2×20 at top, facing viewer. J1 left and J2 right, each twenty positions. Opposite-face
    breadboard pins.
  endpoints:
    J1:
    - +3.3V
    - GND
    J2:
    - +5V
    - P21
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S8c9362eb2baa4ed68f0e956bbf1626ef7.pdf
  status: 2026-12-31 URL confirmed, PDF unavailable in research tool.
study_review:
  checked: '2026-12-31'
  option: GPIO Board
  evidence:
  - Caturda Flagship Store Store. Changed GPIO Cable F-F to GPIO Board and confirmed selected H2061fb45336.
    Ten gallery IDs match. Specifications list a 20 cm cable, not a board size. G8 kit shows upright PI GPIO-T
    Plus V2.4 legends. G4 V2.4 rear and G9 fitted posts agree.
  - 80 drawing-only contacts. G4 square at rear upper left corresponds to front upper right. Key notch at top
    in G8. Cable orientation and IDC mapping require continuity checks.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005003222353618.html
  option: GPIO Board
  question: Outline sanity comparison
  sources:
  - url: https://www.adafruit.com/product/2028
    status: candidate
    match: Similar T breakout, not a confirmed V2.4 match.
    finding: Adafruit quotes 58 mm crossbar, 20 mm stem, 73 mm overall.
    use: Comparison only. Use G4 and G8 measured pitch ratios.
  next_check: Check V2.4 sample radii and IDC polarity.
components:
- item: Breadboard strip
  marking: 20 fitted posts per side
  quantity: 2
  status: unmatched
- item: Box header
  marking: Keyed 2 x 20 socket surround with male pins
  quantity: 1
  status: unmatched
breakout_pcb_width: 57.8
breakout_pcb_height: 72.8
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -26.12
  - 22.9
- - 26.25
  - 23.1
- - -6.96
  - -34.0
- - 7.44
  - -34.0
geometry_evidence: J1 first Y is (276 - 179) / 398 x 72.8 = 17.74 mm. Rear G4 437 x 550 bare outline. 365 px
  across 19 IDC intervals. Shoulders at 122 px, stem about 152 px. G8 stem span 261 px over 19 intervals with
  82 px row separation. About 15.16 mm across vs nominal 15.24. G4 openings about 21 to 22 px. Upper edge on
  G8 is close to housing, use rear for outline. Outer radii about 2.4 mm and inner about 1.3 from rear edge
  transitions. Assume 1.6 mm laminate.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.85
electronics:
  function: T-shaped 40-pin GPIO ribbon breakout with a keyed shrouded header and two breadboard rows.
  placement_assumption: T upright, IDC on front, open key above, posts beneath.
  matching_notes: 20-pin single row candidate checks the grid only. No verified shroud footprint, post height,
    copper profile or pad 1 shape.
  unknowns: Check IDC numbering, cable orientation and GPIO continuity.
interface:
  kind: mixed
  mask: Blue
  orientation: T upright, IDC on front, open key above, posts beneath.
  numbering: Local positions in physical order.
  row_order: J1/J2 downward. J3/J4 upper and lower rows left to right from front.
  placement: T upright, IDC on front, open key above, posts beneath.
  mounting_note: Four plated-looking rings, electrical isolation unknown. Verify narrow lower webs.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check IDC numbering, cable orientation and GPIO continuity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_20
    inventory_item: Breadboard strip
    location_only: true
    location_basis: G8 fitted J1 and J2 visible solder joints. G4 rear IDC joint rows, conditional pitch reference
      per single bank.
    face: rear
    pad1_mm:
    - 21.35
    - 17.74
    pitch_mm: 2.54
    marker_mm: 1.15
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
    - 16
    - 17
    - 18
    - 19
    - 20
    signals:
    - B1_1
    - B1_2
    - B1_3
    - B1_4
    - B1_5
    - B1_6
    - B1_7
    - B1_8
    - B1_9
    - B1_10
    - B1_11
    - B1_12
    - B1_13
    - B1_14
    - B1_15
    - B1_16
    - B1_17
    - B1_18
    - B1_19
    - B1_20
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_20
    inventory_item: Breadboard strip
    location_only: true
    location_basis: G8 fitted J1 and J2 visible solder joints. G4 rear IDC joint rows, conditional pitch reference
      per single bank.
    face: rear
    pad1_mm:
    - 36.59
    - 17.74
    pitch_mm: 2.54
    marker_mm: 1.15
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
    - 16
    - 17
    - 18
    - 19
    - 20
    signals:
    - B2_1
    - B2_2
    - B2_3
    - B2_4
    - B2_5
    - B2_6
    - B2_7
    - B2_8
    - B2_9
    - B2_10
    - B2_11
    - B2_12
    - B2_13
    - B2_14
    - B2_15
    - B2_16
    - B2_17
    - B2_18
    - B2_19
    - B2_20
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_20
    inventory_item: Box header
    location_only: true
    location_basis: G8 fitted J1 and J2 visible solder joints. G4 rear IDC joint rows, conditional pitch reference
      per single bank.
    face: front
    pad1_mm:
    - 5.12
    - 3.47
    pitch_mm: 2.54
    marker_mm: 1.18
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
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    - 19
    - 20
    signals:
    - U1
    - U2
    - U3
    - U4
    - U5
    - U6
    - U7
    - U8
    - U9
    - U10
    - U11
    - U12
    - U13
    - U14
    - U15
    - U16
    - U17
    - U18
    - U19
    - U20
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_20
    inventory_item: Box header
    location_only: true
    location_basis: G8 fitted J1 and J2 visible solder joints. G4 rear IDC joint rows, conditional pitch reference
      per single bank.
    face: front
    pad1_mm:
    - 5.12
    - 6.01
    pitch_mm: 2.54
    marker_mm: 1.18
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
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    - 19
    - 20
    signals:
    - L1
    - L2
    - L3
    - L4
    - L5
    - L6
    - L7
    - L8
    - L9
    - L10
    - L11
    - L12
    - L13
    - L14
    - L15
    - L16
    - L17
    - L18
    - L19
    - L20
    label_edge: bottom
  pin_descriptions:
    B1_1: 3.3 V rail
    B1_2: GPIO2 SDA1
    B1_3: GPIO3 SCL1
    B1_4: GPIO4 clock
    B1_5: Ground
    B1_6: GPIO 17
    B1_7: GPIO 27
    B1_8: GPIO 22
    B1_9: 3.3 V rail
    B1_10: GPIO10 MOSI
    B1_11: GPIO9 MISO
    B1_12: GPIO11 SPI clock
    B1_13: Ground
    B1_14: ID EEPROM data
    B1_15: GPIO 05
    B1_16: GPIO 06
    B1_17: GPIO 13
    B1_18: GPIO 19
    B1_19: GPIO 26
    B1_20: Ground
    B2_1: 5 V rail
    B2_2: 5 V rail
    B2_3: Ground
    B2_4: GPIO14 UART TX
    B2_5: GPIO15 UART RX
    B2_6: GPIO 18
    B2_7: Ground
    B2_8: GPIO 23
    B2_9: GPIO 24
    B2_10: Ground
    B2_11: GPIO 25
    B2_12: GPIO8 CE0
    B2_13: GPIO7 CE1
    B2_14: ID EEPROM clock
    B2_15: Ground
    B2_16: GPIO 12
    B2_17: Ground
    B2_18: GPIO 16
    B2_19: GPIO 20
    B2_20: GPIO 21
    U1: Upper IDC 1, verify
    U2: Upper IDC 2, verify
    U3: Upper IDC 3, verify
    U4: Upper IDC 4, verify
    U5: Upper IDC 5, verify
    U6: Upper IDC 6, verify
    U7: Upper IDC 7, verify
    U8: Upper IDC 8, verify
    U9: Upper IDC 9, verify
    U10: Upper IDC 10, verify
    U11: Upper IDC 11, verify
    U12: Upper IDC 12, verify
    U13: Upper IDC 13, verify
    U14: Upper IDC 14, verify
    U15: Upper IDC 15, verify
    U16: Upper IDC 16, verify
    U17: Upper IDC 17, verify
    U18: Upper IDC 18, verify
    U19: Upper IDC 19, verify
    U20: Upper IDC 20, verify
    L1: Lower IDC 1, verify
    L2: Lower IDC 2, verify
    L3: Lower IDC 3, verify
    L4: Lower IDC 4, verify
    L5: Lower IDC 5, verify
    L6: Lower IDC 6, verify
    L7: Lower IDC 7, verify
    L8: Lower IDC 8, verify
    L9: Lower IDC 9, verify
    L10: Lower IDC 10, verify
    L11: Lower IDC 11, verify
    L12: Lower IDC 12, verify
    L13: Lower IDC 13, verify
    L14: Lower IDC 14, verify
    L15: Lower IDC 15, verify
    L16: Lower IDC 16, verify
    L17: Lower IDC 17, verify
    L18: Lower IDC 18, verify
    L19: Lower IDC 19, verify
    L20: Lower IDC 20, verify
  survey:
  - - Revision
    - GPIO-T Plus V2.4
  - - IDC
    - Key on top
  - - Breadboard
    - Posts to rear
  - - Scale
    - Provisional pitch
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 10
  compact_key: true
  pin_names:
    B1_1: 3V3
    B1_2: P02
    B1_3: P03
    B1_4: P04
    B1_5: GND
    B1_6: P17
    B1_7: P27
    B1_8: P22
    B1_9: 3V3
    B1_10: P10
    B1_11: P09
    B1_12: P11
    B1_13: GND
    B1_14: IDSD
    B1_15: P05
    B1_16: P06
    B1_17: P13
    B1_18: P19
    B1_19: P26
    B1_20: GND
    B2_1: 5V
    B2_2: 5V
    B2_3: GND
    B2_4: P14
    B2_5: P15
    B2_6: P18
    B2_7: GND
    B2_8: P23
    B2_9: P24
    B2_10: GND
    B2_11: P25
    B2_12: P08
    B2_13: P07
    B2_14: IDSC
    B2_15: GND
    B2_16: P12
    B2_17: GND
    B2_18: P16
    B2_19: P20
    B2_20: P21
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Top L
    - charcoal
    - 12.9
    - 0.85
    - 0
    - 25.3
    - 1
    - 8
  - - Top R
    - charcoal
    - 44.9
    - 0.85
    - 0
    - 25.3
    - 1
    - 8
  - - IDC lower wall
    - charcoal
    - 28.9
    - 9
    - 0
    - 57.5
    - 1
    - 8
  - - Left wall
    - charcoal
    - 0.75
    - 4.9
    - 0
    - 1
    - 7
    - 8
  - - Right wall
    - charcoal
    - 57
    - 4.9
    - 0
    - 1
    - 7
    - 8
breakout_outline:
  outer:
  - - 0
    - 0
  - - 57.8
    - 0
  - - 57.8
    - 13.7
  - via:
    - 57.1
    - 15.4
    to:
    - 55.4
    - 16.1
  - - 40.3
    - 16.1
  - via:
    - 39.38
    - 16.48
    to:
    - 39
    - 17.4
  - - 39
    - 70.4
  - via:
    - 38.3
    - 72.1
    to:
    - 36.6
    - 72.8
  - - 21.2
    - 72.8
  - via:
    - 19.5
    - 72.1
    to:
    - 18.8
    - 70.4
  - - 18.8
    - 17.4
  - via:
    - 18.42
    - 16.48
    to:
    - 17.5
    - 16.1
  - - 2.4
    - 16.1
  - via:
    - 0.7
    - 15.4
    to:
    - 0
    - 13.7
photo_metrology:
  views:
  - image: G4 HTB1Jr1HBBmW 800
    source: Rear solder centres, upper IDC bank
    option: GPIO Board
    face: rear
    straight_on: true
    bounds_px:
    - 182
    - 150
    - 619
    - 700
    error_px: 3
    points_px:
      H1:
      - 598
      - 254
      H2:
      - 201
      - 252
      H3:
      - 452
      - 682
      H4:
      - 343
      - 682
      J3.1:
      - 580
      - 179
      J3.2:
      - 561
      - 179
      J3.3:
      - 542
      - 178
      J3.4:
      - 523
      - 178
      J3.5:
      - 503
      - 178
      J3.6:
      - 484
      - 178
      J3.7:
      - 465
      - 177
      J3.8:
      - 446
      - 177
      J3.9:
      - 426
      - 177
      J3.10:
      - 408
      - 177
      J3.11:
      - 389
      - 177
      J3.12:
      - 369
      - 177
      J3.13:
      - 350
      - 177
      J3.14:
      - 331
      - 177
      J3.15:
      - 312
      - 177
      J3.16:
      - 293
      - 177
      J3.17:
      - 274
      - 176
      J3.18:
      - 255
      - 176
      J3.19:
      - 236
      - 176
      J3.20:
      - 215
      - 176
      J4.1:
      - 580
      - 198
      J4.2:
      - 561
      - 198
      J4.3:
      - 541
      - 198
      J4.4:
      - 523
      - 197
      J4.5:
      - 503
      - 197
      J4.6:
      - 484
      - 197
      J4.7:
      - 465
      - 197
      J4.8:
      - 446
      - 197
      J4.9:
      - 427
      - 197
      J4.10:
      - 408
      - 197
      J4.11:
      - 389
      - 196
      J4.12:
      - 369
      - 196
      J4.13:
      - 350
      - 196
      J4.14:
      - 331
      - 196
      J4.15:
      - 312
      - 196
      J4.16:
      - 293
      - 196
      J4.17:
      - 274
      - 195
      J4.18:
      - 255
      - 195
      J4.19:
      - 235
      - 195
      J4.20:
      - 215
      - 195
    rows:
      J3:
        axis: x
        points:
        - J3.1
        - J3.2
        - J3.3
        - J3.4
        - J3.5
        - J3.6
        - J3.7
        - J3.8
        - J3.9
        - J3.10
        - J3.11
        - J3.12
        - J3.13
        - J3.14
        - J3.15
        - J3.16
        - J3.17
        - J3.18
        - J3.19
        - J3.20
      J4:
        axis: x
        points:
        - J4.1
        - J4.2
        - J4.3
        - J4.4
        - J4.5
        - J4.6
        - J4.7
        - J4.8
        - J4.9
        - J4.10
        - J4.11
        - J4.12
        - J4.13
        - J4.14
        - J4.15
        - J4.16
        - J4.17
        - J4.18
        - J4.19
        - J4.20
    axis: x
    pitch_points:
    - J3.1
    - J3.2
    - J3.3
    - J3.4
    - J3.5
    - J3.6
    - J3.7
    - J3.8
    - J3.9
    - J3.10
    - J3.11
    - J3.12
    - J3.13
    - J3.14
    - J3.15
    - J3.16
    - J3.17
    - J3.18
    - J3.19
    - J3.20
  - image: G8 Hbcf9d017ea4 800
    source: Front stem joints on kit image
    option: GPIO Board
    face: front
    straight_on: true
    bounds_px:
    - 77
    - 179
    - 388
    - 577
    error_px: 2.5
    points_px:
      H1:
      - 91
      - 251
      H2:
      - 374
      - 251
      H3:
      - 193
      - 562
      H4:
      - 272
      - 562
      J1.1:
      - 193
      - 276
      J1.2:
      - 193
      - 290
      J1.3:
      - 193
      - 304
      J1.4:
      - 193
      - 317
      J1.5:
      - 193
      - 331
      J1.6:
      - 193
      - 345
      J1.7:
      - 193
      - 358
      J1.8:
      - 193
      - 372
      J1.9:
      - 193
      - 386
      J1.10:
      - 193
      - 400
      J1.11:
      - 193
      - 414
      J1.12:
      - 193
      - 427
      J1.13:
      - 193
      - 441
      J1.14:
      - 193
      - 455
      J1.15:
      - 193
      - 468
      J1.16:
      - 193
      - 482
      J1.17:
      - 193
      - 496
      J1.18:
      - 193
      - 510
      J1.19:
      - 193
      - 524
      J1.20:
      - 193
      - 537
      J2.1:
      - 275
      - 276
      J2.2:
      - 275
      - 290
      J2.3:
      - 275
      - 304
      J2.4:
      - 275
      - 317
      J2.5:
      - 275
      - 331
      J2.6:
      - 275
      - 345
      J2.7:
      - 275
      - 358
      J2.8:
      - 275
      - 372
      J2.9:
      - 275
      - 386
      J2.10:
      - 275
      - 400
      J2.11:
      - 275
      - 414
      J2.12:
      - 275
      - 427
      J2.13:
      - 275
      - 441
      J2.14:
      - 275
      - 455
      J2.15:
      - 275
      - 468
      J2.16:
      - 275
      - 482
      J2.17:
      - 275
      - 496
      J2.18:
      - 275
      - 510
      J2.19:
      - 275
      - 524
      J2.20:
      - 275
      - 537
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
        - J1.7
        - J1.8
        - J1.9
        - J1.10
        - J1.11
        - J1.12
        - J1.13
        - J1.14
        - J1.15
        - J1.16
        - J1.17
        - J1.18
        - J1.19
        - J1.20
      J2:
        axis: y
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
        - J2.5
        - J2.6
        - J2.7
        - J2.8
        - J2.9
        - J2.10
        - J2.11
        - J2.12
        - J2.13
        - J2.14
        - J2.15
        - J2.16
        - J2.17
        - J2.18
        - J2.19
        - J2.20
    axis: y
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
    - J1.5
    - J1.6
    - J1.7
    - J1.8
    - J1.9
    - J1.10
    - J1.11
    - J1.12
    - J1.13
    - J1.14
    - J1.15
    - J1.16
    - J1.17
    - J1.18
    - J1.19
    - J1.20
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_20_pin
    pitch_mm: 2.54
    basis: Two fitted 20-way breadboard strips mate with standard breadboard grid. Shrouded row shares 19 intervals
      and length. A 2 mm pitch would imply only about 46 mm across the T.
    limits: Measure strip and IDC separately. Each estimate scales by actual over proposed pitch. Check fit
      on V2.4 before use.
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
| Breadboard strip · 20 fitted posts per side | unmatched |
| Box header · Keyed 2 x 20 socket surround with male pins | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
