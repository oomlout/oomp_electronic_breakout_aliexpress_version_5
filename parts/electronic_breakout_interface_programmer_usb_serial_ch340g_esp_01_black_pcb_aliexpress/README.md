<!-- oomp:readme:start -->
# CH340G USB programmer adapter for ESP-01

AI-generated CAD images and instructions. Errors possible.

## Summary

USB TO ESP8266 adapter-only option

Sixteen markers. Approximate bodies. No contact drills, copper, radio or small parts.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/programmer/usb_serial/ch340g/esp_01/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006939440457.html)

## Details

[oom.lt/96511b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress) · BIP39 **north match sense afraid** · MD5-6 `96511B`

PCB outline · 32.66 × 16.18 mm<br>
[Part folder](./) · `electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: programmer
taxonomy_5: usb_serial
taxonomy_6: ch340g
taxonomy_7: esp_01
taxonomy_8: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 69
webpage_aliexpress: https://www.aliexpress.com/item/1005006939440457.html
part_number_aliexpress: '1005006939440457'
sources:
  listing: https://www.aliexpress.com/item/1005006939440457.html
title: CH340G USB programmer adapter for ESP-01
description: Black USB-A serial adapter with an eight-contact ESP-01 socket.
variant: USB TO ESP8266 adapter-only option
identity_evidence: Seller title identifies CH340G ESP-01 programmer; selected option
  shows black USB-A adapter with yellow 2 by 4 socket, without the ESP module.
listing_review:
  checked: '2026-12-22'
  item: '1005006939440457'
  store: Realpoy Module Wholesale Store
  selected_variant: USB TO ESP8266
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Socket is at the end opposite the USB-A plug; a large electrolytic capacitor is
    mounted near the socket.
  - No boot-mode switch is visible in the selected image; confirm underside and GPIO0
    wiring.
  - Adapter-only selected image shows fitted yellow 2-by-4 socket and USB-A plug;
    physical socket signal map and dimensions are not established by the listing.
  conflicts:
  - Listing advertises GPIO0 programming but does not visibly establish a boot-mode
    switch or its wiring.
open_questions:
- Establish the 2-by-4 socket pin map by continuity measurements and support fitted
  dual-row sockets in the study generator.
- Verify boot-mode method, serial chip marking, board dimensions and component clearance.
recovery_attempts:
  - checked: '2026-12-23'
    option: USB TO ESP8266
    images: 'Exact configured adapter-only listing, enlarged front and rear gallery images.'
    observations: 'The fitted yellow part is a 2-by-4 female socket. The enlarged rear shows its two rows of four solder tails near the board end, with one square-marked position; the USB plug and its mounting joints are separate.'
    limits: 'The oblique image does not give a verified PCB scale or the physical socket-to-signal map; a square tail alone cannot establish internal order or boot-mode wiring.'
    needed: 'Measured bare PCB and eight socket-tail centres, contact-to-signal continuity and boot-mode method, plus USB connector envelope.'
study_review:
  checked: '2026-12-27'
  option: USB TO ESP8266
  evidence: >-
    Realpoy Module Wholesale Store 1005006939440457. Selected USB TO
    ESP8266. Eleven gallery positions. 1 family, 2 and 7 adapter only,
    3 rear, 4 to 6 and 9 and 11 radio modules, 8 and 10 kits. Black
    HW-305, yellow upright socket, USB-A plug, CH340G marking appears
    consistent, can marked 1000 6.3V VT. Three expanded seller panels.
    Panel 1 explicitly specifies 2x4P 2.54 mm female header and refers
    to manual GPIO0 control, jumper not supplied. No switch or dedicated
    jumper visibly confirmed. Panels 2 and 3 describe removable ESP-01
    and ESP-01S. Their size and gallery 6 pin table cannot establish the
    adapter dimensions or nets. Generic Specifications combine modules.
    Two-page PDF gives no specific model.
  uncertainty: >-
    Seller socket pitch, short baseline and oblique image. Length may vary
    by several mm. All sixteen positions are drawing-only. Verify socket
    and USB wiring by continuity, boot control, UART voltage, actual
    connector type, board size, clearances and revision on sample.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006939440457.html
  option: USB TO ESP8266
  question: Do board and USB estimates agree with comparable hardware?
  sources:
  - url: https://www.voltmaster-samara.ru/catalog/moduli_interfeysnye/hw_305_modul_adaptera_usb_uart_dlya_esp_01_na_ch340g_34kh17mm/
    status: candidate
    match: HW-305 and CH340G ESP-01. No bare board dimension arrows.
    finding: Heading gives 34 x 17 mm, description 48.7 x 16.8. May include USB plug.
    use: Loose comparison only. Exclude from calibration.
  - url: https://datasheet.octopart.com/931-Keystone-datasheet-15716895.pdf
    status: candidate
    match: Keystone 932 through-hole A plug, four tails and two shell tabs, actual maker unknown.
    finding: Compare 7 mm end span, 11.7 mm tab spacing and 12 mm shell width.
    use: Independent plausibility check only. Do not assign drill, routing or mating signals.
  next_check: Measure bare length, height and plug projection. Confirm connector posts, vacant features and boot circuit.
breakout_pcb_width: 32.66
breakout_pcb_height: 16.18
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side rotated with socket left, HW-305 at upper left and USB right. Millimetres right and down from top left. Mirror rear X once.
geometry_evidence:
  method: >-
    Panel 1 identifies the socket and its pitch in the selected adapter.
    Use gallery 3 through joints at the laminate, not tips or yellow rim.
    Map plane.px in order to unit corners [0,0] [1,0] [1,1] [0,1] via
    photo_measure.plane_projector. With rear X still unreflected, differences
    J1 minus J2 at levels 2 and 3 are 0.077950 and 0.077592 of board
    length. Divide 2.54 by their mean for 32.66 mm. J2.4 minus J2.1
    is 0.470928 of board height. Divide 7.62 by that fraction for 16.18.
    These are inferred controls, no measured outline. Hold out both
    J1 endpoints. Their distance is 7.79 vs 7.62 mm, within a 0.55 mm
    allowance for two 3 px solder readings at about 12 px/mm. Row
    separation at these ends projects to about 2.71 and 2.57 mm.
  uncertainty: >-
    Display precision preserves the projection. Reading bound about 1.04 mm
    excludes scale error. Sensitivity check with numpy default_rng(69),
    2000 draws of independent uniform +/-3 px per axis on corners then
    eight joints in order. Refit as above each draw. 5th to 95th percentiles
    30.05 to 35.79 by 15.44 to 16.97 mm. Illustrative, not tolerance or
    confidence interval. Assume square corners and 1.6 mm stock. Material
    and tolerances unknown. J1.1 margin 1.01 within reading error.
  usb: >-
    Rear four joint gaps 2.35, 2.13 and 2.41, span about 6.89 mm.
    Dark pair J7 J8 about 4.44 apart may be locators. End features
    J9 J10 are shield solder, projected separation 11.56. Foil obscured
    by solder, solder mask and watermark. None identified as a free
    mounting bore. Keep J3 to J10 separate. No mating-number inference.
    Lip [64,517] to [147,637] projects about 11.2 wide and 14.7 out from
    PCB. Different Z from rear, envelope only. Compare nominal total
    47.36 with 48.7 mm lead. Verify insertion space.
  socket: >-
    Rear nearest edge row J1 at X 1.01 to 1.19, inner J2 at 3.72 to
    3.76 after reflection. J2.4 has the square land. Use common grid
    X 1.18 and 3.72, Y 4.22 through 11.84. No marked pin one verified.
    Dark features under USB cannot be identified as accessible contacts.
photo_metrology:
  views:
  - image: Gallery 3 underside, 800 x 800
    option: USB TO ESP8266
    face: rear
    source: Four edges rectified using documented socket pitch on two axes. Hold out both ends of outer column. Reflect X to put socket on left.
    error_px: 3
    plane:
      px: [[228,382],[609,158],[738,311],[351,549]]
      mm: [[0,0],[32.66,0],[32.66,16.18],[0,16.18]]
      check_span_px: [[629,202],[689,277]]
      check_span_mm: 7.62
      max_error_mm: 0.55
    bounds_px: [[228,382],[609,158],[738,311],[351,549]]
    points_px:
      J1.1: [629,202]
      J1.2: [649,229]
      J1.3: [669,253]
      J1.4: [689,277]
      J2.1: [600,222]
      J2.2: [620,246]
      J2.3: [640,270]
      J2.4: [660,295]
      J3.1: [318,395]
      J4.1: [337,418]
      J5.1: [351,441]
      J6.1: [371,465]
      J7.1: [300,425]
      J8.1: [333,471]
      J9.1: [263,396]
      J10.1: [360,509]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4]}
      J2: {axis: y, points: [J2.1,J2.2,J2.3,J2.4]}
electronics:
  function: USB serial adapter for ESP-01. Boot-mode operation unconfirmed.
  placement_assumption: Socket left receives module from above. USB plug points right.
  matching_notes: >-
    No OOMP eight-pin 2 x 4 socket with two 2.54 mm rows from local
    machine-solder grid search. Single male rows cannot represent one female
    housing. Local USB-A examples lack usable footprints or matching plug
    evidence. Preserve both four-tail socket banks and each USB feature.
  unknowns: Contact-to-signal mapping, boot circuitry, UART levels, USB plug variant and solder tabs.
components:
- {item: ESP socket, quantity: 1, marking: Yellow 2 x 4 female, status: unmatched}
- {item: USB-A plug, quantity: 1, marking: Four tails and two tabs, status: unmatched}
- {item: Solder lands, quantity: 8, marking: USB joints and two possible locators, status: unmatched}
- {item: Serial bridge, quantity: 1, marking: CH340G per listing, status: unmatched}
- {item: Electrolytic, quantity: 1, marking: 1000 6.3V VT, status: unmatched}
- {item: Crystal, quantity: 1, marking: Frequency unknown, status: unmatched}
- {item: Small device, quantity: 1, marking: Three terminals, status: unmatched}
- {item: Resistors and capacitors, marking: Values unknown, status: unmatched}
- {item: Indicator, marking: Verify population, status: unmatched}
interface:
  kind: mixed
  mask: Black
  guide_layout: indexed_rows
  orientation: Socket left, plug right. Rear joints through front.
  numbering: Outer then inner socket columns top down. USB features top down by type.
  row_order: A and B socket columns. U tails, L possible locators and T tabs.
  placement: Rear centres projected through front. No mating pin numbers.
  mounting_note: No free mounting hole confirmed. Check USB locators and tabs.
  model_note: Sixteen markers. Approximate bodies. No contact drills, copper, radio or small parts.
  pinout_note: Local positions only. Verify wiring, boot method and board length.
  land_location_note: Rear plug joints, possible locators and tabs. Copper and drills obscured.
  survey:
  - [Socket, One housing in two columns.]
  - [USB, Four tails plus two tabs.]
  - [Extra, Check two dark features.]
  - [Fit, Verify length and height.]
  pin_descriptions:
    A1: Outer 1. Net unknown.
    A2: Outer 2. Net unknown.
    A3: Outer 3. Net unknown.
    A4: Outer 4. Net unknown.
    B1: Inner 1. Net unknown.
    B2: Inner 2. Net unknown.
    B3: Inner 3. Net unknown.
    B4: Inner 4. Net unknown.
    U1: USB tail 1. Net unknown.
    U2: USB tail 2. Net unknown.
    U3: USB tail 3. Net unknown.
    U4: USB tail 4. Net unknown.
    L1: Possible locator 1.
    L2: Possible locator 2.
    T1: Shell tab 1. Check bond.
    T2: Shell tab 2. Check bond.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: ESP socket, location_only: true, face: rear, location_basis: Outer joints. Female socket footprint unknown., pad1_mm: [1.18,4.22], pitch_mm: 2.54, marker_mm: 1.25, angle: 0, direction: 1, pads: [1,2,3,4], signals: [A1,A2,A3,A4]}
  - {ref: J2, family: contact_row, id: study_contact_row_4, inventory_item: ESP socket, location_only: true, face: rear, location_basis: Inner joints of same housing. Square at B4., pad1_mm: [3.72,4.22], pitch_mm: 2.54, marker_mm: 1.25, angle: 0, direction: 1, pads: [1,2,3,4], signals: [B1,B2,B3,B4]}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [28.06,4.58], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [U1]}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [27.97,6.93], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [U2]}
  - {ref: J5, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [28.15,9.06], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [U3]}
  - {ref: J6, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [28.04,11.47], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [U4]}
  - {ref: J7, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [30.37,5.9], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [L1]}
  - {ref: J8, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [30.44,10.34], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [L2]}
  - {ref: J9, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: rect, size_mm: [2.5,1.3], pad1_mm: [31.25,2.4], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [T1]}
  - {ref: J10, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: rect, size_mm: [2.5,1.3], pad1_mm: [30.51,13.94], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [T2]}
study_geometry:
  basis: >-
    Gallery 2 rough component sizes relative to the socket and gallery 3
    placement. Socket envelope around documented grid with slight overhang.
    Shell as clearance only, about 12 x 19 x 4.5 including rear shoulder.
    Verify overhang and insertion. Can and bridge approximate. Heights,
    solder, boot access and mating clearance unknown. No separate ESP.
    Silver markers 0.05 high indicate approximate positions only.
  contact_relief_mm: 0.05
  boxes:
  - [Socket, yellow, 2.45, 8.03, 0, 5.08, 10.16, 8.5]
  - [Plug, silver, 37.86, 8.09, 0, 19, 12, 4.5]
  - [UART, charcoal, 21.9, 8.1, 0, 5, 9.8, 1.8]
  - [Crystal, silver, 19, 2.2, 0, 4.3, 2.3, 1.1]
  cylinders:
  - [Can, silver, 10.4, 8.1, 0, 3.9, 11]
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
| ESP socket · Yellow 2 x 4 female | unmatched |
| USB-A plug · Four tails and two tabs | unmatched |
| Solder lands · USB joints and two possible locators | unmatched |
| Serial bridge · CH340G per listing | unmatched |
| Electrolytic · 1000 6.3V VT | unmatched |
| Crystal · Frequency unknown | unmatched |
| Small device · Three terminals | unmatched |
| Resistors and capacitors · Values unknown | unmatched |
| Indicator · Verify population | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
