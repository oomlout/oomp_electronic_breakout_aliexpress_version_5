<!-- oomp:readme:start -->
# 4 by 4 tactile matrix keypad

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Single pictured module

Eight position markers. No contact drills or switch copper.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/keypad/matrix/4x4/tactile/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005011765155077.html)

## Details

[oom.lt/816f8b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress) · BIP39 **lift labor security chair** · MD5-6 `816F8B`

PCB outline · 39.2 × 41.3 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: keypad
taxonomy_5: matrix
taxonomy_6: 4x4
taxonomy_7: tactile
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N025
webpage_aliexpress: https://www.aliexpress.com/item/1005011765155077.html
part_number_aliexpress: '1005011765155077'
sources: {listing: 'https://www.aliexpress.com/item/1005011765155077.html'}
title: 4 by 4 tactile matrix keypad
description: Rigid green keypad with sixteen tactile switches, eight header pins and two mounting holes along
  the top.
variant: Single pictured module
identity_evidence: Galleries 1 and 2 show physical plungers and S1 through S16 in four rows. Gallery 3 confirms
  through-hole joints and a square pad behind pin 1. No membrane tail.
listing_review:
  checked: '2026-12-29'
  item: '1005011765155077'
  store: Manufacturer of Module Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations: [Panels 1 and 2 repeat the back and front views. Two large holes flank the straight eight-way
      header. No separate controller visible. Seller ships the matrix without leads., Description refers to
      an external archive. Its contents have not been verified.]
  conflicts: []
observed_interface:
  reference: Gallery 2 facing buttons, header along top. Read left to right. Gallery 3 rear viewed with header
    still up has square pad on right.
  row: 1 2 3 4 5 6 7 8
  keys: [S1 S2 S3 S4, S5 S6 S7 S8, S9 S10 S11 S12, S13 S14 S15 S16]
