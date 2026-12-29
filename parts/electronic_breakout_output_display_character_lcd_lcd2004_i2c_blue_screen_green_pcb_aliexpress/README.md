<!-- oomp:readme:start -->
# LCD2004A blue display with I2C backpack

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue

34 markers only. Copper and contact drills unknown.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/character_lcd/lcd2004/i2c/blue_screen/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1873368596.html)

## Details

[oom.lt/9dc68d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_character_lcd_lcd2004_i2c_blue_screen_green_pcb_aliexpress) · BIP39 **oven crucial face fossil** · MD5-6 `9DC68D`

PCB outline · 98 × 60 mm<br>
[Part folder](./) · `electronic_breakout_output_display_character_lcd_lcd2004_i2c_blue_screen_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: character_lcd
taxonomy_6: lcd2004
taxonomy_7: i2c
taxonomy_8: blue_screen
taxonomy_9: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N022
webpage_aliexpress: https://www.aliexpress.com/item/1873368596.html
part_number_aliexpress: '1873368596'
sources: {listing: 'https://www.aliexpress.com/item/1873368596.html'}
title: LCD2004A blue display with I2C backpack
description: Green 20 by 4 character display with blue screen, black bezel and fitted MH serial adapter.
variant: Blue
identity_evidence: Selected Blue. Galleries 3 and 5 show the blue assembly. Gallery 4 and panel 6 show 2004A
  with five resin covers and rear adapter. Distinct from the 1602 and loose backpack.
listing_review:
  checked: '2026-12-29'
  item: '1873368596'
  store: RoarKit Store
  selected_variant: Blue
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Galleries 1-2 compare colours, gallery 6 shows the rear and 7 is Yellow Green. Four corner
      bores, long solder row, black adapter, jumper, 16-lead device, blue trimmer and right-angle four-pin connector.',
    'Seller specifies 5 V, address 0x27, adjustable contrast, jumper or software backlight control. Verify actual
      address and chip. Header appears to read GND VCC SDA SCL from the solder row outward.']
  conflicts: []
open_questions: ['Check substrate and bezel edges, mounting pattern, adapter offset and stacking clearance.
    Confirm pin order, address links and expander marking.']
study_review: {checked: '2026-12-29', option: Blue, evidence: 'RoarKit Store 1873368596. Switched Yellow Green
    to Blue. Checked gallery 1 video (20 s at 2 s steps, repeats display images), G2–7, G4 zoom, expanded specifications
    and description, D1–11. Capture 20261229T154538706335Z. D1 short banner checked separately. D2 D5 D7 D9
    Blue, D3 alternate colour, D4 comparison with close MH, D6 D8 rear green 2004A, D10–11 store terms. D9 and
    G3 match. Four bores, 16 joined pins, five black encapsulations. D8 shows MH, 4 posts, shunt, blue trim,
    3 address pairs, two circular split pads at PCB J1 and J2 and 2 lamp connections. No linked PDF. Seller
    says address 0x27 and 5V.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1873368596.html
  option: Blue
  question: What PCB size, hole pattern and MH pin assignment are consistent with the chosen panel?
  sources:
  - {url: 'https://www.handsontec.com/dataspecs/display/LCM2004-Blue.pdf#page=2', status: candidate, match: 'LCM2004A
      blue, same corner pattern and 16 upper left joints. Bare panel with different backlight leads.', finding: 'Page
      2 shows 98 × 60, 93 × 55 fixing grid, 2.50 diameter, header starts at x10, 38.1 span, 1.5 laminate, 76
      × 25.2 opening.', use: Use conditional outline and grid after seller photo checks. Different bores and
      no backpack.}
  - {url: 'https://cdn.velleman.eu/downloads/29/infosheets/lcd2004a_specs.pdf#page=3', status: candidate, match: 'Shenzhen
      EONE 2004A, matches rear marking and parallel layout, yellow green instead of blue.', finding: 'Page 3
      has 98 × 60 laminate, 1.6 thick, centres on 93 × 55 with 2.5 margins. 3 mm bore, x10 row and VSS to BLK.',
    use: 'Compare strip and fixing spans. Use 3 mm as provisional opening. Pin functions indicative. Do not
      transfer driver, tolerance or contrast.'}
  - {url: 'https://www.aliexpress.com/item/32763867041.html', status: candidate, match: 'Previously verified
      WAVGAT N004 D2 and full G7 Ha11e6be7f4594bb590d74b28846f3bf7a. Compare MH adapter only, no display geometry.
      Same MH, POWER, 8050, trim, address pads, end shunt and host direction, same 16-pin row.', finding: 'D2
      41.5 × 19. G7 GND VCC SDA SCL running away from solder row and A0 A1 A2 from IC to host. D4 SDA SCL, D8
      VCC and link positions corroborate. G7 chip includes A suffix. D4 appears PCF8574T, indistinct.', use: Conditional
      projection onto D9 via shared row. Chip revision may differ. Do not transfer address or driver.}
  next_check: Measure mounting openings, tab cutouts and stack. Check LED leads and link state, J1 and J2 splits,
    header, actual expander and pull-ups before connection.
breakout_pcb_width: 98
breakout_pcb_height: 60
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: D9 Blue up with 16 joints at top left. X right Y down from upper left in mm. Hole offsets
  from centre with Y up. Mirror rear horizontally.
photo_metrology:
  views:
  - image: D9 Blue display 800 square
    option: Blue
    source: HandsOnTec p2 outline, check EONE p3 first to last 16-pin joint span. Project only PCB plane.
    face: front
    error_px: 2
    plane:
      px: &id001
      - [23, 416]
      - [553, 238]
      - [755, 504]
      - [198, 762]
      mm:
      - [0, 0]
      - [98, 0]
      - [98, 60]
      - [0, 60]
      check_span_px:
      - &id002 [91, 409]
      - &id003 [312, 333]
      check_span_mm: 38.1
      max_error_mm: 1.1
    bounds_px: *id001
    points_px:
      J1.1: *id002
      J1.2: [107, 404]
      J1.3: [122, 399]
      J1.4: [137, 393]
      J1.5: [153, 388]
      J1.6: [168, 382]
      J1.7: [184, 377]
      J1.8: [198, 372]
      J1.9: [213, 367]
      J1.10: [227, 362]
      J1.11: [242, 357]
      J1.12: [256, 352]
      J1.13: [270, 347]
      J1.14: [284, 342]
      J1.15: [298, 338]
      J1.16: *id003
      H1: [44, 424]
      H2: [548, 250]
      H3: [207, 736]
      H4: [736, 497]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16]
  - image: N004 supplementary MH G7 expanded at 800 square
    option: Blue
    face: rear
    source: Conditional D4 and D8 matching MH layout only. WAVGAT G7 aligned to RoarKit D9 at J1. 41.5 × 19
      per WAVGAT D2. Verify projection and chip variant on physical stack.
    error_px: 3
    straight_on: true
    size_mm: [41.5, 19]
    bounds_px: [133, 293, 670, 539]
    daughterboard: {shared_row: J1, max_error_mm: 0.7}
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
      J8.1: [587, 490]
      J8.2: [557, 490]
      J8.3: [525, 490]
      J9.1: [587, 509]
      J9.2: [557, 509]
      J9.3: [525, 509]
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
      J8:
        axis: x
        points: [J8.1, J8.2, J8.3]
      J9:
        axis: x
        points: [J9.1, J9.2, J9.3]
  - image: D8 green rear 800 square
    option: Blue
    source: LCD corners only. Check EONE 55 mm bore spacing. MH at top right.
    face: rear
    error_px: 2
    plane:
      px: &id004
      - [280, 158]
      - [765, 393]
      - [554, 695]
      - [44, 358]
      mm:
      - [0, 0]
      - [98, 0]
      - [98, 60]
      - [0, 60]
      check_span_px:
      - [282, 169]
      - [64, 354]
      check_span_mm: 55
      max_error_mm: 1.1
    bounds_px: *id004
    points_px:
      J4.1: [207, 228]
      J5.1: [146, 281]
      J6.1: [530, 613]
      J6.2: [524, 610]
      J7.1: [525, 628]
      J7.2: [519, 625]
      H1: [743, 397]
      H2: [282, 169]
      H3: [549, 671]
      H4: [64, 354]
    rows:
      J6:
        axis: x
        points: [J6.1, J6.2]
      J7:
        axis: x
        points: [J7.1, J7.2]
geometry_evidence: {registration: null, scale: '98 × 60 conditional on common 2004A outline in both reference
    drawings. D9 span 38.218 vs 38.1 and D8 left bore span within 0.292 of 55. Four 2.5 margins consistent.
    Front mean 2.548 over 15. First solder projection 9.65,2.69 and last 47.87,2.56. Use 9.7,2.6 and 2.54 pitch.
    1.6 illustrative. PCB material and tolerances unknown.', holes: 'D9 connected white openings near four hole
    centres (all RGB >233 in 800 square, start 3 px below centres), projected horizontal extents 3.14,2.60,2.99,2.20
    mm. D8 3.00,2.26,3.25,2.45. Obliquity hides part of each opening. Estimate 3.0 mm, not a drill specification.
    Check plating, rim, edge clearance and tab slots before mounting.', adapter: 'Rear matching MH proxy, not
    an exact identity. D4 inset checked independently on 41.5 × 19 frame at 392,230 660,115 743,201 461,338.
    Left joint at 408,230 maps 1.74,1.04. A0 to A2 near 657,216 673,209 689,201 map x30.29 32.77 35.39 near
    y15.4, compared G7 x30.29 32.77 35.09 near y15.9. Host posts raised, trimmer masks several joints. G7 to
    D9 maximum joint discrepancy 0.405 mm. D8 J1/J2 centres roughly 9.22,52.05 and 8.47,54.42 after reflection.
    Each appears bisected so two estimated halves per disc. Unknown connection and function. D8 lamp tails on
    right. Polarity unresolved.', parts: 'D4 MH address pairs A0, A1, A2. Expander logo visible, suffix too
    soft. POWER indicator, 8050, 3362 style trimmer and 16 leads. D8 J1 J2 test or solder links, U1–5 resin,
    R1–8 and RF sites, C1–4 positions and vacant IC pattern. Confirm values, population and internal links.'}
mounting_holes:
- [-46.5, 27.5]
- [46.5, 27.5]
- [-46.5, -27.5]
- [46.5, -27.5]
hole_diameter_mm: 3
electronics: {function: Blue 20 × 4 display with I2C adapter., placement_assumption: 'Backpack at top left behind
    display, 16 joined positions.', matching_notes: 'OOMP electronic_connector_header_2_54_mm_pitch_through_hole_16_pin
    span 38.1, 4 and 2 pin equivalents 7.62 and 2.54. No bare holes for drill confirmation, host and shunt right
    angle and raised on second PCB. Use locations only.', unknowns: 'Link assignments, address, controller,
    drill and clearance unknown.'}
components:
- {item: LCD strip, marking: 16 joined, status: unmatched, quantity: 1}
- {item: Host header, marking: 4 bent posts, status: unmatched, quantity: 1}
- {item: Backlight link, marking: LED shunt, status: unmatched, quantity: 1}
- {item: Solder lands, marking: Lamp tails, status: unmatched, quantity: 2}
- {item: LCD links, marking: J1 J2, status: unmatched, quantity: 2}
- {item: Address links, marking: A0 A1 A2, status: unmatched, quantity: 3}
- {item: Display, marking: 2004A, status: unmatched, quantity: 1}
- {item: Resin packages, marking: U1 to U5, status: unmatched, quantity: 5}
- {item: Adapter, marking: MH, status: unmatched, quantity: 1}
- {item: Expander, marking: PCF8574 family candidate, status: unmatched, quantity: 1}
- {item: Indicator, marking: POWER, status: unmatched, quantity: 1}
- {item: Transistor, marking: '8050', status: unmatched, quantity: 1}
- {item: Trimmer, marking: Blue, status: unmatched, quantity: 1}
- {item: Passives, marking: C and R references, status: unmatched}
interface:
  kind: mixed
  mask: Green
  orientation: Blue screen up. Rear contacts seen through the display.
  numbering: Across from left and down. Rear mirrored.
  row_order: LCD, host, shunt, light leads, links then address.
  placement: Host points left.
  mounting_note: Four estimated bores. Allow for tabs and rear shunt.
  model_note: 34 markers only. Copper and contact drills unknown.
  pinout_note: Verify LCD functions, link halves, address and supply on sample. Rear projected through front.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_16
    inventory_item: LCD strip
    location_only: true
    location_basis: D9 solder centres only.
    face: front
    pad1_mm: [9.7, 2.6]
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
    location_basis: Matching MH layout G7 projected through D9. D4 and D8 confirm arrangement. Not drilled positions.
    face: rear
    pad1_mm: [9.55, 7.01]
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
    location_basis: Matching MH layout G7 projected through D9. D4 and D8 confirm arrangement. Not drilled positions.
    face: rear
    pad1_mm: [48.65, 8.63]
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
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.4, 2.5]
    pitch_mm: 2.5
    pad1_mm: [96.55, 21.94]
    angle: 0
    direction: 1
    pads: [1]
    signals: [LT]
    label_edge: right
  - ref: J5
    family: solder_land
    id: study_solder_land
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.4, 2.5]
    pitch_mm: 2.5
    pad1_mm: [96.37, 37.71]
    angle: 0
    direction: 1
    pads: [1]
    signals: [LB]
    label_edge: right
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: LCD links
    location_only: true
    location_basis: D8 visible bisected disc. Left then right in front projection. Function unknown.
    face: rear
    pad1_mm: [8.73, 52.1]
    pitch_mm: 0.89
    marker_mm: 0.54
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [X1, X2]
    label_edge: bottom
  - ref: J7
    family: contact_row
    id: study_contact_row_2
    inventory_item: LCD links
    location_only: true
    location_basis: D8 visible bisected disc. Left then right in front projection. Function unknown.
    face: rear
    pad1_mm: [8.07, 54.36]
    pitch_mm: 0.88
    marker_mm: 0.54
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [Y1, Y2]
    label_edge: bottom
  - ref: J8
    family: contact_row
    id: study_contact_row_3
    inventory_item: Address links
    location_only: true
    location_basis: Matching MH layout G7 projected through D9. D4 and D8 confirm arrangement. Not drilled positions.
    face: rear
    pad1_mm: [14.88, 16.35]
    pitch_mm: 2.4
    marker_mm: 0.78
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [A2T, A1T, A0T]
    label_edge: top
    rear_offset_mm: 4
  - ref: J9
    family: contact_row
    id: study_contact_row_3
    inventory_item: Address links
    location_only: true
    location_basis: Matching MH layout G7 projected through D9. D4 and D8 confirm arrangement. Not drilled positions.
    face: rear
    pad1_mm: [14.88, 17.82]
    pitch_mm: 2.4
    marker_mm: 0.78
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [A2B, A1B, A0B]
    label_edge: bottom
    rear_offset_mm: 4
  pin_descriptions: {VSS: Logic ground label, VDD: Logic supply label, VO: Contrast input, RS: Register select,
    RW: Read or write, E: Enable strobe, D0: LCD data bit 0, D1: LCD data bit 1, D2: LCD data bit 2, D3: LCD
      data bit 3, D4: LCD data bit 4, D5: LCD data bit 5, D6: LCD data bit 6, D7: LCD data bit 7, A: Backlight
      anode label, K: Backlight cathode label, GND: Adapter ground, VCC: Adapter supply, SDA: I2C serial data,
    SCL: I2C serial clock, LK1: LED link upper post, LK2: LED link lower post, LT: Upper lamp lead, LB: Lower
      lamp lead, X1: LCD J1 left half, X2: LCD J1 right half, Y1: LCD J2 left half, Y2: LCD J2 right half, A0T: A0
      upper link pad, A0B: A0 lower link pad, A1T: A1 upper link pad, A1B: A1 lower link pad, A2T: A2 upper
      link pad, A2B: A2 lower link pad}
  survey:
  - [LCD, 16 joined positions]
  - [Rear, 'MH, host left']
  - [Scope, 34 markers only]
  - [Check, Bores and stack]
  guide_layout: indexed_rows
  single_table: true
  key_columns: 1
  key_wrap: 11
  landscape_details: true
  detail_refs: [J6, J7]
  second_detail_refs: [J8, J9]
  detail_title: A LCD links / B Address
  land_location_note: D8 lamp tails estimated at 1.4 × 2.5 mm on rear. Copper shape and polarity not established.
study_geometry:
  contact_relief_mm: 0.04
  basis: D8 projected resin and tab sites. D9 black bezel and light guide approximate. Window per reference
    family. MH board at Z -5.6 to -4.1. Host projects left, shunt to right. Adapter heights and component bodies
    illustrative, passives sampled. Confirm protrusions, tab slots, angle, Z spacing and insertion clearance
    before enclosure design.
  boxes:
  - [Guide, ivory, 49, 30, 0, 95, 34, 4.1]
  - [Bezel, charcoal, 49, 30, 4.1, 96, 38.4, 4.8]
  - [Window, blue, 49, 30, 8.9, 76, 25.2, 0.16]
  - [Spacer, graphite, 28.75, 2.6, -4.1, 40.5, 2.35, 2.5]
  - [Adapter, charcoal, 29.22, 10.64, -5.6, 41.5, 19, 1.5]
  - [Expander, graphite, 29.2, 10.6, -7.2, 8, 10, 1.6]
  - [Trim, blue, 16.7, 9.5, -12, 7.4, 7.4, 6.4]
  - [Shunt, graphite, 51, 10, -8.2, 7.2, 5, 2.6]
  - [Host, graphite, 9.55, 10.84, -8.2, 2.55, 10.2, 2.6]
  - [Power, ivory, 45.2, 13.45, -6.55, 1.6, 3, 0.95]
  - [Post0, silver, 5.25, 7.01, -7.3, 6.3, 0.6, 0.6]
  - [Post1, silver, 5.25, 9.56, -7.3, 6.3, 0.6, 0.6]
  - [Post2, silver, 5.25, 12.11, -7.3, 6.3, 0.6, 0.6]
  - [Post3, silver, 5.25, 14.66, -7.3, 6.3, 0.6, 0.6]
  - [Leg0_0, silver, 24.52, 6.15, -5.85, 1.59, 0.48, 0.25]
  - [Leg0_1, silver, 33.88, 6.15, -5.85, 1.59, 0.48, 0.25]
  - [Leg1_0, silver, 24.52, 7.42, -5.85, 1.59, 0.48, 0.25]
  - [Leg1_1, silver, 33.88, 7.42, -5.85, 1.59, 0.48, 0.25]
  - [Leg2_0, silver, 24.52, 8.69, -5.85, 1.59, 0.48, 0.25]
  - [Leg2_1, silver, 33.88, 8.69, -5.85, 1.59, 0.48, 0.25]
  - [Leg3_0, silver, 24.52, 9.96, -5.85, 1.59, 0.48, 0.25]
  - [Leg3_1, silver, 33.88, 9.96, -5.85, 1.59, 0.48, 0.25]
  - [Leg4_0, silver, 24.52, 11.23, -5.85, 1.59, 0.48, 0.25]
  - [Leg4_1, silver, 33.88, 11.23, -5.85, 1.59, 0.48, 0.25]
  - [Leg5_0, silver, 24.52, 12.5, -5.85, 1.59, 0.48, 0.25]
  - [Leg5_1, silver, 33.88, 12.5, -5.85, 1.59, 0.48, 0.25]
  - [Leg6_0, silver, 24.52, 13.77, -5.85, 1.59, 0.48, 0.25]
  - [Leg6_1, silver, 33.88, 13.77, -5.85, 1.59, 0.48, 0.25]
  - [Leg7_0, silver, 24.52, 15.04, -5.85, 1.59, 0.48, 0.25]
  - [Leg7_1, silver, 33.88, 15.04, -5.85, 1.59, 0.48, 0.25]
  - [Tab0, charcoal, 93.7, 11.7, -3.1, 4.3, 1.08, 1.5]
  - [Tab1, charcoal, 64.7, 11.7, -3.1, 4.3, 1.08, 1.5]
  - [Tab2, charcoal, 4.46, 47.85, -3.1, 4.3, 1.08, 1.5]
  - [Tab3, charcoal, 32.7, 47.6, -3.1, 4.3, 1.08, 1.5]
  - [Tab4, charcoal, 65.26, 48.1, -3.1, 4.3, 1.08, 1.5]
  - [Tab5, charcoal, 93.7, 48.49, -3.1, 4.3, 1.08, 1.5]
  - [R0, charcoal, 12.2, 26.1, -2.23, 1.3, 2, 0.63]
  - [R1, charcoal, 14.7, 26.1, -2.23, 1.3, 2, 0.63]
  - [R2, charcoal, 17.2, 26.1, -2.23, 1.3, 2, 0.63]
  - [R3, charcoal, 19.7, 26.1, -2.23, 1.3, 2, 0.63]
  - [R4, charcoal, 22.2, 26.1, -2.23, 1.3, 2, 0.63]
  - [R5, charcoal, 24.7, 26.1, -2.23, 1.3, 2, 0.63]
  cylinders:
  - [TrimScrew, silver, 16.7, 9.5, -12.1, 1.8, 0.1]
  - [U1, graphite, 31.39, 22.56, -3.6, 5.4, 2]
  - [U2, graphite, 55.35, 25.03, -3.6, 5.4, 2]
  - [U3, graphite, 23.5, 39.5, -3.6, 5.4, 2]
  - [U4, graphite, 53.72, 38.76, -3.6, 5.4, 2]
  - [U5, graphite, 77.53, 29.85, -3.6, 5.4, 2]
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
| LCD strip · 16 joined | unmatched |
| Host header · 4 bent posts | unmatched |
| Backlight link · LED shunt | unmatched |
| Solder lands · Lamp tails | unmatched |
| LCD links · J1 J2 | unmatched |
| Address links · A0 A1 A2 | unmatched |
| Display · 2004A | unmatched |
| Resin packages · U1 to U5 | unmatched |
| Adapter · MH | unmatched |
| Expander · PCF8574 family candidate | unmatched |
| Indicator · POWER | unmatched |
| Transistor · 8050 | unmatched |
| Trimmer · Blue | unmatched |
| Passives · C and R references | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
