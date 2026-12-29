<!-- oomp:readme:start -->
# ESP32-S3 N16R8 with dual USB-C

AI-generated CAD images and instructions. Errors possible.

## Summary

S3-N16R8

68 positions only, including 24 USB tails. No copper, drilling, fitted strips or routing.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/esp32/s3/n16r8/dual_usb_c/44_pin/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006418608267.html)

## Details

[oom.lt/64f235](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress) · BIP39 **gossip museum glow weekend** · MD5-6 `64F235`

PCB outline · 27.94 × 57.15 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: esp32
taxonomy_5: s3
taxonomy_6: n16r8
taxonomy_7: dual_usb_c
taxonomy_8: 44_pin
taxonomy_9: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N003
webpage_aliexpress: https://www.aliexpress.com/item/1005006418608267.html
part_number_aliexpress: '1005006418608267'
sources: {listing: 'https://www.aliexpress.com/item/1005006418608267.html'}
title: ESP32-S3 N16R8 with dual USB-C
description: Black 44-pin development board with a PCB antenna, two USB-C sockets, boot and reset switches and
  an RGB LED.
variant: S3-N16R8
identity_evidence: Gallery 9 shows the selected S3-N16R8 board alone with ESP32-S3 and N16R8 on the shield,
  two unpopulated 22-way rows and dual USB-C.
listing_review:
  checked: '2026-12-29'
  item: '1005006418608267'
  store: Top Tech Store
  selected_variant: S3-N16R8
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: [Gallery 2 advertises dual core Wi-Fi and Bluetooth. Gallery 3 labels native USB/OTG on the
      left with ports down and CH343P USB serial on the right. Markings appear CH343P and 1117 3.3. The large
      white LED is advertised as WS2812., 'Gallery 4 gives a pin chart, 5 shows loose headers, 6 covers programming
      and 7 shows a schematic. Galleries 8, 10 and 11 show the alternate memory or cable packs. Seller specifies
      5 V and claims 16 MB flash and 8 MB PSRAM for the selection.', No separate mounting bores apparent on
      the front. Check back and antenna projection independently.]
  conflicts: ['Reset legend at the switch looks like RET, while the row reads RST. Verify the connection.']
observed_interface: {reference: 'Gallery 9 front, antenna up, ports down, each row top to bottom. Verify small
    legends.', left: 3V3 3V3 RST 4 5 6 7 15 16 17 18 8 3 46 9 10 11 12 13 14 5Vin GND, right: GND TX RX 1 2
    42 41 40 39 38 37 36 35 0 45 48 47 21 20 19 GND GND}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S3faa6404fc614658a153b712d066e8fdA.pdf', status: 'Five-page
    seller PDF inspected. Page 1 title N8R2/N168R, photo WROOM-1 N16R8 with RST, RGB and IN-OUT links and different
    markings. Rear has USB-OTG pads, COM and USB. Reversed port order agrees after reflection but the revision
    of G9 is not established. Page 2 advertises 2.8 × 6.3 cm overall. Pages 3–4 show family chart and schematic
    with GPIO48 RGB link, 5 V link, CH343P, USB19/20 and two 22-way banks. Regulator designation differs from
    G9. Page 5 programming guide. No tool code required. Do not copy rear jumper positions or assert continuity.'}
