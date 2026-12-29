<!-- oomp:readme:start -->
# RP2040-Zero with USB-C and loose headers

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

1PCS

49 markers only. Castellations approximate. No copper or drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/rp2040/zero/usb_c/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010768723373.html)

## Details

[oom.lt/12bb3a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress) · BIP39 **bargain supply place excess** · MD5-6 `12BB3A`

PCB outline · 17.8 × 23.2 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: rp2040
taxonomy_5: zero
taxonomy_6: usb_c
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N029
webpage_aliexpress: https://www.aliexpress.com/item/1005010768723373.html
part_number_aliexpress: '1005010768723373'
sources: {listing: 'https://www.aliexpress.com/item/1005010768723373.html'}
title: RP2040-Zero with USB-C and loose headers
description: Compact blue RP2040 board with castellations on three edges, BOOT and RESET switches and rear solder
  lands.
variant: 1PCS
identity_evidence: Selected 1PCS in gallery 7. RP2040-Zero and V1083 markings, USB-C and two white switches
  with central LED. Three edge rows and a reverse processor distinguish this from Pico.
listing_review:
  checked: '2026-12-29'
  item: '1005010768723373'
  store: Good Luck Electronic Products Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations: ['Gallery 1 and 8-9 are multipacks. Galleries 2-4 show loose 9, 9 and 5 way strips and rear
      lands. No separate mounting holes apparent.', 'Panel 7 identifies RP2040, W25Q16JVUXIQ 2 MB flash, WS2812
      and ME621 regulator. Verify actual chip markings. Panel 6 assigns GP16 to RGB data and GP26-29 to ADC0-3.']
  conflicts: [Panel 6 prints GP51 between GP22 and GP20. Do not silently renumber. Some SPI bus names look inconsistent.]
observed_interface: {reference: 'Panel 6 USB up, switch side facing viewer. Sides downwards, bottom left to
    right excluding corners.', left: 5V GND 3V3 29 28 27 26 15 14, bottom: 13 12 11 10 9, right: 0 1 2 3 4 5
    6 7 8, rear_top_down_as_printed: GND GP25 GP24 GP23 GP22 GP51 GP20 GP19 GP18 GP17}
open_questions: ['Verify GPIO map against V1083, including inner lands and SPI roles. Check contact pitch, castellations,
    outline, USB projections and rear component clearance.']
study_review: {checked: '2026-12-29', option: 1PCS, evidence: 'Good Luck Electronic Products Store 1005010768723373,
    1PCS active. G1–9 in order, G7 selected, magnified switches and G3 solder joints on both faces. Expanded
    listing, no PDF. Same D1–7 as 20261229T014938419654Z. G3 V1083 silk, 23 drilled castellations plus 10 rear
    pads and four retention slots, 12 visible Type-C tails grouped 2+8+2. No separate fixing holes. No Waveshare
    logo. G4 rotated comparison. G5 and G6 match D6 and D7.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005010768723373.html
  option: 1PCS
  question: Check GP51 and possible reference outline.
  sources:
  - {url: 'https://ja-bots.com/wp-content/uploads/2026/02/B1lpcxQMsVL.pdf', status: candidate, match: Waveshare
      wiki copy pp.2–3. 9+9+5 and two buttons match. Logo and finish differ., finding: '18 by 23.5 mm, R1, pitch
      2.54, first centre 1.38 by 1.59. GP21 in GP51 position.', use: Check projections only. Do not transfer
      identity or dimensions.}
  - {url: 'https://files.waveshare.com/upload/4/4c/RP2040_Zero.pdf', status: candidate, match: Waveshare RP2040
      Zero. P1 backwards agrees with 5V corner through GPIO0. P2 and P3 describe nine further GPIOs and GND.,
    finding: 'P2.5 GPIO21, L1 GPIO16, flash W25Q16JVUXIQ. U1 RT9013-33 differs from seller ME621.', use: 'J4.6
      hypothesis only. No bus aliases from D6, no regulator specification or USB pin assignment transferred.'}
  next_check: Check J4.6 to RP2040 GPIO21, GP16 to RGB, power rails, actual regulator and USB interconnect.
    Measure pitch, height, overhang and scallops.
breakout_pcb_width: 17.8
breakout_pcb_height: 23.2
thickness_mm: 1.2
corner_radius_mm: 0
coordinate_system: Switches facing viewer, USB up. X right Y down in mm. Reflect rear X once.
photo_metrology:
  provisional: {oomp: electronic_connector_header_2_54_mm_pitch_through_hole_9_pin, pitch_mm: 2.54, basis: 'Two
      loose nine-way strips and a five-way strip in both selected G7 and D4. Compare the 9+9+5 pattern to Waveshare
      drawing, with two independent scales from edge drill centres on G3. Do not scale to loose hardware.',
    limits: Unbranded V1083. A 2 mm grid would reduce estimates to 79 percent including a roughly 5.6 mm processor
      instead of the expected 7 mm. Measure eight intervals on both sides and row spacing.}
  views:
  - image: G3 gallery-03.avif 1440 square front
    face: front
    option: 1PCS
    straight_on: true
    axis: y
    bounds_px: [765, 246, 1312, 959]
    error_px: 4
    source: G3 bare edge drill centres. V1083 front on right, companion rear on left. USB at top.
    pitch_points: &id001 [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9]
    points_px:
      J1.1: [800, 288]
      J1.2: [800, 366]
      J1.3: [800, 443]
      J1.4: [800, 520]
      J1.5: [800, 598]
      J1.6: [800, 676]
      J1.7: [800, 753]
      J1.8: [800, 830]
      J1.9: [800, 910]
      J2.1: [1269, 282]
      J2.2: [1269, 361]
      J2.3: [1269, 439]
      J2.4: [1269, 517]
      J2.5: [1269, 598]
      J2.6: [1269, 678]
      J2.7: [1269, 757]
      J2.8: [1269, 838]
      J2.9: [1269, 918]
      J3.1: [878, 912]
      J3.2: [956, 914]
      J3.3: [1034, 915]
      J3.4: [1112, 918]
      J3.5: [1190, 919]
      J7.1: [932, 440]
      J7.2: [956, 440]
      J8.1: [976, 440]
      J8.2: [991, 440]
      J8.3: [1006, 440]
      J8.4: [1022, 440]
      J8.5: [1037, 440]
      J8.6: [1053, 440]
      J8.7: [1068, 440]
      J8.8: [1084, 440]
      J9.1: [1103, 440]
      J9.2: [1127, 440]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9]
      J2:
        axis: y
        points: *id001
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4, J3.5]
      J7:
        axis: x
        points: [J7.1, J7.2]
      J8:
        axis: x
        points: [J8.1, J8.2, J8.3, J8.4, J8.5, J8.6, J8.7, J8.8]
      J9:
        axis: x
        points: [J9.1, J9.2]
  - image: G3 gallery-03.avif 1440 square rear
    face: rear
    option: 1PCS
    straight_on: true
    axis: y
    bounds_px: [138, 248, 690, 967]
    error_px: 4
    source: G3 bare edge drill centres. V1083 front on right, companion rear on left. USB at top.
    pitch_points: &id002 [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9]
    points_px:
      J1.1: [648, 294]
      J1.2: [648, 372]
      J1.3: [648, 451]
      J1.4: [648, 529]
      J1.5: [648, 608]
      J1.6: [648, 687]
      J1.7: [648, 765]
      J1.8: [648, 844]
      J1.9: [648, 923]
      J2.1: [178, 292]
      J2.2: [178, 370]
      J2.3: [178, 449]
      J2.4: [178, 528]
      J2.5: [178, 607]
      J2.6: [178, 686]
      J2.7: [178, 765]
      J2.8: [178, 844]
      J2.9: [178, 924]
      J3.1: [570, 924]
      J3.2: [492, 924]
      J3.3: [414, 924]
      J3.4: [336, 924]
      J3.5: [258, 924]
      J4.1: [598, 463]
      J4.2: [598, 502]
      J4.3: [598, 541]
      J4.4: [598, 580]
      J4.5: [598, 619]
      J4.6: [598, 659]
      J4.7: [598, 699]
      J4.8: [598, 738]
      J4.9: [598, 777]
      J4.10: [598, 816]
      J5.1: [546, 288]
      J5.2: [549, 418]
      J6.1: [279, 289]
      J6.2: [279, 417]
    rows:
      J1:
        axis: y
        points: *id002
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4, J3.5]
      J4:
        axis: y
        points: [J4.1, J4.2, J4.3, J4.4, J4.5, J4.6, J4.7, J4.8, J4.9, J4.10]
      J5:
        axis: y
        points: [J5.1, J5.2]
      J6:
        axis: y
        points: [J6.1, J6.2]
geometry_evidence: {registration: null, scale: 'Provisional 2.54. G3 right front 17.48 × 22.78, left rear 17.83
    × 23.23 mm. Prefer the less distorted rear. Eight spans front left recover 19.87 and rear right 20.42 mm
    against 20.32 nominal. ±4 px covers rough edge and fuzzy centres. Compare row separation 14.98 and 15.18
    to 15.24 reference. D6 and D7 reuse G3, not independent. No hardware measurement.', profile: 'G3 15 to 17
    px radii edge cuts, corner rounding around 22 px. Use 0.47 mm semicircles and 0.7 mm corner approximations.
    Lower edge excludes breakoff remnants. Socket projection about 44 px. Estimate 1.4 mm overhang. Thickness
    1.2 mm illustrative, material, drills and tolerances unknown.', cross_check: J4 353 px across nine gaps
    gives 1.267 mm at rear scale. USB tail span front 6.23 mm. Four rear anchor centres about 4.16 mm apart
    vertically. No internal bores established at shield. Check all clearances., candidates: 'Local 5 and 9 way
    2.54 through hole OOMP footprints have 1.7 mm pads and 1 mm drills. With 0.47 relief at x1.29, nominal web
    to copper −0.03 mm. Reject for castellated edge. No through header model fitted.'}
mounting_holes: []
electronics: {function: RP2040 carrier with three castellated banks and ten additional solder lands., placement_assumption: USB-C
    above BOOT and RESET. J4 visible on reverse. Loose headers excluded., matching_notes: 'OOMP electronic_connector_header_2_54_mm_pitch_through_hole_9_pin
    and electronic_connector_header_2_54_mm_pitch_through_hole_5_pin complete but loose. Anchors and 12 visible
    tails of one socket, no verified package.', unknowns: 'Confirm GP51 misprint, all alternate functions, switch
    wiring, exact chip markings, material, regulator and voltage paths.'}
components:
- {item: Edge banks, marking: '9, 9 and 5 holes', status: unmatched, quantity: 3}
- {item: Loose strips, marking: '9, 9 and 5 pins', status: unmatched, quantity: 3}
- {item: Rear pads, marking: GP51 disputed, status: unmatched, quantity: 10}
- {item: Type-C socket, marking: 12 joints and 4 tabs, status: unmatched, quantity: 1}
- {item: Controller, marking: RP2040 per D7, status: unmatched, quantity: 1}
- {item: Flash, marking: W25Q16JVUXIQ per D7, status: unmatched, quantity: 1}
- {item: Regulator, marking: 'ME621 per D7, check', status: unmatched, quantity: 1}
- {item: Buttons, marking: BOOT and RESET, status: unmatched, quantity: 2}
- {item: RGB LED, marking: WS2812 per D7, status: unmatched, quantity: 1}
- {item: Crystal, marking: Metal can on rear, status: unmatched, quantity: 1}
- {item: SMD passives, marking: Values unclear, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: USB up, BOOT left. Rear positions viewed through front.
  numbering: Down each side, across base, then rear pads, tabs and USB.
  row_order: J1 to J3 edges, J4 to J6 rear, J7 to J9 tails.
  placement: Loose strips excluded.
  mounting_note: No separate mounting holes. Check underside processor clearance.
  model_note: 49 markers only. Castellations approximate. No copper or drills.
  pinout_note: GP51 as printed in D6. Confirm GP21 by continuity. GPIO16 reserved for RGB per seller.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_9
    inventory_item: Edge banks
    location_only: true
    location_basis: G3 plated hole centres only. Strips separate. Check pitch and edge drilling.
    face: front
    pad1_mm: [1.29, 1.36]
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    signals: [V5, G1, V33, P29, P28, P27, P26, P15, P14]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_9
    inventory_item: Edge banks
    location_only: true
    location_basis: G3 plated hole centres only. Strips separate. Check pitch and edge drilling.
    face: front
    pad1_mm: [16.47, 1.36]
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    signals: [P0, P1, P2, P3, P4, P5, P6, P7, P8]
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_5
    inventory_item: Edge banks
    location_only: true
    location_basis: G3 plated hole centres only. Strips separate. Check pitch and edge drilling.
    face: front
    pad1_mm: [3.8, 21.68]
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5]
    signals: [P13, P12, P11, P10, P9]
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_10
    inventory_item: Rear pads
    location_only: true
    location_basis: G3 ten solder lands. D6 labels. Reflect X to front.
    face: rear
    pad1_mm: [2.97, 6.94]
    pitch_mm: 1.27
    marker_mm: 0.78
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    signals: [G2, P25, P24, P23, P22, Q51, P20, P19, P18, P17]
    label_edge: left
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Type-C socket
    location_only: true
    location_basis: G3 reverse slotted joints. Shield tabs, electrical bond unknown.
    face: rear
    pad1_mm: [4.6, 1.31]
    pitch_mm: 4.16
    marker_mm: 0.85
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [S1, S2]
    label_edge: left
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: Type-C socket
    location_only: true
    location_basis: G3 reverse slotted joints. Shield tabs, electrical bond unknown.
    face: rear
    pad1_mm: [13.28, 1.31]
    pitch_mm: 4.16
    marker_mm: 0.85
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [S3, S4]
    label_edge: right
  - ref: J7
    family: contact_row
    id: study_contact_row_2
    inventory_item: Type-C socket
    location_only: true
    location_basis: G3 visible tails only. Local identifiers left to right, functions unknown.
    face: front
    pad1_mm: [5.43, 6.31]
    pitch_mm: 0.78
    marker_mm: 0.38
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [U1, U2]
    label_edge: top
  - ref: J8
    family: contact_row
    id: study_contact_row_8
    inventory_item: Type-C socket
    location_only: true
    location_basis: G3 visible tails only. Local identifiers left to right, functions unknown.
    face: front
    pad1_mm: [6.86, 6.31]
    pitch_mm: 0.5
    marker_mm: 0.32
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [U3, U4, U5, U6, U7, U8, U9, U10]
    label_edge: top
  - ref: J9
    family: contact_row
    id: study_contact_row_2
    inventory_item: Type-C socket
    location_only: true
    location_basis: G3 visible tails only. Local identifiers left to right, functions unknown.
    face: front
    pad1_mm: [11, 6.31]
    pitch_mm: 0.78
    marker_mm: 0.38
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [U11, U12]
    label_edge: top
  pin_descriptions: {G1: Edge ground, G2: Rear ground, V5: '5 V rail, check', V33: 3.3 V rail, Q51: 'Likely
      GP21, test', P0: GPIO0 digital I/O, P1: GPIO1 digital I/O, P2: GPIO2 digital I/O, P3: GPIO3 digital I/O,
    P4: GPIO4 digital I/O, P5: GPIO5 digital I/O, P6: GPIO6 digital I/O, P7: GPIO7 digital I/O, P8: GPIO8 digital
      I/O, P9: GPIO9 digital I/O, P10: GPIO10 digital I/O, P11: GPIO11 digital I/O, P12: GPIO12 digital I/O,
    P13: GPIO13 digital I/O, P14: GPIO14 digital I/O, P15: GPIO15 digital I/O, P17: Rear GPIO17, P18: Rear GPIO18,
    P19: Rear GPIO19, P20: Rear GPIO20, P22: Rear GPIO22, P23: Rear GPIO23, P24: Rear GPIO24, P25: Rear GPIO25,
    P26: GPIO26 / ADC0, P27: GPIO27 / ADC1, P28: GPIO28 / ADC2, P29: GPIO29 / ADC3, S1: 'Shell tab 1, check',
    S2: 'Shell tab 2, check', S3: 'Shell tab 3, check', S4: 'Shell tab 4, check', U1: 'USB tail 1, unknown',
    U2: 'USB tail 2, unknown', U3: 'USB tail 3, unknown', U4: 'USB tail 4, unknown', U5: 'USB tail 5, unknown',
    U6: 'USB tail 6, unknown', U7: 'USB tail 7, unknown', U8: 'USB tail 8, unknown', U9: 'USB tail 9, unknown',
    U10: 'USB tail 10, unknown', U11: 'USB tail 11, unknown', U12: 'USB tail 12, unknown'}
  survey:
  - [J4, Rear solder lands]
  - [J4.6, GP51 disputed]
  - [J5 to J9, One USB-C]
  - [Scope, Positions only]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  detail_refs: [J5, J6, J7, J8, J9]
  detail_title: USB-C tabs and tails
  pin_names: {P29: '29', P28: '28', P27: '27', P26: '26', P15: '15', P14: '14', P0: '0', P1: '1', P2: '2', P3: '3',
    P4: '4', P5: '5', P6: '6', P7: '7', P8: '8', P13: '13', P12: '12', P11: '11', P10: '10', P9: '9', V5: 5V,
    G1: GND, G2: GND, V33: 3V3, Q51: GP51, P17: GP17, P18: GP18, P19: GP19, P20: GP20, P22: GP22, P23: GP23,
    P24: GP24, P25: GP25}
breakout_outline:
  outer:
  - [0.7, 0]
  - [17.1, 0]
  - via: [17.595, 0.205]
    to: [17.8, 0.7]
  - [17.8, 0.89]
  - via: [17.33, 1.36]
    to: [17.8, 1.83]
  - [17.8, 3.43]
  - via: [17.33, 3.9]
    to: [17.8, 4.37]
  - [17.8, 5.97]
  - via: [17.33, 6.44]
    to: [17.8, 6.91]
  - [17.8, 8.51]
  - via: [17.33, 8.98]
    to: [17.8, 9.45]
  - [17.8, 11.05]
  - via: [17.33, 11.52]
    to: [17.8, 11.99]
  - [17.8, 13.59]
  - via: [17.33, 14.06]
    to: [17.8, 14.53]
  - [17.8, 16.13]
  - via: [17.33, 16.6]
    to: [17.8, 17.07]
  - [17.8, 18.67]
  - via: [17.33, 19.14]
    to: [17.8, 19.61]
  - [17.8, 21.21]
  - via: [17.33, 21.68]
    to: [17.8, 22.15]
  - [17.8, 22.5]
  - via: [17.595, 22.995]
    to: [17.1, 23.2]
  - [14.43, 23.2]
  - via: [13.96, 22.73]
    to: [13.49, 23.2]
  - [11.89, 23.2]
  - via: [11.42, 22.73]
    to: [10.95, 23.2]
  - [9.35, 23.2]
  - via: [8.88, 22.73]
    to: [8.41, 23.2]
  - [6.81, 23.2]
  - via: [6.34, 22.73]
    to: [5.87, 23.2]
  - [4.27, 23.2]
  - via: [3.8, 22.73]
    to: [3.33, 23.2]
  - [0.7, 23.2]
  - via: [0.205, 22.995]
    to: [0, 22.5]
  - [0.0, 22.15]
  - via: [0.47, 21.68]
    to: [0.0, 21.21]
  - [0.0, 19.61]
  - via: [0.47, 19.14]
    to: [0.0, 18.67]
  - [0.0, 17.07]
  - via: [0.47, 16.6]
    to: [0.0, 16.13]
  - [0.0, 14.53]
  - via: [0.47, 14.06]
    to: [0.0, 13.59]
  - [0.0, 11.99]
  - via: [0.47, 11.52]
    to: [0.0, 11.05]
  - [0.0, 9.45]
  - via: [0.47, 8.98]
    to: [0.0, 8.51]
  - [0.0, 6.91]
  - via: [0.47, 6.44]
    to: [0.0, 5.97]
  - [0.0, 4.37]
  - via: [0.47, 3.9]
    to: [0.0, 3.43]
  - [0.0, 1.83]
  - via: [0.47, 1.36]
    to: [0.0, 0.89]
  - [0, 0.7]
  - via: [0.205, 0.205]
    to: [0.7, 0]
study_geometry:
  contact_relief_mm: 0.04
  basis: G3 component centre and size estimates from each face. Height, shell mouth, buttons, index dot, solder
    marker sizes and relief illustrative. Omit small unclassified parts. Verify alignment and overhang on sample.
  boxes:
  - [Shell, silver, 8.89, 2.29, 0, 8.7, 7.38, 3.1]
  - [Opening, charcoal, 8.89, -1.42, 1.55, 7.91, 0.04, 2.5]
  - [Tongue, graphite, 8.89, -1.46, 1.55, 6.4, 0.04, 0.5]
  - [Flash, charcoal, 8.86, 11.97, 0, 3.1, 2.05, 0.74]
  - [LED, ivory, 8.89, 15.25, 0, 2, 1.83, 0.88]
  - [Die, amber, 8.89, 15.25, 0.88, 0.51, 0.48, 0.02]
  - [RP, charcoal, 9.06, 12.12, -2.14, 7, 7, 0.94]
  - [Crystal, silver, 9.06, 18.22, -2.1, 3.58, 2.77, 0.9]
  - [LDO, charcoal, 9.2, 2.65, -2.26, 1.68, 2.89, 1.06]
  - [Key0, silver, 3.94, 15.85, 0, 3.5, 4.43, 1.12]
  - [Cap0, ivory, 3.94, 15.85, 1.12, 2.28, 3, 0.62]
  - [F00, silver, 6.99, 11.0, 0, 0.62, 0.32, 0.31]
  - [F01, silver, 6.99, 11.65, 0, 0.62, 0.32, 0.31]
  - [F02, silver, 6.99, 12.3, 0, 0.62, 0.32, 0.31]
  - [F03, silver, 6.99, 12.95, 0, 0.62, 0.32, 0.31]
  - [C00, amber, 6.46, 17.2, -1.78, 1.19, 0.58, 0.58]
  - [C01, amber, 6.46, 18.2, -1.78, 1.19, 0.58, 0.58]
  - [C02, amber, 6.46, 19.2, -1.78, 1.19, 0.58, 0.58]
  - [Key1, silver, 13.33, 15.85, 0, 3.5, 4.43, 1.12]
  - [Cap1, ivory, 13.33, 15.85, 1.12, 2.28, 3, 0.62]
  - [F10, silver, 10.73, 11.0, 0, 0.62, 0.32, 0.31]
  - [F11, silver, 10.73, 11.65, 0, 0.62, 0.32, 0.31]
  - [F12, silver, 10.73, 12.3, 0, 0.62, 0.32, 0.31]
  - [F13, silver, 10.73, 12.95, 0, 0.62, 0.32, 0.31]
  - [C10, amber, 11.66, 17.2, -1.78, 1.19, 0.58, 0.58]
  - [C11, amber, 11.66, 18.2, -1.78, 1.19, 0.58, 0.58]
  - [C12, amber, 11.66, 19.2, -1.78, 1.19, 0.58, 0.58]
  - [R0, charcoal, 5.5, 7.95, 0, 0.59, 1.15, 0.58]
  - [R1, charcoal, 6.43, 7.95, 0, 0.59, 1.15, 0.58]
  - [R2, amber, 7.36, 7.95, 0, 0.59, 1.15, 0.58]
  - [R3, amber, 8.29, 7.95, 0, 0.59, 1.15, 0.58]
  - [R4, amber, 9.22, 7.95, 0, 0.59, 1.15, 0.58]
  - [R5, amber, 10.15, 7.95, 0, 0.59, 1.15, 0.58]
  - [R6, charcoal, 11.08, 7.95, 0, 0.59, 1.15, 0.58]
  - [R7, charcoal, 12.010000000000002, 7.95, 0, 0.59, 1.15, 0.58]
  - [B0, amber, 6.49, 6.24, -1.78, 0.59, 1.15, 0.58]
  - [B1, amber, 7.44, 6.24, -1.78, 0.59, 1.15, 0.58]
  - [B2, amber, 8.39, 6.24, -1.78, 0.59, 1.15, 0.58]
  - [B3, amber, 9.34, 6.24, -1.78, 0.59, 1.15, 0.58]
  - [B4, amber, 10.29, 6.24, -1.78, 0.59, 1.15, 0.58]
  - [B5, amber, 11.24, 6.24, -1.78, 0.59, 1.15, 0.58]
  cylinders:
  - [Index, graphite, 11.65, 9.46, -2.17, 0.32, 0.03]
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
| Edge banks · 9, 9 and 5 holes | unmatched |
| Loose strips · 9, 9 and 5 pins | unmatched |
| Rear pads · GP51 disputed | unmatched |
| Type-C socket · 12 joints and 4 tabs | unmatched |
| Controller · RP2040 per D7 | unmatched |
| Flash · W25Q16JVUXIQ per D7 | unmatched |
| Regulator · ME621 per D7, check | unmatched |
| Buttons · BOOT and RESET | unmatched |
| RGB LED · WS2812 per D7 | unmatched |
| Crystal · Metal can on rear | unmatched |
| SMD passives · Values unclear | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
