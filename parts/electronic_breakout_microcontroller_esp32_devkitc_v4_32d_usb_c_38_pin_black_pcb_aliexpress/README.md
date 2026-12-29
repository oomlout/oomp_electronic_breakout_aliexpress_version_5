<!-- oomp:readme:start -->
# ESP32 DevKitC V4 32D with USB-C and CP2102

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

32D Type-C, 1pcs

50 contact markers only. No copper, drilling, post bodies or routing. J3–J5 share one socket.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/esp32/devkitc/v4/32d/usb_c/38_pin/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007820190456.html)

## Details

[oom.lt/c74916](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress) · BIP39 **shrug emerge matrix glad** · MD5-6 `C74916`

PCB outline · 27.6 × 47.9 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: esp32
taxonomy_5: devkitc
taxonomy_6: v4
taxonomy_7: 32d
taxonomy_8: usb_c
taxonomy_9: 38_pin
taxonomy_10: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N002
webpage_aliexpress: https://www.aliexpress.com/item/1005007820190456.html
part_number_aliexpress: '1005007820190456'
sources: {listing: 'https://www.aliexpress.com/item/1005007820190456.html'}
title: ESP32 DevKitC V4 32D with USB-C and CP2102
description: Black ESP32 board with two 19-pin rows, USB-C serial bridge, PCB antenna and EN and Boot buttons.
variant: 32D Type-C, 1pcs
identity_evidence: Gallery 9 selected 32D Type-C, one board. Black PCB, two 19-way rows, metal shield, integral
  antenna, USB-C between two switches. Enlarged device reads SILABS CP2102.
