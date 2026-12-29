<!-- oomp:readme:start -->
# Pro Micro ATmega32U4 5 V USB-C

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

TYPE-C USB

38 positions only. No copper or drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/arduino/pro_micro/atmega32u4/5_volt/usb_c/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008130823088.html)

## Details

[oom.lt/053b88](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress) · BIP39 **ahead sword anchor olive** · MD5-6 `053B88`

PCB outline · 17.84 × 32.67 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: arduino
taxonomy_5: pro_micro
taxonomy_6: atmega32u4
taxonomy_7: 5_volt
taxonomy_8: usb_c
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N013
webpage_aliexpress: https://www.aliexpress.com/item/1005008130823088.html
part_number_aliexpress: '1005008130823088'
sources: {listing: 'https://www.aliexpress.com/item/1005008130823088.html'}
title: Pro Micro ATmega32U4 5 V USB-C
description: Blue 16 MHz Pro Micro with USB-C, two loose header strips and two rows of twelve unpopulated holes.
variant: TYPE-C USB
identity_evidence: Selected TYPE-C USB in gallery 9. Enlarged IC reads MEGA32U4 -MU, crystal 16.000 MHz, J1
  beside USB and pro Micro at opposite end. Specifications and panels 2-3 say 5 V.
listing_review:
  checked: '2026-12-29'
  item: '1005008130823088'
  store: Great IT Electronic Components co., LTD Store
  selected_variant: TYPE-C USB
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: [Gallery 2 compares three layouts. Galleries 4-7 include fitted headers and a longer Type-C
      revision with an extra hole near USB. Galleries 8 and 10-16 are other options. The selected photo has
      no apparent separate bore., 'Panel 3 claims a regulator, fuse and diode and up to 12 V at RAW. Verify
      fitted parts and limits. Gallery 9 shows J1 pads, two 106C packages and resistors marked 103, 102 and
      220.']
  conflicts: ['Panel 2 describes Micro-USB. Panel 4 calls P2 positions 9-11 D17/SCK, D16/MISO and D15/MOSI but
      selected legends are 15, 14 and 16. Check TX and RX mapping as well.']
geometry_evidence: {registration: Gallery 3 gives 32.9 x 18.4 mm and 3.61 g for a Micro-USB board only. No transfer
    to selected Type-C variant., scale: 'G9 selected. Error 2 px on centres and edges. At assumed 2.54 mm, G9
    gives 17.839 × 32.666 with reading bounds 0.306 × 0.405. G2 left 17.909 × 32.863 with bounds 0.408 × 0.541.
    G9 transverse span 326 px about 15.11 vs 15.24 for six pitches. IC diagonal about 212 px or 9.82 mm, side
    6.95 vs 7 for QFN44. Retain G9 estimates over a nominal grid. Thickness illustrative. Material, radius below
    image resolution and tolerance unknown.', headers: 'G9 starts TXO left and RAW right, round lands on both.
    About 46 px = 2.13 mm outer, bright centre 33 px = 1.53 mm with glare. OOMP 12-way 2.54 has 1.70 and first
    square with 1.00 bore. Candidate at estimated centres would leave minimum bottom and right webs about 0.37
    and 0.42 mm respectively. Reject footprint, retain locations only.', contacts: 'J3 represents the printed
    J1 open link at upper left, net and state untested. J4 to J6 single Type C tail run with 2 wide, 8 narrow
    and 2 wide. Outer marker pitches 0.65 and 0.60, middle 0.40. Reading uncertainty means they are not true
    pitches. No shell contacts accessible separately in G9. Dots near TXO and crystal appear vias, no labels
    or matching ring. Inspect rear. Exclude the extra hole on the long variant.', parts: 'G9 MEGA32U4 -MU with
    diagonal QFN and upper dot. Crystal 16.000 MHz. SL marking ambiguous. Two 106C blocks, two 220 and pairs
    of 102 close to indicator positions, plus 103 and 102 beside USB. Do not infer CC population, fuse rating,
    header solder side or LED roles. Regulator marking unreadable.'}
observed_interface: {reference: 'Gallery 9 component side USB up, top to bottom.', left: TXO RXI GND GND 2 3
    4 5 6 7 8 9, right: RAW GND RST VCC A3 A2 A1 A0 15 14 16 10}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S27a4119f5ff94ec395fa5f4ea2fd02daK.pdf', status: Two-page
    generic integrated circuit module information. Blank model. No usable board drawing or pinout.}
open_questions: ['Confirm row geometry, PCB edges, crystal and port clearance, RAW limits, J1 state and pin
    functions for this exact compact option.']
study_review: {checked: '2026-12-29', option: TYPE-C USB, evidence: 'Great IT Electronic Components co., LTD
    Store. 1005008130823088 TYPE-C USB selected in place of default micro usb. G9 zoom on IC and USB. G2–16,
    expanded specifications and D1–13 checked. Archive 20261229T145815513231Z. Video sampled every second 0–8
    s repeats other layouts and comparison. G9 loose 12-way strips and G2 left same compact layout. G10 fitted
    neighbour. G6 rear differs in hole offset and width. D5–6 also long option. D7–13 different port. D4 lower
    and G3 show Micro-USB dimensions. D1 promotional. Manual model blank.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005008130823088.html
  option: TYPE-C USB
  question: Do the pin numbers, header size and compact port placement match the reference Pro Micro?
  sources:
  - {url: 'https://raw.githubusercontent.com/sparkfun/Arduino_Boards/main/sparkfun/avr/variants/promicro/pins_arduino.h',
    status: candidate, match: 'Pro Micro core matches the ATmega32U4 and G9 15, 14, 16 order. Clone routing
      and bootloader unknown.', finding: 'Variant D1 TX, D0 RX, D2 SDA, D3 SCL. 15 SCK, 14 MISO, 16 MOSI. D4
      seller diagram claims D0 TXO and D1 RXI and D17,16,15 for the last three SPI roles.', use: 'Use legends
      as printed, core roles as reference only. Do not substitute the D4 numbers for G9.'}
  - {url: 'https://shop.dailycraft.jp/en/products/promicro_typec', status: candidate, match: Type C compatible
      Pro Micro with two strips. Same compact revision unverified., finding: Different height from Micro USB.
      No verified dimensions for this exact option., use: Height and case clearance warning only.}
  - {url: 'https://www.sparkfun.com/pro-micro-5v-16mhz.html', status: candidate, match: 5 V 16 MHz 32U4 family.
      No proof of matching port or layout., finding: 'Hardware UART, ADC and PWM context only.', use: 'Do not
      transfer RAW limits, dimensions, firmware or schematic to this option.'}
  next_check: Check two header spans, row spacing, copper, pin functions, IC suffix, bootloader, J1 state and
    supply limits. Photograph reverse of this option and trace USB routing.
breakout_pcb_width: 17.84
breakout_pcb_height: 32.67
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: Front USB up. X right, Y down from PCB upper left in mm. No confirmed mounting bores.
photo_metrology:
  provisional: {oomp: electronic_connector_header_2_54_mm_pitch_through_hole_12_pin, pitch_mm: 2.54, basis: G9
      shows two loose straight 12-way strips and two 12-hole banks. G10 fitted version and Pro Micro form factor
      support a 2.54 grid. Scaled QFN side compared to 7 mm and row spacing to six pitches. Loose strip montage
      scale differs and is not used., limits: 'G2 left and G9 appear to share artwork. No independent dimension
      for this option. A 2 mm grid scales estimates by 2/2.54 and yields an unlikely 5.5 mm QFN. Measure both
      11-interval spans, row separation and outline on the delivered unit.'}
  views:
  - image: G9 gallery-09.avif 960 square, selected
    option: TYPE-C USB
    face: front
    straight_on: true
    axis: y
    bounds_px: [292, 96, 677, 801]
    error_px: 2
    source: Seller front, USB up. Centres of the bare holes on the PCB, excluding the loose strips. Visible
      joints only.
    pitch_points: &id001 [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12]
    points_px:
      J1.1: [323, 171]
      J1.2: [324, 226]
      J1.3: [324, 281]
      J1.4: [324, 336]
      J1.5: [324, 391]
      J1.6: [324, 446]
      J1.7: [324, 501]
      J1.8: [324, 556]
      J1.9: [324, 610]
      J1.10: [324, 665]
      J1.11: [324, 719]
      J1.12: [324, 774]
      J2.1: [649, 172]
      J2.2: [649, 227]
      J2.3: [650, 282]
      J2.4: [650, 337]
      J2.5: [650, 392]
      J2.6: [650, 447]
      J2.7: [650, 502]
      J2.8: [650, 557]
      J2.9: [650, 611]
      J2.10: [650, 666]
      J2.11: [650, 720]
      J2.12: [650, 775]
      J3.1: [313, 119]
      J3.2: [332, 119]
      J4.1: [428, 195]
      J4.2: [442, 195]
      J5.1: [454, 195]
      J5.2: [463, 195]
      J5.3: [471, 195]
      J5.4: [480, 195]
      J5.5: [488, 195]
      J5.6: [497, 195]
      J5.7: [506, 195]
      J5.8: [514, 195]
      J6.1: [528, 195]
      J6.2: [541, 195]
    rows:
      J1:
        axis: y
        points: *id001
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12]
      J3:
        axis: x
        points: [J3.1, J3.2]
      J4:
        axis: x
        points: [J4.1, J4.2]
      J5:
        axis: x
        points: [J5.1, J5.2, J5.3, J5.4, J5.5, J5.6, J5.7, J5.8]
      J6:
        axis: x
        points: [J6.1, J6.2]
  - image: G2 gallery-01.avif 960 square, left compact board
    option: TYPE-C USB
    face: front
    straight_on: true
    axis: y
    bounds_px: [60, 165, 351, 699]
    error_px: 2
    source: Seller front, USB up. Centres of the bare holes on the PCB, excluding the loose strips. Visible
      joints only.
    pitch_points: &id002 [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12]
    points_px:
      J1.1: [83, 225]
      J1.2: [83, 266]
      J1.3: [83, 308]
      J1.4: [83, 349]
      J1.5: [83, 390]
      J1.6: [83, 432]
      J1.7: [83, 473]
      J1.8: [83, 514]
      J1.9: [83, 556]
      J1.10: [83, 596]
      J1.11: [83, 638]
      J1.12: [83, 679]
      J2.1: [332, 225]
      J2.2: [332, 266]
      J2.3: [332, 308]
      J2.4: [332, 349]
      J2.5: [332, 390]
      J2.6: [332, 432]
      J2.7: [332, 473]
      J2.8: [332, 514]
      J2.9: [332, 556]
      J2.10: [332, 597]
      J2.11: [332, 638]
      J2.12: [332, 679]
      J3.1: [76, 183]
      J3.2: [91, 183]
      J4.1: [163, 240]
      J4.2: [174, 240]
      J5.1: [183, 240]
      J5.2: [189, 240]
      J5.3: [196, 240]
      J5.4: [202, 240]
      J5.5: [209, 240]
      J5.6: [216, 240]
      J5.7: [222, 240]
      J5.8: [229, 240]
      J6.1: [238, 240]
      J6.2: [248, 240]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12]
      J2:
        axis: y
        points: *id002
      J3:
        axis: x
        points: [J3.1, J3.2]
      J4:
        axis: x
        points: [J4.1, J4.2]
      J5:
        axis: x
        points: [J5.1, J5.2, J5.3, J5.4, J5.5, J5.6, J5.7, J5.8]
      J6:
        axis: x
        points: [J6.1, J6.2]
mounting_holes: []
electronics: {function: 'Pro Micro style USB controller, SPI, serial and analog breakouts.', placement_assumption: 'USB
    at top. Empty rows, loose headers omitted.', matching_notes: 'OOMP electronic_connector_header_2_54_mm_pitch_through_hole_12_pin
    conflicts with round first holes. Shou Han Type C 16 pin has no local footprint and metal anchors unverified.
    OOMP electronic_ic_microcontroller_8_bit_avr_qfn_44_7_mm_x_7_mm_microchip_atmega32u4_mu plausible, 45 pads
    including centre. No local STEP.', unknowns: 'Supply limits, actual row spacing, rear features, jumper links,
    USB tail order, IC finish and actual firmware.'}
components:
- {item: Header rows, marking: '12 each, strips loose', status: unmatched, quantity: 2}
- {item: Solder bridge, marking: J1 appears open, status: unmatched, quantity: 1}
- {item: USB-C socket, marking: 12 visible joints, status: unmatched, quantity: 1}
- {item: Controller, marking: MEGA32U4 -MU, status: unmatched, quantity: 1}
- {item: Crystal, marking: 16.000 MHz, status: unmatched, quantity: 1}
- {item: Regulator candidate, marking: Five leads, status: unmatched, quantity: 1}
- {item: Protection parts, marking: Diode and fuse possible, status: unmatched, quantity: 2}
- {item: Large capacitors, marking: 106C, status: unmatched, quantity: 2}
- {item: Indicators, marking: Likely LEDs, status: unmatched, quantity: 3}
- {item: Resistors, marking: '103, 102 and 220', status: unmatched, quantity: 6}
- {item: Other passives, marking: Values unverified, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Component side. Type-C at top.
  numbering: Top to bottom on the left and right, then link and USB from left.
  row_order: J1 and J2 headers, J3 silk J1, J4 to J6 shared socket.
  placement: Fitted Type-C only. Loose strips omitted.
  mounting_note: No fixing bores seen. Verify underside and post clearances.
  model_note: 38 positions only. No copper or drills.
  pinout_note: J3 is the J1 link. Check SPI and UART mapping against hardware. USB tails unassigned.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_12
    inventory_item: Header rows
    location_only: true
    location_basis: G9 bare holes. G2 comparison. No copper or drills, no sizing from loose strip.
    face: front
    pad1_mm: [1.47, 3.48]
    pitch_mm: 2.54
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    signals: [TXO, RXI, G1, G2, D2, D3, D4, D5, D6, D7, D8, D9]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_12
    inventory_item: Header rows
    location_only: true
    location_basis: G9 bare holes. G2 comparison. No copper or drills, no sizing from loose strip.
    face: front
    pad1_mm: [16.57, 3.52]
    pitch_mm: 2.54
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    signals: [RAW, G3, RST, VCC, A3, A2, A1, A0, D15, D14, D16, D10]
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solder bridge
    location_only: true
    location_basis: G9 two J1 lands. Dimensions and function unverified.
    face: front
    pad1_mm: [0.97, 1.07]
    pitch_mm: 0.88
    marker_mm: 0.53
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [JL, JR]
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C socket
    location_only: true
    location_basis: One G9 USB-C. Local sequence from left, unknown functions.
    face: front
    pad1_mm: [6.3, 4.59]
    pitch_mm: 0.65
    marker_mm: 0.41
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [U1, U2]
    label_edge: top
  - ref: J5
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB-C socket
    location_only: true
    location_basis: One G9 USB-C. Local sequence from left, unknown functions.
    face: front
    pad1_mm: [7.51, 4.59]
    pitch_mm: 0.4
    marker_mm: 0.23
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [U3, U4, U5, U6, U7, U8, U9, U10]
    label_edge: top
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C socket
    location_only: true
    location_basis: One G9 USB-C. Local sequence from left, unknown functions.
    face: front
    pad1_mm: [10.94, 4.59]
    pitch_mm: 0.6
    marker_mm: 0.41
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [U11, U12]
    label_edge: top
  pin_descriptions: {TXO: UART transmit, RXI: UART receive, G1: Upper left ground, G2: Lower left ground, G3: Right
      ground, RAW: 'Raw input, check', RST: Reset input, VCC: Logic supply rail, D2: I2C data, D3: 'I2C clock,
      PWM', D4: Digital I/O or A6, D5: 'Digital I/O, PWM', D6: A7 or PWM, D7: Digital interrupt, D8: Digital
      I/O or A8, D9: A9 or PWM, D10: A10 or PWM, D15: SPI clock, D14: SPI MISO, D16: SPI MOSI, JL: 'Link left,
      unknown', JR: 'Link right, unknown', A0: Analog input 0, A1: Analog input 1, A2: Analog input 2, A3: Analog
      input 3, U1: 'USB tail 1, unknown', U2: 'USB tail 2, unknown', U3: 'USB tail 3, unknown', U4: 'USB tail
      4, unknown', U5: 'USB tail 5, unknown', U6: 'USB tail 6, unknown', U7: 'USB tail 7, unknown', U8: 'USB
      tail 8, unknown', U9: 'USB tail 9, unknown', U10: 'USB tail 10, unknown', U11: 'USB tail 11, unknown',
    U12: 'USB tail 12, unknown'}
  survey:
  - [Rows, Two loose strips]
  - [USB-C, 12 tail positions]
  - [J3, J1 link on silk]
  - [Scope, No copper or drills]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  adjacent_details: true
  detail_refs: [J3]
  second_detail_refs: [J4, J5, J6]
  detail_title: A Link / B USB-C tails
  pin_names: {D2: '2', D3: '3', D4: '4', D5: '5', D6: '6', D7: '7', D8: '8', D9: '9', D15: '15', D14: '14',
    D16: '16', D10: '10', G1: GND, G2: GND, G3: GND}
study_geometry:
  contact_relief_mm: 0.04
  basis: G9 pitch-based projections. 46 px projection above PCB, 182 px at USB ears. Cylindrical index on upper
    QFN corner. Visible passive groups approximated. Thickness, 0.04 mm contact relief and body heights illustrative.
    No rear hardware assumed.
  boxes:
  - [USB, silver, 8.9, 1, 0, 8.4, 6.22, 3.2]
  - [Mouth, charcoal, 8.9, -2.13, 1.6, 7.85, 0.04, 2.55]
  - [Tongue, graphite, 8.9, -2.17, 2.56, 5.94, 0.04, 0.43]
  - [Reg, charcoal, 9, 11.22, 0, 1.64, 2.85, 1.12]
  - [X, silver, 9.04, 27.52, 0, 4.88, 3, 1.1]
  - [Fuse, amber, 8.95, 8, 0, 3.55, 1.66, 0.83]
  - [Diode, charcoal, 8.95, 6.15, 0, 2.25, 1.03, 0.83]
  - [LED0, ivory, 5.2, 7.45, 0, 2.1, 0.85, 0.71]
  - [Cap0, amber, 5.25, 11.14, 0, 1.77, 3.35, 1.76]
  - [Stripe0, graphite, 5.25, 9.76, 1.76, 1.77, 0.34, 0.02]
  - [LED1, ivory, 5.25, 26.3, 0, 0.82, 2.14, 0.73]
  - [RL0, charcoal, 5.25, 28.7, 0, 0.83, 1.86, 0.57]
  - [C0, ivory, 5.25, 14.92, 0, 1.92, 0.87, 0.71]
  - [Y0, ivory, 7.72, 25, 0, 1.87, 0.86, 0.7]
  - [R00, charcoal, 5.25, 4.83, 0, 1.88, 0.9, 0.57]
  - [R01, charcoal, 5.25, 6.15, 0, 1.88, 0.9, 0.57]
  - [Cap1, amber, 12.8, 11.14, 0, 1.77, 3.35, 1.76]
  - [Stripe1, graphite, 12.8, 9.76, 1.76, 1.77, 0.34, 0.02]
  - [LED2, ivory, 12.8, 26.3, 0, 0.82, 2.14, 0.73]
  - [RL1, charcoal, 12.8, 28.7, 0, 0.83, 1.86, 0.57]
  - [C1, ivory, 12.8, 14.92, 0, 1.92, 0.87, 0.71]
  - [Y1, ivory, 10.27, 25, 0, 1.87, 0.86, 0.7]
  - [R10, charcoal, 12.8, 4.83, 0, 1.88, 0.9, 0.57]
  - [R11, charcoal, 12.8, 6.15, 0, 1.88, 0.9, 0.57]
  - [Lead0, silver, 7.92, 10.28, 0, 0.52, 0.42, 0.4]
  - [Lead1, silver, 7.92, 12.16, 0, 0.52, 0.42, 0.4]
  - [Lead2, silver, 10.09, 10.28, 0, 0.52, 0.42, 0.4]
  - [Lead3, silver, 10.09, 11.22, 0, 0.52, 0.42, 0.4]
  - [Lead4, silver, 10.09, 12.16, 0, 0.52, 0.42, 0.4]
  rotated_boxes:
  - [AVR, charcoal, 9.03, 18.77, 0.12, 6.96, 6.96, 0.87, 45]
  - [Q0_-5, silver, 13.294, 19.498, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_-4, silver, 12.94, 19.852, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_-3, silver, 12.587, 20.205, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_-2, silver, 12.233, 20.559, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_-1, silver, 11.88, 20.913, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_0, silver, 11.526, 21.266, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_1, silver, 11.173, 21.62, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_2, silver, 10.819, 21.973, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_3, silver, 10.465, 22.327, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_4, silver, 10.112, 22.68, 0, 0.4, 0.24, 0.12, 45]
  - [Q0_5, silver, 9.758, 23.034, 0, 0.4, 0.24, 0.12, 45]
  - [Q1_-5, silver, 8.302, 23.034, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_-4, silver, 7.948, 22.68, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_-3, silver, 7.595, 22.327, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_-2, silver, 7.241, 21.973, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_-1, silver, 6.887, 21.62, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_0, silver, 6.534, 21.266, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_1, silver, 6.18, 20.913, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_2, silver, 5.827, 20.559, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_3, silver, 5.473, 20.205, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_4, silver, 5.12, 19.852, 0, 0.4, 0.24, 0.12, 135]
  - [Q1_5, silver, 4.766, 19.498, 0, 0.4, 0.24, 0.12, 135]
  - [Q2_-5, silver, 4.766, 18.042, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_-4, silver, 5.12, 17.688, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_-3, silver, 5.473, 17.335, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_-2, silver, 5.827, 16.981, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_-1, silver, 6.18, 16.627, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_0, silver, 6.534, 16.274, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_1, silver, 6.887, 15.92, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_2, silver, 7.241, 15.567, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_3, silver, 7.595, 15.213, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_4, silver, 7.948, 14.86, 0, 0.4, 0.24, 0.12, 225]
  - [Q2_5, silver, 8.302, 14.506, 0, 0.4, 0.24, 0.12, 225]
  - [Q3_-5, silver, 9.758, 14.506, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_-4, silver, 10.112, 14.86, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_-3, silver, 10.465, 15.213, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_-2, silver, 10.819, 15.567, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_-1, silver, 11.173, 15.92, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_0, silver, 11.526, 16.274, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_1, silver, 11.88, 16.627, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_2, silver, 12.233, 16.981, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_3, silver, 12.587, 17.335, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_4, silver, 12.94, 17.688, 0, 0.4, 0.24, 0.12, 315]
  - [Q3_5, silver, 13.294, 18.042, 0, 0.4, 0.24, 0.12, 315]
  cylinders:
  - [Index, graphite, 9.03, 14.85, 0.99, 0.2, 0.02]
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
| Header rows · 12 each, strips loose | unmatched |
| Solder bridge · J1 appears open | unmatched |
| USB-C socket · 12 visible joints | unmatched |
| Controller · MEGA32U4 -MU | unmatched |
| Crystal · 16.000 MHz | unmatched |
| Regulator candidate · Five leads | unmatched |
| Protection parts · Diode and fuse possible | unmatched |
| Large capacitors · 106C | unmatched |
| Indicators · Likely LEDs | unmatched |
| Resistors · 103, 102 and 220 | unmatched |
| Other passives · Values unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
