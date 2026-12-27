<!-- oomp:readme:start -->
# PCA9685 16-channel servo driver, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue 16-channel board from selected 1 PCS option.

74 estimated positions only. No lead drills, copper, mating bodies or wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/servo/controller/pca9685/pwm/16_channel/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010267049791.html)

## Details

[oom.lt/2f72dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress) · BIP39 **control notice leisure behind** · MD5-6 `2F72DD`

PCB outline · 62.18 × 25.17 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: servo
taxonomy_6: controller
taxonomy_7: pca9685
taxonomy_8: pwm
taxonomy_9: 16_channel
taxonomy_10: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 32
webpage_aliexpress: https://www.aliexpress.com/item/1005010267049791.html
part_number_aliexpress: '1005010267049791'
sources:
  listing: https://www.aliexpress.com/item/1005010267049791.html
title: PCA9685 16-channel servo driver, blue PCB
description: I2C PWM controller with sixteen three-pin servo connections, logic header
  and two-position servo power terminal.
variant: Blue 16-channel board from selected 1 PCS option.
identity_evidence: Selected 1 PCS image shows blue PCA9685-marked board with 16 grouped
  servo headers and a green two-screw terminal.
breakout_pcb_width: 62.18
breakout_pcb_height: 25.17
geometry_evidence:
  note: Seller gallery dimension diagram labels 62.18 mm along the servo header bank and 25.17 mm across it. Verify PCB outline and connector overhang on hardware.
  calibration: >-
    In gallery 5 fit the four straight portions of the rear outline. Start at the rightmost virtual
    corner and follow the terminal edge down to the left. Reflect X once to put the bent header at left.
    Seller states 0.1 inch pitch within each servo bank. J4 first to fourth tails span 7.65 mm
    against 7.62 mm expected. Allow 0.65 mm for two 3 px endpoint readings at about 0.12 mm per pixel.
    End rows measure 13.04 and 13.11 mm over five intervals against the stated nominal 12.70 mm.
    Use mean observed spacing within each row. Never extend the pitch across the unequal bank gaps.
  registration: >-
    Both panels share a photo frame. Match four mounting centres H1 to H4 clockwise from the terminal
    edge at the header end. Hold out all six contacts at the open end, never the holes used to fit the map.
    Maximum discrepancy 0.204 mm against a 0.5 mm allowance for centre selection on both images.
    The check tests local alignment, not absolute dimensions. Estimated reading allowances 1.16 mm
    rear and 2.08 mm front exclude optical distortion, control fit error and unknown seller tolerances.
  contacts: >-
    Gallery 4 corroborates the four groups of twelve solder joints, angled header tails and two terminal joints.
    The other two large joints near the end belong to the capacitor position. The paired front panel resolves
    six side-by-side split lands at the upper right. Each has two silver areas separated by a darker gap.
    Use independent E and I labels for edge and inner halves in left to right order. Check actual bit order.
    The open end row on the front, servo edge rows and outer link halves are within reading uncertainty of the outline.
    No edge clearance, drill fit or solder bridge dimensions can be certified.
  mounting: >-
    The four circular apertures have inner horizontal spans around 27 to 28 px in the rear panel,
    about 3.2 to 3.4 mm. Model 3.3 mm provisionally. The front annular outlines are larger.
    Use centres rounded to 0.1 mm before origin conversion. Edge margins around 1 mm need measurement.
    Four short rounded transitions appear within about 2 mm of the edge intersections. Illustrate
    2 mm arcs explicitly in the outline. Confirm actual radii, 1.6 mm illustrative thickness and unknown material.
listing_review:
  checked: '2026-12-22'
  item: '1005010267049791'
  store: HongWeiWei Store
  selected_variant: 1 PCS
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Gallery shows blue PCB, four mounting holes, 16 servo connector positions in four
    groups, input header, green two-screw terminal and electrolytic capacitor.
  - Dimensioned gallery photo labels 62.18 by 25.17 mm; verify on the exact PCB.
  - Seller describes I2C, 12-bit PWM, separate logic and servo supplies and address
    selection pads.
  conflicts:
  - Seller gives inconsistent I2C address descriptions; confirm address range and
    physical address straps.
open_questions:
- Measure PCB outline, hole centres, terminal and capacitor envelope, header heights
  and plug clearances.