seller_reference: http://down.qiannao.com/space/file/zsmcu/share/2011/9/15/-77e9-9635-952e-76d8-8d44-6599.rar/.page
open_questions: ['Trace or check continuity for each row and column before assigning signals. Establish board
    edges, mounting geometry, key pitch, cap clearance, header pitch and height.']
study_review: {checked: '2026-12-29', option: Single pictured module, evidence: 'Manufacturer of Module Store,
    single module. G1 zoom shows fitted straight posts. G2 front and G3 rear agree with D2 and D1 at 750 square,
    archive 20261229T013747136135Z. Header numbers 1–8, S1–S16 in reading order. No signal silk. Expanded specs
    and description give no measured outline. Unverified archive link only, no seller PDF.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005011765155077.html
  option: Single pictured module
  question: Is the 43 × 39 keypad the same layout and can it supply a pinout?
  sources:
  - {url: 'https://protosupplies.com/product/tactile-keypad-4x4-matrix/', status: conflict, match: 'S1–S16,
      green, four by four tactile switches. Connections-1 photo puts the header left of upright legends. Bottom
      photo lacks fixing holes.', finding: 43 × 39 mm and columns in reverse before rows. Rear routing differs.,
    use: 'Exclude dimensions, pin order and switching diagram. Matrix principle only.'}
  next_check: Measure header, switch pitch, PCB edges, bores and travel. Meter all sixteen single presses on
    the isolated board, verify releases and test for shared nets before assigning scan directions.
breakout_pcb_width: 39.2
breakout_pcb_height: 41.3
thickness_mm: 1.6
corner_radius_mm: 2
coordinate_system: D2 keys facing up, numbers upright. mm from top left, Y down. Holes from centre Y up. Rear
  D1 reflected in X.
photo_metrology:
  provisional: {oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin, pitch_mm: 2.54, basis: G1
      shows eight straight posts. D1 square land then seven round joints. Four-leg switch spans independently
      compared., limits: '2 mm alternative would reduce all lengths by 2/2.54. Verify socket fit, hole offsets
      and all pitches physically.'}
  views:
  - image: D1 description-01 750 square
    source: Original rear with header along top. Project bare corners. Reserve two top bores and eight switch
      lead solder centres on D2. Switch indices are front reading order, joints top left through lower right
      in reading order, not lead numbers.
    option: Single pictured module
    face: rear
    axis: x
    error_px: 2
    pitch_points: &id001 [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]
    aspect_pair:
      corners_px:
      - [221, 230]
      - [529, 247]
      - [518, 562]
      - [201, 544]
      front:
        image: D2 description-02 750 square
        option: Single pictured module
        straight_on: true
        error_px: 3
        bounds_px: [181, 213, 565, 618]
        bores_px:
          H1: [196, 224, 231, 258]
          H2: [517, 228, 552, 262]
        through_joints_px:
          S1.1: [199, 278]
          S1.3: [199, 321]
          S4.2: [550, 282]
          S4.4: [550, 325]
          S13.1: [196, 535]
          S13.3: [196, 579]
          S16.2: [553, 539]
          S16.4: [553, 583]
      reflect: x
      max_error_mm: 0.65
    points_px:
      J1.1: [444, 256]
      J1.2: [424, 255]
      J1.3: [404, 253]
      J1.4: [384, 252]
      J1.5: [363, 251]
      J1.6: [344, 250]
      J1.7: [324, 249]
      J1.8: [304, 248]
      H1: [502, 269]
      H2: [244, 254]
      S1.1: [513, 298]
      S1.2: [458, 295]
      S2.1: [435, 293]
      S2.2: [382, 291]
      S3.1: [359, 290]
      S3.2: [306, 287]
      S4.1: [283, 285]
      S4.2: [230, 281]
      S1.3: [511, 331]
      S1.4: [457, 328]
      S2.3: [434, 326]
      S2.4: [381, 324]
      S3.3: [357, 322]
      S3.4: [304, 319]
      S4.3: [281, 318]
      S4.4: [228, 315]
      S5.1: [510, 364]
      S5.2: [456, 361]
      S6.1: [432, 360]
      S6.2: [379, 357]
      S7.1: [356, 355]
      S7.2: [302, 352]
      S8.1: [280, 351]
      S8.2: [226, 348]
      S5.3: [508, 397]
      S5.4: [455, 394]
      S6.3: [431, 392]
      S6.4: [377, 390]
      S7.3: [354, 388]
      S7.4: [301, 386]
      S8.3: [278, 384]
      S8.4: [224, 381]
      S9.1: [507, 430]
      S9.2: [453, 427]
      S10.1: [430, 426]
      S10.2: [376, 423]
      S11.1: [352, 421]
      S11.2: [298, 418]
      S12.1: [275, 417]
      S12.2: [222, 414]
      S9.3: [506, 464]
      S9.4: [452, 461]
      S10.3: [427, 459]
      S10.4: [374, 457]
      S11.3: [350, 455]
      S11.4: [296, 452]
      S12.3: [273, 451]
      S12.4: [219, 448]
      S13.1: [504, 498]
      S13.2: [451, 495]
      S14.1: [426, 494]
      S14.2: [372, 490]
      S15.1: [348, 489]
      S15.2: [295, 487]
      S16.1: [271, 485]
      S16.2: [217, 482]
      S13.3: [503, 533]
      S13.4: [449, 530]
      S14.3: [424, 528]
      S14.4: [370, 525]
      S15.3: [346, 524]
      S15.4: [293, 521]
      S16.3: [269, 519]
      S16.4: [215, 517]
    rows:
      J1:
        axis: x
        points: *id001
geometry_evidence: {registration: null, scale: 'D2 straight within edge reading uncertainty, small residual
    tilt near S13. D1 widths 308 and 317 px. Rear corners projected into D2 aspect then scaled using J1.1 to
    J1.8. Conditional 39.16 × 41.30. Compare full header to local 17.78 mm row. Worst of ten independent checks
    0.614 mm at S13.1. No seller dimensions, material or tolerances. D2 corner extent about 20 px, radius 2
    illustrative. Assume 1.6 thickness.', holes: 'D2 inner spans 3.57 × 3.47 mm conditional. Use 3.5 diameter,
    D1 projected centres 3.32,3.16 and 36.06,3.06. Plating, clearance and usable fastener size unknown.', switches: 'Rear
    top joint spans 6.58–6.95 mm. Left joint spans 4.21–4.51 mm. OOMP electronic_switch_tactile_through_hole_omron_b3f_1000
    machine footprint 6.5 × 4.5, two pairs of same-number pins across. Broadly compatible, whereas 2 mm header
    would imply spans of about 5.3 and 3.5 mm. Neither proves scale or manufacturer. D1 average centres used
    for regularized grid, X 9.66 and Y 8.77. D2 cases about 60 px and buttons 36 px. Height and lead protrusion
    illustrative.'}
mounting_holes:
- [-16.28, 17.49]
- [16.46, 17.59]
hole_diameter_mm: 3.5
matrix_hypothesis:
  source: D1 rear, coordinates in original pixels. Follow square pad on right to S1 top pair, pin 2 bends near
    417,342 to S5 top pair. Pins 3 and 4 step farther left before descending to S9 and S13 upper pairs. Pin
    5 descends to lower S13 joint via 392,488. Pins 6,7,8 turn to lower contacts of S2,S3,S4, respectively.
    Assume internal switch bridges across each pair. Front copper obscured. Interpret as candidate only.
  unverified_pairs:
    S1: [1, 5]
    S2: [1, 6]
    S3: [1, 7]
    S4: [1, 8]
    S5: [2, 5]
    S6: [2, 6]
    S7: [2, 7]
    S8: [2, 8]
    S9: [3, 5]
    S10: [3, 6]
    S11: [3, 7]
    S12: [3, 8]
    S13: [4, 5]
    S14: [4, 6]
    S15: [4, 7]
    S16: [4, 8]
electronics: {function: Passive four by four switch matrix. Candidate eight scan lines., placement_assumption: Headers
    and pushbutton plungers extend up., matching_notes: Eight pin OOMP straight candidate has square 1 and round
    2–8 as D1. Through-hole switch candidate compared in geometry evidence. No positive identification., unknowns: 'Check
    key force, height and travel, pitch, lead sizes, isolation, continuity, bounce and simultaneous key behaviour.'}
components:
- {item: Straight header, marking: 1 to 8, status: unmatched, quantity: 1}
- {item: Tactile pushbutton, marking: S1 to S16, status: unmatched, quantity: 16}
interface:
  kind: mixed
  mask: Green
  orientation: Buttons up. S1 upper left.
  numbering: J1 from 1 at left to 8 at right.
  row_order: Keys S1 to S16 in reading order.
  placement: Upright strip between two holes.
  mounting_note: Top holes only. Check cap and screw clearance.
  model_note: Eight position markers. No contact drills or switch copper.
  pinout_note: Row and column assignments inferred from rear traces. Check all 16 keys unpowered.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    inventory_item: Straight header
    location_only: true
    location_basis: D1 joints and D2 numbering. Assumed strip pitch. Trace interpretation provisional.
    face: front
    pad1_mm: [10.72, 1.8]
    pitch_mm: 2.54
    marker_mm: 1.22
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [R1, R2, R3, R4, C1, C2, C3, C4]
    label_edge: top
  pin_descriptions: {R1: 'Row? S1 to S4', R2: 'Row? S5 to S8', R3: 'Row? S9 to S12', R4: 'Row? S13 to S16',
    C1: 'Col? S1, 5, 9, 13', C2: 'Col? S2, 6, 10, 14', C3: 'Col? S3, 7, 11, 15', C4: 'Col? S4, 8, 12, 16'}
  survey:
  - [Keys, S1 to S16]
  - [Rows, Pins 1 to 4 likely]
  - [Columns, Pins 5 to 8 likely]
  - [Header, Check 2.54 mm]
  body_rgb: [0.06, 0.39, 0.29]
study_geometry:
  contact_relief_mm: 0.04
  boxes:
  - [Header, charcoal, 19.61, 1.8, 0, 20.32, 2.5, 2.5]
  - [Pin0, silver, 10.72, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel0, silver, 10.72, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Pin1, silver, 13.26, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel1, silver, 13.26, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Pin2, silver, 15.8, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel2, silver, 15.8, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Pin3, silver, 18.34, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel3, silver, 18.34, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Pin4, silver, 20.88, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel4, silver, 20.88, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Pin5, silver, 23.42, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel5, silver, 23.42, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Pin6, silver, 25.96, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel6, silver, 25.96, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Pin7, silver, 28.5, 1.8, 2.5, 0.64, 0.64, 6]
  - [Heel7, silver, 28.5, 1.8, -2.4, 0.68, 0.68, 0.8]
  - [Base0, charcoal, 5.27, 9.14, 0, 6.12, 6.12, 3.1]
  - [Cover0, silver, 5.27, 9.14, 3.1, 6, 6, 0.32]
  - [Base1, charcoal, 14.93, 9.14, 0, 6.12, 6.12, 3.1]
  - [Cover1, silver, 14.93, 9.14, 3.1, 6, 6, 0.32]
  - [Base2, charcoal, 24.59, 9.14, 0, 6.12, 6.12, 3.1]
  - [Cover2, silver, 24.59, 9.14, 3.1, 6, 6, 0.32]
  - [Base3, charcoal, 34.25, 9.14, 0, 6.12, 6.12, 3.1]
  - [Cover3, silver, 34.25, 9.14, 3.1, 6, 6, 0.32]
  - [Base4, charcoal, 5.27, 17.91, 0, 6.12, 6.12, 3.1]
  - [Cover4, silver, 5.27, 17.91, 3.1, 6, 6, 0.32]
  - [Base5, charcoal, 14.93, 17.91, 0, 6.12, 6.12, 3.1]
  - [Cover5, silver, 14.93, 17.91, 3.1, 6, 6, 0.32]
  - [Base6, charcoal, 24.59, 17.91, 0, 6.12, 6.12, 3.1]
  - [Cover6, silver, 24.59, 17.91, 3.1, 6, 6, 0.32]
  - [Base7, charcoal, 34.25, 17.91, 0, 6.12, 6.12, 3.1]
  - [Cover7, silver, 34.25, 17.91, 3.1, 6, 6, 0.32]
  - [Base8, charcoal, 5.27, 26.68, 0, 6.12, 6.12, 3.1]
  - [Cover8, silver, 5.27, 26.68, 3.1, 6, 6, 0.32]
  - [Base9, charcoal, 14.93, 26.68, 0, 6.12, 6.12, 3.1]
  - [Cover9, silver, 14.93, 26.68, 3.1, 6, 6, 0.32]
  - [Base10, charcoal, 24.59, 26.68, 0, 6.12, 6.12, 3.1]
  - [Cover10, silver, 24.59, 26.68, 3.1, 6, 6, 0.32]
  - [Base11, charcoal, 34.25, 26.68, 0, 6.12, 6.12, 3.1]
  - [Cover11, silver, 34.25, 26.68, 3.1, 6, 6, 0.32]
  - [Base12, charcoal, 5.27, 35.45, 0, 6.12, 6.12, 3.1]
  - [Cover12, silver, 5.27, 35.45, 3.1, 6, 6, 0.32]
  - [Base13, charcoal, 14.93, 35.45, 0, 6.12, 6.12, 3.1]
  - [Cover13, silver, 14.93, 35.45, 3.1, 6, 6, 0.32]
  - [Base14, charcoal, 24.59, 35.45, 0, 6.12, 6.12, 3.1]
  - [Cover14, silver, 24.59, 35.45, 3.1, 6, 6, 0.32]
  - [Base15, charcoal, 34.25, 35.45, 0, 6.12, 6.12, 3.1]
  - [Cover15, silver, 34.25, 35.45, 3.1, 6, 6, 0.32]
  cylinders:
  - [Button0, charcoal, 5.27, 9.14, 3.42, 1.8, 1.3]
  - [Joint0_0, silver, 1.79, 6.96, -2.25, 0.73, 0.65]
  - [Rivet0_0, charcoal, 3.09, 6.96, 3.42, 0.47, 0.18]
  - [Joint0_1, silver, 8.74, 6.96, -2.25, 0.73, 0.65]
  - [Rivet0_1, charcoal, 7.45, 6.96, 3.42, 0.47, 0.18]
  - [Joint0_2, silver, 1.89, 11.36, -2.25, 0.73, 0.65]
  - [Rivet0_2, charcoal, 3.09, 11.32, 3.42, 0.47, 0.18]
  - [Joint0_3, silver, 8.7, 11.36, -2.25, 0.73, 0.65]
  - [Rivet0_3, charcoal, 7.45, 11.32, 3.42, 0.47, 0.18]
  - [Button1, charcoal, 14.93, 9.14, 3.42, 1.8, 1.3]
  - [Joint1_0, silver, 11.66, 6.87, -2.25, 0.73, 0.65]
  - [Rivet1_0, charcoal, 12.75, 6.96, 3.42, 0.47, 0.18]
  - [Joint1_1, silver, 18.36, 6.99, -2.25, 0.73, 0.65]
  - [Rivet1_1, charcoal, 17.11, 6.96, 3.42, 0.47, 0.18]
  - [Joint1_2, silver, 11.6, 11.27, -2.25, 0.73, 0.65]
  - [Rivet1_2, charcoal, 12.75, 11.32, 3.42, 0.47, 0.18]
  - [Joint1_3, silver, 18.28, 11.39, -2.25, 0.73, 0.65]
  - [Rivet1_3, charcoal, 17.11, 11.32, 3.42, 0.47, 0.18]
  - [Button2, charcoal, 24.59, 9.14, 3.42, 1.8, 1.3]
  - [Joint2_0, silver, 21.26, 7.03, -2.25, 0.73, 0.65]
  - [Rivet2_0, charcoal, 22.41, 6.96, 3.42, 0.47, 0.18]
  - [Joint2_1, silver, 27.97, 7.02, -2.25, 0.73, 0.65]
  - [Rivet2_1, charcoal, 26.77, 6.96, 3.42, 0.47, 0.18]
  - [Joint2_2, silver, 21.31, 11.3, -2.25, 0.73, 0.65]
  - [Rivet2_2, charcoal, 22.41, 11.32, 3.42, 0.47, 0.18]
  - [Joint2_3, silver, 28.0, 11.3, -2.25, 0.73, 0.65]
  - [Rivet2_3, charcoal, 26.77, 11.32, 3.42, 0.47, 0.18]
  - [Button3, charcoal, 34.25, 9.14, 3.42, 1.8, 1.3]
  - [Joint3_0, silver, 30.89, 6.92, -2.25, 0.73, 0.65]
  - [Rivet3_0, charcoal, 32.07, 6.96, 3.42, 0.47, 0.18]
  - [Joint3_1, silver, 37.61, 6.78, -2.25, 0.73, 0.65]
  - [Rivet3_1, charcoal, 36.43, 6.96, 3.42, 0.47, 0.18]
  - [Joint3_2, silver, 30.9, 11.33, -2.25, 0.73, 0.65]
  - [Rivet3_2, charcoal, 32.07, 11.32, 3.42, 0.47, 0.18]
  - [Joint3_3, silver, 37.6, 11.33, -2.25, 0.73, 0.65]
  - [Rivet3_3, charcoal, 36.43, 11.32, 3.42, 0.47, 0.18]
  - [Button4, charcoal, 5.27, 17.91, 3.42, 1.8, 1.3]
  - [Joint4_0, silver, 1.87, 15.73, -2.25, 0.73, 0.65]
  - [Rivet4_0, charcoal, 3.09, 15.73, 3.42, 0.47, 0.18]
  - [Joint4_1, silver, 8.65, 15.73, -2.25, 0.73, 0.65]
  - [Rivet4_1, charcoal, 7.45, 15.73, 3.42, 0.47, 0.18]
  - [Joint4_2, silver, 1.97, 20.08, -2.25, 0.73, 0.65]
  - [Rivet4_2, charcoal, 3.09, 20.09, 3.42, 0.47, 0.18]
  - [Joint4_3, silver, 8.61, 20.08, -2.25, 0.73, 0.65]
  - [Rivet4_3, charcoal, 7.45, 20.09, 3.42, 0.47, 0.18]
  - [Button5, charcoal, 14.93, 17.91, 3.42, 1.8, 1.3]
  - [Joint5_0, silver, 11.67, 15.78, -2.25, 0.73, 0.65]
  - [Rivet5_0, charcoal, 12.75, 15.73, 3.42, 0.47, 0.18]
  - [Joint5_1, silver, 18.33, 15.77, -2.25, 0.73, 0.65]
  - [Rivet5_1, charcoal, 17.11, 15.73, 3.42, 0.47, 0.18]
  - [Joint5_2, silver, 11.62, 19.99, -2.25, 0.73, 0.65]
  - [Rivet5_2, charcoal, 12.75, 20.09, 3.42, 0.47, 0.18]
  - [Joint5_3, silver, 18.38, 20.12, -2.25, 0.73, 0.65]
  - [Rivet5_3, charcoal, 17.11, 20.09, 3.42, 0.47, 0.18]
  - [Button6, charcoal, 24.59, 17.91, 3.42, 1.8, 1.3]
  - [Joint6_0, silver, 21.23, 15.68, -2.25, 0.73, 0.65]
  - [Rivet6_0, charcoal, 22.41, 15.73, 3.42, 0.47, 0.18]
  - [Joint6_1, silver, 28.02, 15.68, -2.25, 0.73, 0.65]
  - [Rivet6_1, charcoal, 26.77, 15.73, 3.42, 0.47, 0.18]
  - [Joint6_2, silver, 21.27, 20.03, -2.25, 0.73, 0.65]
  - [Rivet6_2, charcoal, 22.41, 20.09, 3.42, 0.47, 0.18]
  - [Joint6_3, silver, 27.91, 20.16, -2.25, 0.73, 0.65]
  - [Rivet6_3, charcoal, 26.77, 20.09, 3.42, 0.47, 0.18]
  - [Button7, charcoal, 34.25, 17.91, 3.42, 1.8, 1.3]
  - [Joint7_0, silver, 30.79, 15.71, -2.25, 0.73, 0.65]
  - [Rivet7_0, charcoal, 32.07, 15.73, 3.42, 0.47, 0.18]
  - [Joint7_1, silver, 37.59, 15.71, -2.25, 0.73, 0.65]
  - [Rivet7_1, charcoal, 36.43, 15.73, 3.42, 0.47, 0.18]
  - [Joint7_2, silver, 30.8, 20.06, -2.25, 0.73, 0.65]
  - [Rivet7_2, charcoal, 32.07, 20.09, 3.42, 0.47, 0.18]
  - [Joint7_3, silver, 37.58, 20.07, -2.25, 0.73, 0.65]
  - [Rivet7_3, charcoal, 36.43, 20.09, 3.42, 0.47, 0.18]
  - [Button8, charcoal, 5.27, 26.68, 3.42, 1.8, 1.3]
  - [Joint8_0, silver, 1.94, 24.4, -2.25, 0.73, 0.65]
  - [Rivet8_0, charcoal, 3.09, 24.5, 3.42, 0.47, 0.18]
  - [Joint8_1, silver, 8.69, 24.4, -2.25, 0.73, 0.65]
  - [Rivet8_1, charcoal, 7.45, 24.5, 3.42, 0.47, 0.18]
  - [Joint8_2, silver, 1.92, 28.82, -2.25, 0.73, 0.65]
  - [Rivet8_2, charcoal, 3.09, 28.86, 3.42, 0.47, 0.18]
  - [Joint8_3, silver, 8.64, 28.83, -2.25, 0.73, 0.65]
  - [Rivet8_3, charcoal, 7.45, 28.86, 3.42, 0.47, 0.18]
  - [Button9, charcoal, 14.93, 26.68, 3.42, 1.8, 1.3]
  - [Joint9_0, silver, 11.56, 24.44, -2.25, 0.73, 0.65]
  - [Rivet9_0, charcoal, 12.75, 24.5, 3.42, 0.47, 0.18]
  - [Joint9_1, silver, 18.31, 24.44, -2.25, 0.73, 0.65]
  - [Rivet9_1, charcoal, 17.11, 24.5, 3.42, 0.47, 0.18]
  - [Joint9_2, silver, 11.75, 28.75, -2.25, 0.73, 0.65]
  - [Rivet9_2, charcoal, 12.75, 28.86, 3.42, 0.47, 0.18]
  - [Joint9_3, silver, 18.35, 28.88, -2.25, 0.73, 0.65]
  - [Rivet9_3, charcoal, 17.11, 28.86, 3.42, 0.47, 0.18]
  - [Button10, charcoal, 24.59, 26.68, 3.42, 1.8, 1.3]
  - [Joint10_0, silver, 21.31, 24.36, -2.25, 0.73, 0.65]
  - [Rivet10_0, charcoal, 22.41, 24.5, 3.42, 0.47, 0.18]
  - [Joint10_1, silver, 28.07, 24.36, -2.25, 0.73, 0.65]
  - [Rivet10_1, charcoal, 26.77, 24.5, 3.42, 0.47, 0.18]
  - [Joint10_2, silver, 21.35, 28.79, -2.25, 0.73, 0.65]
  - [Rivet10_2, charcoal, 22.41, 28.86, 3.42, 0.47, 0.18]
  - [Joint10_3, silver, 28.08, 28.8, -2.25, 0.73, 0.65]
  - [Rivet10_3, charcoal, 26.77, 28.86, 3.42, 0.47, 0.18]
  - [Button11, charcoal, 34.25, 26.68, 3.42, 1.8, 1.3]
  - [Joint11_0, silver, 30.94, 24.4, -2.25, 0.73, 0.65]
  - [Rivet11_0, charcoal, 32.07, 24.5, 3.42, 0.47, 0.18]
  - [Joint11_1, silver, 37.57, 24.4, -2.25, 0.73, 0.65]
  - [Rivet11_1, charcoal, 36.43, 24.5, 3.42, 0.47, 0.18]
  - [Joint11_2, silver, 30.95, 28.84, -2.25, 0.73, 0.65]
  - [Rivet11_2, charcoal, 32.07, 28.86, 3.42, 0.47, 0.18]
  - [Joint11_3, silver, 37.68, 28.84, -2.25, 0.73, 0.65]
  - [Rivet11_3, charcoal, 36.43, 28.86, 3.42, 0.47, 0.18]
  - [Button12, charcoal, 5.27, 35.45, 3.42, 1.8, 1.3]
  - [Joint12_0, silver, 2.01, 33.22, -2.25, 0.73, 0.65]
  - [Rivet12_0, charcoal, 3.09, 33.27, 3.42, 0.47, 0.18]
  - [Joint12_1, silver, 8.59, 33.22, -2.25, 0.73, 0.65]
  - [Rivet12_1, charcoal, 7.45, 33.27, 3.42, 0.47, 0.18]
  - [Joint12_2, silver, 1.98, 37.72, -2.25, 0.73, 0.65]
  - [Rivet12_2, charcoal, 3.09, 37.63, 3.42, 0.47, 0.18]
  - [Joint12_3, silver, 8.66, 37.72, -2.25, 0.73, 0.65]
  - [Rivet12_3, charcoal, 7.45, 37.63, 3.42, 0.47, 0.18]
  - [Button13, charcoal, 14.93, 35.45, 3.42, 1.8, 1.3]
  - [Joint13_0, silver, 11.69, 33.27, -2.25, 0.73, 0.65]
  - [Rivet13_0, charcoal, 12.75, 33.27, 3.42, 0.47, 0.18]
  - [Joint13_1, silver, 18.4, 33.15, -2.25, 0.73, 0.65]
  - [Rivet13_1, charcoal, 17.11, 33.27, 3.42, 0.47, 0.18]
  - [Joint13_2, silver, 11.75, 37.65, -2.25, 0.73, 0.65]
  - [Rivet13_2, charcoal, 12.75, 37.63, 3.42, 0.47, 0.18]
  - [Joint13_3, silver, 18.44, 37.66, -2.25, 0.73, 0.65]
  - [Rivet13_3, charcoal, 17.11, 37.63, 3.42, 0.47, 0.18]
  - [Button14, charcoal, 24.59, 35.45, 3.42, 1.8, 1.3]
  - [Joint14_0, silver, 21.38, 33.2, -2.25, 0.73, 0.65]
  - [Rivet14_0, charcoal, 22.41, 33.27, 3.42, 0.47, 0.18]
  - [Joint14_1, silver, 27.96, 33.32, -2.25, 0.73, 0.65]
  - [Rivet14_1, charcoal, 26.77, 33.27, 3.42, 0.47, 0.18]
  - [Joint14_2, silver, 21.41, 37.7, -2.25, 0.73, 0.65]
  - [Rivet14_2, charcoal, 22.41, 37.63, 3.42, 0.47, 0.18]
  - [Joint14_3, silver, 27.98, 37.7, -2.25, 0.73, 0.65]
  - [Rivet14_3, charcoal, 26.77, 37.63, 3.42, 0.47, 0.18]
  - [Button15, charcoal, 34.25, 35.45, 3.42, 1.8, 1.3]
  - [Joint15_0, silver, 30.95, 33.24, -2.25, 0.73, 0.65]
  - [Rivet15_0, charcoal, 32.07, 33.27, 3.42, 0.47, 0.18]
  - [Joint15_1, silver, 37.67, 33.25, -2.25, 0.73, 0.65]
  - [Rivet15_1, charcoal, 36.43, 33.27, 3.42, 0.47, 0.18]
  - [Joint15_2, silver, 30.96, 37.62, -2.25, 0.73, 0.65]
  - [Rivet15_2, charcoal, 32.07, 37.63, 3.42, 0.47, 0.18]
  - [Joint15_3, silver, 37.64, 37.76, -2.25, 0.73, 0.65]
  - [Rivet15_3, charcoal, 36.43, 37.63, 3.42, 0.47, 0.18]
  basis: Estimated static switch bodies, buttons, cover fastenings, header and solder ends from D1 and D2. Heights
    arbitrary for illustration, no travel, switch leads or contact model.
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
| Straight header · 1 to 8 | unmatched |
| Tactile pushbutton · S1 to S16 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
