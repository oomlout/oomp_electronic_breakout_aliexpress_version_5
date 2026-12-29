<!-- oomp:readme:start -->
# NodeMCU V3 ESP8266 with Micro-USB

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

V3-CH340-MICRO-1PCS

35 contact markers. Post heights approximate. No copper or header drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/esp8266/nodemcu_v3/ch340/micro_usb/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008485713481.html)

## Details

[oom.lt/b4849f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress) · BIP39 **region ceiling wealth damage** · MD5-6 `B4849F`

PCB outline · 30.2 × 56.9 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: esp8266
taxonomy_5: nodemcu_v3
taxonomy_6: ch340
taxonomy_7: micro_usb
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N032
webpage_aliexpress: https://www.aliexpress.com/item/1005008485713481.html
part_number_aliexpress: '1005008485713481'
sources: {listing: 'https://www.aliexpress.com/item/1005008485713481.html'}
title: NodeMCU V3 ESP8266 with Micro-USB
description: Full-length ESP8266 development board with USB serial, two 15-pin rows and FLASH and RST switches.
variant: V3-CH340-MICRO-1PCS
identity_evidence: V3-CH340-MICRO-1PCS in gallery 11 shows ESP8266MOD, four corner holes and two long rows.
  Distinct from the blue D1 mini. Gallery 7 is the default carrier, 8 is USB-C.
