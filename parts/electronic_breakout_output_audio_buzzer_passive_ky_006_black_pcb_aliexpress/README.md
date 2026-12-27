<!-- oomp:readme:start -->
# KY-006 passive buzzer module

AI-generated CAD images and instructions. Errors possible.

## Summary

KY-006 passive buzzer

Five markers. Case and leads approximate. No contact drills or vent cut.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/buzzer/passive/ky_006/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006181524488.html)

## Details

[oom.lt/5184e9](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_buzzer_passive_ky_006_black_pcb_aliexpress) · BIP39 **face chef effort follow** · MD5-6 `5184E9`

PCB outline · 15 × 18.5 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_buzzer_passive_ky_006_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: buzzer
taxonomy_6: passive
taxonomy_7: ky_006
taxonomy_8: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 87
webpage_aliexpress: https://www.aliexpress.com/item/1005006181524488.html
part_number_aliexpress: '1005006181524488'
sources:
  listing: https://www.aliexpress.com/item/1005006181524488.html
title: KY-006 passive buzzer module
description: Black passive buzzer board with three-pin header and top sound opening.
variant: KY-006 passive buzzer
identity_evidence: Seller title identifies KY-006 passive buzzer and photo shows black
  three-pin board.
listing_review:
  checked: '2026-12-22'
  item: '1005006181524488'
  store: AITEXM ROBOT Choice Store
  selected_variant: Single pictured KY-006 module
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Black PCB with cylindrical buzzer and central top opening; three pins project
    from one end.
  - A mounting hole appears at the opposite end.
  conflicts: []
open_questions:
- Verify PCB and buzzer dimensions, sound opening, header pinout and mounting hole
  location.
recovery_attempts:
  - checked: '2026-12-23'
    option: Single pictured KY-006 module
    images: 'Exact configured listing front and side gallery photographs.'
    observations: 'A fitted three-pin header projects from one edge, a cylindrical buzzer sits above the black carrier, and a separate PCB hole is visible at the opposite end. Seller identifies a passive buzzer but does not provide carrier or housing dimensions.'
    limits: 'No verified PCB dimension or pitch calibrates the board plane; the raised buzzer diameter cannot serve as a coplanar reference, and the full physical header mapping is not established.'
    needed: 'Measured PCB, hole and three header centres, complete pin mapping and buzzer envelope.'
study_review:
  checked: '2026-12-27'
  option: Single pictured KY-006 module
  evidence: >-
    AITEXM ROBOT Choice Store 1005006181524488. Single product, no selector.
    Gallery 1 and 5 show black PCB, top opening, S at left and minus
    at right with header down. Gallery 2 resolves TWO openings opposite
    the row and a separate pair of lands beside plus and minus at the
    case. Gallery 3 shows S and plus, 4 the wall and projecting pins.
    Description repeats gallery 1, 4, 2 and 3. No manual. Voltage
    regulator and SMD entries conflict with pictured assembly.
  uncertainty: >-
    Verify the dimensions, rear pattern, header pitch, unmarked middle pin,
    polarity, passive operation and drive limits on a sample. Drawing only.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006181524488.html
  option: Single pictured KY-006 module
  question: Can the board size and three header seats be checked independently of the elevated transducer?
  sources:
  - url: https://www.xcluma.com/ky-006-ky006-small-passive-buzzer-module
    status: matched
    match: BE-002542 black two-hole PCB with S left, minus right, two-level body and offset plus and minus lands. Front BE-02-2542 and rear BE-04-2542.
    finding: PCB size 18.5 by 15 mm. Hole spacing and diameter claims of 10 and 3 mm disagree with photos from both sellers.
    use: Bare size and reflected row locations only. Reject printed bore figures. Verify delivered revision.
  - url: https://funduino.com/en/products/ky-006-passive-buzzer-alarm-module-for-arduino
    status: candidate
    match: Same three-pin family. Larger holes and different rear land pattern.
    finding: Claims 2.54 mm pitch and unused centre.
    use: Pitch comparison only. Do not assign centre.
  - url: https://smartqat.com/products/passive-buzzer-module-5v
    status: candidate
    match: Similar carrier with extra Keyes lettering.
    finding: Also quotes 18.5 by 15 mm.
    use: Size comparison only.
  - url: https://shillehtek.com/products/ky-006-passive-piezo-buzzer-alarm-module-for-arduino-projects
    status: conflict
    match: Larger plated bores without the same visible buzzer lands.
    finding: Similar overall dimensions do not resolve this pattern.
    use: No transfer.
  - url: https://forum.arduino.cc/t/passive-buzzer-ky-006-wiring/876043
    status: conflict
    match: MH marked reverse differs in hole pattern and spacing.
    finding: Other revisions circulate under this name.
    use: No transfer of rear or wiring.
  next_check: Measure both openings, pin centres, vent clearance and thickness. Check polarity and middle contact by continuity.
