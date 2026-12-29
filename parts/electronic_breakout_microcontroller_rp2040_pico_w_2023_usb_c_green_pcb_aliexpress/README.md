<!-- oomp:readme:start -->
# RP2040 Pico W-2023 with USB-C

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

TYPE-C PICO W

60 positions only. No copper or header drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/rp2040/pico_w_2023/usb_c/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007393927221.html)

## Details

[oom.lt/f48e98](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress) · BIP39 **virus inquiry cheese stool** · MD5-6 `F48E98`

PCB outline · 20.75 × 50.8 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: rp2040
taxonomy_5: pico_w_2023
taxonomy_6: usb_c
taxonomy_7: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N033
webpage_aliexpress: https://www.aliexpress.com/item/1005007393927221.html
part_number_aliexpress: '1005007393927221'
sources: {listing: 'https://www.aliexpress.com/item/1005007393927221.html'}
title: RP2040 Pico W-2023 with USB-C
description: Pico-format development board with a separate Espressif radio, an end antenna and central debug
  pads.
variant: TYPE-C PICO W
identity_evidence: TYPE-C PICO W in gallery 5 and 9 reads RP2040 Pico W-2023. The antenna, USB-C, middle debug
  row and second button distinguish it from the registered Micro-USB Pico and the wired version in gallery 2.
listing_review:
  checked: '2026-12-29'
  item: '1005007393927221'
  store: HZWDONE Store
  selected_variant: TYPE-C PICO W
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Selected image shows RP2-B2, apparent ESP8285, BOOTSEL and a second button by the radio. Gallery
      6 shows unpopulated castellated edges, no separate corner holes.', 'Generic seller description mentions
      0.1 inch headers, 2 MB flash and 133 MHz. Verify against the W-2023 before use.']
  conflicts: [Text describes the generic Pico with both 256 and 264 KB RAM. No proof of an official Raspberry
      Pi Pico W design or compatible radio firmware.]
observed_interface: {reference: 'Gallery 5 reverse with USB-C up. Two 20-way rows, top to bottom.', left: VBUS
    VSYS GND 3V3_EN 3V3 ADC_VREF GP28_A2 AGND GP27_A1 GP26_A0 RUN GP22 GND GP21 GP20 GP19 GP18 GND GP17 GP16,
  right: GP0 GP1 GND GP2 GP3 GP4 GP5 GND GP6 GP7 GP8 GP9 GND GP10 GP11 GP12 GP13 GND GP14 GP15, debug: SWDIO
    GND SWCLK left to right on reverse. ESP RX and ESP TX legends near GP0 and GP1.}