- Verify connector pin order, servo supply distribution, polarity and actual driver
  marking.
- Confirm address selection and voltage limits on the selected board.
earlier_study_review:
  checked: '2026-12-23'
  option: 1 PCS
  evidence:
  - Selected 1 PCS gallery shows blue board, four grouped banks of 3-by-4 fitted servo
    contacts, power terminal, capacitor, one fitted end row and exposed contacts at
    the other end.
  - Enlarged front photo labels servo rows PWM, V+ and GND; seller claims separate
    logic 3–5 V and servo supply up to 6 V. Seller image labels board 62.18 x 25.17
    mm.
  - Six address selection positions are mentioned by seller; description gives inconsistent
    address claims, including 0x60–0x80 and default 0x40.
  - Angled photos and bodies obscure exact host/end signal mapping, all bank pin centers,
    address pad construction and screw-terminal polarity. Three-row four-column fitted
    banks and large pin count need suitable source-driven multi-row generation and
    guide validation.
  blocker: Obtain a straight-on fully legible image or measured board including every
    bank, end row, terminal and address contact; verify channel ordering, contact
    geometry and continuity. Add and test an accurate multi-row bank representation
    and guide before building.

metrology_retry_2026_12_23:
  source: Exact selected 1 PCS listing, expanded seller description and gallery reverse.
  observations:
  - Seller description explicitly describes 0.1 inch servo header spacing and six address solder jumpers; these are seller claims for this board.
  - Enlarged oblique reverse shows grouped servo solder tails and an end contact row. The previously recorded 62.18 by 25.17 mm image is also oblique.
  limits: Rounded or obscured corners and unresolved end and address contacts do not support a checked full-plane fit or complete interface positions. Do not infer hidden contacts or continuity.
  needed: A calibrated perpendicular front and rear image or sample measurements of all end and address positions, board corners and mounting holes.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1 PCS
    images: 'Exact configured listing, enlarged rear gallery photograph and description dimension drawing.'
    observations: 'Seller gives 62.18 x 25.17 mm and describes 0.1 inch servo pitch. Rear image exposes grouped solder pads, two end rows and mounting holes; pins obscure much of one long PCB edge, and rounded ends limit edge intersections.'
    limits: 'The oblique view does not provide a trustworthy independently checked board-plane fit plus unambiguous centres for both end headers and all address links. No fitted coordinates accepted.'
    needed: 'Orthogonal front and rear measurements with visible board edges, multiple same-bank 2.54 mm intervals, end-header centres and address-bridge centres.'
  - checked: '2026-12-26'
    option: 1 PCS
    images: Gallery 4 enlarged rear and gallery 5 paired faces. Dimensions read on screen in gallery 3. Local capture partial.
    observations: Paired view shows four bores, three rows of four joints in each of four servo banks, both six-way ends, two terminal joints and two sets of six distinct jumper halves.
    limits: No copper sizes, plating, finished drill sizes or actual clearances confirmed. Ignore projecting leads and raised post tips.
    needed: Check bare size, rounded corners, edge webs, voltage, polarity, address bits, connector pitches and wiring on a sample.
study_review:
  checked: '2026-12-26'
  option: 1 PCS
  evidence:
  - HongWeiWei Store. Selected and zoomed 1 PCS and confirmed again after reload. Gallery 1 shows a montage. Gallery 2 and 6 show the single board. Gallery 7 to 9 show quantities 2, 10 and 6.
  - Gallery 3 marks 62.18 mm along the servo banks and 25.17 mm across. The projecting right-angle posts are outside these dimensions. Gallery 4 shows rear solder tails. Gallery 5 contains both faces with the same layout.
  - Blue board shows HW-170, PCA9685, 16 x 12-bit, POWER, PWM, V+, GND, I2C Address and Open=0/Closed=1. Each end reads GND, OE, SCL, SDA, VCC and V+ from the terminal edge. Servo positions run from 0 at the fitted header end to 15 at the open end.
  - Specifications say Drive IC and SMD. Seller panels 1 and 4 repeat the dimension view. Panel 2 gives the address diagram. Panels 3, 5 and 6 show component, reverse and paired views. No manual seen.
  - The diagram and text give a 0x40 default, while other text says 0x60 to 0x80. Seller claims 3 to 5 V logic, maximum 6 V servo power, 220 ohm output resistors and reverse protection. Rear text appears to state 3 to 5 V logic, 6 V max V+ and 40 to 1000 Hz. Seller text also mentions 1.6 kHz.
  uncertainty: Verify bus address, link order, rating conflicts, polarity, actual parts and isolation on hardware. No internal wiring inferred.
