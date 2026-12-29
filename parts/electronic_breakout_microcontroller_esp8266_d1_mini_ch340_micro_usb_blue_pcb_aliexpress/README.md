<!-- oomp:readme:start -->
# ESP8266 D1 Mini with Micro-USB

AI-generated CAD images and instructions. Errors possible.

## Summary

D1 MINI CH340

27 markers. No copper, drills or internal wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/esp8266/d1_mini/ch340/micro_usb/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/32630518881.html)

## Details

[oom.lt/c4d061](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress) · BIP39 **shadow loan funny weasel** · MD5-6 `C4D061`

PCB outline · 25.4 × 34.1 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: esp8266
taxonomy_5: d1_mini
taxonomy_6: ch340
taxonomy_7: micro_usb
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N017
webpage_aliexpress: https://www.aliexpress.com/item/32630518881.html
part_number_aliexpress: '32630518881'
sources: {listing: 'https://www.aliexpress.com/item/32630518881.html'}
title: ESP8266 D1 Mini with Micro-USB
description: Blue wireless board with a shielded module, two bare eight-position rows, reset switch and Micro-USB
  on the reverse.
variant: D1 MINI CH340
identity_evidence: Selected D1 MINI CH340, gallery 3 repeated in 6 and panel 3. Micro-USB, edge notch, two glass
  packages, 16-lead bridge and SLEEP pads distinguish this revision.