breakout_pcb_width: 15
breakout_pcb_height: 18.5
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-5.64,7.35],[5.97,7.44]]
hole_diameter_mm: 1.8
coordinate_system: Header down, S left. Millimetres right and down from top left except bores right and up from centre.
geometry_evidence:
  scale: >-
    Use Xcluma explicit PCB dimensions with short side parallel to header.
    Square corners and 1.6 mm laminate assumed. Material and tolerances unknown.
    Three exposed primary corners alone give 11.49 mm across openings.
    Compare 11.74 and 11.77 on the two Xcluma faces. Reflected rear header
    span 5.31 vs nominal 5.08. Allow 0.70 and 0.65 mm for roughly 3 to
    4 px picking uncertainty at both ends and corners.
  registration: >-
    Gallery 2 near affine front with one hidden corner. Transfer H2 from rear.
    Reserved H1 and both buzzer lands differ by 0.11, 0.27 and 0.56 mm.
    Edge residuals below 0.14 mm. Conservative reading allowances about
    1.03, 1.25 and 2.41 mm respectively across three views. These exclude
    lens distortion, seller error and revision differences.
  holes: >-
    Gallery 2 openings near 48 by 35 and 46 by 33 px. Projected principal
    diameters about 1.79 by 1.73 and 1.70 by 1.64 mm. Xcluma front about
    1.93 and 1.87 mm. Use 1.8 only for illustration. Estimated side webs
    0.96 and 0.63, top webs 1.00 and 0.91 mm within reading uncertainty.
    No fastener fit or purpose established.
  contacts: >-
    Rear J1 centres from left to right project to [5.16,17.25], [7.86,17.20]
    and [10.47,17.16]. Straighten at first Y using half the outer span.
    Check 1.25 mm to bottom edge. Buzzer lands use primary centres only.
    P1 to P4 along the central axis of the comparison rear may be solder
    joints or alternate leads. Hidden on primary. Do not assume another
    connector or replicate unconfirmed holes.
  clearance: >-
    Top opening about 68 px across a 330 px raised lid in gallery 2 and
    45 across 233 px in comparison. Use ratio only. Check case diameter,
    sound path, pin reach and full height physically.
photo_metrology:
  views:
  - image: Xcluma BE-02-2542 front at 800 square
    option: Single pictured KY-006 module
    source: PCB size on the same listing. Check corner bore spacing against gallery 2. Exclude raised row and rim from scale.
    face: front
    error_px: 3
    plane:
      px: [[215,495],[270,256],[584,335],[517,576]]
      mm: [[0,0],[15,0],[15,18.5],[0,18.5]]
      check_span_px: [[248,474],[293,287]]
      check_span_mm: 11.49
      max_error_mm: 0.7
    bounds_px: [[215,495],[270,256],[584,335],[517,576]]
    points_px:
      H1: [248,474]
      H2: [293,287]
      A: [232,474]
      B: [264,474]
      C: [277,287]
      D: [309,287]
  - image: Xcluma BE-04-2542 rear at 800 square
    option: Single pictured KY-006 module
    source: Bare face opposite header plastic, same size reference. Check against two candidate header intervals. Reflect X.
    face: rear
    error_px: 4
    plane:
      px: [[195,487],[228,243],[574,321],[505,570]]
      mm: [[0,0],[15,0],[15,18.5],[0,18.5]]
      check_span_px: [[525,407],[500,494]]
      check_span_mm: 5.08
      max_error_mm: 0.65
    bounds_px: [[195,487],[228,243],[574,321],[505,570]]
    points_px:
      H1: [255,284]
      H2: [227,475]
      J1.1: [525,407]
      J1.2: [512,452]
      J1.3: [500,494]
      J2.1: [309,335]
      J3.1: [287,450]
      P1: [293,396]
      P2: [323,402]
      P3: [356,412]
      P4: [428,431]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3]}
  - image: Primary gallery 2, 800 square
    option: Single pictured KY-006 module
    source: Exposed top face excluding wall. Register by three bare corners and minus side hole. Check plus side hole, buzzer lands and edges.
    face: front
    error_px: 4
    affine_front:
      size_mm: [15,18.5]
      rear:
        image: Xcluma BE-04-2542 rear at 800 square
        option: Single pictured KY-006 module
        error_px: 4
        corners_px: [[195,487],[228,243],[574,321],[505,570]]
        vias_px: {H1: [255,284], H2: [227,475], BZ_A: [309,335], BZ_B: [287,450]}
      hidden_corner: 2
      visible_corners_px: [[293,678],[58,435],[710,460]]
      edge_checks_px: {left: [494,574], top: [180,560], right: [167,379], bottom: [675,428]}
      vias_px: {H1: [307,626], H2: [125,441], BZ_A: [342,556], BZ_B: [221,445]}
      transfer: H2
      checks: [H1,BZ_A,BZ_B]
      max_error_mm: 0.7
    points_px:
      H1: [307,626]
      H2: [125,441]
      J2.1: [342,556]
      J3.1: [221,445]
      H1a: [283,626]
      H1b: [331,626]
      H1c: [307,609]
      H1d: [307,644]
      H2a: [102,441]
      H2b: [148,441]
      H2c: [125,424]
      H2d: [125,457]
