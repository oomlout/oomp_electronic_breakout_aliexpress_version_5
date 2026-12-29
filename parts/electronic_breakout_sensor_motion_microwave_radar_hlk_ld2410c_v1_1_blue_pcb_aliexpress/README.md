<!-- oomp:readme:start -->
# HLK-LD2410C V1.1 presence radar

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue

Nine markers only. Antennas and posts illustrative. No copper or drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/microwave_radar/hlk_ld2410c/v1_1/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013772673692.html)

## Details

[oom.lt/c7f1d3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress) · BIP39 **side model ticket mystery** · MD5-6 `C7F1D3`

PCB outline · 22 × 16 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: microwave_radar
taxonomy_6: hlk_ld2410c
taxonomy_7: v1_1
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N007
webpage_aliexpress: https://www.aliexpress.com/item/1005013772673692.html
part_number_aliexpress: '1005013772673692'
sources: {listing: 'https://www.aliexpress.com/item/1005013772673692.html'}
title: HLK-LD2410C V1.1 presence radar
description: Blue 24 GHz presence module with two patch antennas on the sensing face and a five-pin header on
  the reverse.
variant: Blue
identity_evidence: Blue option, galleries 1-2 show two patches. Galleries 3-5 identify HLK-LD2410C V1.1 with
  a fitted straight header and four round rear contacts. Distinct from RCWL-0516.
