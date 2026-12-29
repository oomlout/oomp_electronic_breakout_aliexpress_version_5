<!-- oomp:readme:start -->
# LM317 adjustable regulator with heatsink

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs

Seven solder locations only. Drills, heat and clearance unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/voltage_regulator/linear/lm317/adjustable/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013158374651.html)

## Details

[oom.lt/856025](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_voltage_regulator_linear_lm317_adjustable_green_pcb_aliexpress) · BIP39 **lyrics abuse elite dismiss** · MD5-6 `856025`

PCB outline · 61.5 × 36 mm<br>
[Part folder](./) · `electronic_breakout_power_voltage_regulator_linear_lm317_adjustable_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: voltage_regulator
taxonomy_5: linear
taxonomy_6: lm317
taxonomy_7: adjustable
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N027
webpage_aliexpress: https://www.aliexpress.com/item/1005013158374651.html
part_number_aliexpress: '1005013158374651'
sources: {listing: 'https://www.aliexpress.com/item/1005013158374651.html'}
title: LM317 adjustable regulator with heatsink
description: Green regulator assembly with a finned heatsink, rotary control, two screw terminal pairs and three-pin
  meter port.
variant: 1pcs
identity_evidence: Selected 1pcs. Galleries 1-5 and panels 2-4 show the same finned board, LM317 silkscreen,
  two offset holes, output JX02 and input JX01.
listing_review:
  checked: '2026-12-29'
  item: '1005013158374651'
  store: Shop1105813336 Store
  selected_variant: 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations: ['Gallery 1 capacitor reads 2200 uF 50 V. Panel 3 shows 7809, RL207, LED, Q1, SKU:0115 and a
      bridge identified by seller as 3 A. Main regulator face hidden. Panel 6 describes protection against loss
      of potentiometer wiper contact.', 'Seller claims 1.25-37 V DC output and 3-40 V input. Panel 8 states
      5 mA to 1.5 A recommended, 2.2 A maximum and 3-40 V differential. Do not treat as tested limits.']
  conflicts: [Panel 6 assembled size is 62 x 38 x 30 mm excluding handle. PCB arrows in gallery 2 give 61.5
      x 36 mm. Panel 7 mentions both LM317 and LM117.]
breakout_pcb_width: 61.5
breakout_pcb_height: 36
geometry_evidence: {registration: 'Gallery 2 and panel 2 PCB edge arrows, component side knob at top with heatsink
    below. Two bores confirmed on reverse panel 4. Assembly envelope is separate. Tolerance unknown.', scale: 'G2
    arrows and G4 four bare corners. G6 62 × 38 × 30 assembled excluding handle distinct. G4 held out 7809 end
    pins project 5.123 versus 5.08 candidate, 0.55 mm threshold for three-pixel centre estimates. Other regulator
    5.135 mm. JX02 interval 5.186 and JX01 5.205. Meter span 5.088, individual X gaps 2.643 and 2.441. Regularize
    each row at measured mean, retain unknown drills. Square corners and assumed 1.6 thickness. No board material
    or tolerance confirmed.', holes: 'G4 H1 at 458,377 H2 at 125,349 project to 22.81,14.02 and 49.38,31.69.
    Approximate rim spans H1 x443–476 y365–390 H2 x109–141 y336–362. Estimated 2.88–3.14 mm. G3 component side
    under light perspective x118–663 y325–647 shows H1 324,450 H2 558,606 corresponding to 23.25,13.98 and 49.65,31.42.
    Use 3 mm and verify rims, plating and screw access. Soldered heatsink tabs excluded.', parts: 'Potentiometer
    centre X10, shaft above board. G3 knob diameter roughly 16 length 18 and neck roughly 6. From G2/G5 six
    fins including sides. Heatsink feet X18.2 and 36.3 near Y30.2. REG leads and bridge contacts on G4. AUX
    contacts run down page. D leads 10.08 mm span supports RL207 family. Confirm chip markings, tab isolation
    and wiring. Resistor bands uncertain. No evidence for complete protection circuit.'}
observed_interface: {reference: 'Panel 3 knob up. JX02 left with upper +, JX01 right by bridge. Meter connector
    across upper edge.', meter_left_to_right: + - +9, functions: 'JX02 DC output, JX01 seller AC/DC input. Verify
    input polarity and meter return.'}
open_questions: ['Check bore centres, screw orientation, terminal and meter pitches, actual regulator, input
    type and limits, heatsink and knob projections.']
study_review: {checked: '2026-12-29', option: 1pcs, evidence: 'Shop1105813336 Store. 1pcs selected, all six
    galleries, zoom G1, G3 and G4, specs, full description D1 through D8. Archive 20261229T014602675557Z, no
    manual. G1 C1 2200µF 50 V. G2 potentiometer appears B50K. G3 meter + − +9, JX02 plus upper, JX01 near bridge,
    LM317 and 7809 board legends. G4 reverse has two fixing holes, six potentiometer joints, three meter pins,
    two larger heatsink attachments and four bridge pins. G5 small capacitor appears 10µF, voltage unclear.
    D1 through D6 repeat gallery. D7 LM317 and LM117 text, D8 differential. Regulator faces obscured.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005013158374651.html
  option: 1pcs
  question: Can limits or package assignments be verified for this adjustable regulator?
  sources:
  - {url: 'https://www.ti.com/lit/ds/symlink/lm317.pdf', status: candidate, match: 'LM317 silk, tabbed regulator.
      No verified maker or package marking.', finding: 'Rev Z page 6 separates 3 to 40 V differential from output
      current. Thermal and current limiting are chip features, conditional on operating conditions.', use: 'Do
      not treat 40 V as an AC input rating or endorse 2.2 A. Unknown rectifier, protection, heatsinking and
      actual control circuit.'}
  next_check: Inspect actual ICs, meter voltage and return, input bridge and polarity, isolation, heat dissipation,
    clearances and mechanical fit. Verify regulator limits, capacitor ratings and protection before power. The
    advertised AC range cannot be assumed safe. Even ideal 40 V RMS sine peaks exceed the illustrated 50 V capacitor
    marking.
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: G3 component side with knob at top and output left. mm right and down from upper left. H
  offsets from centre Y up. G4 knob at upper right with X reflected once.
photo_metrology:
  views:
  - image: G4 gallery-04.avif also D4, 800 square
    option: 1pcs
    source: G2 edges with knob uppermost. Start near capacitor at upper left of reverse. Compare the 7809 package
      outer leads against local candidate, independent of corners. JX02 appears on right of reverse.
    face: rear
    error_px: 3
    plane:
      px:
      - [254, 104]
      - [739, 409]
      - [511, 686]
      - [3, 312]
      mm:
      - [0, 0]
      - [61.5, 0]
      - [61.5, 36]
      - [0, 36]
      check_span_px:
      - [406, 222]
      - [375, 253]
      check_span_mm: 5.08
      max_error_mm: 0.55
    bounds_px:
    - [254, 104]
    - [739, 409]
    - [511, 686]
    - [3, 312]
    points_px:
      J1.1: [530, 592]
      J1.2: [495, 635]
      J2.1: [96, 284]
      J2.2: [56, 316]
      J3.1: [504, 308]
      J3.2: [482, 295]
      J3.3: [462, 283]
      AUX.1: [406, 222]
      AUX.2: [390, 238]
      AUX.3: [375, 253]
      REG.1: [363, 448]
      REG.2: [342, 434]
      REG.3: [319, 420]
      BR.1: [207, 294]
      BR.2: [179, 271]
      BR.3: [149, 254]
      BR.4: [120, 234]
      POT.1: [678, 401]
      POT.2: [634, 372]
      POT.3: [592, 348]
      POT.4: [644, 444]
      POT.5: [599, 408]
      POT.6: [557, 387]
      D.1: [252, 316]
      D.2: [178, 381]
      C.1: [231, 180]
      C.2: [292, 219]
      C.3: [539, 530]
      C.4: [584, 561]
      HS.1: [387, 520]
      HS.2: [238, 411]
      H1: [458, 377]
      H2: [125, 349]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2]
      J2:
        axis: y
        points: [J2.1, J2.2]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3]
  corroboration:
  - option: 1pcs
    source: OOMP two-way blue 5 mm candidate, alternative 5.08
    independent: false
    span: [J1.1, J1.2]
    mm: 5
    error_mm: 0.05
  - option: 1pcs
    source: OOMP two-way blue 5 mm candidate, alternative 5.08
    independent: false
    span: [J2.1, J2.2]
    mm: 5
    error_mm: 0.05
  - option: 1pcs
    source: OOMP JST XH candidate, alternatively 2.54 pitch
    independent: false
    span: [J3.1, J3.3]
    mm: 5
    error_mm: 0.05
  - option: 1pcs
    source: TO-220 shape versus 2.54 pitch candidate
    independent: false
    span: [REG.1, REG.3]
    mm: 5.08
    error_mm: 0.05
mounting_holes:
- [-7.94, 3.98]
- [18.63, -13.69]
hole_diameter_mm: 3
electronics: {function: Adjustable linear supply with input bridge and meter interface., placement_assumption: Knob
    projects above top outline. Output left. Input right. Six heatsink fins behind regulator., matching_notes: 'OOMP
    electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_blue_4ucon_technology_19866 close to observed
    screw pairs, 5 vs 5.08 and exact bodies unresolved. Upright electronic_connector_jst_xh_2_5_mm_pitch_through_hole_3_pin_jst_b3b_xh_a
    possible but keying and 2.50 vs 2.54 uncertain. OOMP L7809CV DG 2.54 grid and RL207 10.16 candidate, not
    maker matches. No local LM317 match.', unknowns: 'Check meter order and supply capacity, terminal polarity,
    bridge type, keying, transistor and adjustment behaviour, shaft and heatsink projections.'}
components:
- {item: Blue screw terminal, marking: JX02 and JX01, status: unmatched, quantity: 2}
- {item: Meter socket, marking: + - +9 per G3 callouts, status: unmatched, quantity: 1}
- {item: Adjustable regulator, marking: LM317 silk, status: unmatched, quantity: 1}
- {item: Fixed regulator, marking: 7809 silk, status: unmatched, quantity: 1}
- {item: Finned heatsink, marking: 'Black, screw mounting', status: unmatched, quantity: 1}
- {item: Rotary potentiometer, marking: Possible B50K, status: unmatched, quantity: 1}
- {item: Rectifier bridge, marking: '3 A annotation, part unknown', status: unmatched, quantity: 1}
- {item: Electrolytic C1, marking: 2200 µF 50 V, status: unmatched, quantity: 1}
- {item: Smaller electrolytics, marking: One appears 10 µF, status: unmatched, quantity: 2}
- {item: Disc capacitor, marking: 104 silk, status: unmatched, quantity: 1}
- {item: Rectifier diode, marking: RL207 silk, status: unmatched, quantity: 1}
- {item: Small transistor, marking: Q1 silk, status: unmatched, quantity: 1}
- {item: Indicator, marking: Red LED, status: unmatched, quantity: 1}
- {item: Axial resistor, marking: R1 R2 R3, status: unmatched, quantity: 3}
interface:
  kind: mixed
  mask: Green
  orientation: Parts up. Adjustment knob at top.
  numbering: Sides top down. Meter left to right.
  row_order: JX02 out, JX01 in, then meter.
  placement: Side openings and top socket.
  mounting_note: Keep access to H1 and H2. Verify tab isolation.
  model_note: Seven solder locations only. Drills, heat and clearance unverified.
  pinout_note: Verify supply type, polarity and meter pins. Seller ratings are unconfirmed.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Blue screw terminal
    location_only: true
    location_basis: G4 right pair reflected. JX02. G3 plus at top.
    face: front
    pad1_mm: [3.93, 27.94]
    pitch_mm: 5.19
    marker_mm: 1.85
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [OUTP, OUTN]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Blue screw terminal
    location_only: true
    location_basis: G4 left pair reflected. JX01 adjacent bridge.
    face: front
    pad1_mm: [57.16, 27.9]
    pitch_mm: 5.2
    marker_mm: 1.85
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [IN1, IN2]
    label_edge: right
    ref_pin: 1
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Meter socket
    location_only: true
    location_basis: G4 central top sockets mirrored. G3 annotations.
    face: front
    pad1_mm: [24.39, 4.78]
    pitch_mm: 2.54
    marker_mm: 1.23
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [SENSE, RETURN, AUX9]
    label_edge: top
  pin_descriptions: {OUTP: DC output positive, OUTN: DC output return, IN1: 'Bridge input, verify', IN2: 'Bridge
      input, verify', SENSE: 'Meter sense, check', RETURN: 'Meter return, check', AUX9: 'Meter supply, verify'}
  survey:
  - [Output, JX02 left]
  - [Input, JX01 right]
  - [Meter, Check +9 supply]
  - [Control, Appears B50K]
  pin_names: {OUTP: OUT+, OUTN: OUT-, SENSE: +, RETURN: '-', AUX9: '+9'}
  body_rgb: [0.06, 0.41, 0.25]
study_geometry:
  contact_relief_mm: 0.04
  boxes:
  - [Bridge, charcoal, 53.82, 21.78, 0, 15.1, 4.3, 14]
  - [Reg, charcoal, 27.2, 25.47, 3, 10.25, 4.44, 9.95]
  - [Tab, silver, 27.2, 27.05, 12.95, 10.25, 1.27, 5.825]
  - [Reg9, charcoal, 38.25, 4.98, 3, 4.44, 10.25, 9.95]
  - [Tab9, silver, 36.67, 4.98, 12.95, 1.27, 10.25, 5.825]
  - [Web, charcoal, 27.25, 28.56, 0, 25.7, 1.7, 26]
  - [PotWafer, amber, 10.1, 11.05, 1, 16, 1, 16]
  - [LEDbase, red, 28.15, 12.82, 0, 3.35, 2, 1]
  - [C2, yellow, 42.45, 3.49, 0, 1.52, 5.44, 6.24]
  - [Transistor, charcoal, 19.1, 18.7, 1, 5.1, 3.8, 5]
  - [MeterBase, ivory, 26.93, 4.78, 0, 10.3, 5.8, 1.6]
  - [MeterWall, ivory, 26.93, 2.28, 1.6, 10.3, 0.8, 5.44]
  - [Fin0, charcoal, 14.76, 33.32, 0, 0.72, 7.82, 26]
  - [Fin1, charcoal, 19.75, 33.32, 0, 0.72, 7.82, 26]
  - [Fin2, charcoal, 24.74, 33.32, 0, 0.72, 7.82, 26]
  - [Fin3, charcoal, 29.73, 33.32, 0, 0.72, 7.82, 26]
  - [Fin4, charcoal, 34.72, 33.32, 0, 0.72, 7.82, 26]
  - [Fin5, charcoal, 39.71, 33.32, 0, 0.72, 7.82, 26]
  - [Side0, charcoal, 14.76, 23.62, 0, 0.72, 8.18, 26]
  - [Side1, charcoal, 39.71, 23.62, 0, 0.72, 8.18, 26]
  - [Vent0, graphite, 52.01, 9.45, 25.95, 14.0201, 0.18, 0.04]
  - [Vent1, graphite, 4.54, 17.1, 12.75, 8.038400000000001, 0.18, 0.04]
  - [Vent2, graphite, 27.2, 19.45, 9.05, 4.0977, 0.18, 0.04]
  - [Wing0, ivory, 22.18, 5.18, 1.6, 0.8, 5, 5.44]
  - [Latch0, ivory, 23.32, 7.3, 1.6, 1.48, 0.76, 4.54]
  - [Wing1, ivory, 31.68, 5.18, 1.6, 0.8, 5, 5.44]
  - [Latch1, ivory, 30.54, 7.3, 1.6, 1.48, 0.76, 4.54]
  - [Meter0, silver, 24.39, 4.78, 1.6, 0.64, 0.64, 4.88]
  - [MainLead0, silver, 24.67, 25.91, 0, 0.87, 0.56, 3]
  - [AuxLead0, silver, 38.58, 2.4, 0, 0.56, 0.87, 3]
  - [Meter1, silver, 26.93, 4.78, 1.6, 0.64, 0.64, 4.88]
  - [MainLead1, silver, 27.21, 25.91, 0, 0.87, 0.56, 3]
  - [AuxLead1, silver, 38.58, 4.94, 0, 0.56, 0.87, 3]
  - [Meter2, silver, 29.47, 4.78, 1.6, 0.64, 0.64, 4.88]
  - [MainLead2, silver, 29.75, 25.91, 0, 0.87, 0.56, 3]
  - [AuxLead2, silver, 38.58, 7.48, 0, 0.56, 0.87, 3]
  - [Block0, blue, 3.93, 30.5, 0, 8.54, 10.27, 9.12]
  - [Port0, graphite, -0.38, 27.94, 1, 0.08, 3.7, 4.16]
  - [Slot0, charcoal, 3.93, 27.94, 9.47, 2.25, 0.35, 0.05]
  - [Port1, graphite, -0.38, 33.13, 1, 0.08, 3.7, 4.16]
  - [Slot1, charcoal, 3.93, 33.13, 9.47, 2.25, 0.35, 0.05]
  - [Block1, blue, 57.16, 30.5, 0, 8.54, 10.27, 9.12]
  - [Port2, graphite, 61.47, 27.9, 1, 0.08, 3.7, 4.16]
  - [Slot2, charcoal, 57.16, 27.9, 9.47, 2.25, 0.35, 0.05]
  - [Port3, graphite, 61.47, 33.1, 1, 0.08, 3.7, 4.16]
  - [Slot3, charcoal, 57.16, 33.1, 9.47, 2.25, 0.35, 0.05]
  cylinders:
  - [LED, red, 28.15, 12.82, 1, 1.75, 5.15]
  - [Cap0, charcoal, 52.01, 9.45, 0, 8.93, 25.7]
  - [Top0, silver, 52.01, 9.45, 25.7, 7.41, 0.25]
  - [Cap1, charcoal, 4.54, 17.1, 0, 5.12, 12.5]
  - [Top1, silver, 4.54, 17.1, 12.5, 4.25, 0.25]
  - [Cap2, charcoal, 27.2, 19.45, 0, 2.61, 8.8]
  - [Top2, silver, 27.2, 19.45, 8.8, 2.17, 0.25]
  - [Recess0, graphite, 3.93, 27.94, 9.12, 1.98, 0.08]
  - [Screw0, silver, 3.93, 27.94, 9.2, 1.51, 0.27]
  - [Recess1, graphite, 3.93, 33.13, 9.12, 1.98, 0.08]
  - [Screw1, silver, 3.93, 33.13, 9.2, 1.51, 0.27]
  - [Recess2, graphite, 57.16, 27.9, 9.12, 1.98, 0.08]
  - [Screw2, silver, 57.16, 27.9, 9.2, 1.51, 0.27]
  - [Recess3, graphite, 57.16, 33.1, 9.12, 1.98, 0.08]
  - [Screw3, silver, 57.16, 33.1, 9.2, 1.51, 0.27]
  - [Joint0, silver, 3.97, 27.94, -2.44, 1.04, 0.84]
  - [Joint1, silver, 3.88, 33.12, -2.44, 1.04, 0.84]
  - [Joint2, silver, 57.07, 27.9, -2.44, 1.04, 0.84]
  - [Joint3, silver, 57.24, 33.11, -2.44, 1.04, 0.84]
  - [Joint4, silver, 24.37, 4.68, -2.44, 0.75, 0.84]
  - [Joint5, silver, 27.01, 4.79, -2.44, 0.75, 0.84]
  - [Joint6, silver, 29.45, 4.87, -2.44, 0.75, 0.84]
  - [Joint7, silver, 38.66, 2.32, -2.44, 0.75, 0.84]
  - [Joint8, silver, 38.58, 4.98, -2.44, 0.75, 0.84]
  - [Joint9, silver, 38.51, 7.44, -2.44, 0.75, 0.84]
  - [Joint10, silver, 24.71, 25.83, -2.44, 0.75, 0.84]
  - [Joint11, silver, 27.19, 25.89, -2.44, 0.75, 0.84]
  - [Joint12, silver, 29.83, 26.07, -2.44, 0.75, 0.84]
  - [Joint13, silver, 47.89, 21.9, -2.44, 0.75, 0.84]
  - [Joint14, silver, 51.96, 21.57, -2.44, 0.75, 0.84]
  - [Joint15, silver, 55.73, 21.9, -2.44, 0.75, 0.84]
  - [Joint16, silver, 59.75, 21.9, -2.44, 0.75, 0.84]
  - [Joint17, silver, 4.99, 2.93, -2.44, 0.75, 0.84]
  - [Joint18, silver, 10.12, 2.83, -2.44, 0.75, 0.84]
  - [Joint19, silver, 14.88, 3.1, -2.44, 0.75, 0.84]
  - [Joint20, silver, 4.8, 8.97, -2.44, 0.75, 0.84]
  - [Joint21, silver, 10.35, 8.35, -2.44, 0.75, 0.84]
  - [Joint22, silver, 14.83, 8.94, -2.44, 0.75, 0.84]
  - [Joint23, silver, 42.7, 21.09, -2.44, 0.75, 0.84]
  - [Joint24, silver, 42.94, 31.17, -2.44, 0.75, 0.84]
  - [Joint25, silver, 56.09, 9.51, -2.44, 1.04, 0.84]
  - [Joint26, silver, 47.81, 9.42, -2.44, 1.04, 0.84]
  - [Joint27, silver, 7.01, 22.48, -2.44, 1.04, 0.84]
  - [Joint28, silver, 2.06, 22.47, -2.44, 1.04, 0.84]
  - [Joint29, silver, 18.19, 30.28, -2.44, 1.04, 0.84]
  - [Joint30, silver, 36.31, 30.1, -2.44, 1.04, 0.84]
  shafts:
  - [Pot, amber, 10.1, 10.55, 9, 8.06, 10.45]
  - [Ring, silver, 10.1, 0.1, 9, 5.42, 2.1]
  - [Stem, silver, 10.1, -2, 9, 3.52, 4.22]
  - [Knob, charcoal, 10.1, -6.22, 9, 7.51, 17.2]
  - [Bolt, silver, 27.2, 26.4, 16, 2.55, 2.36]
  - [Diode, charcoal, 42.83, 29.98, 2.1, 1.4, 7.36]
  - [Band, silver, 42.83, 23.9, 2.1, 1.46, 0.46]
  - [R0, blue, 11.6, 24.2, 1.6, 1.24, 6.52]
  - [Code0_0, graphite, 11.6, 22.47, 1.6, 1.29, 0.4]
  - [Code0_1, graphite, 11.6, 21.02, 1.6, 1.29, 0.4]
  - [Code0_2, graphite, 11.6, 19.57, 1.6, 1.29, 0.4]
  - [R1, blue, 34.36, 18.72, 1.6, 1.24, 6.52]
  - [Code1_0, graphite, 34.36, 16.99, 1.6, 1.29, 0.4]
  - [Code1_1, graphite, 34.36, 15.54, 1.6, 1.29, 0.4]
  - [Code1_2, graphite, 34.36, 14.09, 1.6, 1.29, 0.4]
  - [R2, blue, 42.41, 18.86, 1.6, 1.24, 6.52]
  - [Code2_0, graphite, 42.41, 17.13, 1.6, 1.29, 0.4]
  - [Code2_1, graphite, 42.41, 15.68, 1.6, 1.29, 0.4]
  - [Code2_2, graphite, 42.41, 14.23, 1.6, 1.29, 0.4]
  tab_bores:
  - [Tab, 3.735, 2.77]
  - [Tab9, 3.735, 2.77, x]
  basis: G1–5 envelopes only. Six fins, block openings and screw discs, meter walls, smooth handle, capacitor
    cans, regulator bodies and selected solder joints. TO-220-3_Vertical candidate geometry including tab holes.
    Main hole covered by screw. Knob length, screw profiles, shaft projection, component heights, colours, lead
    details, remaining small parts and heat clearances illustrative or omitted. Nominal case height near 30
    including rear ends. Marker size and relief for printing only.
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
| Blue screw terminal · JX02 and JX01 | unmatched |
| Meter socket · + - +9 per G3 callouts | unmatched |
| Adjustable regulator · LM317 silk | unmatched |
| Fixed regulator · 7809 silk | unmatched |
| Finned heatsink · Black, screw mounting | unmatched |
| Rotary potentiometer · Possible B50K | unmatched |
| Rectifier bridge · 3 A annotation, part unknown | unmatched |
| Electrolytic C1 · 2200 µF 50 V | unmatched |
| Smaller electrolytics · One appears 10 µF | unmatched |
| Disc capacitor · 104 silk | unmatched |
| Rectifier diode · RL207 silk | unmatched |
| Small transistor · Q1 silk | unmatched |
| Indicator · Red LED | unmatched |
| Axial resistor · R1 R2 R3 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
