<!-- oomp:readme:start -->
# ESP32-2432S028R resistive touch display

AI-generated CAD images and instructions. Errors possible.

## Summary

1 display

33 contact markers. No conductor or header drill geometry.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/esp32/2432s028r/resistive_touch/yellow_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009291140081.html)

## Details

[oom.lt/1e0724](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress) · BIP39 **bulk decrease curve glare** · MD5-6 `1E0724`

PCB outline · 86 × 50 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: esp32
taxonomy_5: 2432s028r
taxonomy_6: resistive_touch
taxonomy_7: yellow_pcb
taxonomy_14: aliexpress
intake_queue_id: N021
webpage_aliexpress: https://www.aliexpress.com/item/1005009291140081.html
part_number_aliexpress: '1005009291140081'
sources: {listing: 'https://www.aliexpress.com/item/1005009291140081.html'}
title: ESP32-2432S028R resistive touch display
description: Yellow ESP32 development board with 320 x 240 TFT, resistive touch, RGB LED, speaker output and
  TF slot.
variant: 1 display
identity_evidence: Gallery 11 selected 1 display. Four corner bores and exposed yellow PCB. Panel 6 rear has
  ESP32 radio, Micro-USB and expansion sockets. Excludes default case and separate ILI9341 display without ESP32.
listing_review:
  checked: '2026-12-29'
  item: '1005009291140081'
  store: STEM Hub Store
  selected_variant: 1 display
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Galleries 1-7 show assemblies and calibration. Options 8-10 and 12-13 include cases or multiple
      units. Seller specifies ILI9341, 43.2 x 57.6 mm display area, RGB 65K, 5 V and approximately 115 mA.',
    'Panel 6 diagram labels ESP-WROOM-32, XPT2046, CH340C, 25Q32, 8002A and two AMS1117 devices. Panel 7 indicates
      LDR on IO34 and TF MISO/MOSI/SCK/CS on IO19/23/18/5. Panel 8 shows V1.2 near card slot. Check against
      actual assembly.']
  conflicts: [Panel 6 calls CN1 second contact NC when counted from ground. Panel 8 says GPIO22 is connected
      there. Check continuity. GPIO21 is reportedly shared with the backlight.]
breakout_pcb_width: 86
breakout_pcb_height: 50
geometry_evidence: {registration: 'Seller module size 50 x 86 mm assigned in landscape as shown on panel 6,
    rear up, USB left. Nominal only. Confirm bare outline, four bores and tolerance.', scale: 'Nominal module
    size confirmed by bare board dimensions in Jingcai p6. D6 spans x29–949 and y25–557 excluding socket overhang,
    about 10.7 pixels per mm. Error allowance 5 px for edge blur, slight perspective and annotations. Tail steps
    read to about 1–2 px locally. D6 H1 to H2 about 78.71 and H1 to H3 42.21. Use dimension arrows. No thickness
    or tolerance given. Material unknown.', shape: 'Jingcai p6 embedded image 800 by 800, clockwise 90 into
    reading frame. Display face, notch on right. Corner tangents near 4 mm inset. Antenna step at x670 compared
    to x719 edge, y314 to 452. Estimate 6.6 mm deep from y15.8 to 34.4. D6 antenna starts near x881. Bore diameter
    3.20 from R1.60. Verify before assembly. USB tabs, TFT flex and antenna clearance require physical inspection.',
  contacts: 'P1 P4 CN1 P3 locations on D6 soldered ends. D6 says PH1.25, D8 corroborates four joints per expansion
    socket. Assume 1.25 grid, means 1.22,1.22,1.31,1.28 mm. D6 voltage test lands S5 S1 S3 and S2 S4 near R1
    retained as separate positions. USB five tails top down per D7, 0.66 pitch estimate. TF nine visible joints
    D6 mean 1.075. Read D6 labels in the socket crop from left to right as CD DAT1 DAT0 VSS CLK VDD CMD CD DAT2.
    Second CD is annotated IO5 TF_CS. First CD function unverified. Thin shell anchors and unseen contacts omitted.
    No mating pin numbering or drill sizes inferred. Case hardware and display bond pads under glass excluded.',
  parts: 'D6 Espressif module reads ESP-WROOM-32 Revision 3, CH340C, XPT2046 and 25Q32 printed annotations,
    8002A and 2 × AMS1117 per diagram. D6 cap positions C1–13 include multiple 10uF callouts. 103 and 102 resistors,
    three R G B series sites and R21 at IO34. Confirm values and actual fitted models, including flash, on unit.'}
observed_interface: {reference: 'Panel 6 annotated rear, USB left. PH 1.25 labels are seller designations only.',
  P1_top_down: VIN TX RX GND, P4_left_right: VO1 VO2, CN1_left_right: 3V3 IO27 disputed GND, P3_left_right: IO21
    IO22 IO35 GND}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S607c180b82984aa3a73c9e5500c30cc9V.pdf', status: Generic
    universal safety information. Model and dimensions not specific to the display.}