listing_review:
  checked: '2026-12-29'
  item: '1005008485713481'
  store: SAILSTART Choice Store
  selected_variant: V3-CH340-MICRO-1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: [Gallery 4 shows fitted pins. Gallery 5 labels the Micro assembly 1.25 by 2.36 inches and 0.47
      inches high., 'Selected photo shows an AMS1117 marking, 12.000 can and apparent CH340G. Gallery 2 maps
      D0-D8 to GPIO16,5,4,0,2,14,12,13,15.']
  conflicts: ['Cover advertises CH340C. Confirm the apparent G suffix before part assignment. Galleries 3 and
      6 show USB-C, so their reverse and pin drawings need revision matching.']
breakout_pcb_width: 30.2
breakout_pcb_height: 56.9
geometry_evidence: {registration: 'Gallery 5 nominal inch labels converted at 25.4 mm/in. Antenna up, USB down.
    Precision reflects conversion only. Board versus assembly extent and tolerance unconfirmed.', scale: 'Keep
    G5 nominal 31.75 × 59.944 mm with 11.94 height as assembly estimate. On those bounds G11 14 gaps project
    to 37.47 rather than 35.56 and SOP pitch to 1.33 rather than 1.27. Conditional 2.54 gives G11 bare 30.15
    × 56.90, D3 30.30 × 56.99. G11 width of 293.5 px across rows gives 27.83, D3 27.96. G11 USB tip 13 px beyond
    edge and SOP seven intervals 94 px gives 1.27. D3 shares artwork. Approximate radius 1 and thickness 1.6.
    No material or tolerance measurement.', bores: Luma above 220 on G11 gives four inner areas 941 to 988 px²
    equivalent to 3.28 to 3.36 mm. D3 about 3.29 to 3.45. Use 3.3. Minimal nominal web at top about 0.65. Confirm
    rim and fastener clearance near radio., contacts: 'G11 solder dots. Local straight electronic_connector_header_2_54_mm_pitch_through_hole_15_pin
    has 1.7 mm lands and 1 mm drill. Gap 1.09−0.85 = 0.24 left and 1.28−0.85 = 0.43 right below 0.50. Marker
    study with illustrative pins only. J3 likely standard Micro-B, 0.64 measured pitch. Assume pin 1 on left
    with USB opening down as in KiCad USB_Micro-B_Amphenol_10103594-0001LF_Horizontal comparison only. No footprint
    transfer.'}
observed_interface: {reference: 'Gallery 11 component face with antenna up, top to bottom.', left: A0 G VU S3
    S2 S1 SC S0 SK G 3V EN RST G VIN, right: D0 D1 D2 D3 D4 3V G D5 D6 D7 D8 RX TX G 3V}
open_questions: ['Confirm the outline, mounting circle sizes, offsets, header pitch and overhangs. Verify VU
    and flash bus routing and full chip markings.']
study_review: {checked: '2026-12-29', option: V3-CH340-MICRO-1PCS, evidence: 'SAILSTART Choice Store. Selected
    V3-CH340-MICRO-1PCS instead of base. Read back G11, checked G1–13, magnified bridge, expanded specs and
    D1–11. Capture 20261229T171158767648Z. D7 shopping banner 800 × 65 reviewed separately. D8–11 logistics.
    G11 shows ESP8266MOD, Ver 0.1 style, two yellow capacitors, AMS1117, 12.000 can and CH340G marking. Prefer
    G to cover C. G2 matches including VU. G3 and G6 Type-C, G7 carrier excluded. G4 and G5 show rear pins.
    No reverse photo of selected unit or manual.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005008485713481.html
  option: V3-CH340-MICRO-1PCS
  question: Estimate board dimensions apart from connector and confirm flash labels.
  sources:
  - {url: 'https://www.make-it.ca/nodemcu-details-specifications/', status: candidate, match: 'Wide LoLin family
      with CH340G, two 15-way headers and Micro USB.', finding: '32 × 58 mm, 2.54 pitch and 27.94 between rows.
      Narrow Amica spacing 22.86.', use: Wide row separation matches. Keep board edges projected from G11 and
      D3.}
  - {url: 'https://documentation.espressif.com/esp8266-technical_reference_en.pdf', status: matched, match: 'ESP8266
      GPIO table 2-1, signal functions only.', finding: 'GPIO6 clock, GPIO7 through 10 data 0 through 3, GPIO11
      command.', use: Interpret S labels. Avoid general I/O assumptions on flash lines.}
  next_check: Check corner rims and fixing clearance, rear post fit, supply paths, VU routing and actual flash
    connections.
thickness_mm: 1.6
corner_radius_mm: 1
coordinate_system: Antenna up, Micro USB down. Component view X right Y down from bounding upper left in mm.
  G11 rotate 90 degrees clockwise.
photo_metrology:
  provisional: {oomp: electronic_connector_header_2_54_mm_pitch_through_hole_15_pin, pitch_mm: 2.54, basis: 'G4
      G5 fitted straight strips and G11 two 15-joint rows. LoLin size family 0.1 inch pitch, 1.1 inch separation,
      CH340G, unlike narrow Amica. Check against SOP pitch, header span and USB row.', limits: Use G11 bare
      carrier and retain the G5 assembly arrows for comparison. A 2 mm alternative scales dimensions by 2/2.54
      but reduces the SOP pitch to about 1 mm. Check on delivered board.}
  views:
  - image: G11 gallery-11.avif 800 square selected
    option: V3-CH340-MICRO-1PCS
    source: Micro solder centres. Antenna at top after rotation. Measure white openings separately from rims.
    face: front
    bounds_px: [93, 280, 693, 598]
    straight_on: true
    axis: y
    pitch_points: &id001 [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13,
      J1.14, J1.15]
    error_px: 2
    rotate_cw: 90
    points_px:
      J1.1: [203, 586.5]
      J1.2: [230, 586.5]
      J1.3: [257, 586.5]
      J1.4: [283, 586.5]
      J1.5: [310, 586.5]
      J1.6: [337, 586.5]
      J1.7: [364, 586.5]
      J1.8: [390, 586.5]
      J1.9: [417, 586.5]
      J1.10: [444, 586.5]
      J1.11: [470, 586.5]
      J1.12: [497, 586.5]
      J1.13: [524, 586.5]
      J1.14: [551, 586.5]
      J1.15: [578, 586.5]
      J2.1: [204, 293]
      J2.2: [230, 293]
      J2.3: [257, 293]
      J2.4: [284, 293]
      J2.5: [311, 293]
      J2.6: [338, 293]
      J2.7: [364, 293]
      J2.8: [391, 293]
      J2.9: [418, 293]
      J2.10: [444, 293]
      J2.11: [471, 293]
      J2.12: [498, 293]
      J2.13: [525, 293]
      J2.14: [552, 293]
      J2.15: [579, 293]
      J3.1: [648, 453]
      J3.2: [648, 446]
      J3.3: [648, 440]
      J3.4: [648, 433]
      J3.5: [648, 426]
      H1: [117.3, 570.3]
      H2: [117.3, 306.2]
      H3: [664.4, 308]
      H4: [662.8, 571.8]
    rows:
      J1:
        axis: y
        points: *id001
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4, J3.5]
  - image: D3 description-03.avif 800 square G2
    option: V3-CH340-MICRO-1PCS
    source: Micro solder centres. Antenna at top after rotation. Measure white openings separately from rims.
    face: front
    bounds_px: [288, 23, 599, 608]
    straight_on: true
    axis: y
    pitch_points: &id002 [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13,
      J2.14, J2.15]
    error_px: 2
    points_px:
      J1.1: [299, 131]
      J1.2: [299, 157]
      J1.3: [299, 183]
      J1.4: [299, 209]
      J1.5: [299, 235]
      J1.6: [299, 261]
      J1.7: [299, 287]
      J1.8: [299, 313]
      J1.9: [299, 339]
      J1.10: [299, 365]
      J1.11: [299, 391]
      J1.12: [299, 418]
      J1.13: [299, 444]
      J1.14: [299, 470]
      J1.15: [299, 496]
      J2.1: [586, 132]
      J2.2: [586, 158]
      J2.3: [586, 184]
      J2.4: [586, 210]
      J2.5: [586, 236]
      J2.6: [586, 262]
      J2.7: [586, 288]
      J2.8: [586, 314]
      J2.9: [586, 340]
      J2.10: [586, 366]
      J2.11: [586, 392]
      J2.12: [586, 419]
      J2.13: [586, 445]
      J2.14: [586, 471]
      J2.15: [586, 497]
      J3.1: [429, 565]
      J3.2: [436, 565]
      J3.3: [442, 565]
      J3.4: [449, 565]
      J3.5: [456, 565]
      H1: [314.9, 46.6]
      H2: [572.6, 47.5]
      H3: [569.8, 580.7]
      H4: [312.5, 578.9]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15]
      J2:
        axis: y
        points: *id002
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4, J3.5]
mounting_holes:
- [-12.48, 26.15]
- [12.55, 26.12]
- [12.43, -25.78]
- [-12.64, -25.62]
hole_diameter_mm: 3.3
electronics: {function: ESP8266 Wi-Fi host with USB serial bridge., placement_assumption: Antenna up. Fitted
    strips below. FLASH right and RST left., matching_notes: CH340G and AMS1117 3.3 candidate OOMP entries.
    No ESP8266 match. Header clearance prevents copper assignment., unknowns: 'Power paths and actual ratings,
    flash capacity and antenna clearance.'}
components:
- {item: Rear strips, marking: 15 positions each, status: unmatched, quantity: 2}
- {item: USB socket, marking: Micro-B, status: unmatched, quantity: 1}
- {item: Radio, marking: ESP8266MOD, status: unmatched, quantity: 1}
- {item: USB bridge, marking: CH340G, status: candidate, quantity: 1, oomp: electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340g}
- {item: Regulator, marking: 'AMS1117, likely 3.3 V', status: candidate, quantity: 1, oomp: electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3}
- {item: Crystal, marking: 12.000 MHz, status: unmatched, quantity: 1}
- {item: Pushbuttons, marking: RST and FLASH, status: unmatched, quantity: 2}
- {item: Yellow capacitors, marking: 106 and 476 likely, status: unmatched, quantity: 2}
- {item: Three-lead parts, marking: J3Y candidate, status: unmatched, quantity: 2}
- {item: Other SMD, marking: 103 and small passives, status: unmatched}
interface:
  kind: mixed
  mask: Black
  orientation: Antenna up. RST left of Micro-USB.
  numbering: Down the left and right banks, USB from left.
  row_order: Two 15-way strips and five USB joints.
  placement: Posts underneath.
  mounting_note: Four corner holes. Confirm thin rims and antenna clearance.
  model_note: 35 contact markers. Post heights approximate. No copper or header drills.
  pinout_note: Keep S pins clear for flash. Verify USB and VU before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_15
    inventory_item: Rear strips
    location_only: true
    location_basis: G11 and D3 solder centres, fitted straight strips below per G4.
    face: front
    pad1_mm: [1.09, 10.46]
    pitch_mm: 2.54
    marker_mm: 1.42
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    signals: [A0, G1, VU, S3, S2, S1, SC, S0, SK, G2, VL, EN, RST, G3, VIN]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_15
    inventory_item: Rear strips
    location_only: true
    location_basis: G11 and D3 solder centres, fitted straight strips below per G4.
    face: front
    pad1_mm: [28.92, 10.55]
    pitch_mm: 2.54
    marker_mm: 1.42
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    signals: [D0, D1, D2, D3, D4, VT, G4, D5, D6, D7, D8, RX, TX, G5, VB]
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_5
    inventory_item: USB socket
    location_only: true
    location_basis: G11 and D3 tails. Likely standard sequence.
    face: front
    pad1_mm: [13.75, 52.66]
    pitch_mm: 0.645
    marker_mm: 0.39
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5]
    signals: [U1, U2, U3, U4, U5]
    label_edge: bottom
  pin_descriptions: {A0: Analog input, VU: USB power output, S3: Flash D3 / GPIO10, S2: Flash D2 / GPIO9, S1: Flash
      D1 / GPIO8, SC: Flash CMD / GPIO11, S0: Flash D0 / GPIO7, SK: Flash CLK / GPIO6, EN: Chip enable, RST: 'Reset,
      active low', VIN: 5 V input label, RX: GPIO3 / UART RX, TX: GPIO1 / UART TX, U1: Likely USB VBUS, U2: Likely
      USB D−, U3: Likely USB D+, U4: Likely USB ID, U5: Likely USB ground, G1: Ground return, G2: Ground return,
    G3: Ground return, G4: Ground return, G5: Ground return, VL: 3.3 V rail, VT: 3.3 V rail, VB: 3.3 V rail,
    D0: GPIO16 / wake, D1: GPIO5 / I2C SCL, D2: GPIO4 / I2C SDA, D3: GPIO0 / FLASH, D4: GPIO2 / UART1 TX, D5: GPIO14
      / SPI CLK, D6: GPIO12 / SPI MISO, D7: GPIO13 / SPI MOSI, D8: GPIO15 / SPI CS}
  survey:
  - [Radio, ESP8266MOD]
  - [Bridge, CH340G]
  - [Supply, AMS1117]
  - [Headers, 15 per side]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 10
  detail_refs: [J3]
  detail_title: Micro-USB tails
  pin_names: {G1: G, G2: G, G3: G, G4: G, G5: G, VL: 3V, VT: 3V, VB: 3V}
study_geometry:
  contact_relief_mm: 0.04
  basis: G11 face, D5 rear pin projection. Illustrative component heights and contact relief. G5 11.94 mm assembly
    label vs estimated 13.14 including underside posts, PCB and shield. Measure fitted strip. Antenna trace
    is a visual indication only.
  boxes:
  - [Radio, charcoal, 15.05, 11.8, 0.08, 15.97, 23.6, 0.92]
  - [Shield, silver, 15.05, 14.7, 1, 11.9, 15.5, 2.31]
  - [USB, silver, 15.06, 55.7, 0, 7.29, 4.93, 2.74]
  - [Opening, charcoal, 15.06, 58.19, 1.41, 6.7, 0.04, 2]
  - [Tongue, graphite, 15.06, 58.23, 1.75, 4.61, 0.04, 0.54]
  - [Uart, charcoal, 12.54, 44.74, 0.14, 9.81, 3.94, 1.5]
  - [Reg, charcoal, 18.72, 31.85, 0.15, 3.45, 6.26, 1.76]
  - [Tab, silver, 21.93, 31.85, 0, 2.85, 3.6, 0.28]
  - [X, silver, 10.05, 37.51, 0, 3.05, 2.46, 0.82]
  - [Array, charcoal, 17.75, 37.51, 0, 3.1, 1.5, 0.75]
  - [LED, ivory, 21.21, 6.15, 1, 1, 1.9, 0.78]
  - [Switch0, silver, 7.03, 53.25, 0, 3.51, 4.31, 1.32]
  - [Plastic0, charcoal, 1.09, 28.240000000000002, -4.1, 2.39, 38.1, 2.5]
  - [Post0_0, silver, 1.09, 10.46, -9.83, 0.63, 0.63, 5.73]
  - [Post0_1, silver, 1.09, 13.0, -9.83, 0.63, 0.63, 5.73]
  - [Post0_2, silver, 1.09, 15.54, -9.83, 0.63, 0.63, 5.73]
  - [Post0_3, silver, 1.09, 18.08, -9.83, 0.63, 0.63, 5.73]
  - [Post0_4, silver, 1.09, 20.62, -9.83, 0.63, 0.63, 5.73]
  - [Post0_5, silver, 1.09, 23.16, -9.83, 0.63, 0.63, 5.73]
  - [Post0_6, silver, 1.09, 25.7, -9.83, 0.63, 0.63, 5.73]
  - [Post0_7, silver, 1.09, 28.24, -9.83, 0.63, 0.63, 5.73]
  - [Post0_8, silver, 1.09, 30.78, -9.83, 0.63, 0.63, 5.73]
  - [Post0_9, silver, 1.09, 33.32, -9.83, 0.63, 0.63, 5.73]
  - [Post0_10, silver, 1.09, 35.86, -9.83, 0.63, 0.63, 5.73]
  - [Post0_11, silver, 1.09, 38.4, -9.83, 0.63, 0.63, 5.73]
  - [Post0_12, silver, 1.09, 40.94, -9.83, 0.63, 0.63, 5.73]
  - [Post0_13, silver, 1.09, 43.48, -9.83, 0.63, 0.63, 5.73]
  - [Post0_14, silver, 1.09, 46.02, -9.83, 0.63, 0.63, 5.73]
  - [Lead0_0, silver, 8.095, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_0, silver, 7.1, 7.86, 0, 1.61, 1.04, 0.37]
  - [Lead0_1, silver, 9.365, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_1, silver, 7.1, 9.86, 0, 1.61, 1.04, 0.37]
  - [Lead0_2, silver, 10.635, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_2, silver, 7.1, 11.86, 0, 1.61, 1.04, 0.37]
  - [Lead0_3, silver, 11.905, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_3, silver, 7.1, 13.86, 0, 1.61, 1.04, 0.37]
  - [Lead0_4, silver, 13.175, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_4, silver, 7.1, 15.86, 0, 1.61, 1.04, 0.37]
  - [Lead0_5, silver, 14.445, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_5, silver, 7.1, 17.86, 0, 1.61, 1.04, 0.37]
  - [Lead0_6, silver, 15.715, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_6, silver, 7.1, 19.86, 0, 1.61, 1.04, 0.37]
  - [Lead0_7, silver, 16.985, 41.98, 0, 0.49, 1.63, 0.24]
  - [Cast0_7, silver, 7.1, 21.86, 0, 1.61, 1.04, 0.37]
  - [Switch1, silver, 22.92, 53.25, 0, 3.51, 4.31, 1.32]
  - [Plastic1, charcoal, 28.92, 28.330000000000002, -4.1, 2.39, 38.1, 2.5]
  - [Post1_0, silver, 28.92, 10.55, -9.83, 0.63, 0.63, 5.73]
  - [Post1_1, silver, 28.92, 13.09, -9.83, 0.63, 0.63, 5.73]
  - [Post1_2, silver, 28.92, 15.63, -9.83, 0.63, 0.63, 5.73]
  - [Post1_3, silver, 28.92, 18.17, -9.83, 0.63, 0.63, 5.73]
  - [Post1_4, silver, 28.92, 20.71, -9.83, 0.63, 0.63, 5.73]
  - [Post1_5, silver, 28.92, 23.25, -9.83, 0.63, 0.63, 5.73]
  - [Post1_6, silver, 28.92, 25.79, -9.83, 0.63, 0.63, 5.73]
  - [Post1_7, silver, 28.92, 28.33, -9.83, 0.63, 0.63, 5.73]
  - [Post1_8, silver, 28.92, 30.87, -9.83, 0.63, 0.63, 5.73]
  - [Post1_9, silver, 28.92, 33.41, -9.83, 0.63, 0.63, 5.73]
  - [Post1_10, silver, 28.92, 35.95, -9.83, 0.63, 0.63, 5.73]
  - [Post1_11, silver, 28.92, 38.49, -9.83, 0.63, 0.63, 5.73]
  - [Post1_12, silver, 28.92, 41.03, -9.83, 0.63, 0.63, 5.73]
  - [Post1_13, silver, 28.92, 43.57, -9.83, 0.63, 0.63, 5.73]
  - [Post1_14, silver, 28.92, 46.11, -9.83, 0.63, 0.63, 5.73]
  - [Lead1_0, silver, 8.095, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_0, silver, 23.0, 7.86, 0, 1.61, 1.04, 0.37]
  - [Lead1_1, silver, 9.365, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_1, silver, 23.0, 9.86, 0, 1.61, 1.04, 0.37]
  - [Lead1_2, silver, 10.635, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_2, silver, 23.0, 11.86, 0, 1.61, 1.04, 0.37]
  - [Lead1_3, silver, 11.905, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_3, silver, 23.0, 13.86, 0, 1.61, 1.04, 0.37]
  - [Lead1_4, silver, 13.175, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_4, silver, 23.0, 15.86, 0, 1.61, 1.04, 0.37]
  - [Lead1_5, silver, 14.445, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_5, silver, 23.0, 17.86, 0, 1.61, 1.04, 0.37]
  - [Lead1_6, silver, 15.715, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_6, silver, 23.0, 19.86, 0, 1.61, 1.04, 0.37]
  - [Lead1_7, silver, 16.985, 47.5, 0, 0.49, 1.63, 0.24]
  - [Cast1_7, silver, 23.0, 21.86, 0, 1.61, 1.04, 0.37]
  - [Foot0, silver, 10.05, 23.64, 0, 1.08, 1.61, 0.38]
  - [Foot1, silver, 12.05, 23.64, 0, 1.08, 1.61, 0.38]
  - [Foot2, silver, 14.05, 23.64, 0, 1.08, 1.61, 0.38]
  - [Foot3, silver, 16.05, 23.64, 0, 1.08, 1.61, 0.38]
  - [Foot4, silver, 18.05, 23.64, 0, 1.08, 1.61, 0.38]
  - [Foot5, silver, 20.05, 23.64, 0, 1.08, 1.61, 0.38]
  - [LDO0, silver, 16.03, 29.57, 0, 1.93, 0.8, 0.25]
  - [LDO1, silver, 16.03, 31.85, 0, 1.93, 0.8, 0.25]
  - [LDO2, silver, 16.03, 34.13, 0, 1.93, 0.8, 0.25]
  - [Cap0, amber, 8.26, 31.26, 0, 2.88, 4.24, 1.75]
  - [Bar0, ivory, 8.26, 33.160000000000004, 1.75, 2.88, 0.4, 0.03]
  - [Cap1, amber, 12.19, 32.48, 0, 1.84, 3.5, 1.75]
  - [Bar1, ivory, 12.19, 34.01, 1.75, 1.84, 0.4, 0.03]
  - [Part0, charcoal, 3.62, 5.38, 0, 1.36, 2.64, 0.82]
  - [Part1, charcoal, 3.62, 7.63, 0, 1.36, 2.64, 0.82]
  - [Part2, ivory, 8.2, 26.44, 0, 1.36, 2.64, 0.82]
  - [Part3, ivory, 12.08, 26.44, 0, 1.36, 2.64, 0.82]
  - [Part4, charcoal, 16, 26.44, 0, 1.36, 2.64, 0.82]
  - [Part5, ivory, 21.52, 26.44, 0, 1.36, 2.64, 0.82]
  - [Part6, ivory, 6.95, 37.55, 0, 1.36, 2.64, 0.82]
  - [Part7, ivory, 13, 37.55, 0, 1.36, 2.64, 0.82]
  - [Part8, charcoal, 20.48, 41.55, 0, 1.36, 2.64, 0.82]
  - [Part9, ivory, 20.48, 49.96, 0, 1.36, 2.64, 0.82]
  - [Part10, ivory, 18.39, 49.96, 0, 1.36, 2.64, 0.82]
  - [Q0, charcoal, 21.51, 38.47, 0, 2.89, 1.58, 1.1]
  - [Q1, charcoal, 21.51, 44.989999999999995, 0, 2.89, 1.58, 1.1]
  - [Aerial0, amber, 9.99, 3.685, 1, 0.44, 6.77, 0.02]
  - [Aerial1, amber, 10.46, 0.52, 1, 1.38, 0.44, 0.02]
  - [Aerial2, amber, 10.93, 2.49, 1, 0.44, 4.38, 0.02]
  - [Aerial3, amber, 11.595, 4.46, 1, 1.77, 0.44, 0.02]
  - [Aerial4, amber, 12.26, 2.49, 1, 0.44, 4.38, 0.02]
  - [Aerial5, amber, 12.9, 0.52, 1, 1.72, 0.44, 0.02]
  - [Aerial6, amber, 13.54, 2.49, 1, 0.44, 4.38, 0.02]
  - [Aerial7, amber, 14.195, 4.46, 1, 1.75, 0.44, 0.02]
  - [Aerial8, amber, 14.85, 2.49, 1, 0.44, 4.38, 0.02]
  - [Aerial9, amber, 15.51, 0.52, 1, 1.76, 0.44, 0.02]
  - [Aerial10, amber, 16.17, 2.49, 1, 0.44, 4.38, 0.02]
  - [Aerial11, amber, 16.815, 4.46, 1, 1.73, 0.44, 0.02]
  - [Aerial12, amber, 17.46, 2.49, 1, 0.44, 4.38, 0.02]
  - [Aerial13, amber, 19.3, 0.52, 1, 4.12, 0.44, 0.02]
  cylinders:
  - [Key0, graphite, 7.03, 53.25, 1.32, 0.99, 0.82]
  - [Key1, graphite, 22.92, 53.25, 1.32, 0.99, 0.82]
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
| Rear strips · 15 positions each | unmatched |
| USB socket · Micro-B | unmatched |
| Radio · ESP8266MOD | unmatched |
| [USB bridge · CH340G](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340g) | Candidate — unverified |
| [Regulator · AMS1117, likely 3.3 V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3) | Candidate — unverified |
| Crystal · 12.000 MHz | unmatched |
| Pushbuttons · RST and FLASH | unmatched |
| Yellow capacitors · 106 and 476 likely | unmatched |
| Three-lead parts · J3Y candidate | unmatched |
| Other SMD · 103 and small passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
