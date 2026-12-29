<!-- oomp:readme:start -->
# LCD1602 blue display with I2C backpack

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue and module

24 markers only. Rear stack illustrative. Copper and contact drills unknown.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/character_lcd/lcd1602/i2c/blue_screen/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/32763867041.html)

## Details

[oom.lt/20a600](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress) · BIP39 **camera copy clog silent** · MD5-6 `20A600`

PCB outline · 80 × 36 mm<br>
[Part folder](./) · `electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: character_lcd
taxonomy_6: lcd1602
taxonomy_7: i2c
taxonomy_8: blue_screen
taxonomy_9: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N004
webpage_aliexpress: https://www.aliexpress.com/item/32763867041.html
part_number_aliexpress: '32763867041'
sources: {listing: 'https://www.aliexpress.com/item/32763867041.html'}
title: LCD1602 blue display with I2C backpack
description: Green 16 by 2 character LCD with a blue screen, black bezel and a fitted black I2C adapter with
  a right-angle header.
variant: Blue and module
identity_evidence: Selected gallery 8 reads 5V (blue screen) and shows a soldered adapter with a blue trimmer
  and jumper on the rear. The historical PCF8574 entry covers only a loose adapter.
listing_review:
  checked: '2026-12-29'
  item: '32763867041'
  store: WAVGAT Official Store
  selected_variant: Blue and module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Gallery 1 shows two screen colours. Galleries 2–4 show the assembled versions, 5–6 are bare
      LCDs. Slot 7 is the adapter alone. Options 9–11 are green assembly or bare displays. Specifications say
      WAVGAT 16 by 2.', 'Selected front has four corner bores and a solder row ending in 16. Rear shows QAPASS,
      U1 and U2 resin covers, A and K pads, folded tabs and a black MH backpack marked LED with three address
      links and a 16-lead IC. Four-pin legends appear GND, VCC, SDA, SCL from the LCD solder row outward.']
  conflicts: ['Gallery 3 appears to read RC1602A. The selected photo does not clearly establish that code, chip
      suffix or I2C address.']
open_questions: ['Confirm the selected LCD and adapter outlines, bore pattern, solder row and adapter offset,
    trimmer and jumper access, connector direction and bezel clearance.', 'Read expander marking and address
    links, verify signal order from both sides and record which display controller is fitted.']
study_review: {checked: '2026-12-29', option: Blue and module, evidence: 'WAVGAT Official Store 32763867041,
    selected Blue and module from five. Checked all 11 galleries, enlarged G8 front and reverse, expanded LCD1602
    16*2 specification and D1–13. Receipt 20261229T133410329966Z. G8 says 5V blue screen and shows 16 top joints,
    two right edge pads flanking the attached backlight leads, four bores, two resin packages and QAPASS. Black
    MH backpack carries an LED shunt, 16-lead package, blue trimmer, four side posts and three link pairs. G3
    and D10 appear to read RG1602A on enlargement (initial RC reading uncertain). G6 and D13 are a bare display
    with different model text. G7 separate MH adapter reads PCF8574AT, not a conclusive chip ID for G8. D2 says
    0x27 but D3 explicitly warns about different batches. D4–7 software instructions do not verify the address.
    Verify supply, levels and links on the actual board.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/32763867041.html
  option: Blue and module
  question: Which mechanical dimensions and pin functions agree with the selected assembly?
  sources:
  - {url: 'https://cdn.shopify.com/s/files/1/0675/8419/6925/files/Addicore_AD156_1602_LCD_Dimensions.jpg?v=1749421652',
    status: candidate, match: 'Addicore AD156 1602. Same 80 × 36 bare outline, four corners, 16 joints at top
      left and right backlight projection. No adapter in drawing.', finding: '80 and 36 each ±0.5, 75 × 31 centres,
      Ø3.0, 1.6 substrate, 38.1 over 15 spaces. First at 8 and 2.5 differs in Y from visible solder. No selected
      revision or tolerance match.', use: 'Compare row span and bore pattern. No transfer of offsets, drills,
      heights or tolerances.'}
  - {url: 'https://m.media-amazon.com/images/I/A15%2BBDd0vLL.pdf#page=4', status: candidate, match: 'PTSolns
      Rev 0 figure 3. Blue LCD, same corner layout, two epoxy packages, black MH, edge links, LED and trim,
      host to right from back. Different silk and tab details.', finding: '75 × 31 hole centres, Ø3.2 designation
      differs from AD156. Rear from row down GND VCC SDA SCL as G7 and D3.', use: Compare spacings and names
      only. Neither drill nor address transferred.}
  - {url: 'https://5.imimg.com/data5/SELLER/Doc/2021/7/UG/WJ/EM/1833510/rg1602-character-lcd-display-white.pdf',
    status: candidate, match: 'RG1602A family, 16 pins on top. G8 code not visible.', finding: Parallel VSS
      through K sequence consistent with G8 and D13. No fitted backpack identity., use: Function hints only.
      Do not assume controller or backpack routing.}
  next_check: Measure four holes, stack and bezel. Verify LCD functions, link, chip marking and address at the
    fitted adapter.
breakout_pcb_width: 80
breakout_pcb_height: 36
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.1
mounting_holes:
- [-37.5, 15.5]
- [37.5, 15.5]
- [37.5, -15.5]
- [-37.5, -15.5]
coordinate_system: G8 display facing viewer with 16 joints up. X right, Y down from top left in mm. Hole offsets
  X right Y up from centre. Rear reflected once.
photo_metrology:
  views:
  - image: G8 gallery-08.avif selected front, 800 square
    option: Blue and module
    face: front
    source: D8 PCB arrows on matching artwork. AD156 provides separate 15-interval row span.
    error_px: 2
    plane:
      px: &id001
      - [402, 89]
      - [730, 375]
      - [567, 522]
      - [256, 208]
      mm:
      - [0, 0]
      - [80, 0]
      - [80, 36]
      - [0, 36]
      check_span_px:
      - &id002 [423.5, 117]
      - &id003 [571.5, 247]
      check_span_mm: 38.1
      max_error_mm: 1.2
    bounds_px: *id001
    points_px:
      H1: [402, 103]
      H2: [708, 373]
      H3: [566, 503]
      H4: [274, 208]
      J1.1: *id002
      J1.2: [433, 125.5]
      J1.3: [442, 133]
      J1.4: [451.5, 141.5]
      J1.5: [461, 150]
      J1.6: [470.5, 158]
      J1.7: [480.5, 167.5]
      J1.8: [490.5, 176]
      J1.9: [500.5, 184.5]
      J1.10: [510, 193.5]
      J1.11: [520, 202]
      J1.12: [530.5, 210.5]
      J1.13: [541, 220]
      J1.14: [551, 229]
      J1.15: [562, 238]
      J1.16: *id003
      J4.1: [658, 426]
      J5.1: [621, 460]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16]
  - image: G7 gallery-07, MH board at 800 square, original via magnifier
    option: Blue and module
    face: rear
    source: D2 black adapter dimensions. G7 physical comparison to fitted G8 and diagram D3, projected using
      J1 with the solder edge up.
    error_px: 3
    straight_on: true
    size_mm: [41.5, 19]
    bounds_px: [133, 293, 670, 539]
    points_px:
      J1.1: [653, 313]
      J1.2: [621, 313]
      J1.3: [588, 313]
      J1.4: [555, 313]
      J1.5: [523, 313]
      J1.6: [491, 313]
      J1.7: [457, 313]
      J1.8: [424, 312]
      J1.9: [390, 312]
      J1.10: [357, 312]
      J1.11: [324, 312]
      J1.12: [290, 312]
      J1.13: [256, 312]
      J1.14: [223, 312]
      J1.15: [189, 312]
      J1.16: [155, 311]
      J2.1: [656, 369]
      J2.2: [656, 403]
      J2.3: [656, 436]
      J2.4: [656, 468]
      J3.1: [150, 390]
      J3.2: [150, 425]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16]
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3, J2.4]
      J3:
        axis: y
        points: [J3.1, J3.2]
    daughterboard: {shared_row: J1, max_error_mm: 0.7}
  corroboration:
  - option: Blue and module
    source: Addicore AD156 carrier drawing and PTSolns Fig 3, nominal hole spans. Half unit reading allowance
      only.
    independent: true
    span: [H1, H2]
    mm: 75
    error_mm: 0.5
  - option: Blue and module
    source: Addicore AD156 carrier drawing and PTSolns Fig 3, nominal hole spans. Half unit reading allowance
      only.
    independent: true
    span: [H4, H3]
    mm: 75
    error_mm: 0.5
  - option: Blue and module
    source: Addicore AD156 carrier drawing and PTSolns Fig 3, nominal hole spans. Half unit reading allowance
      only.
    independent: true
    span: [H1, H4]
    mm: 31
    error_mm: 0.5
  - option: Blue and module
    source: Addicore AD156 carrier drawing and PTSolns Fig 3, nominal hole spans. Half unit reading allowance
      only.
    independent: true
    span: [H2, H3]
    mm: 31
    error_mm: 0.5
geometry_evidence: {scale: 'D8 green artwork uses the identical G8 view shifted about -23,+35 px. Same 16 solder
    joints, right backlight leads, mounting and bezel tabs. Count once. Arrows end at long and short substrate
    edges, 80 × 36 mm. G8 perspective prevents direct aspect reading. G7 adapter width/height ratio 537/246
    = 2.183 vs D2 black PCB 41.5/19 = 2.184. Thickness 1.6 illustrative. Square corners, material, stack and
    tolerances unconfirmed.', checks: 'Front four edge corners ±2 px. Initial rough G8 strip pick 421,115 to
    573,249 missed 38.10 by 1.306 mm. Re-read the solder centres in 4× crop from 388,86. Actual 423.5,117 to
    571.5,247 gives 38.286 mm. Same 1.2 mm limit. Projection error about 1.60 mm including corner and solder
    reading. All J1 centre-to-edge estimates fall inside image uncertainty. Confirm on a sample. J1 on 2.54
    pitch from x7.7 y1.4, centres only. No square first copper or verified drilling. Do not shift down to the
    AD156 drawing.', mounting: Four circular corner openings match nominal 75 × 31 pattern. G8 H3 near inner
    rim x556–576 at y503 and y494–513 at x566 project to 3.094 and 3.092 mm. Use 3.1 mm estimated for all four.
    Nominal 0.95 mm webs within photo uncertainty. Ring edges excluded. Verify before drilling or specifying
    screws., adapter: 'G7 separate option matched to fitted assembly by MH, trimmer, power indicator, shunt,
    three link pairs and right angle strip. Use as conditional carrier projection only. Full-size G7 saved at
    web_aliexpress/20261229_supplementary/G7-original.avif. G7 ±3 px at housing centre lines, no bent post tips
    used as PCB holes. Align middle two J1 positions, compare remaining 14. Worst shift 0.52 mm. Long header
    exit span about 7.65 mm and link pair 2.70. Offset X6.58 Y−0.09, projected from rear. Areas with obscured
    holes remain estimates. G8 folded tabs, backlight wires, A0–A2 open-looking pads and test vias are not added
    headers.'}
electronics: {function: '16 by 2 character display with I2C backpack, adjustable contrast and backlight link.',
  placement_assumption: 'J1 joins both boards. Rear J2 exits to display left, J3 to right. J4 and J5 are two
    opposite backlight lands on the right edge.', matching_notes: 'Checked electronic_connector_header_2_54_mm_pitch_through_hole_16_pin
    and electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin and electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_2_pin.
    Local symbols, 1-row machine footprints and models exist. Straight J1 pitch plausible, but solder shape,
    offset and drill differ or remain hidden. Tall posts and bent tails on a separate board cannot be assigned
    to LCD holes. G7 does not confirm post reach. 24 surveyed positions only.', unknowns: 'Electrical mapping,
    controller, pull-ups, voltage limits, adapter address and link state. Measure display aperture, PCB thickness,
    fixing holes, cable projection and underside clearance.'}
components:
- {item: LCD strip, status: unmatched, marking: 16 soldered joints, quantity: 1}
- {item: Host header, status: unmatched, marking: 4 bent posts, quantity: 1}
- {item: Backlight link, status: unmatched, marking: LED shunt, quantity: 1}
- {item: Solder lands, status: unmatched, marking: A / K by leads, quantity: 2}
- {item: LCD and bezel, status: unmatched, marking: Blue 16 × 2, quantity: 1}
- {item: Adapter, status: unmatched, marking: 'MH, black', quantity: 1}
- {item: Expander, status: unmatched, marking: PCF8574 family candidate, quantity: 1}
- {item: Display ICs, status: unmatched, marking: U1 U2 under resin, quantity: 2}
- {item: Trimmer, status: unmatched, marking: 'Blue, contrast', quantity: 1}
- {item: Address pairs, status: unmatched, marking: A0 A1 A2, quantity: 3}
- {item: Indicator, status: unmatched, marking: POWER, quantity: 1}
- {item: Passives and driver, status: unmatched, marking: Values unconfirmed}
interface:
  kind: mixed
  mask: Green
  orientation: Display up. Rear J2 and J3 seen through board.
  numbering: LCD left to right. Host then link down. Two edge lands.
  row_order: 16 solder joints, 4 host pins, 2 shunt posts, 2 lands.
  placement: Rear header opens left. Link projects right.
  land_location_note: Estimated 1.8 mm squares flanking the wired backlight on G8. Finish, connection to the
    A/K side and hole geometry unverified.
  mounting_note: Four estimated openings. Check bore sizes, edge webs and bezel clearance.
  model_note: 24 markers only. Rear stack illustrative. Copper and contact drills unknown.
  pinout_note: 24 locations only. Check A/K, wiring, voltages and address. No contact copper or drills.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_16
    inventory_item: LCD strip
    location_only: true
    location_basis: G8 16 LCD solder joints. Header pitch fits within reading error. No land or drill assignment.
    face: front
    pad1_mm: [7.7, 1.4]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    signals: [VSS, VDD, VO, RS, RW, E, D0, D1, D2, D3, D4, D5, D6, D7, A, K]
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Host header
    location_only: true
    location_basis: G7 four post lines over housing, G8 fitted. Rear projection only.
    face: rear
    pad1_mm: [7.67, 5.78]
    pitch_mm: 2.55
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [GND, VCC, SDA, SCL]
    label_edge: left
    rear_offset_mm: 6.6
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Backlight link
    location_only: true
    location_basis: G7 shunt openings. Projected positions, not hole centres.
    face: rear
    pad1_mm: [46.77, 7.4]
    pitch_mm: 2.7
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [LK1, LK2]
    label_edge: right
    rear_offset_mm: 6.6
  - ref: J4
    family: solder_land
    id: study_solder_land
    face: front
    location_only: true
    outline: rect
    size_mm: [1.8, 1.8]
    pitch_mm: 2.5
    pad1_mm: [78.37, 14.43]
    angle: 0
    direction: 1
    pads: [1]
    signals: [LA]
    label_edge: right
  - ref: J5
    family: solder_land
    id: study_solder_land
    face: front
    location_only: true
    outline: rect
    size_mm: [1.8, 1.8]
    pitch_mm: 2.5
    pad1_mm: [78.46, 22.7]
    angle: 0
    direction: 1
    pads: [1]
    signals: [LK]
    label_edge: right
  pin_descriptions: {VSS: Logic ground label, VDD: Logic supply label, VO: Contrast input, RS: Register select,
    RW: Read or write, E: Enable strobe, D0: LCD data bit 0, D1: LCD data bit 1, D2: LCD data bit 2, D3: LCD
      data bit 3, D4: LCD data bit 4, D5: LCD data bit 5, D6: LCD data bit 6, D7: LCD data bit 7, A: Backlight
      anode label, K: Backlight cathode label, GND: Adapter ground, VCC: Adapter supply, SDA: I2C serial data,
    SCL: I2C serial clock, LK1: LED link upper post, LK2: LED link lower post, LA: 'Upper land, A candidate',
    LK: 'Lower land, K candidate'}
  survey:
  - [LCD, 16 joined positions]
  - [Adapter, 'Host left, link right']
  - [Scope, '24 markers, no copper']
  - [Check, Bores and rear spacing]
study_geometry:
  contact_relief_mm: 0.04
  basis: Illustrative envelopes per G8, G3, G7 and AD156 comparison. Bezel 72 × 25, blue window and right edge
    light guide approximate. Board thickness and underside spacing unmeasured. Rear adapter at Z −5.6 to −4.1.
    Header and shunt top at −8.2 shown with 1.2 mm marker discs. J1 discs and two 1.8 mm edge squares use the
    same 0.04 mm display relief. Cable fit and stack height unknown.
  boxes:
  - [LightGuide, ivory, 40, 18.5, 0, 71, 17, 4.5]
  - [Bezel, charcoal, 40, 18.5, 4.5, 72, 25, 4]
  - [Glass, blue, 40, 18.5, 8.5, 65, 15.5, 0.2]
  - [Lamp, ivory, 76.7, 18.5, 0, 1.4, 8.5, 4.2]
  - [Spacer, graphite, 26.75, 1.4, -4.1, 40, 2.4, 2.5]
  - [Adapter, charcoal, 27.33, 9.41, -5.6, 41.5, 19, 1.5]
  - [Expander, graphite, 27, 9.5, -7.2, 8, 10, 1.6]
  - [Trim, blue, 14.8, 8.4, -12, 7.4, 7.4, 6.4]
  - [Shunt, graphite, 49.1, 8.75, -8.2, 7.2, 5, 2.6]
  - [Host, graphite, 7.67, 9.6, -8.2, 2.55, 10.2, 2.6]
  - [Power, ivory, 43.2, 12.85, -6.55, 1.6, 3, 0.95]
  - [Post0, silver, 3.4, 5.78, -7.3, 6, 0.6, 0.6]
  - [Post1, silver, 3.4, 8.33, -7.3, 6, 0.6, 0.6]
  - [Post2, silver, 3.4, 10.88, -7.3, 6, 0.6, 0.6]
  - [Post3, silver, 3.4, 13.43, -7.3, 6, 0.6, 0.6]
  cylinders:
  - [TrimScrew, silver, 14.8, 8.4, -12.1, 1.8, 0.1]
  - [U1, graphite, 25, 17, -3.6, 5.2, 2]
  - [U2, graphite, 51, 17, -3.6, 5.2, 2]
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
| LCD strip · 16 soldered joints | unmatched |
| Host header · 4 bent posts | unmatched |
| Backlight link · LED shunt | unmatched |
| Solder lands · A / K by leads | unmatched |
| LCD and bezel · Blue 16 × 2 | unmatched |
| Adapter · MH, black | unmatched |
| Expander · PCF8574 family candidate | unmatched |
| Display ICs · U1 U2 under resin | unmatched |
| Trimmer · Blue, contrast | unmatched |
| Address pairs · A0 A1 A2 | unmatched |
| Indicator · POWER | unmatched |
| Passives and driver · Values unconfirmed | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