open_questions: ['Verify USB and connector revision, housing pin numbering, CN1 conflict, connector spacing,
    board thickness, bore pattern, flex and antenna clearances.']
study_review: {checked: '2026-12-29', option: 1 display, evidence: 'STEM Hub Store 1005009291140081 switched
    only 1 case to 1 display. G11 zoom and G2–13, expanded description and specs, D1–8. Capture 20261229T153426331946Z.
    Video every second 0–14 shows supplier montage. D1 option comparison, D2 stylus, D3–4 acrylic, D5 case,
    D6 component map and D7 and D8 close-ups. G7 shows CN1 example. D8 V1.2 microSD side. D6 USB left and four
    corner bores, antenna exposed through right cut. G11 shows opposite face turned so notch at right. Case,
    wiring and stylus excluded.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005009291140081.html
  option: 1 display
  question: Can single Micro USB geometry be confirmed and can the CN1 disagreement be resolved?
  sources:
  - {url: 'https://mischianti.org/wp-content/uploads/2025/04/ESP32-2432S028-Specifications-EN.pdf', status: matched,
    match: 'Shenzhen Jingcai ESP32-2432S028R, p5 arrangement matches Micro USB, TF socket, radio, P1 and P4,
      expansion, buttons and four bores.', finding: 'Page 6 centre spans 78 and 42, all offsets 4, leader R1.60
      to opening. Antenna cut. 86 by 50 and 57.6 by 43.2 active.', use: Apply outline and bores after D6 cross-check.
      Not a wiring authority for this PCB revision.}
  - {url: 'https://randomnerdtutorials.com/esp32-cheap-yellow-display-cyd-pinout-esp32-2432s028r/', status: candidate,
    match: Same module designation. D7–8 appear to reuse tutorial information., finding: 'GPIO22 shared between
      CN1 and P3, GPIO21 controls backlight. Speaker control GPIO26.', use: Not independent proof against D6
      NC. Retain disputed position and verify continuity.}
  next_check: Confirm CN1 third from left against P3 GPIO22 on delivery, USB suffix, actual connector series
    and clearances. Measure bore plating and rim, board and display stack, verify chip suffixes, S pads and
    TF routing.
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: Component side facing viewer, single Micro USB left. Coordinates in mm from top left, Y down.
  Hole offsets from centre Y up. Screen on opposite side.
photo_metrology:
  views:
  - image: D6 description-06.avif 970 by 600 annotated component face
    option: 1 display
    source: Seller module and Jingcai size p6, joint estimates at labels over solder in D6. USB left.
    face: front
    straight_on: true
    bounds_px: [29, 25, 949, 557]
    size_mm: [86, 50]
    error_px: 5
    points_px:
      J1.1: [89, 173]
      J1.2: [89, 186]
      J1.3: [89, 199]
      J1.4: [89, 212]
      J2.1: [316, 75]
      J2.2: [329, 75]
      J3.1: [598, 500]
      J3.2: [612, 500]
      J3.3: [626, 500]
      J3.4: [640, 500]
      J4.1: [767, 501]
      J4.2: [781, 501]
      J4.3: [794, 501]
      J4.4: [808, 501]
      J5.1: [211, 355]
      J5.2: [237, 355]
      J5.3: [259, 355]
      J6.1: [932, 117]
      J6.2: [931, 157]
      J7.1: [371, 392]
      J7.2: [383, 392]
      J7.3: [394, 392]
      J7.4: [406, 392]
      J7.5: [417, 392]
      J7.6: [428, 392]
      J7.7: [440, 392]
      J7.8: [451, 392]
      J7.9: [463, 392]
      J8.1: [89, 382]
      J8.2: [89, 389]
      J8.3: [89, 396]
      J8.4: [89, 403]
      J8.5: [89, 410]
      H1: [68, 67]
      H2: [910, 69]
      H3: [74, 516]
      H4: [905, 518]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4]
      J2:
        axis: x
        points: [J2.1, J2.2]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4]
      J4:
        axis: x
        points: [J4.1, J4.2, J4.3, J4.4]
      J5:
        axis: x
        points: [J5.1, J5.2, J5.3]
      J6:
        axis: y
        points: [J6.1, J6.2]
      J7:
        axis: x
        points: [J7.1, J7.2, J7.3, J7.4, J7.5, J7.6, J7.7, J7.8, J7.9]
      J8:
        axis: y
        points: [J8.1, J8.2, J8.3, J8.4, J8.5]
  - image: Jingcai p6 embedded 800 square rotated clockwise 90 for measurement, display face
    option: 1 display
    source: Report shows 4 mm margins and 78 and 42 centre spans. Align USB on left and reflect Y via rotation
      before horizontal mirror.
    face: rear
    straight_on: true
    rotate_cw: 180
    bounds_px: [83, 197, 719, 568]
    size_mm: [86, 50]
    error_px: 2
    points_px:
      H1: [113, 537]
      H2: [689, 537]
      H3: [113, 228]
      H4: [689, 228]
  corroboration:
  - span: [H1, H2]
    mm: 78
    error_mm: 0.05
    source: Jingcai p6 centre arrow
    option: 1 display
    independent: false
  - span: [H1, H3]
    mm: 42
    error_mm: 0.05
    source: Jingcai p6 centre arrow
    option: 1 display
    independent: false