open_questions: ['Check rear, row pitch and spacing, bare dimensions, dual USB overhangs and antenna clearance.',
  'Compare gallery 7 and the linked manual to this exact board. Confirm header supply, USB routing, PSRAM pin
    usage, component marks and reset label.']
study_review: {checked: '2026-12-29', option: S3-N16R8, evidence: 'Top Tech Store 1005006418608267. Changed
    S3-N8R2 to S3-N16R8. Checked eleven positions including repeated video cover, selected enlarged G9, expanded
    specifications and all 18 description panels. Capture 20261229T131546440603Z. G9 shield ESP32-S3 with N16R8
    suffix, markings 1117 3.3 and CH343P, RET and BOOT buttons, large white LED, three smaller indicators, three
    diode cases and zero link near 12. Two rows of 22 empty holes. G3 labels left native USB and right serial
    with antenna up. G5 shows loose strips. G4 and G7 describe the family. D13 matches contact sequence, component
    orientation and asymmetric features but labels RST, RGB and IN-OUT. D18 clearly shows N8R2. Exclude its
    jumper instructions, green adapter and alternate chip.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005006418608267.html
  option: S3-N16R8
  question: Check serial aliases, USB, RGB and octal memory conflicts.
  sources:
  - {url: 'https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html?pubDate=20260606',
    status: matched, match: 'ESP32-S3 family. TX, RX and USB aliases agree with the G4 chart and G7 schematic.
      Board and RGB assignment revision differ.', finding: GPIO43/44 correspond to UART0 TX/RX. GPIO20 and 19
      are USB D+ and D−. GPIO35–37 are reserved on octal memory variants. V1.1 uses GPIO38 for RGB whereas the
      original uses GPIO48., use: Pin descriptions and conditional exclusions only. Keep seller RGB48 as unverified.
      No mechanical or revision transfer.}
  - {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S3faa6404fc614658a153b712d066e8fdA.pdf', status: candidate,
    match: WROOM-1 N16R8 pictured with matching dual port orientation but different link pads and RET/RST silk.,
    finding: 'Five-page seller PDF inspected. Page 1 title N8R2/N168R, photo WROOM-1 N16R8 with RST, RGB and
      IN-OUT links and different markings. Rear has USB-OTG pads, COM and USB. Reversed port order agrees after
      reflection but the revision of G9 is not established. Page 2 advertises 2.8 × 6.3 cm overall. Pages 3–4
      show family chart and schematic with GPIO48 RGB link, 5 V link, CH343P, USB19/20 and two 22-way banks.
      Regulator designation differs from G9. Page 5 programming guide. No tool code required. Do not copy rear
      jumper positions or assert continuity.', use: Compare families and alternate rear only. Carry G9 as the
      selected revision.}
  next_check: Confirm actual module, memory wiring, rear and any additional jumper pads, RGB pin, USB pinout
    and power link before use.
geometry_evidence: {scale: 'D13 dimension sheet. 1100 × 2250 mil = 27.94 × 57.15 mm at the bare purple outline.
    Header spans 1000 × 2100 mil give 25.40 × 53.34 mm, 21 intervals of 2.54 mm. Centre both banks as drawn
    at x1.27 and 26.67, y1.905 to 55.245 mm. Width fraction by G9 is 397/817 vs 27.94/57.15. Seller arrow errors,
    edge offsets and laminate tolerances unspecified.', checks: 'G9 bare edges x82–479 y104–921. Allow 3 px
    per pick for blurred edge, hole reflections and slight roll. Transverse residual +0.429 mm, both length
    residuals +0.522 mm within combined two-axis allowance about 0.60 mm. This is not independent corroboration.
    The 2495.63 mil arrow reaches past the antenna to the substrate bottom (63.39 mm). Applying that overall
    height to the substrate would shift the last contact about 6 mm. G9 antenna projects about 6 mm, both shells
    about 1.4 mm. No separate bores visible. Square corners assumed from G9. Thickness 1.6 mm illustrative,
    material unknown.', tails: 'G9 two groups of twelve visible joints behind the mouths, each 2 wider, 8 fine
    and 2 wider. Outer pair intervals 0.77–0.85 mm, inner mean 0.50–0.51. Local identifiers describe physical
    positions only. On each socket the visible shell flanks near x140/269 and x297/424 at y838 and 900 px are
    separate mechanical anchors. No slot or bond model. G9 shows devices at the link areas. No exposed jumper
    pair confirmed on this option.', candidate_review: 'With centred rows at 1.27 and 26.67 mm, candidate 1.7
    mm copper gives 0.42 mm on both sides vs 0.50 mm limit. All 44 pads failed copper_edge_clearance. At G9
    measured centres the same assumed copper leaves roughly 0.21 mm left and right. No adjustment to outline,
    centres or rules. G9 top lands have rounded ends, roughly 29 by 24 px including highlights and white opening
    about 17 px across. D13 top symbols square. PDF p1 square pads on another version. Actual copper and drill
    dimensions unresolved. D13 still supports centre spacing.'}
breakout_pcb_width: 27.94
breakout_pcb_height: 57.15
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: G9 component side up, antenna at top. Upper left carrier origin, +X right and +Y down, mm.
photo_metrology:
  views:
  - image: G9 gallery-09.avif, 960 x 960, S3-N16R8 option
    source: D13 dimension drawing with explicit bare arrows. G9 substrate excludes antenna, solder and USB shell.
    option: S3-N16R8
    face: front
    straight_on: true
    error_px: 3
    size_mm: [27.94, 57.15]
    bounds_px: [82, 104, 479, 921]
    points_px:
      J1.1: [97, 128]
      J1.2: [97, 165]
      J1.3: [97, 201]
      J1.4: [97, 238]
      J1.5: [97, 274]
      J1.6: [97, 311]
      J1.7: [97, 348]
      J1.8: [97, 385]
      J1.9: [97, 421]
      J1.10: [97, 458]
      J1.11: [97, 495]
      J1.12: [97, 532]
      J1.13: [97, 568]
      J1.14: [97, 605]
      J1.15: [97, 642]
      J1.16: [97, 678]
      J1.17: [97, 715]
      J1.18: [97, 752]
      J1.19: [97, 788]
      J1.20: [97, 825]
      J1.21: [97, 861]
      J1.22: [97, 898]
      J2.1: [464, 126]
      J2.2: [464, 163]
      J2.3: [464, 199]
      J2.4: [464, 236]
      J2.5: [464, 273]
      J2.6: [464, 310]
      J2.7: [464, 347]
      J2.8: [464, 383]
      J2.9: [464, 420]
      J2.10: [464, 456]
      J2.11: [464, 493]
      J2.12: [464, 530]
      J2.13: [464, 567]
      J2.14: [464, 603]
      J2.15: [464, 640]
      J2.16: [464, 676]
      J2.17: [464, 713]
      J2.18: [464, 750]
      J2.19: [464, 786]
      J2.20: [464, 823]
      J2.21: [464, 859]
      J2.22: [464, 896]
      J3.1: [158, 829]
      J3.2: [170, 829]
      J4.1: [179, 829]
      J4.2: [186, 829]
      J4.3: [193, 829]
      J4.4: [200.5, 829]
      J4.5: [208, 829]
      J4.6: [215, 829]
      J4.7: [222, 829]
      J4.8: [229, 829]
      J5.1: [238, 829]
      J5.2: [250, 829]
      J6.1: [314, 829]
      J6.2: [326, 829]
      J7.1: [335, 829]
      J7.2: [342, 829]
      J7.3: [350, 829]
      J7.4: [357, 829]
      J7.5: [364, 829]
      J7.6: [371, 829]
      J7.7: [378, 829]
      J7.8: [386, 829]
      J8.1: [395, 829]
      J8.2: [406, 829]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16, J1.17, J1.18, J1.19, J1.20, J1.21, J1.22]
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16, J2.17, J2.18, J2.19, J2.20, J2.21, J2.22]
      J3:
        axis: x
        points: [J3.1, J3.2]
      J4:
        axis: x
        points: [J4.1, J4.2, J4.3, J4.4, J4.5, J4.6, J4.7, J4.8]
      J5:
        axis: x
        points: [J5.1, J5.2]
      J6:
        axis: x
        points: [J6.1, J6.2]
      J7:
        axis: x
        points: [J7.1, J7.2, J7.3, J7.4, J7.5, J7.6, J7.7, J7.8]
      J8:
        axis: x
        points: [J8.1, J8.2]
  corroboration:
  - option: S3-N16R8
    source: D13 transverse and longitudinal header arrows, same seller
    independent: false
    span: [J1.1, J2.1]
    mm: 25.4
    error_mm: 0.005
  - option: S3-N16R8
    source: D13 transverse and longitudinal header arrows, same seller
    independent: false
    span: [J1.1, J1.22]
    mm: 53.34
    error_mm: 0.005
  - option: S3-N16R8
    source: D13 transverse and longitudinal header arrows, same seller
    independent: false
    span: [J2.1, J2.22]
    mm: 53.34
    error_mm: 0.005
electronics: {function: 'ESP32-S3 module carrier with advertised 16 MB flash, 8 MB PSRAM and dual USB-C.', placement_assumption: G5
    loose strips. G9 shows unpopulated holes with oval rings. Record positions without declaring a land pattern.
    USB opens downward., matching_notes: 'electronic_connector_header_2_54_mm_pitch_through_hole_22_pin local
    symbol and machine-solder footprint with 22 positions 0 through 53.34 mm, 1.7 mm lands and 1 mm drills.
    Nominal side gap 0.42 mm, end 1.055. D13 top square, shape obscured on G9. Referenced straight STEP available,
    omitted for loose strips. Right-angle and long variants unsupported. USB-C 12 and 16 position library candidates
    lack a local machine pattern to confirm these tails. 8 MB S3-WROOM-1-N8 is a different memory option. Reject
    the candidate copper. G9 oval end lands differ from D13 and from the square first pads of the local part.
    No source defines the actual width or drill. Retain contact locations only.', unknowns: 'Actual flash, PSRAM,
    component models, header drill and plating, USB shell slots, link states, rear contacts, RET connection,
    voltage levels, LED assignment, pin use and continuity.'}
components:
- {item: Header strips, quantity: 2, marking: '22 ways each, loose', status: unmatched, candidate_oomp_id: electronic_connector_header_2_54_mm_pitch_through_hole_22_pin}
- {item: USB-C sockets, status: unmatched, marking: 12 visible tails each, quantity: 2}
- {item: Radio module, status: unmatched, marking: 'ESP32-S3, N16R8 suffix', quantity: 1}
- {item: Serial bridge, status: unmatched, marking: CH343P, quantity: 1}
- {item: Regulator, status: unmatched, marking: 1117 3.3, quantity: 1}
- {item: Buttons, status: unmatched, marking: RET and BOOT, quantity: 2}
- {item: RGB package, status: unmatched, marking: WS2812 seller claim, quantity: 1}
- {item: Indicators, status: unmatched, marking: PWR and serial per G3, quantity: 3}
- {item: Three-pin devices, status: unmatched, marking: Auto boot candidates, quantity: 2}
- {item: Diodes, status: unmatched, marking: 'Near USB, type unknown', quantity: 3}
- {item: SMD passives, status: unmatched, marking: Includes zero link and capacitors}
interface:
  kind: mixed
  mask: Black
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  detail_refs: [J3, J4, J5]
  second_detail_refs: [J6, J7, J8]
  detail_title: USB-C solder tails
  orientation: Antenna up. A left USB, B right serial per G3.
  numbering: Left bank and socket first, then right bank and socket. J1 and J2 correspond to the schematic header
    names.
  row_order: Headers top down. Tails left to right on each port. G3 assigns native USB to A and serial to B.
  placement: G9 bare rows and G5 separate headers. No installed posts.
  mounting_note: No fixing holes visible. Exclude the terminal adapter and the eight shell retention points.
  model_note: 68 positions only, including 24 USB tails. No copper, drilling, fitted strips or routing.
  pinout_note: 68 locations only. No copper or drills. Check GPIO35–37, RGB and USB wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_22
    pad1_mm: [1.27, 1.905]
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
    signals: [VA, VB, RST, IO4, IO5, IO6, IO7, IO15, IO16, IO17, IO18, IO8, IO3, IO46, IO9, IO10, IO11, IO12,
      IO13, IO14, V5, GL]
    location_only: true
    location_basis: D13 supports the pitch and G9 shows the full row. G9 oval versus D13 square first pad. Verify
      drilled diameters and copper on the actual option.
    inventory_item: Header strips
    marker_mm: 1.4
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C sockets
    location_only: true
    location_basis: Selected G9 visible solder tails. No mating contact mapping.
    face: front
    pad1_mm: [5.35, 50.71]
    pitch_mm: 0.845
    marker_mm: 0.45
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [L1, L2]
  - ref: J4
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB-C sockets
    location_only: true
    location_basis: Selected G9 visible solder tails. No mating contact mapping.
    face: front
    pad1_mm: [6.83, 50.71]
    pitch_mm: 0.503
    marker_mm: 0.27
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [L3, L4, L5, L6, L7, L8, L9, L10]
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C sockets
    location_only: true
    location_basis: Selected G9 visible solder tails. No mating contact mapping.
    face: front
    pad1_mm: [10.98, 50.71]
    pitch_mm: 0.845
    marker_mm: 0.45
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [L11, L12]
  - ref: J2
    family: contact_row
    id: study_contact_row_22
    pad1_mm: [26.67, 1.905]
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
    signals: [GT, TX, RX, IO1, IO2, IO42, IO41, IO40, IO39, IO38, IO37, IO36, IO35, IO0, IO45, IO48, IO47, IO21,
      IO20, IO19, GB, GC]
    location_only: true
    location_basis: D13 supports the pitch and G9 shows the full row. G9 oval versus D13 square first pad. Verify
      drilled diameters and copper on the actual option.
    inventory_item: Header strips
    marker_mm: 1.4
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C sockets
    location_only: true
    location_basis: Selected G9 visible solder tails. No mating contact mapping.
    face: front
    pad1_mm: [16.33, 50.71]
    pitch_mm: 0.845
    marker_mm: 0.45
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [R1, R2]
  - ref: J7
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB-C sockets
    location_only: true
    location_basis: Selected G9 visible solder tails. No mating contact mapping.
    face: front
    pad1_mm: [17.81, 50.71]
    pitch_mm: 0.513
    marker_mm: 0.27
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [R3, R4, R5, R6, R7, R8, R9, R10]
  - ref: J8
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C sockets
    location_only: true
    location_basis: Selected G9 visible solder tails. No mating contact mapping.
    face: front
    pad1_mm: [22.03, 50.71]
    pitch_mm: 0.774
    marker_mm: 0.45
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [R11, R12]
  pin_names: {IO4: '4', IO5: '5', IO6: '6', IO7: '7', IO15: '15', IO16: '16', IO17: '17', IO18: '18', IO8: '8',
    IO3: '3', IO46: '46', IO9: '9', IO10: '10', IO11: '11', IO12: '12', IO13: '13', IO14: '14', IO1: '1', IO2: '2',
    IO42: '42', IO41: '41', IO40: '40', IO39: '39', IO38: '38', IO37: '37', IO36: '36', IO35: '35', IO0: '0',
    IO45: '45', IO48: '48', IO47: '47', IO21: '21', IO20: '20', IO19: '19', VA: 3V3, VB: 3V3, GL: GND, GT: GND,
    GB: GND, GC: GND, V5: 5Vin}
  pin_descriptions: {IO4: GPIO4 data, IO5: GPIO5 data, IO6: GPIO6 data, IO7: GPIO7 data, IO15: GPIO15 data,
    IO16: GPIO16 data, IO17: GPIO17 data, IO18: GPIO18 data, IO8: GPIO8 data, IO3: GPIO3 data, IO46: GPIO46
      data, IO9: GPIO9 data, IO10: GPIO10 data, IO11: GPIO11 data, IO12: GPIO12 data, IO13: GPIO13 data, IO14: GPIO14
      data, IO1: GPIO1 data, IO2: GPIO2 data, IO42: GPIO42 data, IO41: GPIO41 data, IO40: GPIO40 data, IO39: GPIO39
      data, IO38: 'GPIO38, check RGB', IO37: Check octal memory use, IO36: Check octal memory use, IO35: Check
      octal memory use, IO0: GPIO0 boot strap, IO45: GPIO45 data, IO48: 'GPIO48, RGB per G7', IO47: GPIO47 data,
    IO21: GPIO21 data, IO20: GPIO20 USB D+, IO19: GPIO19 USB D−, VA: '3.3 V label, first', VB: '3.3 V label,
      second', RST: 'Reset label, check RET', V5: 5 V input label, GL: Left ground label, GT: Top ground label,
    GB: Lower ground label, GC: Bottom ground label, TX: GPIO43 UART0 TX, RX: GPIO44 UART0 RX, L1: 'Left tail
      1, unknown', L2: 'Left tail 2, unknown', L3: 'Left tail 3, unknown', L4: 'Left tail 4, unknown', L5: 'Left
      tail 5, unknown', L6: 'Left tail 6, unknown', L7: 'Left tail 7, unknown', L8: 'Left tail 8, unknown',
    L9: 'Left tail 9, unknown', L10: 'Left tail 10, unknown', L11: 'Left tail 11, unknown', L12: 'Left tail
      12, unknown', R1: 'Right tail 1, unknown', R2: 'Right tail 2, unknown', R3: 'Right tail 3, unknown', R4: 'Right
      tail 4, unknown', R5: 'Right tail 5, unknown', R6: 'Right tail 6, unknown', R7: 'Right tail 7, unknown',
    R8: 'Right tail 8, unknown', R9: 'Right tail 9, unknown', R10: 'Right tail 10, unknown', R11: 'Right tail
      11, unknown', R12: 'Right tail 12, unknown'}
  survey:
  - [Headers, Two loose 22-way strips]
  - [USB-C, 24 joint markers only]
  - [Memory, Check GPIO35 to 37]
  - [Scope, '68 markers, no copper']
study_geometry:
  contact_relief_mm: 0.04
  basis: G9 estimated body extents. Heights and 1.6 mm thickness illustrative. USB-C projecting 1.4 mm, antenna
    about 6 mm. Marker discs 0.27 and 0.45 mm with 0.04 relief for display only. 1.4 mm discs identify header
    centres only.
  boxes:
  - [Module, charcoal, 14, 6.97, 0, 17.5, 25.94, 0.9]
  - [Shield, silver, 14, 9.35, 0.9, 15.55, 18.3, 2.4]
  - [Native, silver, 8.6, 54.9, 0, 8.75, 7.3, 3.2]
  - [Serial, silver, 19.67, 54.9, 0, 8.75, 7.3, 3.2]
  - [RET, graphite, 19.9, 24.9, 0, 4.4, 3.0, 2.5]
  - [BOOT, graphite, 19.9, 29.9, 0, 4.4, 3.0, 2.5]
  - [Bridge, charcoal, 21.8, 45.25, 0, 3.3, 3.3, 0.85]
  - [Regulator, charcoal, 9, 29.6, 0, 3.3, 6, 1.85]
  - [RGB, ivory, 8.3, 39.55, 0, 5.1, 5.1, 1.7]
  - [Cap1, ivory, 9.2, 24.4, 0, 4.5, 1.9, 1.4]
  - [Cap2, ivory, 9.2, 34.85, 0, 4.5, 1.9, 1.4]
  - [D1, graphite, 7.1, 45.5, 0, 1.55, 3.1, 1.1]
  - [D2, graphite, 9.32, 45.5, 0, 1.55, 3.1, 1.1]
  - [D3, graphite, 11.5, 45.5, 0, 1.55, 3.1, 1.1]
  - [Lamp1, ivory, 17, 39.95, 0, 1.15, 2.2, 0.9]
  - [Lamp2, ivory, 20, 39.95, 0, 1.15, 2.2, 0.9]
  - [Lamp3, ivory, 23, 39.95, 0, 1.15, 2.2, 0.9]
recovery_attempts:
- {checked: '2026-12-29', stage: Candidate fit and schematic, evidence: D13 and G9 plus seller manual. J1 and
    J2 at Y1.905 to 55.245. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_22_pin gave 44 clearance
    errors. Two 22-pin schematic banks spaced 38.1 mm shared seven label positions., result: Rejected unsupported
    square land pattern. Retained all 44 centres for location survey. Separated the two tiers of schematic symbols.
    Recheck actual annuli and drilling against a sample.}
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
| Header strips · 22 ways each, loose | unmatched |
| USB-C sockets · 12 visible tails each | unmatched |
| Radio module · ESP32-S3, N16R8 suffix | unmatched |
| Serial bridge · CH343P | unmatched |
| Regulator · 1117 3.3 | unmatched |
| Buttons · RET and BOOT | unmatched |
| RGB package · WS2812 seller claim | unmatched |
| Indicators · PWR and serial per G3 | unmatched |
| Three-pin devices · Auto boot candidates | unmatched |
| Diodes · Near USB, type unknown | unmatched |
| SMD passives · Includes zero link and capacitors | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
