<!-- oomp:readme:start -->
# CD74HC4067 16-channel multiplexer

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs

24 markers. No header copper or drills. Bodies illustrative.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/multiplexer/cd74hc4067/16_channel/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013760303966.html)

## Details

[oom.lt/520a37](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress) · BIP39 **faith faculty venture pride** · MD5-6 `520A37`

PCB outline · 41 × 18 mm<br>
[Part folder](./) · `electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: multiplexer
taxonomy_5: cd74hc4067
taxonomy_6: 16_channel
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N005
webpage_aliexpress: https://www.aliexpress.com/item/1005013760303966.html
part_number_aliexpress: '1005013760303966'
sources: {listing: 'https://www.aliexpress.com/item/1005013760303966.html'}
title: CD74HC4067 16-channel multiplexer
description: Blue analogue and digital switch board with 16 channel contacts opposite eight signal, address,
  enable and supply contacts.
variant: 1pcs
identity_evidence: Selected 1pcs. Galleries 2-6 and description panel 1 agree on a blue board, two holes flanking
  the shorter row, a 24-lead IC and 16-Channel Analog Multiplexer legend.
listing_review:
  checked: '2026-12-29'
  item: '1005013760303966'
  store: ZC Technology Store
  selected_variant: 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations: ['Gallery 3 shows the bare back, galleries 4-5 show unpopulated pads, square GND, a resistor
      marked 103 and a small component across the supply. IC marking appears HC4067, full suffix uncertain.',
    'Panel 1 describes bidirectional switching between GND and VCC, 2-6 V operation, 70 ohm on resistance and
      6 ns break before make at 4.5 V. Seller claims only.']
  conflicts: [Gallery 1 has distorted lettering and a different package. Use gallery 5 and panel 1. Pin summary
      says DIG but photo and prose say SIG., Specifications classify as a voltage regulator and give -40 to
      +85 degrees C. Description says -55 to +125 degrees C. Neither verified.]
breakout_pcb_width: 41
breakout_pcb_height: 18
geometry_evidence: {registration: 'Gallery 6 and panel 1 give 41 mm along the 16 contacts and 18 mm across the
    board. Component side up, two bores at top, C15 at lower left. Seller nominal only. Tolerance unknown.',
  scale: 'D1 and G6 arrows at bare PCB edges. Use separate projective frames on 1000 × 7798 D1, actual corners
    excluding edge thickness. Allow ±3 px per pick for edge blur, glare and opening wall. Nominal dimensions,
    no stated tolerance. Square corners per G3–5, 1.6 mm thickness illustrative. Material unspecified.', checks: 'G5
    detailed D1 view projects 15 channel intervals to 38.45 mm. G3 reverse projects 38.49. Both within 0.6 mm
    of 38.10 comparison. Controls mean 2.560 front, 2.566 rear. Channel means 2.564 and 2.566. Mirrored square
    GND at upper right and both corner openings align. Use the clearer front centres and projected pitch rounded
    to 2.56, with reading allowances 1.13 front and 1.23 mm rear. Row pitch is an estimate, not a revised header
    standard.', mounting: 'Front near inner left rim (76,3192)–(156,3192) and (116,3155)–(116,3230) give 3.73
    and 3.82. Back same bore (285,7629)–(368,7629) and (327,7593)–(327,7667) give 3.75 and 3.72. Right opening
    appears same size. Use 3.75 mm tentative diameter. Web at top 0.675 mm and right 0.715 mm within image uncertainty.
    Check both before mounting.', candidate_review: 'Local electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    with square at GND and 16_pin with square at either end both have 1.7 mm lands and 1 mm drills. Top measured
    centres at 1.09 to 1.11 mm from edge give only 0.24 to 0.26 mm candidate gap versus 0.50 rule. Lower row
    ends measured 1.25 and 1.30 mm from side edges give 0.40 and 0.45 mm. Both lower endpoints are round. No
    fitted strips. Contact copper, plating and bores unresolved. Retain observed locations only.'}
observed_interface: {reference: 'Gallery 5 and panel 1 front, left to right.', upper: SIG S3 S2 S1 S0 EN VCC
    GND, lower: C15 C14 C13 C12 C11 C10 C9 C8 C7 C6 C5 C4 C3 C2 C1 C0, functions: 'Panel 1 identifies SIG as
    common, S0-S3 as binary address, EN high as disconnect, C0-C15 as selectable channels, VCC and GND as supply
    and return.'}
open_questions: ['Derive bore centres and diameter, both pitches, row offsets and thickness. Confirm IC suffix,
    enable polarity, resistor connection and ratings.']
study_review: {checked: '2026-12-29', option: 1pcs, evidence: 'ZC Technology Store 1005013760303966. Switched
    5pcs to 1pcs and checked six photos, magnified cover, G3 rear, G5 front and both expanded sections against
    capture 20261229T011013445713Z. D1 includes full-resolution front, underside, pin text and 41 × 18 mm arrows
    as G6. D2 store feedback only. Reject G1 distorted channel legends and four-sided package. G2–6 show a blue
    board with two bores flanking eight control positions opposite 16 channels. G5 square GND, 103 resistor,
    small tan component, pin dot toward C6. Reads HC4067 family at best. Use SIG on silk over DIG in D1 list.
    Voltage regulator category and conflicting temperatures remain unverified.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005013760303966.html
  option: 1pcs
  question: Verify the address and enable roles and check spacing and outline against sources with the same
    channel count.
  sources:
  - {url: 'https://www.ti.com/lit/ds/symlink/cd74hc4067.pdf', status: matched, match: CD74HC4067 family named
      in D1. Exact manufacturer and suffix on the selected package unknown., finding: 'TI Rev D. Four selects,
      high enable isolates switches and one bidirectional common. PW 24-lead option has a 7.8 by 6.4 mm overall
      footprint.', use: 'Family roles only. No claim of tested ratings, exact package, routing or manufacturer.'}
  - {url: 'https://www.bastelgarage.ch/16-channel-analog-digital-multiplexer-mux-cd74hc4067', status: candidate,
    match: '16 channels plus the SIG S3 S2 S1 S0 EN VCC GND group, same advertised 41 × 18. No board revision
      match.', finding: Lists RM 2.54 mm and 2.2 mm overall third dimension., use: Independent pitch comparison.
      No thickness or drill transfer.}
  - {url: 'https://www.openimpulse.com/blog/products-page/product-category/cd74hc4067-16-channel-analog-multiplexer-module/',
    status: conflict, match: 'Same family, incompatible short side.', finding: 41 × 14 × 3 mm., use: Reject
      narrower module dimensions.}
  next_check: Measure both headers and bores. Read package and check resistor net, control order and disconnect
    level before use.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.75
mounting_holes:
- [-17.87, 6.45]
- [17.91, 6.45]
coordinate_system: G5 front, two bores at top. Upper left in mm, X right Y down. Mounting offsets from centre
  Y up. Rotate rear to put short row up then reflect X once.
photo_metrology:
  views:
  - image: D1 description-01.avif 1000 × 7798, front
    face: front
    option: 1pcs
    source: G6 and D1 bare outline arrows. Bastelgarage 41 × 18 module 2.54 mm grid as comparison across 15
      channels.
    error_px: 3
    plane:
      px:
      - [61, 3142]
      - [941, 3143]
      - [948, 3502]
      - [51, 3500]
      mm:
      - [0, 0]
      - [41, 0]
      - [41, 18]
      - [0, 18]
      check_span_px:
      - [79, 3472]
      - [919, 3472]
      check_span_mm: 38.1
      max_error_mm: 0.6
    bounds_px:
    - [61, 3142]
    - [941, 3143]
    - [948, 3502]
    - [51, 3500]
    points_px:
      H1: [116, 3192]
      H2: [886, 3193]
      J1.1: [308, 3164]
      J1.2: [363, 3164]
      J1.3: [418, 3164]
      J1.4: [472, 3164]
      J1.5: [527, 3164]
      J1.6: [582, 3164]
      J1.7: [637, 3164]
      J1.8: [693, 3164]
      J2.1: [79, 3472]
      J2.2: [135, 3472]
      J2.3: [191, 3472]
      J2.4: [247, 3472]
      J2.5: [303, 3472]
      J2.6: [359, 3472]
      J2.7: [415, 3472]
      J2.8: [471, 3472]
      J2.9: [526, 3472]
      J2.10: [582, 3472]
      J2.11: [638, 3472]
      J2.12: [694, 3472]
      J2.13: [750, 3472]
      J2.14: [806, 3472]
      J2.15: [862, 3472]
      J2.16: [919, 3472]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16]
  - image: D1 description-01.avif 1000 × 7798, rear
    face: rear
    option: 1pcs
    source: G6 and D1 bare outline arrows. Bastelgarage 41 × 18 module 2.54 mm grid as comparison across 15
      channels.
    error_px: 3
    plane:
      px:
      - [949, 7145]
      - [326, 7704]
      - [50, 7453]
      - [675, 6914]
      mm:
      - [0, 0]
      - [41, 0]
      - [41, 18]
      - [0, 18]
      check_span_px:
      - [89, 7453]
      - [676, 6946]
      check_span_mm: 38.1
      max_error_mm: 0.6
    bounds_px:
    - [949, 7145]
    - [326, 7704]
    - [50, 7453]
    - [675, 6914]
    points_px:
      H1: [327, 7629]
      H2: [871, 7144]
      J1.1: [488, 7525]
      J1.2: [528, 7489]
      J1.3: [567, 7455]
      J1.4: [606, 7420]
      J1.5: [645, 7385]
      J1.6: [683, 7350]
      J1.7: [722, 7316]
      J1.8: [760, 7280]
      J2.1: [89, 7453]
      J2.2: [130, 7418]
      J2.3: [170, 7383]
      J2.4: [210, 7348]
      J2.5: [251, 7314]
      J2.6: [290, 7280]
      J2.7: [330, 7245]
      J2.8: [369, 7212]
      J2.9: [408, 7178]
      J2.10: [447, 7145]
      J2.11: [485, 7111]
      J2.12: [524, 7077]
      J2.13: [562, 7044]
      J2.14: [600, 7011]
      J2.15: [638, 6978]
      J2.16: [676, 6946]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16]
electronics: {function: 'Bidirectional common and 16 switched channels, four address lines and a disconnect
    control.', placement_assumption: 'Two empty rows, square GND at top right. G5 front with C15 left. No posts
    installed.', matching_notes: 'Inspected OOMP electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    and electronic_connector_header_2_54_mm_pitch_through_hole_16_pin symbols, straight footprints and STEP
    availability. Land shapes and margins unsupported. No connector bodies. Visible IC lead pitch about 0.65
    mm. OOMP 74HCT4067PW118 differs in family and CD4067BM96 is a 1.27 mm SOIC. Neither assigned.', unknowns: 'Manufacturer,
    suffix, ratings, resistor connection, capacitor value, through-hole finish, clearances and continuity.'}
components:
- {item: Control row, quantity: 1, marking: '8 holes, square GND', status: unmatched}
- {item: Channel row, quantity: 1, marking: 16 round positions, status: unmatched}
- {item: Switch IC, quantity: 1, marking: 'HC4067, 24 leads', status: unmatched}
- {item: Resistor, quantity: 1, marking: '103, likely 10 kΩ', status: unmatched}
- {item: Capacitor candidate, quantity: 1, marking: Unmarked by VCC, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Component side. Bores up, square GND at right.
  numbering: Read upper then lower row from left to right.
  row_order: SIG to GND then C15 down to C0.
  placement: No strips fitted.
  mounting_note: Two estimated bores. Check diameter and edge webs before mounting.
  model_note: 24 markers. No header copper or drills. Bodies illustrative.
  pinout_note: 24 locations only. Check row spacing, copper, holes and control logic on a sample.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    inventory_item: Control row
    location_only: true
    location_basis: D1 centres on both faces. No copper dimensions or finished hole sizes.
    face: front
    pad1_mm: [11.54, 1.1]
    pitch_mm: 2.56
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [SIG, S3, S2, S1, S0, EN, VCC, GND]
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_16
    inventory_item: Channel row
    location_only: true
    location_basis: D1 centres on both faces. No copper dimensions or finished hole sizes.
    face: front
    pad1_mm: [1.25, 16.57]
    pitch_mm: 2.56
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    signals: [C15, C14, C13, C12, C11, C10, C9, C8, C7, C6, C5, C4, C3, C2, C1, C0]
    label_edge: bottom
  pin_descriptions: {SIG: Bidirectional common, S3: Address bit 3, S2: Address bit 2, S1: Address bit 1, S0: Address
      bit 0, EN: High disconnects all, VCC: Supply rail, GND: Ground return, C0: Switched channel 0, C1: Switched
      channel 1, C2: Switched channel 2, C3: Switched channel 3, C4: Switched channel 4, C5: Switched channel
      5, C6: Switched channel 6, C7: Switched channel 7, C8: Switched channel 8, C9: Switched channel 9, C10: Switched
      channel 10, C11: Switched channel 11, C12: Switched channel 12, C13: Switched channel 13, C14: Switched
      channel 14, C15: Switched channel 15}
  survey:
  - [Common, 'SIG, not DIG on silk']
  - [Control, High EN disconnects]
  - [Channels, C15 at lower left]
  - [Scope, '24 markers, no copper']
study_geometry:
  contact_relief_mm: 0.04
  basis: D1 G5 front package bounds estimated. Dot toward C6. Heights, 1.35 mm discs and 0.04 mm relief illustrative,
    no copper. Leads shown for clearance only.
  boxes:
  - [Switch, charcoal, 20.5, 8.35, 0.15, 4.55, 7.85, 1.05]
  - [R, graphite, 14.1, 6.2, 0, 2.3, 1.2, 0.75]
  - [C, ivory, 29.45, 6.2, 0, 2.3, 1.2, 0.85]
  - [Lead0_0, silver, 17.75, 4.75, 0, 0.96, 0.3, 0.28]
  - [Lead0_1, silver, 17.75, 5.4, 0, 0.96, 0.3, 0.28]
  - [Lead0_2, silver, 17.75, 6.05, 0, 0.96, 0.3, 0.28]
  - [Lead0_3, silver, 17.75, 6.7, 0, 0.96, 0.3, 0.28]
  - [Lead0_4, silver, 17.75, 7.35, 0, 0.96, 0.3, 0.28]
  - [Lead0_5, silver, 17.75, 8.0, 0, 0.96, 0.3, 0.28]
  - [Lead0_6, silver, 17.75, 8.65, 0, 0.96, 0.3, 0.28]
  - [Lead0_7, silver, 17.75, 9.3, 0, 0.96, 0.3, 0.28]
  - [Lead0_8, silver, 17.75, 9.95, 0, 0.96, 0.3, 0.28]
  - [Lead0_9, silver, 17.75, 10.6, 0, 0.96, 0.3, 0.28]
  - [Lead0_10, silver, 17.75, 11.25, 0, 0.96, 0.3, 0.28]
  - [Lead0_11, silver, 17.75, 11.9, 0, 0.96, 0.3, 0.28]
  - [Lead1_0, silver, 23.25, 4.75, 0, 0.96, 0.3, 0.28]
  - [Lead1_1, silver, 23.25, 5.4, 0, 0.96, 0.3, 0.28]
  - [Lead1_2, silver, 23.25, 6.05, 0, 0.96, 0.3, 0.28]
  - [Lead1_3, silver, 23.25, 6.7, 0, 0.96, 0.3, 0.28]
  - [Lead1_4, silver, 23.25, 7.35, 0, 0.96, 0.3, 0.28]
  - [Lead1_5, silver, 23.25, 8.0, 0, 0.96, 0.3, 0.28]
  - [Lead1_6, silver, 23.25, 8.65, 0, 0.96, 0.3, 0.28]
  - [Lead1_7, silver, 23.25, 9.3, 0, 0.96, 0.3, 0.28]
  - [Lead1_8, silver, 23.25, 9.95, 0, 0.96, 0.3, 0.28]
  - [Lead1_9, silver, 23.25, 10.6, 0, 0.96, 0.3, 0.28]
  - [Lead1_10, silver, 23.25, 11.25, 0, 0.96, 0.3, 0.28]
  - [Lead1_11, silver, 23.25, 11.9, 0, 0.96, 0.3, 0.28]
  cylinders:
  - [Index, graphite, 21.6, 10.95, 1.2, 0.56, 0.04]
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
| Control row · 8 holes, square GND | unmatched |
| Channel row · 16 round positions | unmatched |
| Switch IC · HC4067, 24 leads | unmatched |
| Resistor · 103, likely 10 kΩ | unmatched |
| Capacitor candidate · Unmarked by VCC | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