mounting_holes:
- [-39, 21]
- [39, 21]
- [-39, -21]
- [39, -21]
hole_diameter_mm: 3.2
breakout_outline:
  outer:
  - [4, 0]
  - [82, 0]
  - via: [84.828427, 1.171573]
    to: [86, 4]
  - [86, 15.8]
  - [79.4, 15.8]
  - [79.4, 34.4]
  - [86, 34.4]
  - [86, 46]
  - via: [84.828427, 48.828427]
    to: [82, 50]
  - [4, 50]
  - via: [1.171573, 48.828427]
    to: [0, 46]
  - [0, 4]
  - via: [1.171573, 1.171573]
    to: [4, 0]
electronics: {function: ESP32 resistive touchscreen controller and ILI9341 display., placement_assumption: Rear
    electronics used as front of drawing. Screen on reverse., matching_notes: Local electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf
    lacks footprint and unconfirmed housing. Micro USB 4UCON 20329 lacks footprint. No microsd or XPT2046 matching
    result. OOMP WROOM 32E N8 is a different revision. CH340C SOP16 plausible from D6 only., unknowns: 'JST
    family, S labels, SD switch, connector rating, internal routing, board thickness, LED roles and power limits.'}
components:
- {item: Four-way sockets, marking: P1 CN1 P3, status: unmatched, quantity: 3}
- {item: Speaker socket, marking: P4, status: unmatched, quantity: 1}
- {item: Test lands, marking: S1 to S5, status: unmatched, quantity: 5}
- {item: Card socket, marking: TF, status: unmatched, quantity: 1}
- {item: USB socket, marking: Micro USB, status: unmatched, quantity: 1}
- {item: Radio, marking: ESP-WROOM-32, status: unmatched, quantity: 1}
- {item: TFT and touch, marking: ILI9341 per seller, status: unmatched, quantity: 1}
- {item: Touch controller, marking: XPT2046, status: unmatched, quantity: 1}
- {item: USB bridge, marking: CH340C, status: unmatched, quantity: 1}
- {item: Audio amplifier, marking: 8002A, status: unmatched, quantity: 1}
- {item: Flash, marking: 25Q32, status: unmatched, quantity: 1}
- {item: Regulators, marking: AMS1117, status: unmatched, quantity: 2}
- {item: Buttons, marking: BOOT and RESET, status: unmatched, quantity: 2}
- {item: RGB LED, marking: LED1, status: unmatched, quantity: 1}
- {item: Light sensor, marking: R21, status: unmatched, quantity: 1}
- {item: Small transistors, marking: A29T and J3Y, status: unmatched, quantity: 3}
- {item: Passives, marking: '103, 102 and tan parts', status: unmatched}
interface:
  kind: mixed
  mask: Yellow
  orientation: Electronics up. Micro USB at left. Display underneath.
  numbering: Vertical rows down and horizontal rows across from left.
  row_order: P1 P4 CN1 P3, test pads, card and USB joints.
  placement: No case or cables.
  mounting_note: Four 3.2 mm bores. Leave antenna and card opening clear.
  model_note: 33 contact markers. No conductor or header drill geometry.
  pinout_note: J3.3 is disputed. Check CN1 against P3. Card and USB numbers follow visible joints only.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Four-way sockets
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [5.61, 13.87]
    pitch_mm: 1.25
    marker_mm: 0.68
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [VIN, TX, RX, G1]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Speaker socket
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [26.81, 4.7]
    pitch_mm: 1.25
    marker_mm: 0.68
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [VO1, VO2]
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Four-way sockets
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [53.28, 44.65]
    pitch_mm: 1.25
    marker_mm: 0.68
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [V33, IO27, Q22, G2]
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Four-way sockets
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [69.03, 44.74]
    pitch_mm: 1.25
    marker_mm: 0.68
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [IO21, IO22, IO35, G3]
    label_edge: bottom
  - ref: J5
    family: contact_row
    id: study_contact_row_3
    inventory_item: Test lands
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [17.06, 31.02]
    pitch_mm: 2.24
    marker_mm: 1.27
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [S5, S1, S3]
    label_edge: bottom
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: Test lands
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [84.37, 8.65]
    pitch_mm: 3.76
    marker_mm: 1.27
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [S2, S4]
    label_edge: right
  - ref: J7
    family: contact_row
    id: study_contact_row_9
    inventory_item: Card socket
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [31.97, 34.49]
    pitch_mm: 1.075
    marker_mm: 0.62
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    signals: [T1, T2, T3, T4, T5, T6, T7, T8, T9]
    label_edge: bottom
  - ref: J8
    family: contact_row
    id: study_contact_row_5
    inventory_item: USB socket
    location_only: true
    location_basis: D6 physical joints, local names only. Pitch estimated. No copper or routing.
    face: front
    pad1_mm: [5.61, 33.55]
    pitch_mm: 0.66
    marker_mm: 0.35
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5]
    signals: [U5, DM, DP, NC, UG]
    label_edge: left
  pin_descriptions: {VIN: 'P1 supply, verify', TX: P1 UART transmit, RX: P1 UART receive, G1: P1 ground, VO1: P4
      speaker out 1, VO2: P4 speaker out 2, V33: CN1 3.3 V rail, IO27: CN1 GPIO27, Q22: CN1 NC or GPIO22, G2: CN1
      ground, IO21: P3 backlight / IO21, IO22: P3 GPIO22, IO35: P3 GPIO35 input, G3: P3 ground, S5: TFT 3.3
      V test, S1: Ground test, S3: 5 V test per diagram, S2: ESP supply test, S4: Ground test, U5: USB 5 V label,
    DM: USB data minus, DP: USB data plus, NC: USB marked NC, UG: USB ground, T1: 'TF detect, verify', T2: TF
      DAT1, T3: TF DAT0 / MISO, T4: TF ground, T5: TF clock, T6: TF 3.3 V rail, T7: TF CMD / MOSI, T8: TF DAT3
      / CS, T9: TF DAT2}
  survey:
  - [Display, 57.6 × 43.2 active]
  - [CN1, NC or GPIO22]
  - [S1 to S5, Verify before use]
  - [Scope, 33 markers only]
  guide_layout: indexed_rows
  single_table: true
  key_columns: 1
  key_wrap: 11
  landscape_details: true
  detail_refs: [J7]
  second_detail_refs: [J8]
  detail_title: A Card / B Micro USB
  pin_names: {V33: 3V3, Q22: '?22', G1: GND, G2: GND, G3: GND, U5: 5V, DM: D-, DP: D+, UG: GND}
