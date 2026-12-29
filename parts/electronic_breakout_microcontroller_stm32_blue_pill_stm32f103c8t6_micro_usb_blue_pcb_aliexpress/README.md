<!-- oomp:readme:start -->
# STM32F103C8T6 Blue Pill with Micro-USB

AI-generated CAD images and instructions. Errors possible.

## Summary

STM32F103C8T6 Micro

40 candidate pads and 15 markers. No internal wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/stm32/blue_pill/stm32f103c8t6/micro_usb/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009717969232.html)

## Details

[oom.lt/00bec6](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress) · BIP39 **absent wage main garage** · MD5-6 `00BEC6`

PCB outline · 22.3 × 52.8 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: stm32
taxonomy_5: blue_pill
taxonomy_6: stm32f103c8t6
taxonomy_7: micro_usb
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N030
webpage_aliexpress: https://www.aliexpress.com/item/1005009717969232.html
part_number_aliexpress: '1005009717969232'
sources: {listing: 'https://www.aliexpress.com/item/1005009717969232.html'}
title: STM32F103C8T6 Blue Pill with Micro-USB
description: Blue microcontroller board with two twenty-contact edge rows, boot jumpers, reset switch and four-way
  end header.
variant: STM32F103C8T6 Micro
identity_evidence: Explicit STM32F103C8T6 Micro selection read back in gallery 4 with loose strips, Micro-USB
  and red reset switch. Gallery 2 is the default C6 option, 3 is C8 Type-C. Panels 1-2 distinguish the memory
  variants.