open_questions: ['Confirm ESP marking and UART wiring, button functions, antenna clearance, outline, pitch and
    USB-C overhang with W-2023 evidence.']
study_review: {checked: '2026-12-29', option: TYPE-C PICO W, evidence: 'HZWDONE Store. TYPE-C PICO W selected
    from MICRO PICO. All nine gallery tiles checked, G7–9 repeat G4 G2 G5. Zoom G5 fronts and rear, expanded
    details D1–6. 20261229T172729817659Z. G3 wired seen live only. D2 numbers the W-2023 and matches G5 reverse
    silk after reflection. G5 and D6 show RP2-B2, ESP8285, BOOTSEL, BOOT, 12.000 and 26.000 cans, LED, DEBUG
    and exposed circular land near BOOTSEL. ESP RX and TX at GP0 and GP1. Wired D1 D4 D5 have different holes.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005007393927221.html
  option: TYPE-C PICO W
  question: Confirm ESP8285, shared UART and BOOT function on this variant.
  sources:
  - {url: 'https://blog.shibby.fr/2025/05/premiers-pas-avec-la-carte-rp2040-pico-w-2023/', status: candidate,
    match: RP2040 Pico W-2023 with two boot keys and Type-C., finding: BOOTSEL at USB for RP2040 and far BOOT
      for ESP8285., use: Button identification.}
  - {url: 'https://4pc.webnode.cz/news/raspbery-pi-pico-w-2023/', status: candidate, match: Pico W 2023 with
      separate ESP8285., finding: UART0 GP0 and GP1 observed working., use: Corroborates ESP RX and ESP TX labels.
      Firmware varies.}
  - {url: 'https://next.esphome.io/components/rp2/', status: candidate, match: Names W-2023 ESP radio family.,
    finding: Different from CYW43439 on official Pico W., use: 'Keep antenna clear, no standard wireless compatibility
      claim.'}
  next_check: Confirm radio firmware, GP0/1 sharing, LED and test pad wiring and edge clearances.
breakout_pcb_width: 20.75
breakout_pcb_height: 50.8
thickness_mm: 1
corner_radius_mm: 0
coordinate_system: USB-C up, BOOTSEL left. Front coordinates in mm from upper left, X right Y down. Reflect
  G5 reverse horizontally.
photo_metrology:
  provisional: {oomp: electronic_connector_header_2_54_mm_pitch_through_hole_20_pin, pitch_mm: 2.54, basis: 0.1
      inch option family claim. G5 20 positions per edge and 3 DEBUG at equal pitch. D2 matches W-2023 specifically.
      Compare controller and radio to local candidates., limits: No specific W-2023 metric drawing. A 2 mm alternative
      shrinks expected 7 and 5 mm chip bodies to 5.5 and 4 mm. Verify row separation and connector projection.}
  views:
  - image: G5 gallery-05.avif 960 square front
    face: front
    option: TYPE-C PICO W
    source: W-2023 seller 0.1 inch pitch applied conditionally only. Bare edge holes and DEBUG. Rear mirrored
      once.
    axis: y
    bounds_px: [171, 151, 448, 829]
    straight_on: true
    error_px: 2
    pitch_points: &id001 [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13,
      J1.14, J1.15, J1.16, J1.17, J1.18, J1.19, J1.20]
    points_px:
      J1.1: [191, 166]
      J1.2: [191, 200]
      J1.3: [191, 234]
      J1.4: [191, 268]
      J1.5: [191, 302]
      J1.6: [191, 336]
      J1.7: [191, 370]
      J1.8: [191, 404]
      J1.9: [191, 438]
      J1.10: [191, 471]
      J1.11: [191, 505]
      J1.12: [191, 539]
      J1.13: [191, 573]
      J1.14: [191, 607]
      J1.15: [191, 641]
      J1.16: [191, 675]
      J1.17: [191, 709]
      J1.18: [191, 742]
      J1.19: [191, 776]
      J1.20: [191, 810]
      J2.1: [428, 167]
      J2.2: [428, 200]
      J2.3: [428, 234]
      J2.4: [428, 268]
      J2.5: [428, 302]
      J2.6: [428, 336]
      J2.7: [428, 370]
      J2.8: [428, 403]
      J2.9: [428, 438]
      J2.10: [428, 471]
      J2.11: [428, 505]
      J2.12: [428, 539]
      J2.13: [428, 573]
      J2.14: [428, 607]
      J2.15: [428, 641]
      J2.16: [428, 674]
      J2.17: [428, 708]
      J2.18: [428, 742]
      J2.19: [428, 776]
      J2.20: [428, 810]
      J3.1: [318, 562]
      J3.2: [351, 562]
      J3.3: [385, 562]
      J7.1: [266, 239]
      J7.2: [277, 239]
      J8.1: [286, 239]
      J8.2: [293, 239]
      J8.3: [299, 239]
      J8.4: [306, 239]
      J8.5: [313, 239]
      J8.6: [319, 239]
      J8.7: [326, 239]
      J8.8: [332, 239]
      J9.1: [341, 239]
      J9.2: [352, 239]
      J4.1: [233, 250]
    rows:
      J1:
        axis: y
        points: *id001
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16, J2.17, J2.18, J2.19, J2.20]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3]
      J7:
        axis: x
        points: [J7.1, J7.2]
      J8:
        axis: x
        points: [J8.1, J8.2, J8.3, J8.4, J8.5, J8.6, J8.7, J8.8]
      J9:
        axis: x
        points: [J9.1, J9.2]
  - image: G5 gallery-05.avif 960 square rear
    face: rear
    option: TYPE-C PICO W
    source: W-2023 seller 0.1 inch pitch applied conditionally only. Bare edge holes and DEBUG. Rear mirrored
      once.
    axis: y
    bounds_px: [512, 151, 789, 829]
    straight_on: true
    error_px: 2
    pitch_points: &id002 [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13,
      J2.14, J2.15, J2.16, J2.17, J2.18, J2.19, J2.20]
    points_px:
      J1.1: [769, 166]
      J1.2: [769, 200]
      J1.3: [769, 234]
      J1.4: [769, 268]
      J1.5: [769, 302]
      J1.6: [769, 336]
      J1.7: [769, 370]
      J1.8: [769, 404]
      J1.9: [769, 438]
      J1.10: [769, 472]
      J1.11: [769, 506]
      J1.12: [769, 540]
      J1.13: [769, 574]
      J1.14: [769, 608]
      J1.15: [769, 642]
      J1.16: [769, 676]
      J1.17: [769, 710]
      J1.18: [769, 743]
      J1.19: [769, 777]
      J1.20: [769, 811]
      J2.1: [531, 166]
      J2.2: [531, 200]
      J2.3: [531, 234]
      J2.4: [531, 268]
      J2.5: [531, 302]
      J2.6: [531, 336]
      J2.7: [531, 370]
      J2.8: [531, 404]
      J2.9: [531, 438]
      J2.10: [531, 472]
      J2.11: [531, 506]
      J2.12: [531, 540]
      J2.13: [531, 574]
      J2.14: [531, 608]
      J2.15: [531, 642]
      J2.16: [531, 676]
      J2.17: [531, 710]
      J2.18: [531, 743]
      J2.19: [531, 777]
      J2.20: [531, 811]
      J3.1: [643, 563]
      J3.2: [609, 563]
      J3.3: [575, 563]
      J5.1: [708, 168]
      J5.2: [708, 224]
      J6.1: [592, 168]
      J6.2: [592, 224]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16, J1.17, J1.18, J1.19, J1.20]
      J2:
        axis: y
        points: *id002
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3]
      J5:
        axis: y
        points: [J5.1, J5.2]
      J6:
        axis: y
        points: [J6.1, J6.2]