listing_review:
  checked: '2026-12-29'
  item: '1005007820190456'
  store: NEVER GIVE UP Store
  selected_variant: 32D Type-C, 1pcs
  source: Visible AliExpress item and selected image with zoom, 31 gallery and option slots, expanded specifications
    and description. Partial local export. Revisit remaining seller panels for the study.
  observations: ['Gallery cover identifies DevKitC V4 with 38 pins, CP2102 and advertised 4 MB flash. Specifications
      say 5 V supply. Signal levels and fitted memory unverified.', 'Gallery 6 shows the Type-C board beside
      an independent ESP32/V4 terminal adapter. Gallery 8 is the default antenna accessory. Exclude 32U, Micro,
      adapter, cable and kit options.', 'Selected USB end reads EN, Boot, 5V, CMD, D3, D2 opposite CLK, D0,
      D1, 15, 2, 0. Enlarged bridge reads SILABS CP2102. Check regulator marking and shield suffix.']
  conflicts: [Gallery 3 to 5 and 7 show or describe Micro USB. Do not assume that layout or all pin assignments
      transfer to Type-C.]
geometry_evidence: {registration: 'Gallery 5 shows Micro-USB sibling in portrait with port down. Its drawing
    gives 27.94 by 48.26 mm, 25.40 row span, 2.54 pitch, 18.00 antenna width and 6.04 projection. Comparison
    only. Verify matching Type-C substrate edges and header centres before use.', estimate: 'D7 left face, carrier
    only x30–478 y150–928. J1 spans 743 pixels. Assuming 18 × 2.54 mm gives 0.06153 mm/px and 27.57 × 47.87
    mm. Three pixel centre and edge allowance for solder highlights and edge blur implies ±0.60 and ±0.76 mm
    respectively, excluding lens and pitch errors. Use 27.6 × 47.9 as provisional. Black finish, material unknown.
    R0.8 corner estimate from 12–14 px rounding. Thickness 1.6 mm is a display assumption, verify on hardware.',
  checks: 'D7 J1 and J2 gaps 2.46–2.58 mm, lateral drift up to 0.12 mm. Row span 25.41–25.54 mm. Module width
    290 px or 17.85 mm. G6 scaled independently from right strip gives 27.52 × 47.85 and 25.39–25.47 row spacing.
    Same photo artwork, not independent evidence. D7 module projects 100 px or 6.15 mm above substrate. USB
    projects about 21 px or 1.29 mm below it. Do not average with D4.', usb: 'D7 left shows 2 wide, 8 narrow
    and 2 wide solder tails, centre line y816. Inner spacing 0.49 to 0.55 mm. Outer pairs 0.86 and 0.80 mm.
    Tail designators are locations only. D7 right four shell locks near (666,834), (805,834), (666,902), (805,902)
    px, antenna up. Mechanical features only. Retain in photo coordinates because post housings hide the rear
    edges. No footprint, tab bonding or mating pin assignments inferred.'}
observed_interface: {reference: 'Gallery 6 front view of board at left, antenna up. Preliminary printed legends
    from top to bottom. Check against the selected board.', left: 3V3 EN VP VN 34 35 32 33 25 26 27 14 12 GND
    13 D2 D3 CMD 5V, right: GND 23 22 TX RX 21 GND 19 18 5 17 16 4 0 2 15 D1 D0 CLK}
open_questions: ['Verify substrate length, row offsets, antenna and USB projections, underside and possible
    bores on this Type-C option.', 'Confirm flash, regulator, module marking and contact map including the silicon-specific
    restrictions on flash pins.']
study_review: {checked: '2026-12-29', option: '32D Type-C, 1pcs', evidence: 'Reopened item 1005007820190456
    at NEVER GIVE UP Store. Changed Only IPEX Antenna to 32D Type-C, retained 1pcs. Checked 31 gallery positions
    (G1 video cover repeats G2), enlarged G9 and reviewed expanded specifications plus 17 description panels.
    Local images in web_aliexpress/20261229T130112545325Z. G1/G2 cover present as D1. G6 left and D6–7 left
    show the 38-way board with CP2102, 117C marking, EN, Boot, LED, two three-lead devices, double line around
    spare module lands and integral PCB antenna. D7 right has ESP32, rear posts, matching reversed legends and
    four USB shell anchors. D10 matches G9 oblique. D2–5, D8–9 and D11 include a Micro connector or generic
    family material. D12–17 are seller and shipment information. No linked manual seen. Stock, exact module
    suffix, voltage and flash unverified.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005007820190456.html
  option: 32D Type-C, 1pcs
  question: Can V4 dimensions and functions transfer to the Type-C version?
  sources:
  - {url: 'https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf', status: candidate, match: 'Single
      sheet, units mm. Same diagram as D4. Both columns have 19 positions, matching ends and EN and Boot positions.
      The socket and component layout differ.', finding: Bare 27.94 × 48.26 mm with 25.40 row centres and 2.54
      pitch. Module width 18.00 and projection 6.04 mm. Drawing shows a different USB port., use: Compare only.
      Neither this sheet nor the D4 reproduction sets the selected carrier size.}
  - {url: 'https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html',
    status: matched, match: V4 J2 and J3 sequence agrees with D7 from 3V3 to 5V and GND to CLK. Documentation
      shows Micro USB., finding: 'VP and VN use GPIO36 and GPIO39. TX and RX use GPIO1 and GPIO3. D2, D3, CMD,
      D1, D0 and CLK share flash functions. IO16 and IO17 depend on the fitted module.', use: 'Family descriptions
      for observed header labels only. Study J1 and J2 correspond to reference J2 and J3. No net, USB wiring
      or mechanical transfer.'}
  next_check: Measure the actual carrier and connector spacings, identify the module, verify wiring and accessible
    flash signals.
breakout_pcb_width: 27.6
breakout_pcb_height: 47.9
thickness_mm: 1.6
corner_radius_mm: 0.8
mounting_holes: []
coordinate_system: Component side with antenna at top and USB-C at bottom. Origin at upper left carrier edge,
  +X right and +Y down in mm.
photo_metrology:
  provisional: {oomp: electronic_connector_header_2_54_mm_pitch_through_hole_19_pin, pitch_mm: 2.54, basis: D7
      and D10 show two fitted straight 19-way strips. D4 and Espressif show the related Micro board on 2.54
      mm pitch. G6 Type-C board is shown with a mating socket adapter. The opposite header and 18 mm module
      width serve as consistency checks., limits: Same front artwork in both panels. The pitch is assumed. A
      2 mm part would scale all in-plane lengths by 2/2.54 and conflict with the expected module width. Measure
      18 intervals per strip and the transverse centres before using the estimates.}
  views:
  - image: D7 description-07.avif at 1000 x 1000, left board
    source: Seller photo, antenna up, substrate only. References are solder joint centres on the carrier face.
    option: 32D Type-C, 1pcs
    face: front
    straight_on: true
    axis: y
    error_px: 3
    bounds_px: [30, 150, 478, 928]
    points_px:
      J1.1: [46, 167]
      J1.2: [46, 209]
      J1.3: [46, 249]
      J1.4: [46, 290]
      J1.5: [46, 332]
      J1.6: [46, 373]
      J1.7: [46, 414]
      J1.8: [46, 455]
      J1.9: [46, 497]
      J1.10: [46, 539]
      J1.11: [46, 580]
      J1.12: [46, 620]
      J1.13: [46, 662]
      J1.14: [46, 703]
      J1.15: [46, 745]
      J1.16: [46, 786]
      J1.17: [46, 828]
      J1.18: [46, 869]
      J1.19: [46, 910]
      J2.1: [459, 167]
      J2.2: [459, 209]
      J2.3: [459, 249]
      J2.4: [459, 290]
      J2.5: [459, 331]
      J2.6: [459, 372]
      J2.7: [459, 414]
      J2.8: [460, 454]
      J2.9: [460, 496]
      J2.10: [460, 537]
      J2.11: [460, 579]
      J2.12: [460, 620]
      J2.13: [460, 661]
      J2.14: [460, 703]
      J2.15: [461, 744]
      J2.16: [461, 786]
      J2.17: [461, 828]
      J2.18: [461, 869]
      J2.19: [461, 910]
      J3.1: [200, 816]
      J3.2: [214, 816]
      J4.1: [225, 816]
      J4.2: [233, 816]
      J4.3: [241, 816]
      J4.4: [250, 816]
      J4.5: [258, 816]
      J4.6: [266, 816]
      J4.7: [274, 816]
      J4.8: [282, 816]
      J5.1: [293, 816]
      J5.2: [306, 816]
    pitch_points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14,
      J1.15, J1.16, J1.17, J1.18, J1.19]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16, J1.17, J1.18, J1.19]
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16, J2.17, J2.18, J2.19]
      J3:
        axis: x
        points: [J3.1, J3.2]
      J4:
        axis: x
        points: [J4.1, J4.2, J4.3, J4.4, J4.5, J4.6, J4.7, J4.8]
      J5:
        axis: x
        points: [J5.1, J5.2]
  - image: G6 gallery-06.avif at 1000 x 1000, left board
    source: Seller photo, antenna up, substrate only. References are solder joint centres on the carrier face.
    option: 32D Type-C, 1pcs
    face: front
    straight_on: true
    axis: y
    error_px: 3
    bounds_px: [12, 188, 387, 840]
    points_px:
      J1.1: [26, 203]
      J1.2: [26, 238]
      J1.3: [26, 272]
      J1.4: [26, 307]
      J1.5: [26, 341]
      J1.6: [26, 376]
      J1.7: [26, 411]
      J1.8: [26, 446]
      J1.9: [26, 479]
      J1.10: [26, 514]
      J1.11: [26, 549]
      J1.12: [26, 583]
      J1.13: [26, 618]
      J1.14: [26, 653]
      J1.15: [26, 687]
      J1.16: [26, 722]
      J1.17: [26, 757]
      J1.18: [26, 791]
      J1.19: [26, 826]
      J2.1: [372, 203]
      J2.2: [372, 238]
      J2.3: [372, 272]
      J2.4: [372, 307]
      J2.5: [372, 342]
      J2.6: [372, 376]
      J2.7: [372, 411]
      J2.8: [373, 446]
      J2.9: [373, 479]
      J2.10: [373, 514]
      J2.11: [373, 549]
      J2.12: [373, 583]
      J2.13: [373, 618]
      J2.14: [373, 653]
      J2.15: [373, 687]
      J2.16: [373, 722]
      J2.17: [373, 757]
      J2.18: [373, 791]
      J2.19: [373, 826]
    pitch_points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14,
      J2.15, J2.16, J2.17, J2.18, J2.19]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16, J1.17, J1.18, J1.19]
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16, J2.17, J2.18, J2.19]
electronics: {function: ESP32 wireless development module with USB to serial bridge. Family signal descriptions
    only., placement_assumption: 'Two underside post strips observed. Survey board-side centres from the component
    face. No header bodies, copper or drilling. USB opens down.', matching_notes: 'electronic_connector_header_2_54_mm_pitch_through_hole_19_pin
    has local symbol, 19 pads in one column at 2.54 mm and model. This is a scale candidate only. Fitted straight
    posts exclude right-angle variants, but pin length, drill and actual pitch are unknown. The S3, WROVER and
    32E N8 module candidates do not establish 32D. CP2102 GMR candidate has 29 pads including centre and a model
    but lacks a local symbol. CP2102N is a different type. USB-C 12 and 16 pin candidates lack machine footprints
    and do not confirm the observed stagger of joint widths.', unknowns: 'Shield suffix, bridge package and
    authenticity, voltage limits, regulator type, USB pinout, shell connection, LED polarity, switches, flash
    and continuity. Verify all before use.'}
components:
- {item: Header strips, marking: '19 posts each, underside', status: unmatched, quantity: 2, candidate_oomp_id: electronic_connector_header_2_54_mm_pitch_through_hole_19_pin}
- {item: USB-C socket, marking: 12 visible tails and four anchors, status: unmatched, quantity: 1}
- {item: Wireless module, marking: 32D option with PCB antenna, status: unmatched, quantity: 1}
- {item: Serial bridge, marking: SILABS CP2102, status: unmatched, quantity: 1, candidate_oomp_id: electronic_ic_converter_usb_to_serial_converter_qfn_28_5_mm_x_5_mm_silicon_labs_cp2102_gmr}
- {item: Regulator, marking: '117C marking, rating unknown', status: unmatched, quantity: 1}
- {item: Push buttons, marking: EN and Boot, status: unmatched, quantity: 2}
- {item: Indicator, marking: Near EN button, status: unmatched, quantity: 1}
- {item: Three-lead packages, marking: Near Boot side, status: unmatched, quantity: 2}
- {item: SMD passives, marking: 'Various, values unknown', status: unmatched}
interface:
  kind: mixed
  mask: Black
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  detail_refs: [J3, J4, J5]
  detail_title: USB-C solder tails
  orientation: Components up. Antenna at top, USB-C below.
  numbering: J1 left and J2 right, each top to bottom. J3 to J5 are the twelve USB tails, left to right.
  row_order: Left 19, right 19, USB tail groups of 2, 8 and 2.
  placement: Fitted strips under the board. Board-side joints only. USB opens toward bottom.
  mounting_note: No dedicated mounting bores visible on D7. Exclude shell tabs, vias and adapter holes.
  model_note: 50 contact markers only. No copper, drilling, post bodies or routing. J3–J5 share one socket.
  pinout_note: Position survey only. U1–U12 are tail locations, no wiring inferred. Check flash pins.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_19
    inventory_item: Header strips
    location_only: true
    location_basis: D7 and G6 solder joint centres. Post holes, length and copper unknown.
    face: front
    pad1_mm: [1, 1.05]
    pitch_mm: 2.54
    marker_mm: 1.25
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
    signals: [V33, EN, VP, VN, IO34, IO35, IO32, IO33, IO25, IO26, IO27, IO14, IO12, G14, IO13, D2, D3, CMD,
      V5]
  - ref: J2
    family: contact_row
    id: study_contact_row_19
    inventory_item: Header strips
    location_only: true
    location_basis: D7 and G6 solder joint centres. Post holes, length and copper unknown.
    face: front
    pad1_mm: [26.46, 1.05]
    pitch_mm: 2.54
    marker_mm: 1.25
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
    signals: [G20, IO23, IO22, TX, RX, IO21, G26, IO19, IO18, IO5, IO17, IO16, IO4, IO0, IO2, IO15, D1, D0,
      CLK]
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C socket
    location_only: true
    location_basis: D7 visible solder tails on one socket. Local numbering only. No copper or pin function inferred.
    face: front
    pad1_mm: [10.46, 40.98]
    pitch_mm: 0.86
    marker_mm: 0.48
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [U1, U2]
  - ref: J4
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB-C socket
    location_only: true
    location_basis: D7 visible solder tails on one socket. Local numbering only. No copper or pin function inferred.
    face: front
    pad1_mm: [12, 40.98]
    pitch_mm: 0.5
    marker_mm: 0.28
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [U3, U4, U5, U6, U7, U8, U9, U10]
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C socket
    location_only: true
    location_basis: D7 visible solder tails on one socket. Local numbering only. No copper or pin function inferred.
    face: front
    pad1_mm: [16.18, 40.98]
    pitch_mm: 0.8
    marker_mm: 0.48
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [U11, U12]
  pin_names: {IO34: '34', IO35: '35', IO32: '32', IO33: '33', IO25: '25', IO26: '26', IO27: '27', IO14: '14',
    IO12: '12', IO13: '13', IO23: '23', IO22: '22', IO21: '21', IO19: '19', IO18: '18', IO5: '5', IO17: '17',
    IO16: '16', IO4: '4', IO0: '0', IO2: '2', IO15: '15', V33: 3V3, V5: 5V, G14: GND, G20: GND, G26: GND}
  pin_descriptions: {IO34: GPIO34 input, IO35: GPIO35 input, IO32: GPIO32 data, IO33: GPIO33 data, IO25: GPIO25
      data, IO26: GPIO26 data, IO27: GPIO27 data, IO14: GPIO14 data, IO12: GPIO12 data, IO13: GPIO13 data, IO23: GPIO23
      data, IO22: GPIO22 data, IO21: GPIO21 data, IO19: GPIO19 data, IO18: GPIO18 data, IO5: GPIO5 data, IO17: 'GPIO17,
      check module', IO16: 'GPIO16, check module', IO4: GPIO4 data, IO0: GPIO0 boot strap, IO2: GPIO2 data,
    IO15: GPIO15 data, V33: 3.3 V rail label, EN: Module enable, VP: GPIO36 input, VN: GPIO39 input, G14: Left
      ground label, G20: Upper ground label, G26: Second ground label, V5: 5 V rail label, TX: GPIO1 UART0 TX,
    RX: GPIO3 UART0 RX, CLK: 'GPIO6 flash, avoid use', D0: 'GPIO7 flash, avoid use', D1: 'GPIO8 flash, avoid
      use', D2: 'GPIO9 flash, avoid use', D3: 'GPIO10 flash, avoid use', CMD: 'GPIO11 flash, avoid use', U1: 'USB
      tail 1, unknown', U2: 'USB tail 2, unknown', U3: 'USB tail 3, unknown', U4: 'USB tail 4, unknown', U5: 'USB
      tail 5, unknown', U6: 'USB tail 6, unknown', U7: 'USB tail 7, unknown', U8: 'USB tail 8, unknown', U9: 'USB
      tail 9, unknown', U10: 'USB tail 10, unknown', U11: 'USB tail 11, unknown', U12: 'USB tail 12, unknown'}
  survey:
  - [Headers, Two 19-way strips]
  - [Socket, 12 tails on one USB-C]
  - [Mounting, No fixing bores seen]
  - [Scope, '50 locations, no copper']
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate footprint envelopes from D7 against 743 px header span. Heights and thickness are illustrative.
    Contact diameters 1.25, 0.48 and 0.28 mm, 0.04 mm relief for visibility only. Ignore post and switch actuation
    clearance until measured.
  boxes:
  - [Module, charcoal, 13.8, 9.6, 0, 17.85, 31.5, 0.8]
  - [Shield, silver, 13.8, 9.2, 0.8, 16.2, 17.6, 2.3]
  - [USB, silver, 13.75, 45.45, 0, 9.0, 7.5, 3.2]
  - [EN, graphite, 5.8, 44.2, 0, 3.3, 4.2, 2.5]
  - [Boot, graphite, 21.9, 44.2, 0, 3.3, 4.2, 2.5]
  - [Bridge, charcoal, 13.75, 35.8, 0, 5, 5, 0.9]
  - [Regulator, charcoal, 14, 28.9, 0, 4, 6.4, 1.8]
  - [LED, ivory, 5.9, 34.9, 0, 1.2, 2.5, 1]
  - [Q1, graphite, 21.5, 28.6, 0, 3, 1.6, 1.2]
  - [Q2, graphite, 21.5, 36.3, 0, 3, 1.6, 1.2]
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
| Header strips · 19 posts each, underside | unmatched |
| USB-C socket · 12 visible tails and four anchors | unmatched |
| Wireless module · 32D option with PCB antenna | unmatched |
| Serial bridge · SILABS CP2102 | unmatched |
| Regulator · 117C marking, rating unknown | unmatched |
| Push buttons · EN and Boot | unmatched |
| Indicator · Near EN button | unmatched |
| Three-lead packages · Near Boot side | unmatched |
| SMD passives · Various, values unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
