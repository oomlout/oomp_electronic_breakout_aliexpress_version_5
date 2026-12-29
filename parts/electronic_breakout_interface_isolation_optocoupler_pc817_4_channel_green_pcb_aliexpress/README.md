<!-- oomp:readme:start -->
# PC817 four-channel optocoupler isolation module

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 7.62 mm DIP span assumed. Verify on a sample before use.**

PC817 4 Channel

24 projected markers. No verified copper or connector drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/isolation/optocoupler/pc817/4_channel/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007822538373.html)

## Details

[oom.lt/cb60d4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress) · BIP39 **slice allow direct choose** · MD5-6 `CB60D4`

PCB outline · 35.1 × 43.4 mm · Provisional scale · 7.62 mm DIP span assumed<br>
[Part folder](./) · `electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: isolation
taxonomy_5: optocoupler
taxonomy_6: pc817
taxonomy_7: 4_channel
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N028
webpage_aliexpress: https://www.aliexpress.com/item/1005007822538373.html
part_number_aliexpress: '1005007822538373'
sources: {listing: 'https://www.aliexpress.com/item/1005007822538373.html'}
title: PC817 four-channel optocoupler isolation module
description: Green four-channel board with opposite banks of screw terminals, four optocouplers, four indicators
  and four yellow jumpers.
variant: PC817 4 Channel
identity_evidence: Selected PC817 4 Channel instead of default dual. Gallery 3 and 9 match panels 8-10 with
  817 Module, 4 Channel Isolation and four corner holes.
listing_review:
  checked: '2026-12-29'
  item: '1005007822538373'
  store: Aokin Wholesale Store
  selected_variant: PC817 4 Channel
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: [Panel 9 has 817 packages with a pin-one dot and 302 resistor markings. In panel 10 the four
      channels run down the board. Each has a two-way input and a two-way output. Jumper function unverified.,
    'Hidden storefront name resolved from the visible seller information line. Gallery 1 is a family overview.
      Galleries 2, 4-8 and 10 cover different counts or alternatives.']
  conflicts: ['Generic type Voltage Regulator conflicts with optocoupler circuit. Do not transfer dimensions,
      schematic or ratings from other counts or treat 3.6-30 V family claim as verified.']
observed_interface: {reference: 'Panel 10 with 817 Module at top, inputs left, outputs right, read down. Panel
    9 rotated for comparison.', left: IN1 G IN2 G IN3 G IN4 G, right: V1 G V2 G V3 G V4 G, functions: 'Right
    side called OUT1 through OUT4 in panel 10. G marked GND per pair, commoning unknown.'}
open_questions: ['Establish outline, four holes, terminal pitches and offsets, V versus U output legend, jumper
    connections and isolation boundaries. Check each return separately.']
study_review: {checked: '2026-12-29', option: PC817 4 Channel, evidence: 'Aokin Wholesale Store, PC817 4 Channel
    explicitly selected from default dual. All ten gallery tiles, zoom G3 and G9, expanded specs and 17 description
    panels. Saved capture 20261229T163945532952Z. G3 and G9 repeat D8, yellow jumpers, green mask, eight two-way
    blocks. D9 dot, EL over 817 most visible on channel 4. D10 calls outputs OUT1–4. D9 angular glyphs read
    V or U. D1–7 other channel counts. D11 schematic on HY-M154 red cap board, D12–15 eight channels. D16–17
    logistics. No manual or confirmed underside for yellow four. Family description mentions high or low through
    jumper, 3.3–24 drive, 3.3–30 output, 10 mA and below 3 kHz. No exact circuit or verified limits.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005007822538373.html
  option: PC817 4 Channel
  question: Are EL817 dimensions consistent with all four carriers, and can the HY-M154 pin drawing be used?
  sources:
  - {url: 'https://en.everlight.com/wp-content/plugins/ItemRelationship/product_files/pdf/EL817-G.pdf', status: candidate,
    match: 'EL and 817 visible on one DIP, seller title PC817. Package outline and four lands consistent across
      all positions, bin and authenticity unknown.', finding: 'Pages 1 and 7. Standard DIP typical transverse
      7.62 and lead pitch 2.54. Wide option 10.16. Emitter 3 and collector 4, reversed in D11 text.', use: 'Conditional
      scale and conflict check only. Do not inherit an isolation rating, internal circuit or optocoupler output
      order from the family drawing.'}
  next_check: Check four chip markings, pin 1, pitch and actual dimensions. Trace both sides of each channel,
    returns and jumper posts independently with caps off. Check actual separation and electrical limits before
    use. No safety isolation assumed.
breakout_pcb_width: 35.1
breakout_pcb_height: 43.4
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: D10 front with 817 Module uppermost. X right, Y down in mm. D9 rotated 270 clockwise. Hole
  offsets from centre Y up.
photo_metrology:
  provisional: {oomp: electronic_ic_optocoupler_phototransistor_output_optocoupler_dip_4_everlight_el817_b_f,
    pitch_mm: 2.54, dip4_span_mm: 7.62, basis: 'D9 EL 817, four straight DIP packages with visible plated lands
      and dots. Everlight standard DIP and local grid. Cross row span compared to pin pitch on every part.',
    limits: No board dimension for this colour and count. Check actual lead spread and pitch. A 10.16 mm wide
      form would increase dimensions by a third but its aspect does not match. Do not infer ratings or unobserved
      tails.}
  views:
  - image: D9 description-09.jpg 1050 square
    source: Front, 817 Module uppermost after rotation. Optocoupler landing centres in dot order. Screw head
      projections and centres of the two halves of each jumper footprint at its black base. No solder tail claim.
    face: front
    option: PC817 4 Channel
    error_px: 4
    bounds_px: [206, 247, 844, 763]
    straight_on: true
    dip4_groups:
    - [U1.1, U1.2, U1.3, U1.4]
    - [U2.1, U2.2, U2.3, U2.4]
    - [U3.1, U3.2, U3.3, U3.4]
    - [U4.1, U4.2, U4.3, U4.4]
    rotate_cw: 270
    points_px:
      J1.1: [746, 313]
      J1.2: [698, 311]
      J2.1: [621, 308]
      J2.2: [572, 309]
      J3.1: [492, 313]
      J3.2: [443, 315]
      J4.1: [363, 310]
      J4.2: [313, 311]
      J5.1: [744, 685]
      J5.2: [695, 687]
      J6.1: [618, 689]
      J6.2: [568, 689]
      J7.1: [491, 689]
      J7.2: [441, 689]
      J8.1: [362, 686]
      J8.2: [312, 689]
      J9.1: [678, 571]
      J9.2: [678, 607]
      J10.1: [553, 570]
      J10.2: [553, 606]
      J11.1: [429, 572]
      J11.2: [429, 608]
      J12.1: [303, 573]
      J12.2: [303, 609]
      H1: [804, 285]
      H2: [804, 723]
      H3: [242, 725]
      H4: [243, 285]
      U1.1: [748, 400]
      U1.2: [713, 401]
      U1.3: [713, 512]
      U1.4: [748, 512]
      U2.1: [625, 400]
      U2.2: [589, 401]
      U2.3: [589, 512]
      U2.4: [625, 512]
      U3.1: [500, 401]
      U3.2: [465, 401]
      U3.3: [465, 512]
      U3.4: [500, 512]
      U4.1: [375, 401]
      U4.2: [340, 401]
      U4.3: [340, 512]
      U4.4: [375, 512]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2]
      J2:
        axis: y
        points: [J2.1, J2.2]
      J3:
        axis: y
        points: [J3.1, J3.2]
      J4:
        axis: y
        points: [J4.1, J4.2]
      J5:
        axis: y
        points: [J5.1, J5.2]
      J6:
        axis: y
        points: [J6.1, J6.2]
      J7:
        axis: y
        points: [J7.1, J7.2]
      J8:
        axis: y
        points: [J8.1, J8.2]
      J9:
        axis: x
        points: [J9.1, J9.2]
      J10:
        axis: x
        points: [J10.1, J10.2]
      J11:
        axis: x
        points: [J11.1, J11.2]
      J12:
        axis: x
        points: [J12.1, J12.2]
  - image: D10 description-10.jpg 1200 square
    source: Front, 817 Module uppermost after rotation. Optocoupler landing centres in dot order. Screw head
      projections and centres of the two halves of each jumper footprint at its black base. No solder tail claim.
    face: front
    option: PC817 4 Channel
    error_px: 4
    bounds_px: [306, 228, 890, 951]
    straight_on: true
    dip4_groups:
    - [U1.1, U1.2, U1.3, U1.4]
    - [U2.1, U2.2, U2.3, U2.4]
    - [U3.1, U3.2, U3.3, U3.4]
    - [U4.1, U4.2, U4.3, U4.4]
    points_px:
      J1.1: [389, 349]
      J1.2: [389, 404]
      J2.1: [390, 492]
      J2.2: [392, 547]
      J3.1: [391, 636]
      J3.2: [391, 690]
      J4.1: [393, 777]
      J4.2: [395, 832]
      J5.1: [815, 350]
      J5.2: [814, 404]
      J6.1: [812, 489]
      J6.2: [813, 543]
      J7.1: [811, 634]
      J7.2: [814, 689]
      J8.1: [812, 778]
      J8.2: [808, 831]
      J9.1: [680, 413]
      J9.2: [719, 413]
      J10.1: [679, 554]
      J10.2: [718, 554]
      J11.1: [680, 701]
      J11.2: [720, 701]
      J12.1: [680, 844]
      J12.2: [721, 844]
      H1: [349, 270]
      H2: [846, 270]
      H3: [846, 906]
      H4: [349, 906]
      U1.1: [479, 335]
      U1.2: [479, 376]
      U1.3: [607, 376]
      U1.4: [607, 335]
      U2.1: [479, 476]
      U2.2: [479, 517]
      U2.3: [607, 517]
      U2.4: [607, 476]
      U3.1: [479, 618]
      U3.2: [479, 659]
      U3.3: [607, 659]
      U3.4: [607, 618]
      U4.1: [479, 759]
      U4.2: [479, 799]
      U4.3: [607, 799]
      U4.4: [607, 759]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2]
      J2:
        axis: y
        points: [J2.1, J2.2]
      J3:
        axis: y
        points: [J3.1, J3.2]
      J4:
        axis: y
        points: [J4.1, J4.2]
      J5:
        axis: y
        points: [J5.1, J5.2]
      J6:
        axis: y
        points: [J6.1, J6.2]
      J7:
        axis: y
        points: [J7.1, J7.2]
      J8:
        axis: y
        points: [J8.1, J8.2]
      J9:
        axis: x
        points: [J9.1, J9.2]
      J10:
        axis: x
        points: [J10.1, J10.2]
      J11:
        axis: x
        points: [J11.1, J11.2]
      J12:
        axis: x
        points: [J12.1, J12.2]
geometry_evidence: {registration: null, scale: 'D9 conditional on U1 lands 1 and 4 measured 112 px apart. Local
    EL817 machine footprint 7.62 across, 2.54 down. Predicted offsets of remaining lands across four packages
    differ by up to 0.173 mm. 35.106 × 43.407. D10 same test 128 px, max 0.159, outline 34.766 × 43.041. Retain
    clearer D9. Difference up to 1.024 mm on raised screw axes. Perspective, refraction, illustration resizing
    and pitch uncertainty not tolerances. No width from two or eight channel pictures. Assume 1.6 thickness,
    square corners, material unknown.', holes: 'D9 four inner rims about 44–47 px, D10 about 50–52 px, estimate
    3.1 mm. D9 coordinates rounded 0.01 to preserve placement. Plating and clearances unresolved.', terminals: 'D9
    and D10 screw head centres only, display projection. D9 two-way gaps 3.26–3.41, D10 3.16–3.28. Estimate
    with D9. No tail locations. Shunts shown fitted at all four black bases, contact positions inferred from
    two footprint halves. D9 first cap appears at x705 versus base x678 on D9. D10 shows much less lateral shift.
    Reject raised cap as joint reference. D9 pair span about 2.45 and D10 2.32–2.44. No isolation slot inferred.
    Main groups indexed separately.'}
mounting_holes:
- [-14.96, 18.98]
- [14.83, 18.98]
- [14.97, -19.26]
- [-14.96, -19.19]
hole_diameter_mm: 3.1
electronics: {function: 'Four optical signal channels. Return topology, jumper purpose and input polarity unverified.',
  placement_assumption: 'Inputs left, outputs right, channel 1 top. Yellow shunts aligned across board.', matching_notes: 'OOMP
    green two-way 3.5 mm candidate near screw spacing. 2.54 two-post strip near black shunt base span. Pitch,
    shape and drills unresolved. Local EL817 and Sharp PC817 DIP candidates share land pitches. No accepted
    chip grade.', unknowns: 'Check V versus U legend, channel returns, jumper links, current transfer grade,
    switching polarity and isolation. No mains or protective rating inferred.'}
components:
- {item: Screw pair, marking: 'Green, two ways', status: unmatched, quantity: 8}
- {item: Link strip, marking: Two posts, status: unmatched, quantity: 4}
- {item: Jumper cap, marking: Yellow fitted, status: unmatched, quantity: 4}
- {item: Photocoupler, marking: 'EL 817 visible, check all', status: unmatched, quantity: 4}
- {item: Indicator, marking: 'White SMD, polarity unclear', status: unmatched, quantity: 4}
- {item: Resistor, marking: '302 appears on both banks, likely 3 kΩ', status: unmatched, quantity: 8}
interface:
  kind: mixed
  mask: Green
  orientation: 817 Module at top. Input pairs left.
  numbering: Read banks down. Links left to right.
  row_order: Four inputs, four outputs, four links.
  placement: Yellow caps fitted on right.
  mounting_note: Four corner holes. Confirm rims and copper clearance.
  model_note: 24 projected markers. No verified copper or connector drills.
  pinout_note: Check every G and link separately. Isolation and ratings unverified.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection, cross-check D10.
    face: front
    pad1_mm: [4.42, 6.67]
    pitch_mm: 3.26
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [IN1, IG1]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection, cross-check D10.
    face: front
    pad1_mm: [4.19, 15.17]
    pitch_mm: 3.34
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [IN2, IG2]
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection, cross-check D10.
    face: front
    pad1_mm: [4.56, 23.95]
    pitch_mm: 3.33
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [IN3, IG3]
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection, cross-check D10.
    face: front
    pad1_mm: [4.32, 32.73]
    pitch_mm: 3.4
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [IN4, IG4]
    label_edge: left
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection. OUT per D10.
    face: front
    pad1_mm: [29.87, 6.8]
    pitch_mm: 3.34
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [OUT1, OG1]
    label_edge: right
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection. OUT per D10.
    face: front
    pad1_mm: [30.07, 15.38]
    pitch_mm: 3.4
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [OUT2, OG2]
    label_edge: right
  - ref: J7
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection. OUT per D10.
    face: front
    pad1_mm: [30.07, 24.02]
    pitch_mm: 3.4
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [OUT3, OG3]
    label_edge: right
  - ref: J8
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw pair
    location_only: true
    location_basis: D9 screw projection. OUT per D10.
    face: front
    pad1_mm: [29.97, 32.79]
    pitch_mm: 3.41
    marker_mm: 1.55
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [OUT4, OG4]
    label_edge: right
  - ref: J9
    family: contact_row
    id: study_contact_row_2
    inventory_item: Link strip
    location_only: true
    location_basis: Cap fitted, positions at D9 base halves. No jumper net assumed.
    face: front
    pad1_mm: [22.04, 11.29]
    pitch_mm: 2.45
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [L1A, L1B]
    label_edge: top
  - ref: J10
    family: contact_row
    id: study_contact_row_2
    inventory_item: Link strip
    location_only: true
    location_basis: Cap fitted, positions at D9 base halves. No jumper net assumed.
    face: front
    pad1_mm: [21.98, 19.8]
    pitch_mm: 2.45
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [L2A, L2B]
    label_edge: top
  - ref: J11
    family: contact_row
    id: study_contact_row_2
    inventory_item: Link strip
    location_only: true
    location_basis: Cap fitted, positions at D9 base halves. No jumper net assumed.
    face: front
    pad1_mm: [22.11, 28.23]
    pitch_mm: 2.45
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [L3A, L3B]
    label_edge: top
  - ref: J12
    family: contact_row
    id: study_contact_row_2
    inventory_item: Link strip
    location_only: true
    location_basis: Cap fitted, positions at D9 base halves. No jumper net assumed.
    face: front
    pad1_mm: [22.18, 36.81]
    pitch_mm: 2.45
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [L4A, L4B]
    label_edge: top
  pin_descriptions: {IN1: Input 1, IG1: Input 1 return, IN2: Input 2, IG2: Input 2 return, IN3: Input 3, IG3: Input
      3 return, IN4: Input 4, IG4: Input 4 return, OUT1: 'Output 1, V or U', OG1: Output 1 return, OUT2: 'Output
      2, V or U', OG2: Output 2 return, OUT3: 'Output 3, V or U', OG3: Output 3 return, OUT4: 'Output 4, V or
      U', OG4: Output 4 return, L1A: 'Link 1 left, check', L1B: 'Link 1 right, check', L2A: 'Link 2 left, check',
    L2B: 'Link 2 right, check', L3A: 'Link 3 left, check', L3B: 'Link 3 right, check', L4A: 'Link 4 left, check',
    L4B: 'Link 4 right, check'}
  survey:
  - [Inputs, IN1 to IN4]
  - [Outputs, OUT per D10]
  - [Links, Check both posts]
  - [Packages, Check EL vs PC]
  guide_layout: indexed_rows
  single_table: true
  key_wrap: 11
  key_columns: 1
  pin_names: {IG1: G, IG2: G, IG3: G, IG4: G, OG1: G, OG2: G, OG3: G, OG4: G}
  body_rgb: [0.05, 0.43, 0.28]
study_geometry:
  contact_relief_mm: 0.04
  boxes:
  - [Block0, green, 4.42, 8.3, 0, 6.47, 7.31, 8.42]
  - [Mouth0, charcoal, 1.14, 6.67, 1.2, 0.09, 2.75, 3.9]
  - [Clamp0, silver, 1.06, 6.67, 4.14, 0.08, 2.52, 0.82]
  - [Slot0, charcoal, 4.42, 6.67, 8.73, 1.78, 0.3, 0.06]
  - [Mouth1, charcoal, 1.14, 9.93, 1.2, 0.09, 2.75, 3.9]
  - [Clamp1, silver, 1.06, 9.93, 4.14, 0.08, 2.52, 0.82]
  - [Slot1, charcoal, 4.42, 9.93, 8.73, 1.78, 0.3, 0.06]
  - [Block1, green, 4.19, 16.84, 0, 6.47, 7.31, 8.42]
  - [Mouth2, charcoal, 0.91, 15.17, 1.2, 0.09, 2.75, 3.9]
  - [Clamp2, silver, 0.83, 15.17, 4.14, 0.08, 2.52, 0.82]
  - [Slot2, charcoal, 4.19, 15.17, 8.73, 1.78, 0.3, 0.06]
  - [Mouth3, charcoal, 0.91, 18.51, 1.2, 0.09, 2.75, 3.9]
  - [Clamp3, silver, 0.83, 18.51, 4.14, 0.08, 2.52, 0.82]
  - [Slot3, charcoal, 4.19, 18.51, 8.73, 1.78, 0.3, 0.06]
  - [Block2, green, 4.56, 25.61, 0, 6.47, 7.31, 8.42]
  - [Mouth4, charcoal, 1.28, 23.95, 1.2, 0.09, 2.75, 3.9]
  - [Clamp4, silver, 1.2, 23.95, 4.14, 0.08, 2.52, 0.82]
  - [Slot4, charcoal, 4.56, 23.95, 8.73, 1.78, 0.3, 0.06]
  - [Mouth5, charcoal, 1.28, 27.28, 1.2, 0.09, 2.75, 3.9]
  - [Clamp5, silver, 1.2, 27.28, 4.14, 0.08, 2.52, 0.82]
  - [Slot5, charcoal, 4.56, 27.28, 8.73, 1.78, 0.3, 0.06]
  - [Block3, green, 4.32, 34.43, 0, 6.47, 7.31, 8.42]
  - [Mouth6, charcoal, 1.04, 32.73, 1.2, 0.09, 2.75, 3.9]
  - [Clamp6, silver, 0.96, 32.73, 4.14, 0.08, 2.52, 0.82]
  - [Slot6, charcoal, 4.32, 32.73, 8.73, 1.78, 0.3, 0.06]
  - [Mouth7, charcoal, 1.04, 36.13, 1.2, 0.09, 2.75, 3.9]
  - [Clamp7, silver, 0.96, 36.13, 4.14, 0.08, 2.52, 0.82]
  - [Slot7, charcoal, 4.32, 36.13, 8.73, 1.78, 0.3, 0.06]
  - [Block4, green, 29.87, 8.47, 0, 6.47, 7.31, 8.42]
  - [Mouth8, charcoal, 33.15, 6.8, 1.2, 0.09, 2.75, 3.9]
  - [Clamp8, silver, 33.23, 6.8, 4.14, 0.08, 2.52, 0.82]
  - [Slot8, charcoal, 29.87, 6.8, 8.73, 1.78, 0.3, 0.06]
  - [Mouth9, charcoal, 33.15, 10.14, 1.2, 0.09, 2.75, 3.9]
  - [Clamp9, silver, 33.23, 10.14, 4.14, 0.08, 2.52, 0.82]
  - [Slot9, charcoal, 29.87, 10.14, 8.73, 1.78, 0.3, 0.06]
  - [Block5, green, 30.07, 17.08, 0, 6.47, 7.31, 8.42]
  - [Mouth10, charcoal, 33.35, 15.38, 1.2, 0.09, 2.75, 3.9]
  - [Clamp10, silver, 33.43, 15.38, 4.14, 0.08, 2.52, 0.82]
  - [Slot10, charcoal, 30.07, 15.38, 8.73, 1.78, 0.3, 0.06]
  - [Mouth11, charcoal, 33.35, 18.78, 1.2, 0.09, 2.75, 3.9]
  - [Clamp11, silver, 33.43, 18.78, 4.14, 0.08, 2.52, 0.82]
  - [Slot11, charcoal, 30.07, 18.78, 8.73, 1.78, 0.3, 0.06]
  - [Block6, green, 30.07, 25.72, 0, 6.47, 7.31, 8.42]
  - [Mouth12, charcoal, 33.35, 24.02, 1.2, 0.09, 2.75, 3.9]
  - [Clamp12, silver, 33.43, 24.02, 4.14, 0.08, 2.52, 0.82]
  - [Slot12, charcoal, 30.07, 24.02, 8.73, 1.78, 0.3, 0.06]
  - [Mouth13, charcoal, 33.35, 27.42, 1.2, 0.09, 2.75, 3.9]
  - [Clamp13, silver, 33.43, 27.42, 4.14, 0.08, 2.52, 0.82]
  - [Slot13, charcoal, 30.07, 27.42, 8.73, 1.78, 0.3, 0.06]
  - [Block7, green, 29.97, 34.49, 0, 6.47, 7.31, 8.42]
  - [Mouth14, charcoal, 33.25, 32.79, 1.2, 0.09, 2.75, 3.9]
  - [Clamp14, silver, 33.33, 32.79, 4.14, 0.08, 2.52, 0.82]
  - [Slot14, charcoal, 29.97, 32.79, 8.73, 1.78, 0.3, 0.06]
  - [Mouth15, charcoal, 33.25, 36.2, 1.2, 0.09, 2.75, 3.9]
  - [Clamp15, silver, 33.33, 36.2, 4.14, 0.08, 2.52, 0.82]
  - [Slot15, charcoal, 29.97, 36.2, 8.73, 1.78, 0.3, 0.06]
  - [Strip0, charcoal, 23.27, 11.29, 0, 4.92, 2.43, 2.3]
  - [Cap0, yellow, 23.27, 11.29, 2.3, 4.97, 2.49, 5.35]
  - [Spring0, amber, 23.27, 11.29, 7.65, 3.09, 0.84, 0.06]
  - [Post0_0, silver, 22.04, 11.29, 7.71, 0.59, 0.59, 0.16]
  - [Post0_1, silver, 24.49, 11.29, 7.71, 0.59, 0.59, 0.16]
  - [Chip0, charcoal, 14.22, 7.72, 0.61, 6.32, 4.5, 3.6]
  - [Lead0_0, silver, 10.81, 6.53, 0, 1.07, 0.79, 1.2]
  - [Lead0_1, silver, 10.88, 8.91, 0, 1.07, 0.79, 1.2]
  - [Lead0_2, silver, 17.63, 8.91, 0, 1.07, 0.79, 1.2]
  - [Lead0_3, silver, 17.63, 6.53, 0, 1.07, 0.79, 1.2]
  - [Smd0_0, charcoal, 11.54, 11.29, 0, 3.19, 1.6, 0.77]
  - [End0_0_-1, silver, 10.24, 11.29, 0, 0.55, 1.65, 0.81]
  - [End0_0_1, silver, 12.84, 11.29, 0, 0.55, 1.65, 0.81]
  - [Smd0_1, ivory, 16.74, 11.29, 0, 3.19, 1.6, 0.77]
  - [End0_1_-1, silver, 15.44, 11.29, 0, 0.55, 1.65, 0.81]
  - [End0_1_1, silver, 18.04, 11.29, 0, 0.55, 1.65, 0.81]
  - [Smd0_2, charcoal, 23.1, 6.52, 0, 3.19, 1.6, 0.77]
  - [End0_2_-1, silver, 21.8, 6.52, 0, 0.55, 1.65, 0.81]
  - [End0_2_1, silver, 24.4, 6.52, 0, 0.55, 1.65, 0.81]
  - [Strip1, charcoal, 23.21, 19.8, 0, 4.92, 2.43, 2.3]
  - [Cap1, yellow, 23.21, 19.8, 2.3, 4.97, 2.49, 5.35]
  - [Spring1, amber, 23.21, 19.8, 7.65, 3.09, 0.84, 0.06]
  - [Post1_0, silver, 21.98, 19.8, 7.71, 0.59, 0.59, 0.16]
  - [Post1_1, silver, 24.43, 19.8, 7.71, 0.59, 0.59, 0.16]
  - [Chip1, charcoal, 14.22, 16.12, 0.61, 6.32, 4.5, 3.6]
  - [Lead1_0, silver, 10.81, 14.9, 0, 1.07, 0.79, 1.2]
  - [Lead1_1, silver, 10.88, 17.35, 0, 1.07, 0.79, 1.2]
  - [Lead1_2, silver, 17.63, 17.35, 0, 1.07, 0.79, 1.2]
  - [Lead1_3, silver, 17.63, 14.9, 0, 1.07, 0.79, 1.2]
  - [Smd1_0, charcoal, 11.54, 19.8, 0, 3.19, 1.6, 0.77]
  - [End1_0_-1, silver, 10.24, 19.8, 0, 0.55, 1.65, 0.81]
  - [End1_0_1, silver, 12.84, 19.8, 0, 0.55, 1.65, 0.81]
  - [Smd1_1, ivory, 16.74, 19.8, 0, 3.19, 1.6, 0.77]
  - [End1_1_-1, silver, 15.44, 19.8, 0, 0.55, 1.65, 0.81]
  - [End1_1_1, silver, 18.04, 19.8, 0, 0.55, 1.65, 0.81]
  - [Smd1_2, charcoal, 23.1, 14.92, 0, 3.19, 1.6, 0.77]
  - [End1_2_-1, silver, 21.8, 14.92, 0, 0.55, 1.65, 0.81]
  - [End1_2_1, silver, 24.4, 14.92, 0, 0.55, 1.65, 0.81]
  - [Strip2, charcoal, 23.34, 28.23, 0, 4.92, 2.43, 2.3]
  - [Cap2, yellow, 23.34, 28.23, 2.3, 4.97, 2.49, 5.35]
  - [Spring2, amber, 23.34, 28.23, 7.65, 3.09, 0.84, 0.06]
  - [Post2_0, silver, 22.11, 28.23, 7.71, 0.59, 0.59, 0.16]
  - [Post2_1, silver, 24.56, 28.23, 7.71, 0.59, 0.59, 0.16]
  - [Chip2, charcoal, 14.25, 24.59, 0.61, 6.32, 4.5, 3.6]
  - [Lead2_0, silver, 10.88, 23.4, 0, 1.07, 0.79, 1.2]
  - [Lead2_1, silver, 10.88, 25.79, 0, 1.07, 0.79, 1.2]
  - [Lead2_2, silver, 17.63, 25.79, 0, 1.07, 0.79, 1.2]
  - [Lead2_3, silver, 17.63, 23.4, 0, 1.07, 0.79, 1.2]
  - [Smd2_0, charcoal, 11.54, 28.23, 0, 3.19, 1.6, 0.77]
  - [End2_0_-1, silver, 10.24, 28.23, 0, 0.55, 1.65, 0.81]
  - [End2_0_1, silver, 12.84, 28.23, 0, 0.55, 1.65, 0.81]
  - [Smd2_1, ivory, 16.74, 28.23, 0, 3.19, 1.6, 0.77]
  - [End2_1_-1, silver, 15.44, 28.23, 0, 0.55, 1.65, 0.81]
  - [End2_1_1, silver, 18.04, 28.23, 0, 0.55, 1.65, 0.81]
  - [Smd2_2, charcoal, 23.1, 23.39, 0, 3.19, 1.6, 0.77]
  - [End2_2_-1, silver, 21.8, 23.39, 0, 0.55, 1.65, 0.81]
  - [End2_2_1, silver, 24.4, 23.39, 0, 0.55, 1.65, 0.81]
  - [Strip3, charcoal, 23.41, 36.81, 0, 4.92, 2.43, 2.3]
  - [Cap3, yellow, 23.41, 36.81, 2.3, 4.97, 2.49, 5.35]
  - [Spring3, amber, 23.41, 36.81, 7.65, 3.09, 0.84, 0.06]
  - [Post3_0, silver, 22.18, 36.81, 7.71, 0.59, 0.59, 0.16]
  - [Post3_1, silver, 24.63, 36.81, 7.71, 0.59, 0.59, 0.16]
  - [Chip3, charcoal, 14.25, 33.1, 0.61, 6.32, 4.5, 3.6]
  - [Lead3_0, silver, 10.88, 31.91, 0, 1.07, 0.79, 1.2]
  - [Lead3_1, silver, 10.88, 34.29, 0, 1.07, 0.79, 1.2]
  - [Lead3_2, silver, 17.63, 34.29, 0, 1.07, 0.79, 1.2]
  - [Lead3_3, silver, 17.63, 31.91, 0, 1.07, 0.79, 1.2]
  - [Smd3_0, charcoal, 11.54, 36.81, 0, 3.19, 1.6, 0.77]
  - [End3_0_-1, silver, 10.24, 36.81, 0, 0.55, 1.65, 0.81]
  - [End3_0_1, silver, 12.84, 36.81, 0, 0.55, 1.65, 0.81]
  - [Smd3_1, ivory, 16.74, 36.81, 0, 3.19, 1.6, 0.77]
  - [End3_1_-1, silver, 15.44, 36.81, 0, 0.55, 1.65, 0.81]
  - [End3_1_1, silver, 18.04, 36.81, 0, 0.55, 1.65, 0.81]
  - [Smd3_2, charcoal, 23.1, 31.9, 0, 3.19, 1.6, 0.77]
  - [End3_2_-1, silver, 21.8, 31.9, 0, 0.55, 1.65, 0.81]
  - [End3_2_1, silver, 24.4, 31.9, 0, 0.55, 1.65, 0.81]
  cylinders:
  - [Recess0, charcoal, 4.42, 6.67, 8.42, 1.39, 0.11]
  - [Bolt0, silver, 4.42, 6.67, 8.53, 1.17, 0.2]
  - [Recess1, charcoal, 4.42, 9.93, 8.42, 1.39, 0.11]
  - [Bolt1, silver, 4.42, 9.93, 8.53, 1.17, 0.2]
  - [Recess2, charcoal, 4.19, 15.17, 8.42, 1.39, 0.11]
  - [Bolt2, silver, 4.19, 15.17, 8.53, 1.17, 0.2]
  - [Recess3, charcoal, 4.19, 18.51, 8.42, 1.39, 0.11]
  - [Bolt3, silver, 4.19, 18.51, 8.53, 1.17, 0.2]
  - [Recess4, charcoal, 4.56, 23.95, 8.42, 1.39, 0.11]
  - [Bolt4, silver, 4.56, 23.95, 8.53, 1.17, 0.2]
  - [Recess5, charcoal, 4.56, 27.28, 8.42, 1.39, 0.11]
  - [Bolt5, silver, 4.56, 27.28, 8.53, 1.17, 0.2]
  - [Recess6, charcoal, 4.32, 32.73, 8.42, 1.39, 0.11]
  - [Bolt6, silver, 4.32, 32.73, 8.53, 1.17, 0.2]
  - [Recess7, charcoal, 4.32, 36.13, 8.42, 1.39, 0.11]
  - [Bolt7, silver, 4.32, 36.13, 8.53, 1.17, 0.2]
  - [Recess8, charcoal, 29.87, 6.8, 8.42, 1.39, 0.11]
  - [Bolt8, silver, 29.87, 6.8, 8.53, 1.17, 0.2]
  - [Recess9, charcoal, 29.87, 10.14, 8.42, 1.39, 0.11]
  - [Bolt9, silver, 29.87, 10.14, 8.53, 1.17, 0.2]
  - [Recess10, charcoal, 30.07, 15.38, 8.42, 1.39, 0.11]
  - [Bolt10, silver, 30.07, 15.38, 8.53, 1.17, 0.2]
  - [Recess11, charcoal, 30.07, 18.78, 8.42, 1.39, 0.11]
  - [Bolt11, silver, 30.07, 18.78, 8.53, 1.17, 0.2]
  - [Recess12, charcoal, 30.07, 24.02, 8.42, 1.39, 0.11]
  - [Bolt12, silver, 30.07, 24.02, 8.53, 1.17, 0.2]
  - [Recess13, charcoal, 30.07, 27.42, 8.42, 1.39, 0.11]
  - [Bolt13, silver, 30.07, 27.42, 8.53, 1.17, 0.2]
  - [Recess14, charcoal, 29.97, 32.79, 8.42, 1.39, 0.11]
  - [Bolt14, silver, 29.97, 32.79, 8.53, 1.17, 0.2]
  - [Recess15, charcoal, 29.97, 36.2, 8.42, 1.39, 0.11]
  - [Bolt15, silver, 29.97, 36.2, 8.53, 1.17, 0.2]
  - [Dot0, graphite, 11.96, 6.26, 4.21, 0.46, 0.05]
  - [Dot1, graphite, 11.96, 14.66, 4.21, 0.46, 0.05]
  - [Dot2, graphite, 11.99, 23.13, 4.21, 0.46, 0.05]
  - [Dot3, graphite, 11.99, 31.64, 4.21, 0.46, 0.05]
  basis: D8 and D9 approximate access geometry. Packages follow D9 lands and standard DIP candidate shape. Four
    shunts fitted as observed. Terminals with illustrative apertures, clamp edges and screw discs. Heights and
    hidden tails unknown, underside omitted. Marker size and relief illustrative. No certified isolation distances.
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
| Screw pair · Green, two ways | unmatched |
| Link strip · Two posts | unmatched |
| Jumper cap · Yellow fitted | unmatched |
| Photocoupler · EL 817 visible, check all | unmatched |
| Indicator · White SMD, polarity unclear | unmatched |
| Resistor · 302 appears on both banks, likely 3 kΩ | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