photo_metrology:
  views:
  - image: &rear_photo Gallery 5 rear panel in original 800 x 800 px image
    option: 1 PCS
    source: Seller dimension arrows in gallery 3 and 0.1 inch servo pitch over three intervals within the first bank.
    face: rear
    error_px: 3
    plane:
      mm: [[0,0],[62.18,0],[62.18,25.17],[0,25.17]]
      edge_samples_px:
        top: [[726,385],[690,420],[618,491],[547,560],[475,630],[438,665]]
        right: [[376,693],[349,665],[322,637],[295,609],[268,580]]
        bottom: [[298,519],[333,485],[439,383],[475,350],[545,281],[581,248]]
        left: [[643,220],[671,245],[699,271],[727,297],[755,323]]
      check_span_px: [[326,559],[373,514]]
      check_span_mm: 7.62
      max_error_mm: 0.65
    points_px:
      H1: [392,676]
      H2: [738,341]
      H3: [624,235]
      H4: [283,562]
      J1.1: [367,666]
      J1.2: [352,650]
      J1.3: [337,635]
      J1.4: [323,620]
      J1.5: [308,605]
      J1.6: [294,590]
      J2.1: [727,316]
      J2.2: [711,302]
      J2.3: [696,288]
      J2.4: [681,274]
      J2.5: [666,260]
      J2.6: [651,245]
      J3.1: [551,515]
      J3.2: [573,495]
      J4.1: [326,559]
      J4.2: [341,544]
      J4.3: [357,529]
      J4.4: [373,514]
      J5.1: [311,544]
      J5.2: [327,529]
      J5.3: [342,514]
      J5.4: [358,499]
      J6.1: [297,529]
      J6.2: [313,515]
      J6.3: [329,499]
      J6.4: [344,485]
      J7.1: [404,483]
      J7.2: [420,469]
      J7.3: [435,454]
      J7.4: [451,439]
      J8.1: [390,469]
      J8.2: [405,454]
      J8.3: [421,439]
      J8.4: [436,424]
      J9.1: [375,455]
      J9.2: [391,440]
      J9.3: [406,425]
      J9.4: [422,411]
      J10.1: [497,394]
      J10.2: [513,379]
      J10.3: [528,364]
      J10.4: [544,349]
      J11.1: [482,380]
      J11.2: [499,365]
      J11.3: [514,350]
      J11.4: [529,336]
      J12.1: [468,365]
      J12.2: [484,351]
      J12.3: [499,336]
      J12.4: [515,321]
      J13.1: [574,319]
      J13.2: [590,305]
      J13.3: [605,290]
      J13.4: [620,275]
      J14.1: [559,306]
      J14.2: [575,290]
      J14.3: [590,276]
      J14.4: [605,261]
      J15.1: [545,291]
      J15.2: [561,277]
      J15.3: [576,263]
      J15.4: [591,247]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6]}
      J2: {axis: y, points: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6]}
      J3: {axis: x, points: [J3.1,J3.2]}
      J4: {axis: x, points: [J4.1,J4.2,J4.3,J4.4]}
      J5: {axis: x, points: [J5.1,J5.2,J5.3,J5.4]}
      J6: {axis: x, points: [J6.1,J6.2,J6.3,J6.4]}
      J7: {axis: x, points: [J7.1,J7.2,J7.3,J7.4]}
      J8: {axis: x, points: [J8.1,J8.2,J8.3,J8.4]}
      J9: {axis: x, points: [J9.1,J9.2,J9.3,J9.4]}
      J10: {axis: x, points: [J10.1,J10.2,J10.3,J10.4]}
      J11: {axis: x, points: [J11.1,J11.2,J11.3,J11.4]}
      J12: {axis: x, points: [J12.1,J12.2,J12.3,J12.4]}
      J13: {axis: x, points: [J13.1,J13.2,J13.3,J13.4]}
      J14: {axis: x, points: [J14.1,J14.2,J14.3,J14.4]}
      J15: {axis: x, points: [J15.1,J15.2,J15.3,J15.4]}
  - image: Gallery 5 front panel in original 800 x 800 px image
    option: 1 PCS
    source: Four bore centres from rear alignment. Hold out the complete exposed six-way row on both faces.
    face: front
    error_px: 2
    registration:
      rear: *rear_photo
      controls: [H1,H2,H3,H4]
      checks: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6]
      max_error_mm: 0.5
    points_px:
      H1: [109,412]
      H2: [441,89]
      H3: [551,200]
      H4: [221,522]
      J2.1: [465,99]
      J2.2: [480,114]
      J2.3: [495,129]
      J2.4: [510,143]
      J2.5: [524,158]
      J2.6: [539,173]
      J16.1: [324,183]
      J16.2: [339,169]
      J16.3: [354,154]
      J16.4: [369,139]
      J16.5: [384,125]
      J16.6: [399,110]
      J17.1: [333,192]
      J17.2: [348,178]
      J17.3: [363,163]
      J17.4: [378,149]
      J17.5: [393,134]
      J17.6: [408,120]
    rows:
      J2: {axis: y, points: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6]}
      J16: {axis: x, points: [J16.1,J16.2,J16.3,J16.4,J16.5,J16.6]}
      J17: {axis: x, points: [J17.1,J17.2,J17.3,J17.4,J17.5,J17.6]}
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer:
  - [2,0]
  - [60.18,0]
  - {via: [61.594214,0.585786], to: [62.18,2]}
  - [62.18,23.17]
  - {via: [61.594214,24.584214], to: [60.18,25.17]}
  - [2,25.17]
  - {via: [0.585786,24.584214], to: [0,23.17]}
  - [0,2]
  - {via: [0.585786,0.585786], to: [2,0]}