electronics:
  function: Seller identifies passive sounder. Confirm drive and polarity.
  placement_assumption: Bent pins project below the PCB. Leave central sound opening clear.
  matching_notes: >-
    OOMP short and long right-angle 2.54 mm three-pin headers have symbols
    and STEP but the bend, seat, pitch and drills remain uncertain.
    No exact transducer identified. All five contacts are drawing markers.
  unknowns: Middle connection, buzzer technology, net mapping, drive limits and hidden rear joints.
components:
- {item: Bent header, quantity: 1, marking: S and minus, status: unmatched}
- {item: Short candidate, marking: Grid only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin}
- {item: Long candidate, marking: Verify length, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin}
- {item: Sounder, quantity: 1, marking: Plus on lid, status: unmatched}
- {item: Solder lands, quantity: 2, marking: Plus and minus, status: unmatched}
interface:
  kind: mixed
  mask: Black
  land_location_note: Case hides copper and any slots. Rectangles show estimated centres only.
  orientation: Header down, S left, sound opening facing viewer.
  numbering: Header left to right then two lands by the case.
  row_order: S MID NEG then BZ_A and BZ_B.
  placement: Reflected rear header estimate and two front lands.
  mounting_note: Two small openings. Check edge webs and case clearance.
  model_note: Five markers. Case and leads approximate. No contact drills or vent cut.
  pinout_note: Verify MID and polarity. Case lands are separate from header pins.
  survey:
  - [Header, S left and minus right.]
  - [Middle, Unmarked.]
  - [Case, Plus at left land.]
  - [Check, Keep vent clear.]
  pin_descriptions:
    S: Signal mark. Check drive.
    MID: Unmarked. Verify continuity.
    NEG: Minus mark. Check return.
    BZ_A: Plus by case. Verify lead.
    BZ_B: Minus by case. Verify lead.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_3, inventory_item: Bent header, location_only: true, face: rear, location_basis: Estimated from three reflected joints. Check pitch and bend., pad1_mm: [5.16,17.25], pitch_mm: 2.655, marker_mm: 1.1, angle: 90, direction: 1, pads: [1,2,3], signals: [S,MID,NEG], label_edge: bottom}
  - {ref: J2, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [1.2,1.0], pad1_mm: [4,4.92], pitch_mm: 1, angle: 0, direction: 1, pads: [1], signals: [BZ_A], label_edge: top}
  - {ref: J3, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [1.2,1.0], pad1_mm: [11.23,4.52], pitch_mm: 1, angle: 0, direction: 1, pads: [1], signals: [BZ_B], label_edge: top}
study_geometry:
  basis: >-
    Two illustrative tiers around 12.5 mm outside diameter. Height assumed
    8.5 mm. Thin dark disc locates vent only. Assumed header reach near
    6 mm and straight tails omit bends. Contact relief illustrative.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 7.815, 17.25, 0, 7.85, 2.54, 2.5]
  - [Pin1, silver, 5.16, 21.42, 1, 0.6, 5.8, 0.6]
  - [Pin2, silver, 7.815, 21.42, 1, 0.6, 5.8, 0.6]
  - [Pin3, silver, 10.47, 21.42, 1, 0.6, 5.8, 0.6]
  cylinders:
  - [Base, charcoal, 7.65, 9.35, 0.05, 6.25, 2.5]
  - [Sounder, graphite, 7.65, 9.35, 2.55, 6.05, 6]
  - [Vent, charcoal, 7.65, 9.35, 8.55, 1.23, 0.05]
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
| Bent header · S and minus | unmatched |
| [Short candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Sounder · Plus on lid | unmatched |
| Solder lands · Plus and minus | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