listing_review:
  checked: '2026-12-29'
  item: '1005009717969232'
  store: HZWDONE Store
  selected_variant: STM32F103C8T6 Micro
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations: ['Panels 5-6 show P4 and P3, P1 jumpers, PWR and PC13 indicators and a fitted right-angle SWD
      header. Seller specifies 2.54 mm rows, 8 MHz crystal and C8 as 64 KB flash and 20 KB RAM versus C6 at
      32 KB and 10 KB.', 'The selected SKU is C8. Package suffix, die identity and memory capacity not independently
      legible or tested.']
  conflicts: [Panel 1 advertises a CH340G or CP2102 USB serial bridge. No such part identified on the pictured
      front. Confirm actual USB circuit before documenting programming support.]
geometry_evidence: {registration: Panel 1 claims 2.54 mm header pitch. Two 20-position rows observed in selected
    image. No independent bores apparent from top., scale: 'D1 seller 2.54 mm pitch. G4 P4 full 19 intervals.
    P3 average 2.538 mm. G4 22.302 × 52.765 mm. D5 and G1 left repeat this artwork. D6 different angle 22.414
    × 52.995 via G4 transverse spacing 15.16 and D1 length, dependent check. STM32-base length agrees, nominal
    23 mm width 0.7 mm wider. Retain G4 rounded to 0.1 mm. No mechanical tolerance. Thickness 1.6 and finish
    illustrative. Material unknown.', method: 'G4 threshold L >175 connected bright regions, confirm 20 hole
    centres per bank with silk. ±2 px at bare edges. D6 ±3 px. D6 P3.15–17 covered by jumper projection, omit
    these centres from the comparison. Angled P3.1 and P4.1 square centres read by eye. SWD and boot positions
    from G4 only. Both front views lack underside verification.', outline: 'Top lip steps down about 10 px over
    10 px either side of Micro cutaway. G4 X310,321,414,424 and Y252 to 262. Inner edge under USB interpolated
    straight between shoulders. Confirm cut depth and socket engagement. No visible independent through bores.',
  headers: 'G4 annular lands about 14–15 px. Square copper at bottom of each 20-way. Candidate OOMP machine
    20 pin 1.7 mm lands and 1 mm drills. Bottom gap 52.8−50.64−0.85 = 1.31 mm, top gap 1.53 mm. Verify hole
    size, plating and web. No loose strips fitted.', projections: 'J3 metallic exits at edge of plastic block
    on P2, x336 to 404. No drill assignment. J4 and J5 estimated centres under yellow caps from shunt windows
    and exposed pins. G4 spans 46 px. Allow another ±0.6 mm at projecting parts. J6 five tails left to right
    with average pitch 0.643 mm. Outer shell lugs visible, no unambiguous shield drill centres. No unseen terminals
    inferred.'}
observed_interface: {reference: 'Gallery 4 USB top, visible legends downward. End row left to right. Recheck
    obscured SWD legends.', P4: B12 B13 B14 B15 A8 A9 A10 A11 A12 A15 B3 B4 B5 B6 B7 B8 B9 5V GND 3.3, P3: GND
    GND 3.3 RES B11 B10 B1 B0 A7 A6 A5 A4 A3 A2 A1 A0 C15 C14 C13 VBT, end: 3V3 SWDIO SWCLK GND}
open_questions: ['Verify board outline, edges, pitch and row separation, rear, SWD numbering, actual controller
    suffix and USB circuit.']
study_review: {checked: '2026-12-29', option: STM32F103C8T6 Micro, evidence: 'HZWDONE Store 1005009717969232.
    Changed default C6 to STM32F103C8T6 Micro and checked readback on G4. Gallery G1 to G4, magnifier at processor
    and SWD, expanded details and D1 to D6. No manual or rear. Capture 20261229T015050485279Z. Use G1 left,
    G4, D5, D6 red RESET and notch. G2 and D3–4 pale switches, G3 Type-C excluded. D6 appears STM32F103 but
    suffix indistinct. D6 32.768K can and G4 8.000 can. D1 serial bridge unconfirmed. D2 PC13 agrees with silk.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005009717969232.html
  option: STM32F103C8T6 Micro
  question: Check board length, reverse pad sequence, boot and USB roles.
  sources:
  - {url: 'https://stm32-base.org/boards/STM32F103C8T6-Blue-Pill.html', status: candidate, match: 'Micro-USB,
      two 20-way rows, C8 and matching SWD sequence. Different printed aliases.', finding: '23 × 53 mm. Both
      rows and SWD at 2.54 mm. SWDIO PA13, SWCLK PA14. USB data PA11/12. Notes possible D+ pull-up variants
      and shared 5 V path.', use: Compare only. Retain G4 size and seller VBT. Do not infer safe supply combinations.}
  - {url: 'https://stm32-base.org/assets/pdf/boards/original-schematic-STM32F103C8T6-Blue_Pill.pdf', status: candidate,
    match: '2016 vcc-gnd drawing via STM32-base. P4.1 3V3, P3.1 VBAT, P2.1 3V3 and P1 six-way. Exact revision
      unknown.', finding: 'P4 and P3 match all 40. P1 central BOOT0 and BOOT1. USB directly to MCU through two
      resistors. Regulator RT9193-33, D1 power, D2 PC13.', use: 'Check naming, never transfer reverse components
      or resistor values. D1 serial claim remains unresolved.'}
  next_check: Read the die, verify memory, photograph back and check supply path, R10, P1 states, SWD, D+/D−
    and USB orientation by continuity.
breakout_pcb_width: 22.3
breakout_pcb_height: 52.8
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: Micro-USB at top, component side, red RESET left. X right Y down mm from top left PCB.
photo_metrology:
  views:
  - image: G4 gallery-04.avif 720 by 960 selected
    option: STM32F103C8T6 Micro
    face: front
    source: D1 2.54 mm header pitch on G4 P4 left. Both 20-way banks. LED and red switch variant.
    straight_on: true
    axis: y
    pitch_mm: 2.54
    reference_px:
    - &id020 [298.9, 273.1]
    - &id019 [299.2, 296]
    - &id018 [299.1, 318.9]
    - &id017 [299.2, 341.3]
    - &id016 [298.9, 364.1]
    - &id015 [298.9, 386.9]
    - &id014 [298.6, 409.2]
    - &id013 [298.7, 432.1]
    - &id012 [298.8, 454.9]
    - &id011 [298.8, 477.7]
    - &id010 [298.9, 500.1]
    - &id009 [299, 522.9]
    - &id008 [299.1, 545.7]
    - &id007 [299, 568.2]
    - &id006 [298.7, 591.1]
    - &id005 [298.9, 613.9]
    - &id004 [299, 636.5]
    - &id003 [298.8, 659.4]
    - &id002 [298.9, 682.5]
    - &id001 [298.9, 704.8]
    bounds_px: [268.5, 252, 468, 724]
    error_px: 2
    points_px:
      J1.1: *id001
      J1.2: *id002
      J1.3: *id003
      J1.4: *id004
      J1.5: *id005
      J1.6: *id006
      J1.7: *id007
      J1.8: *id008
      J1.9: *id009
      J1.10: *id010
      J1.11: *id011
      J1.12: *id012
      J1.13: *id013
      J1.14: *id014
      J1.15: *id015
      J1.16: *id016
      J1.17: *id017
      J1.18: *id018
      J1.19: *id019
      J1.20: *id020
      J2.1: [435.1, 705.1]
      J2.2: [434.6, 682.3]
      J2.3: [434.5, 659.6]
      J2.4: [434.6, 636.9]
      J2.5: [434.6, 614.1]
      J2.6: [434.7, 591.3]
      J2.7: [434.7, 568.8]
      J2.8: [434.5, 546.1]
      J2.9: [434.4, 523.1]
      J2.10: [434.4, 500.6]
      J2.11: [434.6, 477.7]
      J2.12: [434.5, 455.1]
      J2.13: [434.7, 432.5]
      J2.14: [434.2, 410]
      J2.15: [434.3, 387.1]
      J2.16: [434.3, 364.5]
      J2.17: [434.4, 341.8]
      J2.18: [434.7, 319]
      J2.19: [434.5, 296.4]
      J2.20: [434.4, 273.8]
      J3.1: [336, 685]
      J3.2: [359, 685]
      J3.3: [381, 685]
      J3.4: [404, 685]
      J4.1: [383, 342]
      J4.2: [383, 365]
      J4.3: [383, 388]
      J5.1: [406, 342]
      J5.2: [406, 365]
      J5.3: [406, 388]
      J6.1: [355.5, 309.5]
      J6.2: [361.3, 309.5]
      J6.3: [367, 309.5]
      J6.4: [372.9, 309.5]
      J6.5: [378.5, 309.5]
    rows:
      J1:
        axis: y
        points: [J1.20, J1.19, J1.18, J1.17, J1.16, J1.15, J1.14, J1.13, J1.12, J1.11, J1.10, J1.9, J1.8, J1.7,
          J1.6, J1.5, J1.4, J1.3, J1.2, J1.1]
      J2:
        axis: y
        points: [J2.20, J2.19, J2.18, J2.17, J2.16, J2.15, J2.14, J2.13, J2.12, J2.11, J2.10, J2.9, J2.8, J2.7,
          J2.6, J2.5, J2.4, J2.3, J2.2, J2.1]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4]
      J4:
        axis: y
        points: [J4.1, J4.2, J4.3]
      J5:
        axis: y
        points: [J5.1, J5.2, J5.3]
      J6:
        axis: x
        points: [J6.1, J6.2, J6.3, J6.4, J6.5]
  - image: D6 description-06.avif 750 square red RESET
    option: STM32F103C8T6 Micro
    face: front
    source: D1 pitch over 19 gaps. Transverse separation from G4. Check 17 unused intervals down P3. Project
      through hole centres only.
    plane:
      px:
      - &id022 [244.7, 561.6]
      - &id026 [152.3, 462.5]
      - &id023 [504, 178]
      - &id021 [599, 271]
      mm:
      - [0, 0]
      - [15.16, 0]
      - [15.16, 48.26]
      - [0, 48.26]
      check_span_px:
      - &id025 [171.1, 447.5]
      - &id024 [485.6, 192.7]
      check_span_mm: 43.18
      max_error_mm: 0.5
    bounds_px:
    - [290, 566]
    - [132, 476]
    - [410, 213]
    - [615, 258]
    error_px: 3
    points_px:
      J1.1: *id021
      J1.2: [581.2, 285.6]
      J1.3: [562.7, 301]
      J1.4: [544, 316]
      J1.5: [525.8, 331.1]
      J1.6: [507.1, 346.3]
      J1.7: [488.8, 361.5]
      J1.8: [470.1, 376.8]
      J1.9: [451.6, 391.8]
      J1.10: [433, 407]
      J1.11: [414.5, 422]
      J1.12: [395.7, 437.6]
      J1.13: [377.1, 453.1]
      J1.14: [358.1, 468.2]
      J1.15: [339.4, 483.8]
      J1.16: [320.4, 499.2]
      J1.17: [301.7, 514.8]
      J1.18: [282.9, 530.2]
      J1.19: [263.5, 545.8]
      J1.20: *id022
      J2.1: *id023
      J2.2: *id024
      J2.3: [467.2, 207.3]
      J2.4: [449, 222.2]
      J2.5: [430.7, 237.1]
      J2.6: [412.3, 251.8]
      J2.7: [394, 266.6]
      J2.8: [375.8, 281.8]
      J2.9: [357.4, 296.6]
      J2.10: [338.7, 311.3]
      J2.11: [320.1, 326.5]
      J2.12: [301.8, 341.5]
      J2.13: [283.7, 356.3]
      J2.14: [265.2, 370.8]
      J2.18: [189.4, 431.9]
      J2.19: *id025
      J2.20: *id026
    rows:
      J1:
        axis: y
        points: [J1.20, J1.19, J1.18, J1.17, J1.16, J1.15, J1.14, J1.13, J1.12, J1.11, J1.10, J1.9, J1.8, J1.7,
          J1.6, J1.5, J1.4, J1.3, J1.2, J1.1]
mounting_holes: []
electronics: {function: 'STM32F103 development board, C8 Micro seller option.', placement_assumption: 'P4 left,
    P3 right. P2 bent header, P1 yellow links, red switch.', matching_notes: OOMP 20 pin straight candidate
    for bare land rows. Bent four-way short and long pin bodies differ in projection. Dual row 6 pin numbering
    and seating unknown. Keep fitted contacts as markers., unknowns: 'Processor suffix and authenticity, actual
    flash, boot wiring, Micro-B USB orientation and underside assembly.'}
components:
- {item: Edge banks, marking: 'P4 and P3, strips loose', status: candidate, quantity: 2, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_20_pin}
- {item: Debug header, marking: 'P2 SWD, bent', status: unmatched, quantity: 1}
- {item: Boot bank, marking: 'P1, 2 × 3 posts', status: unmatched, quantity: 1}
- {item: Shorting caps, marking: Yellow at 0 end, status: unmatched, quantity: 2}
- {item: USB socket, marking: 'Micro, five tails', status: unmatched, quantity: 1}
- {item: Controller, marking: 'C8T6 per SKU, 48 leads', status: unmatched, quantity: 1}
- {item: Reset switch, marking: Red RESET, status: unmatched, quantity: 1}
- {item: Indicators, marking: PWR D1 and PC13 D2, status: unmatched, quantity: 2}
- {item: Main crystal, marking: Y2 8.000, status: unmatched, quantity: 1}
- {item: Watch crystal, marking: D6 32.768K, status: unmatched, quantity: 1}
reference_circuit: {source: 2016 schematic only. No rear evidence from HZWDONE., possible_rear: 'U1 RT9193-33,
    R9 and R11 20 ohm, R10 4.7k, R1 and R5 510, R2 10k, R3 and R4 100k, R6 1M and capacitors. Check population.',
  USB: 'U3 Vbus D- D+ ID G in schematic order. PA11 D-, PA12 D+. KiCad Connector_USB USB_Micro-B_Amphenol_10103594-0001LF_Horizontal
    comparison only. Five contacts on 0.65 centres, pad 1 left when opening at bottom. Rotate 180 degrees for
    G4, giving likely 5 to 1 from left. Socket type and wiring require confirmation. No KiCad footprint imported.'}
interface:
  kind: mixed
  mask: Blue
  orientation: Red RESET left. Micro-USB up. Read both banks down.
  numbering: Top to bottom on edges and boot, across SWD and USB.
  row_order: P4 and P3 start at pad 20 here. P2 then P1 and USB.
  placement: Loose strips omitted. SWD pins project past edge.
  mounting_note: No fixing holes visible. Verify USB notch and SWD projection.
  model_note: 40 candidate pads and 15 markers. No internal wiring.
  pinout_note: Pad 1 at bottom of P4 and P3. USB tails read left to right. Verify supply pins before use.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_20_pin
    pad1_mm: [3.4, 50.64]
    pitch_mm: 2.54
    angle: 180
    direction: -1
    pads: [20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    signals: [B12, B13, B14, B15, A8, A9, A10, A11, A12, A15, B3, B4, B5, B6, B7, B8, B9, V5, G1, VL]
    label_edge: left
    pads_only: true
  - ref: J2
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_20_pin
    pad1_mm: [18.56, 50.64]
    pitch_mm: 2.54
    angle: 180
    direction: -1
    pads: [20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    signals: [G2, G3, VR, RES, B11, B10, B1, B0, A7, A6, A5, A4, A3, A2, A1, A0, C15, C14, C13, VBT]
    label_edge: right
    pads_only: true
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Debug header
    location_only: true
    location_basis: G4 P2 bent lead exits. D6 projection. No underside evidence.
    face: front
    pad1_mm: [7.54, 48.41]
    pitch_mm: 2.54
    marker_mm: 1.05
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [VD, DIO, CLK, G4]
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_3
    inventory_item: Boot bank
    location_only: true
    location_basis: G4 shunt windows and lower posts, spacing estimated. No physical pad numbers assigned.
    face: front
    pad1_mm: [12.8, 10.1]
    pitch_mm: 2.54
    marker_mm: 1.06
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [L0, BT0, L1]
    label_edge: left
  - ref: J5
    family: contact_row
    id: study_contact_row_3
    inventory_item: Boot bank
    location_only: true
    location_basis: G4 shunt windows and lower posts, spacing estimated. No physical pad numbers assigned.
    face: front
    pad1_mm: [15.34, 10.1]
    pitch_mm: 2.54
    marker_mm: 1.06
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [R0, BT1, R1]
    label_edge: right
  - ref: J6
    family: contact_row
    id: study_contact_row_5
    inventory_item: USB socket
    location_only: true
    location_basis: G4 five visible Micro USB tails, physical labels U1–5 with estimated functions.
    face: front
    pad1_mm: [9.72, 6.43]
    pitch_mm: 0.645
    marker_mm: 0.39
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5]
    signals: [U1, U2, U3, U4, U5]
    label_edge: top
  pin_descriptions: {B12: PB12 digital I/O, B13: PB13 digital I/O, B14: PB14 digital I/O, B15: PB15 digital
      I/O, A8: PA8 digital I/O, A9: PA9 digital I/O, A10: PA10 digital I/O, A11: PA11 / USB D−, A12: PA12 /
      USB D+, A15: PA15 digital I/O, B3: PB3 digital I/O, B4: PB4 digital I/O, B5: PB5 digital I/O, B6: PB6
      digital I/O, B7: PB7 digital I/O, B8: PB8 digital I/O, B9: PB9 digital I/O, B11: PB11 digital I/O, B10: PB10
      digital I/O, B1: PB1 digital I/O, B0: PB0 digital I/O, A7: PA7 digital I/O, A6: PA6 digital I/O, A5: PA5
      digital I/O, A4: PA4 digital I/O, A3: PA3 digital I/O, A2: PA2 digital I/O, A1: PA1 digital I/O, A0: PA0
      digital I/O, C15: PC15 / LSE output, C14: PC14 / LSE input, C13: PC13 / user LED, V5: 5 V rail, G1: P4
      ground, G2: P3 upper ground, G3: P3 second ground, G4: SWD ground, VL: P4 3.3 V rail, VR: P3 3.3 V rail,
    VD: SWD 3.3 V rail, DIO: Debug data / PA13, CLK: Debug clock / PA14, VBT: Backup supply VBAT, RES: 'Reset,
      active low', L0: BOOT0 low, BT0: BOOT0 select, L1: BOOT0 high, R0: BOOT1 low, BT1: BOOT1 / PB2, R1: BOOT1
      high, U1: Likely USB ground, U2: Likely USB ID, U3: Likely USB D+, U4: Likely USB D−, U5: Likely USB VBUS}
  survey:
  - [P4 and P3, Square pads at base]
  - [P2, Four SWD positions]
  - [P1, Two boot links]
  - [USB, Check data paths]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 10
  detail_refs: [J4, J5, J6]
  detail_title: USB tails and boot links
  pin_names: {V5: 5V, G1: GND, G2: GND, G3: GND, G4: GND, VL: '3.3', VR: '3.3', VD: 3V3, DIO: SWDIO, CLK: SWCLK}
breakout_outline:
  outer:
  - [0, 0]
  - [4.65, 0]
  - [5.8, 1.1]
  - [16.25, 1.1]
  - [17.4, 0]
  - [22.3, 0]
  - [22.3, 52.8]
  - [0, 52.8]
study_geometry:
  contact_relief_mm: 0.04
  boxes:
  - [USB, silver, 10.98, 2.9, 0, 7.45, 5.63, 2.66]
  - [Mouth, charcoal, 10.98, 0.063, 1.34, 6.67, 0.045, 1.96]
  - [Tongue, graphite, 10.98, 0.027, 1.04, 4.68, 0.02, 0.57]
  - [Reset, silver, 8.12, 12.74, 0.18, 3.52, 5.49, 2.28]
  - [Key, red, 8.12, 12.74, 2.46, 1.64, 3.15, 0.74]
  - [P1, amber, 14.07, 12.64, 0.065, 5.06, 7.58, 2.5]
  - [P2, charcoal, 11.35, 48.41, 0.065, 10.15, 2.53, 2.47]
  - [Y3, charcoal, 11.04, 41.24, 0.2, 7.65, 3.12, 2.33]
  - [Y2, silver, 11.02, 35.43, 0, 10.85, 4.59, 3.37]
  - [Y2top, graphite, 11.02, 35.43, 3.37, 10.6, 4.3, 0.14]
  - [Y2lid, silver, 11.02, 35.43, 3.51, 10.27, 3.97, 0.14]
  - [SWD0, silver, 7.54, 52.12, 1, 0.64, 7.44, 0.64]
  - [SWD1, silver, 10.08, 52.12, 1, 0.64, 7.44, 0.64]
  - [SWD2, silver, 12.62, 52.12, 1, 0.64, 7.44, 0.64]
  - [SWD3, silver, 15.16, 52.12, 1, 0.64, 7.44, 0.64]
  - [Link0, yellow, 12.8, 11.37, 3.92, 2.39, 5.02, 4.85]
  - [Clip0, amber, 12.8, 11.37, 8.77, 0.97, 2.86, 0.17]
  - [End0, silver, 8.12, 8.8, 0, 1.57, 2.3, 0.31]
  - [LED0, ivory, 8.05, 45.5, 0, 2.28, 1.36, 0.82]
  - [Pin0_0, amber, 12.8, 10.1, 2.565, 0.64, 0.64, 1.35]
  - [Pin0_1, amber, 12.8, 12.64, 2.565, 0.64, 0.64, 1.35]
  - [Pin0_2, amber, 12.8, 15.18, 2.565, 0.64, 0.64, 5.84]
  - [Watch0_0, silver, 8.35, 39.45, 0, 1.31, 1.05, 0.31]
  - [Watch0_1, silver, 8.35, 42.93, 0, 1.31, 1.05, 0.31]
  - [Link1, yellow, 15.34, 11.37, 3.92, 2.39, 5.02, 4.85]
  - [Clip1, amber, 15.34, 11.37, 8.77, 0.97, 2.86, 0.17]
  - [End1, silver, 8.12, 16.740000000000002, 0, 1.57, 2.3, 0.31]
  - [LED1, ivory, 14.190000000000001, 45.5, 0, 2.28, 1.36, 0.82]
  - [Pin1_0, amber, 15.34, 10.1, 2.565, 0.64, 0.64, 1.35]
  - [Pin1_1, amber, 15.34, 12.64, 2.565, 0.64, 0.64, 1.35]
  - [Pin1_2, amber, 15.34, 15.18, 2.565, 0.64, 0.64, 5.84]
  - [Watch1_0, silver, 13.7, 39.45, 0, 1.31, 1.05, 0.31]
  - [Watch1_1, silver, 13.7, 42.93, 0, 1.31, 1.05, 0.31]
  rotated_boxes:
  - [U2, charcoal, 10.73, 26.21, 0.17, 7, 7, 1.42, 45]
  - [Lead0_0, silver, 15.503, 27.094, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_1, silver, 15.149, 27.447, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_2, silver, 14.796, 27.801, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_3, silver, 14.442, 28.155, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_4, silver, 14.089, 28.508, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_5, silver, 13.735, 28.862, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_6, silver, 13.382, 29.215, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_7, silver, 13.028, 29.569, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_8, silver, 12.675, 29.922, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_9, silver, 12.321, 30.276, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_10, silver, 11.967, 30.629, 0, 1.03, 0.26, 0.18, 45]
  - [Lead0_11, silver, 11.614, 30.983, 0, 1.03, 0.26, 0.18, 45]
  - [Lead1_0, silver, 9.846, 30.983, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_1, silver, 9.493, 30.629, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_2, silver, 9.139, 30.276, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_3, silver, 8.785, 29.922, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_4, silver, 8.432, 29.569, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_5, silver, 8.078, 29.215, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_6, silver, 7.725, 28.862, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_7, silver, 7.371, 28.508, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_8, silver, 7.018, 28.155, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_9, silver, 6.664, 27.801, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_10, silver, 6.311, 27.447, 0, 1.03, 0.26, 0.18, 135]
  - [Lead1_11, silver, 5.957, 27.094, 0, 1.03, 0.26, 0.18, 135]
  - [Lead2_0, silver, 5.957, 25.326, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_1, silver, 6.311, 24.973, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_2, silver, 6.664, 24.619, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_3, silver, 7.018, 24.265, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_4, silver, 7.371, 23.912, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_5, silver, 7.725, 23.558, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_6, silver, 8.078, 23.205, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_7, silver, 8.432, 22.851, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_8, silver, 8.785, 22.498, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_9, silver, 9.139, 22.144, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_10, silver, 9.493, 21.791, 0, 1.03, 0.26, 0.18, 225]
  - [Lead2_11, silver, 9.846, 21.437, 0, 1.03, 0.26, 0.18, 225]
  - [Lead3_0, silver, 11.614, 21.437, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_1, silver, 11.967, 21.791, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_2, silver, 12.321, 22.144, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_3, silver, 12.675, 22.498, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_4, silver, 13.028, 22.851, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_5, silver, 13.382, 23.205, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_6, silver, 13.735, 23.558, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_7, silver, 14.089, 23.912, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_8, silver, 14.442, 24.265, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_9, silver, 14.796, 24.619, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_10, silver, 15.149, 24.973, 0, 1.03, 0.26, 0.18, 315]
  - [Lead3_11, silver, 15.503, 25.326, 0, 1.03, 0.26, 0.18, 315]
  cylinders:
  - [Index, graphite, 10.73, 29.96, 1.59, 0.31, 0.03]
  basis: G4 projected widths and locations, D6 raised bodies. Height, relief, LQFP legs, underside clearance,
    pins, shunts and shell illustrative. White orientation spot near lower corner of U2 on board in G4. Verify
    actual pin 1 and socket offset. No backside parts assumed.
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
| [Edge banks · P4 and P3, strips loose](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) (J1, J2) | Candidate — unverified |
| Debug header · P2 SWD, bent | unmatched |
| Boot bank · P1, 2 × 3 posts | unmatched |
| Shorting caps · Yellow at 0 end | unmatched |
| USB socket · Micro, five tails | unmatched |
| Controller · C8T6 per SKU, 48 leads | unmatched |
| Reset switch · Red RESET | unmatched |
| Indicators · PWR D1 and PC13 D2 | unmatched |
| Main crystal · Y2 8.000 | unmatched |
| Watch crystal · D6 32.768K | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