geometry_evidence: {registration: null, scale: G5 front 20.76 × 50.81 mm and rear 20.73 × 50.73 conditional.
    DEBUG pitch 2.51 and 2.54. G5 RP2 body 94 px about 7.04 and ESP8285 body 69 px about 5.17. Use RP2040 nominal
    264 KB SRAM. Flash probably 2 MB. Verify actual chip. No board tolerances or material given., profile: '40
    edge recesses roughly 14 to 16 px wide. Use 0.54 mm semicircles, omit slight corner rounding. Bare top edge
    Y151, shell lip Y132, ignore green step at rear Y147 below socket. Visual overhang 1.4 mm. No separate mount
    holes. Rear dark pair at (612,218) and (688,218) likely alignment features, no clear openings. Thickness
    illustrative.', candidate_review: 'Local electronic_connector_header_2_54_mm_pitch_through_hole_20_pin and
    3 pin equivalents fit nominal pitch only. 1.7 mm lands leave 1.50−0.85−0.54 = 0.11 mm at edge recesses.
    Bare rows. DEBUG physically square at clock end. No verified copper. Rear four shell joints, front twelve
    tails. Front circular land near BOOTSEL unassigned. No generic test pad row copied.'}
mounting_holes: []
electronics: {function: RP2040 host with ESP8285 serial radio., placement_assumption: Antenna below BOOT. Debug
    row near middle., matching_notes: RP2040 local candidate. ESP8285H16 package plausible but suffix unknown.
    Use 5 mm envelope. No alternate Pico W radio or fitted strips., unknowns: 'Firmware, pin sharing, LED routing,
    USB pin functions and antenna clearance.'}
components:
- {item: Edge banks, marking: 20 castellations each, status: unmatched, quantity: 2}
- {item: Debug row, marking: DEBUG, status: unmatched, quantity: 1}
- {item: Solder lands, marking: Unlabelled by BOOTSEL, status: unmatched, quantity: 1}
- {item: Type-C socket, marking: '12 tails, four tabs', status: unmatched, quantity: 1}
- {item: Controller, marking: RP2-B2, status: candidate, quantity: 1, oomp: electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040}
- {item: Radio, marking: ESP8285, status: unmatched, quantity: 1}
- {item: Flash, marking: 8 pins, status: unmatched, quantity: 1}
- {item: Crystal cans, marking: 12 and 26 MHz, status: unmatched, quantity: 2}
- {item: Buttons, marking: BOOTSEL and BOOT, status: unmatched, quantity: 2}
- {item: Regulator, marking: AG3P likely, status: unmatched, quantity: 1}
- {item: LED candidates, marking: Near USB and antenna, status: unmatched, quantity: 2}
- {item: Passives, marking: Values unverified, status: unmatched}
interface:
  kind: mixed
  mask: Green
  orientation: USB-C up, antenna down. Tabs projected through front.
  numbering: Down both sides, debug across, then land, tabs and tails.
  row_order: J1 Pico 1 to 20, J2 Pico 40 to 21.
  placement: Bare edge rows.
  mounting_note: No fixing bores. Leave the antenna end clear.
  model_note: 60 positions only. No copper or header drills.
  pinout_note: J2 reads Pico 40 to 21. GP0 and GP1 shared with ESP8285. USB joints use local numbers.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_20
    inventory_item: Edge banks
    location_only: true
    location_basis: G5 bare holes and D2 names. No fitted strip.
    face: front
    pad1_mm: [1.5, 1.14]
    pitch_mm: 2.54
    marker_mm: 1.19
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    signals: [GP0, GP1, G1, GP2, GP3, GP4, GP5, G2, GP6, GP7, GP8, GP9, G3, GP10, GP11, GP12, GP13, G4, GP14,
      GP15]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_20
    inventory_item: Edge banks
    location_only: true
    location_basis: G5 bare holes and D2 names. No fitted strip.
    face: front
    pad1_mm: [19.27, 1.14]
    pitch_mm: 2.54
    marker_mm: 1.19
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    signals: [VBUS, VSYS, G5, EN, V33, REF, GP28, AGND, GP27, GP26, RUN, GP22, G6, GP21, GP20, GP19, GP18, G7,
      GP17, GP16]
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Debug row
    location_only: true
    location_basis: D2 front, G5 rear SWCLK square.
    face: front
    pad1_mm: [10.96, 30.81]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [CLK, G8, DIO]
    label_edge: bottom
  - ref: J4
    family: solder_land
    id: study_solder_land
    face: front
    location_only: true
    outline: circle
    size_mm: [0.9, 0.9]
    pad1_mm: [4.65, 7.42]
    pitch_mm: 0.9
    angle: 0
    direction: 1
    pads: [1]
    signals: [TP]
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Type-C socket
    location_only: true
    location_basis: G5 rear shell joints viewed through front.
    face: rear
    pad1_mm: [6.06, 1.27]
    pitch_mm: 4.19
    marker_mm: 0.78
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
    location_basis: G5 rear shell joints viewed through front.
    face: rear
    pad1_mm: [14.74, 1.27]
    pitch_mm: 4.19
    marker_mm: 0.78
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
    location_basis: G5 Type-C tails from left. Physical labels only.
    face: front
    pad1_mm: [7.12, 6.6]
    pitch_mm: 0.82
    marker_mm: 0.4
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
    location_basis: G5 Type-C tails from left. Physical labels only.
    face: front
    pad1_mm: [8.6, 6.6]
    pitch_mm: 0.5
    marker_mm: 0.31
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
    location_basis: G5 Type-C tails from left. Physical labels only.
    face: front
    pad1_mm: [12.74, 6.6]
    pitch_mm: 0.82
    marker_mm: 0.4
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [U11, U12]
    label_edge: top
  pin_descriptions: {G1: Ground return, G2: Ground return, G3: Ground return, G4: Ground return, G5: Ground
      return, G6: Ground return, G7: Ground return, G8: Ground return, V33: 3.3 V output, EN: 3.3 V enable,
    REF: ADC reference, CLK: Debug clock, DIO: Debug data, VBUS: USB supply, VSYS: System supply, AGND: Analog
      ground, RUN: 'Reset, active low', TP: Test land by BOOTSEL, GP0: UART TX to ESP RX, GP1: UART RX from
      ESP TX, GP2: GPIO2 / I2C1 SDA, GP3: GPIO3 / I2C1 SCL, GP4: GPIO4 / I2C0 SDA, GP5: GPIO5 / I2C0 SCL, GP6: GPIO6
      / SPI0 SCK, GP7: GPIO7 / SPI0 TX, GP8: GPIO8 / UART1 TX, GP9: GPIO9 / UART1 RX, GP10: GPIO10 / SPI1 SCK,
    GP11: GPIO11 / SPI1 TX, GP12: GPIO12 / SPI1 RX, GP13: GPIO13 / SPI1 CS, GP14: GPIO14 / SPI1 SCK, GP15: GPIO15
      / SPI1 TX, GP16: GPIO16 / SPI0 RX, GP17: GPIO17 / SPI0 CS, GP18: GPIO18 / SPI0 SCK, GP19: GPIO19 / SPI0
      TX, GP20: GPIO20 / I2C0 SDA, GP21: GPIO21 / I2C0 SCL, GP22: GPIO22 / I2C1 SDA, GP26: GPIO26 / ADC0, GP27: GPIO27
      / ADC1, GP28: GPIO28 / ADC2, S1: Shell tab 1, S2: Shell tab 2, S3: Shell tab 3, S4: Shell tab 4, U1: USB
      joint 1, U2: USB joint 2, U3: USB joint 3, U4: USB joint 4, U5: USB joint 5, U6: USB joint 6, U7: USB
      joint 7, U8: USB joint 8, U9: USB joint 9, U10: USB joint 10, U11: USB joint 11, U12: USB joint 12}
  survey:
  - [Wi-Fi, ESP8285 over UART]
  - [Switches, BOOTSEL and BOOT]
  - [J3, SWCLK at square pad]
  - [J4, Bare test land]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  detail_refs: [J4, J5, J6, J7, J8, J9]
  detail_title: Test land and USB-C
  pin_names: {G1: GND, G2: GND, G3: GND, G4: GND, G5: GND, G6: GND, G7: GND, G8: GND, V33: 3V3, EN: 3V3_EN,
    REF: VREF, CLK: SWCLK, DIO: SWDIO}
  land_location_note: G5 and D6 round land left of USB. Marker only. Net unknown.
breakout_outline:
  outer:
  - [0, 0]
  - [20.75, 0]
  - [20.75, 0.6]
  - via: [20.21, 1.14]
    to: [20.75, 1.68]
  - [20.75, 3.14]
  - via: [20.21, 3.68]
    to: [20.75, 4.22]
  - [20.75, 5.68]
  - via: [20.21, 6.22]
    to: [20.75, 6.76]
  - [20.75, 8.22]
  - via: [20.21, 8.76]
    to: [20.75, 9.3]
  - [20.75, 10.76]
  - via: [20.21, 11.3]
    to: [20.75, 11.84]
  - [20.75, 13.3]
  - via: [20.21, 13.84]
    to: [20.75, 14.38]
  - [20.75, 15.84]
  - via: [20.21, 16.38]
    to: [20.75, 16.92]
  - [20.75, 18.38]
  - via: [20.21, 18.92]
    to: [20.75, 19.46]
  - [20.75, 20.92]
  - via: [20.21, 21.46]
    to: [20.75, 22.0]
  - [20.75, 23.46]
  - via: [20.21, 24.0]
    to: [20.75, 24.54]
  - [20.75, 26.0]
  - via: [20.21, 26.54]
    to: [20.75, 27.08]
  - [20.75, 28.54]
  - via: [20.21, 29.08]
    to: [20.75, 29.62]
  - [20.75, 31.08]
  - via: [20.21, 31.62]
    to: [20.75, 32.16]
  - [20.75, 33.62]
  - via: [20.21, 34.16]
    to: [20.75, 34.7]
  - [20.75, 36.16]
  - via: [20.21, 36.7]
    to: [20.75, 37.24]
  - [20.75, 38.7]
  - via: [20.21, 39.24]
    to: [20.75, 39.78]
  - [20.75, 41.24]
  - via: [20.21, 41.78]
    to: [20.75, 42.32]
  - [20.75, 43.78]
  - via: [20.21, 44.32]
    to: [20.75, 44.86]
  - [20.75, 46.32]
  - via: [20.21, 46.86]
    to: [20.75, 47.4]
  - [20.75, 48.86]
  - via: [20.21, 49.4]
    to: [20.75, 49.94]
  - [20.75, 50.8]
  - [0, 50.8]
  - [0.0, 49.94]
  - via: [0.54, 49.4]
    to: [0.0, 48.86]
  - [0.0, 47.4]
  - via: [0.54, 46.86]
    to: [0.0, 46.32]
  - [0.0, 44.86]
  - via: [0.54, 44.32]
    to: [0.0, 43.78]
  - [0.0, 42.32]
  - via: [0.54, 41.78]
    to: [0.0, 41.24]
  - [0.0, 39.78]
  - via: [0.54, 39.24]
    to: [0.0, 38.7]
  - [0.0, 37.24]
  - via: [0.54, 36.7]
    to: [0.0, 36.16]
  - [0.0, 34.7]
  - via: [0.54, 34.16]
    to: [0.0, 33.62]
  - [0.0, 32.16]
  - via: [0.54, 31.62]
    to: [0.0, 31.08]
  - [0.0, 29.62]
  - via: [0.54, 29.08]
    to: [0.0, 28.54]
  - [0.0, 27.08]
  - via: [0.54, 26.54]
    to: [0.0, 26.0]
  - [0.0, 24.54]
  - via: [0.54, 24.0]
    to: [0.0, 23.46]
  - [0.0, 22.0]
  - via: [0.54, 21.46]
    to: [0.0, 20.92]
  - [0.0, 19.46]
  - via: [0.54, 18.92]
    to: [0.0, 18.38]
  - [0.0, 16.92]
  - via: [0.54, 16.38]
    to: [0.0, 15.84]
  - [0.0, 14.38]
  - via: [0.54, 13.84]
    to: [0.0, 13.3]
  - [0.0, 11.84]
  - via: [0.54, 11.3]
    to: [0.0, 10.76]
  - [0.0, 9.3]
  - via: [0.54, 8.76]
    to: [0.0, 8.22]
  - [0.0, 6.76]
  - via: [0.54, 6.22]
    to: [0.0, 5.68]
  - [0.0, 4.22]
  - via: [0.54, 3.68]
    to: [0.0, 3.14]
  - [0.0, 1.68]
  - via: [0.54, 1.14]
    to: [0.0, 0.6]
study_geometry:
  contact_relief_mm: 0.04
  basis: G5 projected parts. D6 raised body comparison. Height, clearance, marker sizes and thickness illustrative.
    Keep last 6.5 mm visible for antenna, verify actual RF keepout. Trace simplified for recognition only.
  boxes:
  - [USB, silver, 10.32, 2.28, 0, 8.96, 7.35, 3.13]
  - [Opening, charcoal, 10.32, -1.42, 1.56, 7.95, 0.04, 2.45]
  - [Tongue, graphite, 10.32, -1.46, 1.56, 6.4, 0.04, 0.57]
  - [RP2, charcoal, 10.39, 23.05, 0, 7, 7, 1]
  - [Radio, charcoal, 10.98, 38.32, 0, 5, 5, 0.91]
  - [Flash, charcoal, 6.7, 16.91, 0, 3, 2, 0.81]
  - [Reg, charcoal, 13.64, 10.84, 0, 1.64, 2.87, 1.02]
  - [Diode, charcoal, 16.43, 6.07, 0, 1.43, 2.93, 1.14]
  - [LED, ivory, 4.13, 2.53, 0, 1.01, 1.81, 0.82]
  - [LED2, ivory, 4.6, 45.29, 0, 1.89, 0.92, 0.73]
  - [X1, silver, 6.04, 30.4, 0, 3.17, 2.45, 0.84]
  - [X2, silver, 6.13, 38.52, 0, 2.29, 3.15, 0.83]
  - [Key0, silver, 7.02, 11.92, 0, 3.61, 4.57, 1.09]
  - [Key1, silver, 6.7, 33.73, 0, 4.52, 3.46, 1.09]
  - [SMD0, amber, 13.32, 8.4, 0, 2.93, 1.34, 0.74]
  - [SMD1, amber, 13.32, 13.26, 0, 2.93, 1.34, 0.74]
  - [SMD2, graphite, 15.65, 15.12, 0, 1.38, 0.68, 0.74]
  - [SMD3, graphite, 15.24, 17.84, 0, 0.71, 1.47, 0.74]
  - [SMD4, graphite, 16.63, 17.84, 0, 0.75, 1.54, 0.74]
  - [SMD5, graphite, 3.58, 19.75, 0, 1.57, 0.81, 0.74]
  - [SMD6, graphite, 15.09, 35.56, 0, 1.12, 0.65, 0.74]
  - [SMD7, graphite, 15.09, 36.51, 0, 1.12, 0.65, 0.74]
  - [SMD8, graphite, 15.09, 37.46, 0, 1.12, 0.65, 0.74]
  - [SMD9, graphite, 6.23, 41.79, 0, 1.51, 0.78, 0.74]
  - [SMD10, graphite, 6.23, 42.96, 0, 1.51, 0.78, 0.74]
  - [SMD11, graphite, 9.93, 43.14, 0, 1.27, 0.61, 0.74]
  - [SMD12, graphite, 12.25, 43.14, 0, 1.31, 0.65, 0.74]
  - [SPI0_0, silver, 4.96, 15.94, 0, 0.48, 0.31, 0.29]
  - [SPI0_1, silver, 8.44, 15.94, 0, 0.48, 0.31, 0.29]
  - [SPI1_0, silver, 4.96, 16.59, 0, 0.48, 0.31, 0.29]
  - [SPI1_1, silver, 8.44, 16.59, 0, 0.48, 0.31, 0.29]
  - [SPI2_0, silver, 4.96, 17.24, 0, 0.48, 0.31, 0.29]
  - [SPI2_1, silver, 8.44, 17.24, 0, 0.48, 0.31, 0.29]
  - [SPI3_0, silver, 4.96, 17.89, 0, 0.48, 0.31, 0.29]
  - [SPI3_1, silver, 8.44, 17.89, 0, 0.48, 0.31, 0.29]
  - [LDO0, silver, 12.54, 9.9, 0, 0.56, 0.38, 0.41]
  - [LDO1, silver, 12.54, 10.84, 0, 0.56, 0.38, 0.41]
  - [LDO2, silver, 12.54, 11.78, 0, 0.56, 0.38, 0.41]
  - [LDO3, silver, 14.78, 9.9, 0, 0.56, 0.38, 0.41]
  - [LDO4, silver, 14.78, 11.78, 0, 0.56, 0.38, 0.41]
  - [Trace0, amber, 3.44, 48.755, 0, 0.53, 3.12, 0.04]
  - [Trace1, amber, 4.525, 50.05, 0, 2.7, 0.53, 0.04]
  - [Trace2, amber, 5.61, 48.85, 0, 0.53, 2.93, 0.04]
  - [Trace3, amber, 6.84, 47.65, 0, 2.99, 0.53, 0.04]
  - [Trace4, amber, 8.07, 48.85, 0, 0.53, 2.93, 0.04]
  - [Trace5, amber, 9.24, 50.05, 0, 2.87, 0.53, 0.04]
  - [Trace6, amber, 10.41, 48.85, 0, 0.53, 2.93, 0.04]
  - [Trace7, amber, 11.63, 47.65, 0, 2.97, 0.53, 0.04]
  - [Trace8, amber, 12.85, 48.85, 0, 0.53, 2.93, 0.04]
  - [Trace9, amber, 15.07, 50.05, 0, 4.97, 0.53, 0.04]
  - [Trace10, amber, 17.29, 47.72, 0, 0.53, 5.19, 0.04]
  - [Feed, amber, 15.12, 47.56, 0, 0.54, 4.93, 0.04]
  cylinders:
  - [Dot, graphite, 7.97, 20.71, 1, 0.25, 0.02]
  - [Index, graphite, 9.18, 40.12, 0.91, 0.2, 0.02]
  - [Cap0, ivory, 7.02, 11.92, 1.09, 1.34, 0.8]
  - [Cap1, ivory, 6.7, 33.73, 1.09, 1.34, 0.8]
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
| Edge banks · 20 castellations each | unmatched |
| Debug row · DEBUG | unmatched |
| Solder lands · Unlabelled by BOOTSEL | unmatched |
| Type-C socket · 12 tails, four tabs | unmatched |
| [Controller · RP2-B2](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Candidate — unverified |
| Radio · ESP8285 | unmatched |
| Flash · 8 pins | unmatched |
| Crystal cans · 12 and 26 MHz | unmatched |
| Buttons · BOOTSEL and BOOT | unmatched |
| Regulator · AG3P likely | unmatched |
| LED candidates · Near USB and antenna | unmatched |
| Passives · Values unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