listing_review:
  checked: '2026-12-29'
  item: '1005013772673692'
  store: GlowLiving Studio Store
  selected_variant: Blue
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Galleries 4 and 6 show a detachable cable. Seller supplies one board and one cable of variable
      colour, PCB and metal. Rear also marked HK-JL. Four lands include apparent VIN and GND. No independent
      mounting bores apparent.', 'Seller claims stationary and moving presence, Bluetooth and serial setup,
      24 GHz, up to 6 m and +/-60 degrees. Description states 5-12 V. Confirm against exact revision before
      use.']
  conflicts: ['Description gives a minimum size and a generic +/-1-3 cm allowance, unsuitable for PCB tolerances.
      Supply claim needs independent verification.']
geometry_evidence: {registration: Seller says minimum 16 x 22 mm without edge arrows. Header edge appears longer.
    Verify bare outline before assigning axes. No tolerance established., scale: 'Seller nominal minimum with
    Hi-Link Fig 5 edge assignments. G2 and G5 fit distinct edge frames. Allow 3 pixels for solder glare, compression
    and rim blur and 0.55 mm for span or centre residual on a 16 mm high tilted board. Rounded corners about
    1.5 mm from G2 tangent runs near 30 px. Thickness 1.2 illustrative. Material PCB and metal, stack and tolerances
    unknown.', front: 'G2 solder bases, not tops. Span 10.341 vs 10.16. Mean 2.585 mm. Use 2.54 pitch about
    projected centre contact at 11.22, 1.46. Reading allowance 0.83 mm.', rear: 'G3 insufficient left edge coverage
    under regulator, excluded from fit. G5 lower right and opposite upper left limits of header footprint at
    board surface approximately (539,458) and (326,534). Use diagonal midpoint (432.5,496) as estimated central
    joint registration against projected G2 OUT reflected once. Residual 0.251 mm, subject to silk and perspective
    bias. Checks orientation only. VIN through GND 7.654 mm. G5 mean 2.551, use 2.55 with X 0.95. Reading allowance
    1.17 mm. All four 0.95 mm edge offsets are within reading uncertainty. Check before layout. Front and rear
    rows are distinct with no common contact IDs. No separate mounting holes apparent.', candidate_review: 'Local
    electronic_connector_header_2_54_mm_pitch_through_hole_5_pin is straight with symbol, STEP and pad 1 square,
    pitch 2.54, drill 1.00 and width 1.70. Manual 0.9 mm holes on earlier version disagree. Pin length and underside
    copper unknown. Reject long and right-angle alternatives. Model fitted body and posts as illustration only.
    Rear lands are flush. No strip or copper transfer.'}
observed_interface: {reference: 'Gallery 1 antenna side up, solder joints at top, left to right. Header projects
    from rear.', row: TX RX OUT GND VCC}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S9a712f0cc0914c41ae87ba8c03ce498b3.pdf', status: 'Read
    listing PDF, three pages. Page 1 repeats minimum 16 × 22 mm and wide input claim. No revision-specific dimension
    drawing.'}
open_questions: ['Verify actual edges, corner radius, rear contact names, header pitch, V1.1 supply limits,
    logic levels, UART and antenna clearance.']
study_review: {checked: '2026-12-29', option: Blue, evidence: 'GlowLiving Studio Store item 1005013772673692.
    Blue option active. Rechecked all galleries, expanded description and specs and seller manual against capture
    20261229T140558918755Z. D3–8 repeat G1–6. External D1 title and D9 feedback banners viewed separately, D2
    unavailable. G2 square TX joint on left, VCC right. G3 and G5 reverse show HLK-LD2410C V1.1 HK-JL, fitted
    header and four round lands, VIN and GND apparent. Cable detachable. Magnified original G3 and G5 show no
    legible IC codes or unambiguous central land names.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005013772673692.html
  option: Blue
  question: Establish edge axes, pin spacing, UART, rear contacts and usable supply evidence for V1.1.
  sources:
  - {url: 'https://atta.szlcsc.com/upload/public/pdf/source/20240914/B05FAB673DEA8E2DA4942DF421E9CC23.pdf#page=7',
    status: matched, match: 'Hi-Link manual V1.00 dated 2022-11-07, Figs 4–6. Front matches Blue, both antenna
      patches, asymmetrical via clusters, light package at left, same five labels and square TX. Outline arrows
      and pitch consistent with G2 and listing. Fig 4 rear V1.0 differs.', finding: 'Fig 5 indicates 22 × 16
      mm, 2.54 mm pitch and text says 0.9 mm holes. Fig 6 TX, RX, active high OUT, GND, VCC. Page 8 states 5
      V, source capacity over 200 mA, 3.3 V IO output, default 256000 baud, one stop and no parity.', use: 'Corroborates
      seller size with axes, nominal header pitch and family roles only. Verify levels, firmware, hole diameters
      and power on V1.1. Keep sensing face clear, no verified keepout.'}
  - {url: 'https://atta.szlcsc.com/upload/public/pdf/source/20240914/B05FAB673DEA8E2DA4942DF421E9CC23.pdf#page=17',
    status: conflict, match: 'Same manual. Table 2 inconsistent with Fig 5, V1.0 back in Fig 4 has different
      placement and pad spacing.', finding: Table 2 gives 7 × 35 and 5 V. Page 7 and seller include 5–12 V.
      V1.0 rear calls middle contacts DM and DP., use: Reject long thin dimensions. No 12 V approval or transfer
      of V1.0 rear functions to V1.1.}
  next_check: Measure rounded outline, header and rear pads. Obtain V1.1 electrical drawing, antenna clearance
    guidance and confirm terminal roles and levels before connection.
breakout_pcb_width: 22
breakout_pcb_height: 16
thickness_mm: 1.2
corner_radius_mm: 1.5
mounting_holes: []
coordinate_system: Antenna face with TX left, joints at top. X right and Y down from virtual top left in mm.
  Reflect rear X once.
photo_metrology:
  views:
  - image: G2 gallery-02.avif 800 square
    source: Blue 16 × 22 minimum with Hi-Link Figure 5 edge arrows. Check front against four 2.54 mm gaps, rear
      against other rear view.
    face: front
    error_px: 3
    plane:
      edge_samples_px:
        top:
        - [317, 86]
        - [486, 153]
        - [649, 219]
        right:
        - [671, 258]
        - [594, 396]
        - [522, 526]
        bottom:
        - [464, 549]
        - [301, 474]
        - [139, 397]
        left:
        - [121, 344]
        - [197, 205]
        - [256, 101]
      mm:
      - [0, 0]
      - [22, 0]
      - [22, 16]
      - [0, 16]
      max_error_mm: 0.55
      check_span_px:
      - &id001 [365, 140]
      - &id002 [558, 218]
      check_span_mm: 10.16
    option: Blue
    points_px:
      J1.1: *id001
      J1.2: [412, 159]
      J1.3: [460, 179]
      J1.4: [508, 198]
      J1.5: *id002
    rows:
      J1:
        points: [J1.1, J1.2, J1.3, J1.4, J1.5]
        axis: x
  - image: G5 gallery-05.avif 800 square
    source: Blue 16 × 22 minimum with Hi-Link Figure 5 edge arrows. Check front against four 2.54 mm gaps, rear
      against other rear view.
    face: rear
    error_px: 3
    plane:
      edge_samples_px:
        top:
        - [284, 554]
        - [315, 536]
        - [536, 421]
        - [549, 414]
        right:
        - [593, 423]
        - [678, 479]
        - [745, 522]
        bottom:
        - [740, 563]
        - [622, 632]
        - [495, 702]
        left:
        - [443, 697]
        - [373, 648]
        - [284, 586]
      mm:
      - [0, 0]
      - [22, 0]
      - [22, 16]
      - [0, 16]
      max_error_mm: 0.55
      check_px: [432.5, 496]
      check_mm: [10.779149249128062, 1.4605736069860809]
    option: Blue
    points_px:
      J2.1: [590, 437]
      J2.2: [623, 458]
      J2.3: [657, 480]
      J2.4: [692, 502]
    rows:
      J2:
        points: [J2.1, J2.2, J2.3, J2.4]
        axis: y
electronics: {function: '24 GHz presence radar with serial data and configuration, logic indication and claimed
    Bluetooth.', placement_assumption: Five posts below the board. Four adjacent rear lands at left in front
    projection. Cable excluded., matching_notes: Inspected electronic_connector_header_2_54_mm_pitch_through_hole_5_pin
    footprint. Different drill in reference manual. No verified OOMP match for rear pads or ICs., unknowns: 'V1.1
    supply limits, firmware, input tolerance, pad names and continuity, exact ICs, heights and antenna clearances.'}
components:
- {item: Rear header, quantity: 1, marking: Five straight posts, status: unmatched}
- {item: Rear service lands, quantity: 4, marking: VIN and GND apparent, status: unmatched}
- {item: Patch antennas, quantity: 2, marking: Front pair, status: unmatched}
- {item: Front IC, quantity: 1, marking: Code obscured, status: unmatched}
- {item: Rear IC, quantity: 1, marking: Code obscured, status: unmatched}
- {item: Regulator candidate, quantity: 1, marking: Rear three-lead, status: unmatched}
- {item: Metal packages, quantity: 3, marking: 'Rear, functions unknown', status: unmatched}
- {item: Optical candidates, quantity: 2, marking: Opposite lower corners, status: unmatched}
- {item: SMD passives, status: unmatched, marking: Values unreadable}
interface:
  kind: mixed
  mask: Blue
  orientation: Antenna face up. TX at upper left of header.
  numbering: J1 left to right, rear J2 projected top to bottom.
  row_order: TX to VCC, then rear R1 to R4.
  placement: Posts on rear. Cable omitted.
  mounting_note: No mounting bores seen. Verify antenna clearance and rear access.
  model_note: Nine markers only. Antennas and posts illustrative. No copper or drills.
  pinout_note: Rear R1 to R4 projected through board. Verify functions and V1.1 supply before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Rear header
    location_only: true
    location_basis: G2 solder centres, rear posts. Drill in manual differs from local header.
    face: front
    pad1_mm: [6.14, 1.46]
    pitch_mm: 2.54
    marker_mm: 1.25
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5]
    signals: [TX, RX, OUT, GND, VCC]
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Rear service lands
    location_only: true
    location_basis: G5 rear lands reflected. Plating and size unconfirmed.
    face: rear
    pad1_mm: [0.95, 2.92]
    pitch_mm: 2.55
    marker_mm: 1.25
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [R1, R2, R3, R4]
    label_edge: left
  pin_descriptions: {TX: Module UART output, RX: Module UART input, OUT: High on presence, GND: Ground return,
    VCC: 'Supply, verify V1.1', R1: 'Rear VIN marking?', R2: 'Rear 2, unknown', R3: 'Rear 3, unknown', R4: 'Rear
      GND marking?'}
  survey:
  - [Header, 'Rear posts, TX left']
  - [Lands, Rear R1 to R4]
  - [Voltage, Verify V1.1 limits]
  - [Scope, No RF or copper model]
study_geometry:
  contact_relief_mm: 0.04
  basis: G2 and G5 estimates, illustrative heights, 1.25 mm markers, flat patch envelopes only. Rear posts assume
    2.5 mm insulator and 6 mm exposed. No copper, routing or radiation prediction.
  boxes:
  - [PatchL, yellow, 5, 5.55, 0, 4.05, 3.05, 0.04]
  - [PatchR, yellow, 17.12, 5.55, 0, 4.05, 3.05, 0.04]
  - [RF, charcoal, 11, 11.15, 0.06, 4.2, 4.15, 0.95]
  - [Left, ivory, 2.45, 13.7, 0, 2.65, 1.32, 0.8]
  - [Right, ivory, 20.08, 14.5, 0, 2.5, 1.25, 0.8]
  - [Cap, amber, 6.25, 14.5, 0, 1.8, 0.95, 0.7]
  - [Header, charcoal, 11.22, 1.46, -3.7, 12.7, 2.5, 2.5]
  - [RearIC, charcoal, 16.48, 10.35, -2.2, 4, 4, 1]
  - [Power, graphite, 18.65, 4.78, -2.7, 4.4, 2.25, 1.5]
  - [Can1, silver, 5.85, 13.55, -2.5, 2.65, 2, 1.3]
  - [Can2, silver, 13.85, 14.04, -1.95, 2, 1.95, 0.75]
  - [Can3, silver, 3.42, 11.84, -1.95, 1.85, 2, 0.75]
  - [Post1, silver, 6.14, 1.46, -9.7, 0.64, 0.64, 6]
  - [R1, graphite, 12.1, 14.55, 0, 0.56, 1.4, 0.45]
  - [Post2, silver, 8.68, 1.46, -9.7, 0.64, 0.64, 6]
  - [R2, graphite, 13.01, 14.55, 0, 0.56, 1.4, 0.45]
  - [Post3, silver, 11.22, 1.46, -9.7, 0.64, 0.64, 6]
  - [R3, graphite, 13.92, 14.55, 0, 0.56, 1.4, 0.45]
  - [Post4, silver, 13.76, 1.46, -9.7, 0.64, 0.64, 6]
  - [R4, graphite, 14.83, 14.55, 0, 0.56, 1.4, 0.45]
  - [Post5, silver, 16.3, 1.46, -9.7, 0.64, 0.64, 6]
  - [R5, graphite, 15.74, 14.55, 0, 0.56, 1.4, 0.45]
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
| Rear header · Five straight posts | unmatched |
| Rear service lands · VIN and GND apparent | unmatched |
| Patch antennas · Front pair | unmatched |
| Front IC · Code obscured | unmatched |
| Rear IC · Code obscured | unmatched |
| Regulator candidate · Rear three-lead | unmatched |
| Metal packages · Rear, functions unknown | unmatched |
| Optical candidates · Opposite lower corners | unmatched |
| SMD passives · Values unreadable | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