hole_diameter_mm: 3.3
mounting_holes: [[-28.39,9.585],[28.11,9.685],[28.11,-9.915],[-28.29,-9.915]]
coordinate_system: Component face, terminal on top. Contacts from top left in mm with Y down. Bores relative to centre with Y up.
electronics:
  function: Sixteen advertised PWM channels with a separate servo supply and six address links.
  placement_assumption: Terminal edge up. Bent header projects left, exposed row on right. Address links above the right two banks.
  matching_notes: >-
    The local electronic_connector_header_2_54_mm_pitch_through_hole_6_pin and
    electronic_connector_header_2_54_mm_pitch_through_hole_4_pin include straight models and footprints.
    Neither establishes a bent six-way, open plated row or 3 by 4 multicolour assembly. No matching triple bank found.
    electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_green_4ucon_technology_19696
    has a two-pad footprint and symbol but no installed model. The estimated 3.49 mm terminal spacing cannot
    establish this part or its drill and clamp orientation. No accepted matches or copper patterns.
  unknowns: Confirm IC, address bits, servo numbering, OE polarity, voltage domains, terminal polarity and actual current limits.
components:
- {item: Angled header, quantity: 1, marking: Six bent pins, status: unmatched}
- {item: Open end row, quantity: 1, marking: Six plated positions, status: unmatched}
- {item: Power terminal, quantity: 1, marking: Green two-way, status: unmatched}
- {item: Servo banks, quantity: 4, marking: Yellow red and black rows of four, status: unmatched}
- {item: Address links, quantity: 6, marking: I2C Address and paired silver lands, status: unmatched}
- {item: PWM controller, quantity: 1, marking: PCA9685 on board, status: unmatched}
- {item: Electrolytic capacitor, quantity: 1, marking: Black sleeve by header, status: unmatched}
- {item: Power indicator, quantity: 1, marking: POWER, status: unmatched}
- {item: Surface mount passives, marking: Rows by address links and PWM outputs, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  guide_layout: indexed_rows
  orientation: Terminal up. Angled header left. Servo banks below.
  numbering: End rows top to bottom. Other rows left to right.
  row_order: Ends, terminal, four banks in order from signal to ground, then both halves of six address links.
  placement: Solder locations and open end from rear. Link halves from registered front.
  mounting_note: Estimated bores and rounded ends. Check fit on hardware.
  model_note: 74 estimated positions only. No lead drills, copper, mating bodies or wiring.
  pinout_note: Check polarity and address bits. Link numbers are local. Repeated legends do not establish continuity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Angled header
    location_only: true
    location_basis: Six solder joints behind bent pins.
    pad1_mm: [1.4,6]
    pitch_mm: 2.61
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads: [1,2,3,4,5,6]
    signals: [L_GND,L_OE,L_SCL,L_SDA,L_VCC,L_VP]
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Open end row
    location_only: true
    location_basis: Six open contacts observed on both faces.
    pad1_mm: [60.5,6]
    pitch_mm: 2.62
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads: [1,2,3,4,5,6]
    signals: [R_GND,R_OE,R_SCL,R_SDA,R_VCC,R_VP]
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Power terminal
    location_only: true
    location_basis: Two rear joints beside the power legend.
    pad1_mm: [29,3.5]
    pitch_mm: 3.49
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2]
    signals: [T_VP,T_GND]
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 1, inner row of four rear tails.
    pad1_mm: [6.6,19.1]
    pitch_mm: 2.55
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [P0,P1,P2,P3]
  - ref: J5
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 1, middle row of four rear tails.
    pad1_mm: [6.6,21.7]
    pitch_mm: 2.56
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [V0,V1,V2,V3]
  - ref: J6
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 1, edge row of four rear tails.
    pad1_mm: [6.6,24.3]
    pitch_mm: 2.53
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [G0,G1,G2,G3]
  - ref: J7
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 2, inner row of four rear tails.
    pad1_mm: [19.5,19.1]
    pitch_mm: 2.54
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [P4,P5,P6,P7]
  - ref: J8
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 2, middle row of four rear tails.
    pad1_mm: [19.5,21.7]
    pitch_mm: 2.55
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [V4,V5,V6,V7]
  - ref: J9
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 2, edge row of four rear tails.
    pad1_mm: [19.4,24.2]
    pitch_mm: 2.56
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [G4,G5,G6,G7]
  - ref: J10
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 3, inner row of four rear tails.
    pad1_mm: [34.8,19.1]
    pitch_mm: 2.6
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [P8,P9,P10,P11]
  - ref: J11
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 3, middle row of four rear tails.
    pad1_mm: [34.7,21.7]
    pitch_mm: 2.57
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [V8,V9,V10,V11]
  - ref: J12
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 3, edge row of four rear tails.
    pad1_mm: [34.8,24.3]
    pitch_mm: 2.58
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [G8,G9,G10,G11]
  - ref: J13
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 4, inner row of four rear tails.
    pad1_mm: [47.6,19.1]
    pitch_mm: 2.56
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [P12,P13,P14,P15]
  - ref: J14
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 4, middle row of four rear tails.
    pad1_mm: [47.5,21.7]
    pitch_mm: 2.6
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [V12,V13,V14,V15]
  - ref: J15
    family: contact_row
    id: study_contact_row_4
    inventory_item: Servo banks
    location_only: true
    location_basis: Bank 4, edge row of four rear tails.
    pad1_mm: [47.7,24.3]
    pitch_mm: 2.57
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4]
    signals: [G12,G13,G14,G15]
  - ref: J16
    family: contact_row
    id: study_contact_row_6
    inventory_item: Address links
    location_only: true
    location_basis: Outer silver halves by top edge.
    pad1_mm: [40.9,1.2]
    pitch_mm: 2.56
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6]
    signals: [E1,E2,E3,E4,E5,E6]
  - ref: J17
    family: contact_row
    id: study_contact_row_6
    inventory_item: Address links
    location_only: true
    location_basis: Inner silver halves by resistor row.
    pad1_mm: [40.9,2.8]
    pitch_mm: 2.55
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6]
    signals: [I1,I2,I3,I4,I5,I6]
  pin_names:
    L_GND: GND
    L_OE: OE
    L_SCL: SCL
    L_SDA: SDA
    L_VCC: VCC
    L_VP: V+
    R_GND: GND
    R_OE: OE
    R_SCL: SCL
    R_SDA: SDA
    R_VCC: VCC
    R_VP: V+
    T_VP: V+
    T_GND: GND
    P0: PWM
    P1: PWM
    P2: PWM
    P3: PWM
    V0: V+
    V1: V+
    V2: V+
    V3: V+
    G0: GND
    G1: GND
    G2: GND
    G3: GND
    P4: PWM
    P5: PWM
    P6: PWM
    P7: PWM
    V4: V+
    V5: V+
    V6: V+
    V7: V+
    G4: GND
    G5: GND
    G6: GND
    G7: GND
    P8: PWM
    P9: PWM
    P10: PWM
    P11: PWM
    V8: V+
    V9: V+
    V10: V+
    V11: V+
    G8: GND
    G9: GND
    G10: GND
    G11: GND
    P12: PWM
    P13: PWM
    P14: PWM
    P15: PWM
    V12: V+
    V13: V+
    V14: V+
    V15: V+
    G12: GND
    G13: GND
    G14: GND
    G15: GND
  pin_descriptions:
    L_GND: Left ground
    L_OE: Left output enable
    L_SCL: Left I2C clock
    L_SDA: Left I2C data
    L_VCC: Left logic supply
    L_VP: Left servo supply
    R_GND: Right ground
    R_OE: Right output enable
    R_SCL: Right I2C clock
    R_SDA: Right I2C data
    R_VCC: Right logic supply
    R_VP: Right servo supply
    T_VP: Terminal supply
    T_GND: Terminal ground
    P0: Ch 0 signal
    P1: Ch 1 signal
    P2: Ch 2 signal
    P3: Ch 3 signal
    V0: Ch 0 servo supply
    V1: Ch 1 servo supply
    V2: Ch 2 servo supply
    V3: Ch 3 servo supply
    G0: Ch 0 ground
    G1: Ch 1 ground
    G2: Ch 2 ground
    G3: Ch 3 ground
    P4: Ch 4 signal
    P5: Ch 5 signal
    P6: Ch 6 signal
    P7: Ch 7 signal
    V4: Ch 4 servo supply
    V5: Ch 5 servo supply
    V6: Ch 6 servo supply
    V7: Ch 7 servo supply
    G4: Ch 4 ground
    G5: Ch 5 ground
    G6: Ch 6 ground
    G7: Ch 7 ground
    P8: Ch 8 signal
    P9: Ch 9 signal
    P10: Ch 10 signal
    P11: Ch 11 signal
    V8: Ch 8 servo supply
    V9: Ch 9 servo supply
    V10: Ch 10 servo supply
    V11: Ch 11 servo supply
    G8: Ch 8 ground
    G9: Ch 9 ground
    G10: Ch 10 ground
    G11: Ch 11 ground
    P12: Ch 12 signal
    P13: Ch 13 signal
    P14: Ch 14 signal
    P15: Ch 15 signal
    V12: Ch 12 servo supply
    V13: Ch 13 servo supply
    V14: Ch 14 servo supply
    V15: Ch 15 servo supply
    G12: Ch 12 ground
    G13: Ch 13 ground
    G14: Ch 14 ground
    G15: Ch 15 ground
    E1: Link 1 edge half
    E2: Link 2 edge half
    E3: Link 3 edge half
    E4: Link 4 edge half
    E5: Link 5 edge half
    E6: Link 6 edge half
    I1: Link 1 inner half
    I2: Link 2 inner half
    I3: Link 3 inner half
    I4: Link 4 inner half
    I5: Link 5 inner half
    I6: Link 6 inner half
  survey:
  - [Ends, Angled left and open right]
  - [Channels, Four banks of four]
  - [Links, Check all six bit positions]
  - [Model, 74 estimated positions]
study_geometry:
  contact_relief_mm: 0.04
  basis: Illustrative 0.7 mm markers raised 0.04 mm. No copper, land shapes, contact drills, fitted components or physical clearance claims.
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
| Angled header · Six bent pins | unmatched |
| Open end row · Six plated positions | unmatched |
| Power terminal · Green two-way | unmatched |
| Servo banks · Yellow red and black rows of four | unmatched |
| Address links · I2C Address and paired silver lands | unmatched |
| PWM controller · PCA9685 on board | unmatched |
| Electrolytic capacitor · Black sleeve by header | unmatched |
| Power indicator · POWER | unmatched |
| Surface mount passives · Rows by address links and PWM outputs | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