study_geometry:
  contact_relief_mm: 0.04
  basis: D6 projected envelopes with adjacent D5 and D8 views. Jingcai p6 display boundaries give about 69.2
    mm glass stack width. 57.6 by 43.2 nominal window shown centred. Estimate radio antenna in recess. Thickness,
    relief, post and socket heights, flex path, optical borders, cable and card clearance unverified. Passive
    groups illustrative. Verify sample.
  boxes:
  - [Display, silver, 43, 25, -5.75, 69.2, 49.5, 4.15]
  - [Bezel, charcoal, 43, 25, -6.37, 68.7, 49.5, 0.62]
  - [Glass, graphite, 43, 25, -6.55, 57.6, 43.2, 0.18]
  - [LDR, ivory, 82.1, 10.67, -2.52, 3, 5, 0.92]
  - [Radio, charcoal, 73.87, 25.14, 0, 24.98, 17.93, 0.9]
  - [Shield, silver, 70.66, 25.14, 0.9, 17.54, 16.75, 2.48]
  - [Card, silver, 38.27, 42.83, 0, 14.57, 15.3, 1.94]
  - [Slot, charcoal, 38.27, 50.52, 0.87, 12.15, 0.09, 1.18]
  - [USB, silver, 1.65, 34.87, 0, 5.84, 7.6, 2.7]
  - [Mouth, charcoal, -1.3, 34.87, 1.25, 0.06, 6.6, 2.04]
  - [Insert, graphite, -1.37, 34.87, 0.84, 0.08, 5.55, 0.48]
  - [LED, ivory, 53.96, 38.55, 0, 5, 5, 1.45]
  - [P1, ivory, 2.18, 15.74, 0, 4.99, 10.32, 3.18]
  - [P1Slot, graphite, -0.345, 15.74, 1.55, 0.06, 6.35, 1.98]
  - [P4, ivory, 27.41, 2.09, 0, 8.11, 4.28, 3.18]
  - [P4Slot, graphite, 27.41, -0.08, 1.55, 4.5, 0.06, 1.98]
  - [CN1, ivory, 55.16, 47.71, 0, 10.31, 4.46, 3.18]
  - [CN1Slot, graphite, 55.16, 49.97, 1.55, 6.700000000000001, 0.06, 1.98]
  - [P3, ivory, 70.91, 47.71, 0, 10.31, 4.46, 3.18]
  - [P3Slot, graphite, 70.91, 49.97, 1.55, 6.700000000000001, 0.06, 1.98]
  - [Switch0, silver, 73.82, 4.13, 0, 3.13, 5.2, 1.66]
  - [Switch1, silver, 77.67, 4.13, 0, 3.13, 5.2, 1.66]
  - [Touch, charcoal, 65.82, 5.7, 0.1, 5.05, 5.12, 1.36]
  - [Touch_0_-1, silver, 62.735, 3.425, 0, 1.21, 0.27, 0.32]
  - [Touch_0_1, silver, 68.905, 3.425, 0, 1.21, 0.27, 0.32]
  - [Touch_1_-1, silver, 62.735, 4.075, 0, 1.21, 0.27, 0.32]
  - [Touch_1_1, silver, 68.905, 4.075, 0, 1.21, 0.27, 0.32]
  - [Touch_2_-1, silver, 62.735, 4.725, 0, 1.21, 0.27, 0.32]
  - [Touch_2_1, silver, 68.905, 4.725, 0, 1.21, 0.27, 0.32]
  - [Touch_3_-1, silver, 62.735, 5.375, 0, 1.21, 0.27, 0.32]
  - [Touch_3_1, silver, 68.905, 5.375, 0, 1.21, 0.27, 0.32]
  - [Touch_4_-1, silver, 62.735, 6.025, 0, 1.21, 0.27, 0.32]
  - [Touch_4_1, silver, 68.905, 6.025, 0, 1.21, 0.27, 0.32]
  - [Touch_5_-1, silver, 62.735, 6.675, 0, 1.21, 0.27, 0.32]
  - [Touch_5_1, silver, 68.905, 6.675, 0, 1.21, 0.27, 0.32]
  - [Touch_6_-1, silver, 62.735, 7.325, 0, 1.21, 0.27, 0.32]
  - [Touch_6_1, silver, 68.905, 7.325, 0, 1.21, 0.27, 0.32]
  - [Touch_7_-1, silver, 62.735, 7.975, 0, 1.21, 0.27, 0.32]
  - [Touch_7_1, silver, 68.905, 7.975, 0, 1.21, 0.27, 0.32]
  - [Bridge, charcoal, 17.05, 42.16, 0.1, 3.95, 9.89, 1.36]
  - [Bridge_0_-1, silver, 14.515, 37.715, 0, 1.21, 0.27, 0.32]
  - [Bridge_0_1, silver, 19.585, 37.715, 0, 1.21, 0.27, 0.32]
  - [Bridge_1_-1, silver, 14.515, 38.985, 0, 1.21, 0.27, 0.32]
  - [Bridge_1_1, silver, 19.585, 38.985, 0, 1.21, 0.27, 0.32]
  - [Bridge_2_-1, silver, 14.515, 40.255, 0, 1.21, 0.27, 0.32]
  - [Bridge_2_1, silver, 19.585, 40.255, 0, 1.21, 0.27, 0.32]
  - [Bridge_3_-1, silver, 14.515, 41.525, 0, 1.21, 0.27, 0.32]
  - [Bridge_3_1, silver, 19.585, 41.525, 0, 1.21, 0.27, 0.32]
  - [Bridge_4_-1, silver, 14.515, 42.795, 0, 1.21, 0.27, 0.32]
  - [Bridge_4_1, silver, 19.585, 42.795, 0, 1.21, 0.27, 0.32]
  - [Bridge_5_-1, silver, 14.515, 44.065, 0, 1.21, 0.27, 0.32]
  - [Bridge_5_1, silver, 19.585, 44.065, 0, 1.21, 0.27, 0.32]
  - [Bridge_6_-1, silver, 14.515, 45.335, 0, 1.21, 0.27, 0.32]
  - [Bridge_6_1, silver, 19.585, 45.335, 0, 1.21, 0.27, 0.32]
  - [Bridge_7_-1, silver, 14.515, 46.605, 0, 1.21, 0.27, 0.32]
  - [Bridge_7_1, silver, 19.585, 46.605, 0, 1.21, 0.27, 0.32]
  - [Flash, charcoal, 51.31, 25.74, 0.1, 5, 4.77, 1.36]
  - [Flash_0_-1, silver, 48.25, 23.835, 0, 1.21, 0.46, 0.32]
  - [Flash_0_1, silver, 54.37, 23.835, 0, 1.21, 0.46, 0.32]
  - [Flash_1_-1, silver, 48.25, 25.105, 0, 1.21, 0.46, 0.32]
  - [Flash_1_1, silver, 54.37, 25.105, 0, 1.21, 0.46, 0.32]
  - [Flash_2_-1, silver, 48.25, 26.375, 0, 1.21, 0.46, 0.32]
  - [Flash_2_1, silver, 54.37, 26.375, 0, 1.21, 0.46, 0.32]
  - [Flash_3_-1, silver, 48.25, 27.645, 0, 1.21, 0.46, 0.32]
  - [Flash_3_1, silver, 54.37, 27.645, 0, 1.21, 0.46, 0.32]
  - [Audio, charcoal, 48.71, 5.17, 0.1, 4.88, 4.16, 1.36]
  - [Audio_0_-1, silver, 45.71, 3.265, 0, 1.21, 0.46, 0.32]
  - [Audio_0_1, silver, 51.71, 3.265, 0, 1.21, 0.46, 0.32]
  - [Audio_1_-1, silver, 45.71, 4.535, 0, 1.21, 0.46, 0.32]
  - [Audio_1_1, silver, 51.71, 4.535, 0, 1.21, 0.46, 0.32]
  - [Audio_2_-1, silver, 45.71, 5.805, 0, 1.21, 0.46, 0.32]
  - [Audio_2_1, silver, 51.71, 5.805, 0, 1.21, 0.46, 0.32]
  - [Audio_3_-1, silver, 45.71, 7.075, 0, 1.21, 0.46, 0.32]
  - [Audio_3_1, silver, 51.71, 7.075, 0, 1.21, 0.46, 0.32]
  - [Reg0, charcoal, 18.22, 16.02, 0.15, 4.29, 3.07, 1.59]
  - [Tab0, silver, 18.22, 18.27, 0, 3.23, 1.55, 0.27]
  - [Leg0_0, silver, 16.72, 13.799999999999999, 0, 0.65, 1.5, 0.28]
  - [Leg0_1, silver, 18.22, 13.799999999999999, 0, 0.65, 1.5, 0.28]
  - [Leg0_2, silver, 19.72, 13.799999999999999, 0, 0.65, 1.5, 0.28]
  - [Reg1, charcoal, 18.22, 24.03, 0.15, 4.29, 3.07, 1.59]
  - [Tab1, silver, 18.22, 26.28, 0, 3.23, 1.55, 0.27]
  - [Leg1_0, silver, 16.72, 21.810000000000002, 0, 0.65, 1.5, 0.28]
  - [Leg1_1, silver, 18.22, 21.810000000000002, 0, 0.65, 1.5, 0.28]
  - [Leg1_2, silver, 19.72, 21.810000000000002, 0, 0.65, 1.5, 0.28]
  - [Part0, charcoal, 10.94, 23.31, 0, 1.52, 2.16, 0.81]
  - [Part1, charcoal, 25.33, 38.82, 0, 1.52, 2.16, 0.81]
  - [Part2, charcoal, 25.33, 44.45, 0, 1.52, 2.16, 0.81]
  - [Part3, charcoal, 16.17, 3.67, 0, 1.52, 2.16, 0.81]
  - [Part4, ivory, 10.94, 38.53, 0, 0.91, 1.81, 0.81]
  - [Part5, charcoal, 10.19, 14.94, 0, 0.91, 1.81, 0.81]
  - [Part6, charcoal, 10.19, 16.82, 0, 0.91, 1.81, 0.81]
  - [Part7, ivory, 13.93, 15.79, 0, 0.91, 1.81, 0.81]
  - [Part8, ivory, 14.12, 23.68, 0, 0.91, 1.81, 0.81]
  - [Part9, ivory, 21.97, 16.54, 0, 0.91, 1.81, 0.81]
  - [Part10, ivory, 24.12, 16.45, 0, 0.91, 1.81, 0.81]
  - [Part11, ivory, 21.97, 23.97, 0, 0.91, 1.81, 0.81]
  - [Part12, ivory, 24.21, 23.97, 0, 0.91, 1.81, 0.81]
  - [Part13, ivory, 53.0, 3.38, 0, 0.91, 1.81, 0.81]
  - [Part14, ivory, 54.78, 3.48, 0, 0.91, 1.81, 0.81]
  - [Part15, charcoal, 35.05, 3.67, 0, 0.91, 1.81, 0.81]
  - [Part16, charcoal, 36.64, 3.38, 0, 0.91, 1.81, 0.81]
  - [Part17, ivory, 38.42, 3.67, 0, 0.91, 1.81, 0.81]
  - [Part18, ivory, 39.92, 3.38, 0, 0.91, 1.81, 0.81]
  - [Part19, charcoal, 41.69, 3.29, 0, 0.91, 1.81, 0.81]
  - [Part20, charcoal, 43.37, 3.57, 0, 0.91, 1.81, 0.81]
  - [Part21, ivory, 44.96, 3.48, 0, 0.91, 1.81, 0.81]
  - [Part22, ivory, 77.21, 11.0, 0, 0.91, 1.81, 0.81]
  - [Part23, ivory, 79.64, 10.81, 0, 0.91, 1.81, 0.81]
  - [Part24, charcoal, 81.61, 11.18, 0, 0.91, 1.81, 0.81]
  - [Part25, charcoal, 66.37, 40.13, 0, 0.91, 1.81, 0.81]
  - [Part26, charcoal, 68.05, 40.13, 0, 0.91, 1.81, 0.81]
  - [Part27, charcoal, 69.92, 40.13, 0, 0.91, 1.81, 0.81]
  - [Part28, charcoal, 71.6, 40.13, 0, 0.91, 1.81, 0.81]
  - [Part29, charcoal, 73.1, 40.13, 0, 0.91, 1.81, 0.81]
  - [Part30, charcoal, 51.88, 38.82, 0, 0.91, 1.81, 0.81]
  - [Part31, charcoal, 37.67, 27.73, 0, 0.91, 1.81, 0.81]
  - [Part32, charcoal, 38.98, 27.73, 0, 0.91, 1.81, 0.81]
  - [Part33, ivory, 41.13, 27.73, 0, 0.91, 1.81, 0.81]
  - [Part34, ivory, 42.91, 27.73, 0, 0.91, 1.81, 0.81]
  cylinders:
  - [Lens, silver, 53.96, 38.55, 1.45, 1.96, 0.26]
  - [Actuator0, charcoal, 73.82, 4.13, 1.66, 1.18, 1.15]
  - [Actuator1, charcoal, 77.67, 4.13, 1.66, 1.18, 1.15]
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
| Four-way sockets · P1 CN1 P3 | unmatched |
| Speaker socket · P4 | unmatched |
| Test lands · S1 to S5 | unmatched |
| Card socket · TF | unmatched |
| USB socket · Micro USB | unmatched |
| Radio · ESP-WROOM-32 | unmatched |
| TFT and touch · ILI9341 per seller | unmatched |
| Touch controller · XPT2046 | unmatched |
| USB bridge · CH340C | unmatched |
| Audio amplifier · 8002A | unmatched |
| Flash · 25Q32 | unmatched |
| Regulators · AMS1117 | unmatched |
| Buttons · BOOT and RESET | unmatched |
| RGB LED · LED1 | unmatched |
| Light sensor · R21 | unmatched |
| Small transistors · A29T and J3Y | unmatched |
| Passives · 103, 102 and tan parts | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