listing_review:
  checked: '2026-12-29'
  item: '32630518881'
  store: WCMCU Store
  selected_variant: D1 MINI CH340
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Gallery 1 compares the ports and header choices. Gallery 4 gives the Micro dimensions. Seller
      identifies ESP8266, ESP-12F and CH340 family. Exact radio suffix and bridge marks unreadable. No separate
      mounting bores evident.', 'Seller table gives D0-D8 as GPIO16,5,4,0,2,14,12,13,15. D1 SCL, D2 SDA, D3
      and D4 pulled up, LED on D4, D5-D8 SCK/MISO/MOSI/SS and D8 pulled down. Claims A0 and digital IO up to
      3.3 V.']
  conflicts: ['Gallery 2, 5 and 7 show Type-C at 25.6 x 34.2 mm. Ignore its dimensions. Generic voltage regulator
      fields and claim of 24 V maximum input lack support from this assembly.']
breakout_pcb_width: 25.4
breakout_pcb_height: 34.1
geometry_evidence: {registration: Gallery 4 selected Micro-USB layout. Seller marks 25.4 mm across antenna edge
    and 34.1 mm along side. Radio face up and USB down. Confirm bare edge and tolerances., calibration: 'D6
    nominal 25.4 by 34.1. Reject four-edge calibration as reset recess ends straight side before final fifth.
    Instead test conditional D1-compatible grid with actual RST, TX, 5V, 3V3 centres and reflected rear. Independent
    second pair A0 to RX within 0.06 of reference. Allow 0.45 mm from two centre readings and grid uncertainty.
    Front bounds 25.21 by 33.71, rear 24.82 by 33.88 agree within reading allowances 0.67 and 0.91. Other edge
    samples in edge_readings ordered top right bottom left. Span hypothesis only. Retain seller outline. Check
    grid and both edge margins on actual board.', outline: 'D6 antenna corners reach straight edges near (765,426)
    and (1090,682). Estimate R2. Reset step (365,596) to (368,619) and (263,667) at base. USB relief from (340,734)
    through (452,830). Simplified radii and depth. Thickness illustrative. Material and tolerances unknown.',
  contacts: 'G1 loose 8-pin strips. OOMP straight 8-way 1.70 first square and 1 mm drill inconsistent with round
    first lands. Left web just 0.05, below 0.5, right edge uncertain across views. No fit claim. J3 SLEEP appears
    open. J4 local indices of five rear socket tails. J5 and J6 round and elongated shell sites from D6 projected
    onto front. No shell net assumed. Dark pair (311,658) (339,645) adjacent to side actuator appears to be
    retention, not labelled contacts. Verify drill status.', parts: 'D6 8+8 side castellations and six bottom
    pads on daughter module. Soldered internal joints, not expansion header positions. G3 back two orange glass
    parts, five-lead regulator with partly readable code, SLEEP pads and RESET silk. Seller title CH340G but
    no separate crystal obvious. Suffix unverified. No flash size confirmation.'}
observed_interface: {reference: 'Gallery 3 radio up and USB down. Read also on mirrored reverse, top to bottom.',
  left: RST A0 D0 D5 D6 D7 D8 3V3, right: TX RX D1 D2 D3 D4 GND 5V}
open_questions: ['Check overhang, notch, antenna keepout, socket spacing, radio and bridge markings and verified
    supply and ADC limits.']
edge_readings:
  front:
  - - [826, 430]
    - &id002 [849, 449]
    - [1060, 622]
    - [1090, 645]
  - - [1085, 686]
    - &id003 [933, 754]
    - [800, 812]
    - [553, 921]
  - - [549, 917]
    - &id004 [454, 834]
    - [339, 734]
    - [264, 667]
  - - [366, 596]
    - &id001 [532, 525]
    - [649, 475]
    - [760, 428]
  rear:
  - - [501, 768]
    - &id012 [402, 689]
    - [299, 607]
  - - [306, 582]
    - &id013 [451, 517]
    - [613, 445]
  - - [719, 421]
    - &id014 [758, 448]
    - [864, 525]
    - [946, 586]
  - - [555, 771]
    - &id011 [739, 685]
    - [946, 587]
study_review: {checked: '2026-12-29', option: D1 MINI CH340, evidence: 'WCMCU 32630518881 D1 MINI CH340. Selected
    G3 = G6 = D3. Zoomed underside and read both faces. Archive 20261229T151121115470Z includes D6 and D1 IDE
    menu. G1 loose strip choices, G4 = D6 Micro dimensions. Exclude G2 G5 G7 and D4 D5 Type C. Expanded specs
    generic. Seller table and RST through 5V silk agree. No PDF link.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/32630518881.html
  option: D1 MINI CH340
  question: Does this match the D1 header grid and the sleep jumper of the reference board?
  sources:
  - {url: 'https://www.wemos.cc/en/latest/_static/files/sch_d1_mini_v3.0.0.pdf', status: candidate, match: 'Same
      header order, Micro USB and 16-lead serial interface, different radio implementation.', finding: Reference
      SJ1 connects GPIO16 and RST. U3 is CH340C., use: Check link function and chip on delivery. Do not transfer
      the circuit.}
  - {url: 'https://www.wemos.cc/en/latest/d1/d1_mini.html', status: candidate, match: Newer Type C board., finding: 34.2
      by 25.6 matches excluded G5., use: Keep D6 dimensions. Verify analog divider before using A0.}
  - {url: 'https://www.studiopieters.nl/esp32-s2-mini-pinout/', status: candidate, match: Different S2 board
      with compatible outer rows. Local KiCad 10.99 RF_Module.pretty/WEMOS_D1_mini_light.kicad_mod also checked.,
    finding: D1 compatible span 22.86 and pitch 2.54. Local reference endpoints at y 0 and 17.78., use: 'Conditional
      measurement grid only, no footprint imported.'}
  next_check: Measure all edges, hole centres, spacing, notch and port lead pattern. Check regulator, RF keepout,
    rear switch tabs, supply, ADC, link and USB continuity on a sample.
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: Shield up, antenna above, Micro USB below. Millimetres right and down from upper left bounding
  corner. No dedicated fixing holes seen.
photo_metrology:
  views:
  - image: D6 description-06.avif 1360 square
    option: D1 MINI CH340
    face: front
    bounds_px:
    - *id001
    - *id002
    - *id003
    - *id004
    plane:
      px:
      - &id005 [690, 471]
      - &id008 [979, 709]
      - &id010 [681, 843]
      - &id007 [397, 597]
      mm:
      - [0, 0]
      - [22.86, 0]
      - [22.86, 17.78]
      - [0, 17.78]
      check_span_px:
      - &id006 [649, 489]
      - &id009 [937, 729]
      check_span_mm: 22.86
      max_error_mm: 0.45
    source: Conditional grid check. Two eight-way rows and G1 loose strips, D1 fit standard. Verify independently
      against D6 outline.
    error_px: 3
    points_px:
      J1.1: *id005
      J1.2: *id006
      J1.3: [608, 506]
      J1.4: [566, 524]
      J1.5: [525, 542]
      J1.6: [483, 560]
      J1.7: [440, 579]
      J1.8: *id007
      J2.1: *id008
      J2.2: *id009
      J2.3: [895, 747]
      J2.4: [853, 767]
      J2.5: [810, 785]
      J2.6: [768, 805]
      J2.7: [725, 824]
      J2.8: *id010
      J5.1: [456, 714]
      J5.2: [516, 767]
      J6.1: [396, 721]
      J6.2: [486, 801]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8]
      J5:
        axis: x
        points: [J5.1, J5.2]
      J6:
        axis: x
        points: [J6.1, J6.2]
  - image: G3 gallery-03.avif 960 square, lower
    option: D1 MINI CH340
    face: rear
    bounds_px:
    - *id011
    - *id012
    - *id013
    - *id014
    plane:
      px:
      - &id018 [610, 732]
      - &id015 [386, 556]
      - &id017 [606, 458]
      - &id020 [833, 627]
      mm:
      - [0, 0]
      - [22.86, 0]
      - [22.86, 17.78]
      - [0, 17.78]
      check_span_px:
      - &id019 [643, 716]
      - &id016 [418, 542]
      check_span_mm: 22.86
      max_error_mm: 0.45
    source: Conditional grid check. Two eight-way rows and G1 loose strips, D1 fit standard. Verify independently
      against D6 outline.
    error_px: 3
    points_px:
      J1.1: *id015
      J1.2: *id016
      J1.3: [450, 528]
      J1.4: [482, 514]
      J1.5: [513, 500]
      J1.6: [544, 486]
      J1.7: [575, 472]
      J1.8: *id017
      J2.1: *id018
      J2.2: *id019
      J2.3: [675, 702]
      J2.4: [707, 686]
      J2.5: [738, 671]
      J2.6: [770, 656]
      J2.7: [801, 642]
      J2.8: *id020
      J3.1: [572, 640]
      J3.2: [587, 652]
      J4.1: [734, 514]
      J4.2: [741, 519]
      J4.3: [747, 524]
      J4.4: [754, 529]
      J4.5: [761, 534]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8]
      J3:
        axis: x
        points: [J3.1, J3.2]
      J4:
        axis: x
        points: [J4.1, J4.2, J4.3, J4.4, J4.5]
mounting_holes: []
electronics: {function: ESP8266 controller with USB serial programming and two expansion rows., placement_assumption: 'Radio
    front, rear socket and switch. Loose headers excluded.', matching_notes: 'OOMP electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    rejected for land shape and web. electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329
    lacks footprint. electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c and ch340g both 1.27
    SOP16, marking unresolved.', unknowns: 'Header fit, link state, RF suffix, current and voltage limits, passives
    and routing.'}
components:
- {item: Expansion strips, marking: Bare 8-way rows, status: unmatched, quantity: 2}
- {item: Sleep jumper, marking: SLEEP, status: unmatched, quantity: 1}
- {item: Micro USB, marking: '5 tails, 4 retainers', status: unmatched, quantity: 1}
- {item: Radio module, marking: ESP-12 family, status: unmatched, quantity: 1}
- {item: Bridge, marking: 16 leads, status: unmatched, quantity: 1}
- {item: Reset switch, marking: RESET, status: unmatched, quantity: 1}
- {item: Glass parts, marking: Unmarked, status: unmatched, quantity: 2}
- {item: Regulator candidate, marking: Five leads, status: unmatched, quantity: 1}
- {item: Other small ICs, marking: Three leads, status: unmatched, quantity: 2}
- {item: Indicator, marking: Near antenna, status: unmatched, quantity: 1}
- {item: Passives, marking: Values unreadable, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Radio up. Antenna at top. Rear projected.
  numbering: Both edge rows down. Short rows left to right.
  row_order: J3 sleep, J4 USB tails and J5 to J6 shell sites.
  placement: Rear Micro USB. Loose strips omitted.
  mounting_note: No mounting bores seen. Leave antenna clear.
  model_note: 27 markers. No copper, drills or internal wiring.
  pinout_note: Verify SLEEP link, USB joints and supply levels. Rear features projected onto radio face.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    inventory_item: Expansion strips
    location_only: true
    location_basis: D6 and G3 projected, conditional D1 grid. Bare header row.
    face: front
    pad1_mm: [0.9, 7.55]
    pitch_mm: 2.54
    marker_mm: 1.22
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [RST, A0, D0, D5, D6, D7, D8, V33]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_8
    inventory_item: Expansion strips
    location_only: true
    location_basis: D6 and G3 projected, conditional D1 grid. Bare header row.
    face: front
    pad1_mm: [23.76, 7.55]
    pitch_mm: 2.54
    marker_mm: 1.22
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [TX, RX, D1, D2, D3, D4, GND, V5]
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Sleep jumper
    location_only: true
    location_basis: G3 rear, SLEEP link ends.
    face: rear
    pad1_mm: [14.95, 11.47]
    pitch_mm: 1.54
    marker_mm: 0.9
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [SL, SR]
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_5
    inventory_item: Micro USB
    location_only: true
    location_basis: G3 rear five exposed joints, function unverified.
    face: rear
    pad1_mm: [10.65, 28.01]
    pitch_mm: 0.68
    marker_mm: 0.38
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5]
    signals: [U1, U2, U3, U4, U5]
    label_edge: bottom
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Micro USB
    location_only: true
    location_basis: D6 shell retention, local order and rounded estimates. Unverified slots.
    face: front
    pad1_mm: [9.9, 28.32]
    pitch_mm: 4.88
    marker_mm: 0.65
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [T1, T2]
    label_edge: bottom
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: Micro USB
    location_only: true
    location_basis: D6 shell retention, local order and rounded estimates. Unverified slots.
    face: front
    pad1_mm: [8.7, 31]
    pitch_mm: 7.34
    marker_mm: 0.95
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [T3, T4]
    label_edge: bottom
  pin_descriptions: {RST: Reset input, A0: 'ADC, check divider', D0: 'GPIO16, wake I/O', D5: 'GPIO14, SPI clock',
    D6: 'GPIO12, SPI MISO', D7: 'GPIO13, SPI MOSI', D8: 'GPIO15, SPI select', V33: 3.3 V rail, TX: UART transmit,
    RX: UART receive, D1: 'GPIO5, I2C clock', D2: 'GPIO4, I2C data', D3: 'GPIO0, boot strap', D4: 'GPIO2, LED
      per seller', GND: Ground return, V5: '5 V rail, verify', SL: Sleep link left, SR: Sleep link right, U1: 'USB
      tail 1, unknown', U2: 'USB tail 2, unknown', U3: 'USB tail 3, unknown', U4: 'USB tail 4, unknown', U5: 'USB
      tail 5, unknown', T1: 'Shell site 1, verify', T2: 'Shell site 2, verify', T3: 'Shell site 3, verify',
    T4: 'Shell site 4, verify'}
  survey:
  - [Expansion, Two bare rows]
  - [Link, SLEEP on rear]
  - [USB, 5 tails and 4 tabs]
  - [Scope, Positions only]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 9
  detail_refs: [J4, J5, J6]
  detail_title: Micro USB tail and shell
  pin_names: {V33: 3V3, V5: 5V}
breakout_outline:
  outer:
  - [2, 0]
  - [23.4, 0]
  - via: [24.814214, 0.585786]
    to: [25.4, 2]
  - [25.4, 34.1]
  - [17, 34.1]
  - via: [16.765685, 33.534315]
    to: [16.2, 33.3]
  - [8.8, 33.3]
  - via: [8.234315, 33.534315]
    to: [8, 34.1]
  - [1.7, 34.1]
  - [1.7, 28.3]
  - via: [1.202082, 27.097918]
    to: [0, 26.6]
  - [0, 2]
  - via: [0.585786, 0.585786]
    to: [2, 0]
study_geometry:
  contact_relief_mm: 0.04
  basis: Envelope estimates only. D6 module base and side pad projections. G3 lower view rear placement near
    span midpoints. Antenna pattern illustrative, not RF artwork. No continuity implied. Verify antenna exclusion
    zone, solder, height, cable overhang and button travel. Switch retention drill status unknown.
  boxes:
  - [Module, charcoal, 12.39, 11.66, 0, 15.95, 23.42, 1.03]
  - [Shield, silver, 12.39, 13.75, 1.03, 14.87, 13.83, 2.06]
  - [LED, ivory, 19.33, 5.92, 1.03, 1.48, 0.89, 0.7]
  - [USB, silver, 12.16, 31.62, -4.38, 7.62, 5.95, 2.78]
  - [Opening, charcoal, 12.16, 34.62, -4.15, 6.8, 0.05, 2.27]
  - [Tongue, graphite, 12.16, 34.67, -3.75, 5.4, 0.05, 0.52]
  - [Reset, silver, 3.38, 30.75, -3.56, 3.1, 5.23, 1.96]
  - [Cap, charcoal, 1.25, 30.75, -3.18, 1.16, 2.18, 1.31]
  - [Bridge, charcoal, 12.16, 18.74, -3.28, 9.98, 3.94, 1.56]
  - [Reg, charcoal, 21.07, 31, -2.7, 1.6, 2.9, 1.1]
  - [Lead0_-1, silver, 7.715, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio0_-1, silver, 4.390000000000001, 6.78, 0, 1.62, 1.23, 0.73]
  - [Lead0_1, silver, 7.715, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio0_1, silver, 20.39, 6.78, 0, 1.62, 1.23, 0.73]
  - [Lead1_-1, silver, 8.985, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio1_-1, silver, 4.390000000000001, 8.78, 0, 1.62, 1.23, 0.73]
  - [Lead1_1, silver, 8.985, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio1_1, silver, 20.39, 8.78, 0, 1.62, 1.23, 0.73]
  - [Lead2_-1, silver, 10.255, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio2_-1, silver, 4.390000000000001, 10.78, 0, 1.62, 1.23, 0.73]
  - [Lead2_1, silver, 10.255, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio2_1, silver, 20.39, 10.78, 0, 1.62, 1.23, 0.73]
  - [Lead3_-1, silver, 11.525, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio3_-1, silver, 4.390000000000001, 12.78, 0, 1.62, 1.23, 0.73]
  - [Lead3_1, silver, 11.525, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio3_1, silver, 20.39, 12.78, 0, 1.62, 1.23, 0.73]
  - [Lead4_-1, silver, 12.795, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio4_-1, silver, 4.390000000000001, 14.78, 0, 1.62, 1.23, 0.73]
  - [Lead4_1, silver, 12.795, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio4_1, silver, 20.39, 14.78, 0, 1.62, 1.23, 0.73]
  - [Lead5_-1, silver, 14.065, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio5_-1, silver, 4.390000000000001, 16.78, 0, 1.62, 1.23, 0.73]
  - [Lead5_1, silver, 14.065, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio5_1, silver, 20.39, 16.78, 0, 1.62, 1.23, 0.73]
  - [Lead6_-1, silver, 15.335, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio6_-1, silver, 4.390000000000001, 18.78, 0, 1.62, 1.23, 0.73]
  - [Lead6_1, silver, 15.335, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio6_1, silver, 20.39, 18.78, 0, 1.62, 1.23, 0.73]
  - [Lead7_-1, silver, 16.605, 16.189999999999998, -2.08, 0.45, 1.16, 0.48]
  - [Radio7_-1, silver, 4.390000000000001, 20.78, 0, 1.62, 1.23, 0.73]
  - [Lead7_1, silver, 16.605, 21.29, -2.08, 0.45, 1.16, 0.48]
  - [Radio7_1, silver, 20.39, 20.78, 0, 1.62, 1.23, 0.73]
  - [Base0, silver, 7.39, 23.43, 0, 1.13, 1.53, 0.7]
  - [Base1, silver, 9.39, 23.43, 0, 1.13, 1.53, 0.7]
  - [Base2, silver, 11.39, 23.43, 0, 1.13, 1.53, 0.7]
  - [Base3, silver, 13.39, 23.43, 0, 1.13, 1.53, 0.7]
  - [Base4, silver, 15.39, 23.43, 0, 1.13, 1.53, 0.7]
  - [Base5, silver, 17.39, 23.43, 0, 1.13, 1.53, 0.7]
  - [Part0, charcoal, 6.51, 11.99, -2.42, 0.85, 1.92, 0.82]
  - [Part1, charcoal, 7.75, 11.99, -2.42, 0.85, 1.92, 0.82]
  - [Part2, charcoal, 9.36, 12.28, -2.42, 0.85, 1.92, 0.82]
  - [Part3, ivory, 12.5, 12.64, -2.42, 0.85, 1.92, 0.82]
  - [Part4, ivory, 13.66, 12.64, -2.42, 0.85, 1.92, 0.82]
  - [Part5, ivory, 15.9, 13.65, -2.42, 0.85, 1.92, 0.82]
  - [Part6, charcoal, 17.8, 25.34, -2.42, 0.85, 1.92, 0.82]
  - [Part7, ivory, 20.78, 28.11, -2.42, 0.85, 1.92, 0.82]
  - [Part8, ivory, 20.78, 26.98, -2.42, 0.85, 1.92, 0.82]
  - [Part9, ivory, 23.36, 31.1, -2.42, 0.85, 1.92, 0.82]
  - [Glass0, amber, 8.52, 23.82, -3.3, 3.7, 1.65, 1.7]
  - [Glass1, amber, 8.52, 26.07, -3.3, 3.7, 1.65, 1.7]
  - [Antenna0, amber, 6.45, 3.815, 1.03, 0.45, 5.66, 0.02]
  - [Antenna1, amber, 7.815, 1.21, 1.03, 3.18, 0.45, 0.02]
  - [Antenna2, amber, 9.18, 3.045, 1.03, 0.45, 4.12, 0.02]
  - [Antenna3, amber, 10.28, 4.88, 1.03, 2.65, 0.45, 0.02]
  - [Antenna4, amber, 11.38, 3.045, 1.03, 0.45, 4.12, 0.02]
  - [Antenna5, amber, 12.65, 1.21, 1.03, 2.99, 0.45, 0.02]
  - [Antenna6, amber, 13.92, 3.045, 1.03, 0.45, 4.12, 0.02]
  - [Antenna7, amber, 15.065, 4.88, 1.03, 2.74, 0.45, 0.02]
  - [Antenna8, amber, 16.21, 3.045, 1.03, 0.45, 4.12, 0.02]
  - [Antenna9, amber, 17.2, 1.21, 1.03, 2.43, 0.45, 0.02]
  - [Antenna10, amber, 18.19, 2.94, 1.03, 0.45, 3.91, 0.02]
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
| Expansion strips · Bare 8-way rows | unmatched |
| Sleep jumper · SLEEP | unmatched |
| Micro USB · 5 tails, 4 retainers | unmatched |
| Radio module · ESP-12 family | unmatched |
| Bridge · 16 leads | unmatched |
| Reset switch · RESET | unmatched |
| Glass parts · Unmarked | unmatched |
| Regulator candidate · Five leads | unmatched |
| Other small ICs · Three leads | unmatched |
| Indicator · Near antenna | unmatched |
| Passives · Values unreadable | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
