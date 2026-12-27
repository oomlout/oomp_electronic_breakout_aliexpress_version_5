<!-- oomp:readme:start -->
# KY-003 Hall magnetic switch module

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

1pcs option, black PCB

Nine markers and approximate bodies. No wiring, contact drills or bends.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/magnetic/hall_switch/ky_003/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006396288261.html)

## Details

[oom.lt/a0f7c7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress) · BIP39 **path sail sibling system** · MD5-6 `A0F7C7`

PCB outline · 14.62 × 18.49 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: magnetic
taxonomy_5: hall_switch
taxonomy_6: ky_003
taxonomy_7: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 72
webpage_aliexpress: https://www.aliexpress.com/item/1005006396288261.html
part_number_aliexpress: '1005006396288261'
sources:
  listing: https://www.aliexpress.com/item/1005006396288261.html
title: KY-003 Hall magnetic switch module
description: Black three-pin Hall switch breakout with a sensing package extending
  beyond the board edge.
variant: 1pcs option, black PCB
identity_evidence: Seller title identifies KY-003 Hall sensor; image shows a black
  PCB with three-pin header and a three-lead sensor package extending from the opposite
  edge.
listing_review:
  checked: '2026-12-22'
  item: '1005006396288261'
  store: YouKeyi Store
  selected_variant: 1pcs
  source: Exact AliExpress listing in visible in-app browser and selected option photograph.
  observations:
  - The sensor package projects past the edge opposite the three-pin header; the active
    magnetic face is not established by the image.
  - A board mounting hole is visible near the sensing end.
  - Expanded seller text claims a 3144-series Hall switch and digital output, but
    gives no board measurements or complete physical header map.
  - Selected photo shows two holes near the sensor end; only S and a minus marking
    are visible near the three-pin header.
  conflicts: []
open_questions:
- Identify the centre header contact and verify complete physical signal map by continuity;
  measure PCB, both holes and projecting sensor package.
- Confirm sensor marking, sensitive face and magnetic polarity.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1pcs
    images: 'Exact configured listing selected black KY-003 option.'
    observations: 'The selected photograph shows three fitted header contacts, two holes in the black PCB near the opposite edge and a Hall package projecting on three leads. S and minus silkscreen are visible, but the centre contact function is not established.'
    limits: 'No selected bare PCB size, hole diameter or verified pitch supplies a metric board-plane reference; the projecting package is not part of the board edge.'
    needed: 'Measured PCB and two holes and three header centres, physical contact mapping and sensor package clearance.'
study_review:
  checked: '2026-12-27'
  option: 1pcs
  evidence: >-
    YouKeyi Store 1005006396288261. Selected and read back Color 1pcs.
    Gallery 1 and only Description panel show the same black carrier,
    projecting three-lead package, two holes, LED and R1 marked 102.
    Header reads minus at left, S at right with sensor at top.
    Gallery 2 shows a plus beside the middle pin but a different lead
    extension and silk. Gallery 3 reverse shows three header joints,
    six open auxiliary holes in two rows and three fitted switch joints.
    Each open row has a square land at right viewed from the front.
    Sensor-end row has a minus at right, inner row S at right.
    Expanded text claims 3144 series with open collector. Specifications
    say switching transducer. Porcelain entry does not establish PCB stock.
  uncertainty: >-
    Nine drawing positions only. Assumed 2.54 mm grid. Verify the centre
    pin, both auxiliary rows, supply, indicator wiring and actual polarity.
    Measure both bores, all contacts, package extension and board on sample.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006396288261.html
  option: 1pcs
  question: Do the black KY-003 dimensions and header labels agree with this revision?
  sources:
  - url: https://synacorp.my/v3/en/index.php?controller=attachment&id_attachment=734
    status: candidate
    match: Page 1 black two-hole carrier with LED left, two extra triplets and right S.
    finding: Board dimensions 18.5 by 15 mm. No edge arrows. Later text calls the signal analog despite the digital introduction.
    use: Check nominal aspect and inferred size only. No voltage or pin map transfer.
  - url: https://www.blue-pcb.com/products/ky-003-hall-magneticfield-sensor-module
    status: candidate
    match: Product photo 99187578-1-500x500 has same two spare triplets, square lands, minus and S. Resistor appears 681 versus selected 102.
    finding: Lists same 18.5 by 15 mm and describes centre power. 680 ohms in text differs from selected marking.
    use: Possible centre supply only. Two sources may share dimensions. Keep MID unresolved.
  next_check: Verify pin order by continuity and measure spacing, edge webs and overhang on delivered 1pcs carrier.
breakout_pcb_width: 14.62
breakout_pcb_height: 18.49
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-4.94,6.865],[4.97,6.905]]
hole_diameter_mm: 2.3
coordinate_system: Sensor at top and LED left. Millimetres right and down from top left. Bores right and up from centre.
geometry_evidence:
  scale: >-
    Gallery 3 almost normal rear face, rotate then reflect X once.
    Approximately 264 by 334 px excluding edge thickness. Rear header
    intervals 45.7 and 46.1 px with under 1 px drift. 2.54 assumption
    yields 14.62 by 18.49 mm, reading allowances 1.38 and 1.65 mm
    excluding scale and distortion. Auxiliary spans project to 4.98
    and 5.03 versus 5.08 nominal. Assume square corners, 1.6 stock,
    laminate and tolerances unconfirmed.
  cross_check: >-
    Gallery 1 front corners [448,230] [602,444] [334,610] [180,389]
    projected onto the rear estimate. Bore centres [442,279] [547,426]
    give [2.19,2.03] [12.19,2.05]. Open lower row [337,393] [363,431]
    [390,469] gives X 4.63 to 9.71 near Y 11.1. Upper row [433,338]
    [459,374] [486,413] gives X 4.76 to 9.83 near Y 4.55.
    Within 0.4 mm of reflected positions. Allow 4 px on oblique face.
    Header seats concealed on front. Use rear only for model.
  holes: >-
    Gallery 3 bright inner widths near y292 x429 to 469 and y364
    x264 to 306. About 2.3 mm ignoring wall and glint. Estimated outer
    webs near 1.2 mm. Both webs of each hole fall inside the 1.38
    and 1.65 mm reading allowances. Measure before drilling. Check
    fastener, head and lead clearance physically.
  clearance: >-
    Rear package about 66 px wide and 51 long. Outermost edge about
    90 px past laminate. Other views show different lead lengths.
    Reserve more room until measured. Three fitted joints between
    the unfilled rows are component leads. No extra header inferred.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin
    pitch_mm: 2.54
    basis: Fitted three-way bent header. Three underside joints at PCB surface and two more rows with similar pitch. Exclude tips, housing and Hall leads.
    limits: A 2 mm pitch would shrink both axes by 21 percent and conflict with comparison PCB dimensions. Multiply all lengths by true pitch divided by 2.54 and check against sample.
  corroboration:
  - {source: Synacorp page 1 board dimensions, option: 1pcs, independent: false, span: width, mm: 15, error_mm: 0.5}
  - {source: Synacorp page 1 board dimensions, option: 1pcs, independent: false, span: height, mm: 18.5, error_mm: 0.5}
  views:
  - image: Gallery 3 rear 800 x 800
    option: 1pcs
    source: Rotate black laminate with sensor at top. Reflect X to put square auxiliary pads to right.
    face: rear
    straight_on: true
    axis: x
    error_px: 3
    corners_px: [[229,343],[470,236],[609,540],[367,647]]
    pitch_points: [J1.1,J1.2,J1.3]
    points_px:
      J1.1: [511,535]
      J1.2: [469,553]
      J1.3: [427,572]
      J2.1: [475,456]
      J2.2: [434,474]
      J2.3: [393,493]
      J3.1: [426,350]
      J3.2: [385,368]
      J3.3: [343,387]
      H1: [450,292]
      H2: [286,364]
      Q1: [449,400]
      Q2: [408,420]
      Q3: [366,436]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3]}
      J2: {axis: x, points: [J2.1,J2.2,J2.3]}
      J3: {axis: x, points: [J3.1,J3.2,J3.3]}
electronics:
  function: Magnetic switch with indicator. Confirm actual device type and pull-up.
  placement_assumption: Header projects below PCB. Sensor extends above top edge on three leads.
  matching_notes: >-
    Both OOMP right-angle three-pin lengths have symbols, 2.54 grids
    and STEP. Exact bend, length and drilling unknown. Neither matches
    the two loose rows as fitted hardware. Use observed positions only.
  unknowns: Middle pin, output stage, supply limits, auxiliary connections, active face and sensor marking.
components:
- {item: Bent header, quantity: 1, marking: Minus and S, status: unmatched}
- {item: Short candidate, marking: Grid only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin}
- {item: Long candidate, marking: Verify length, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin}
- {item: Lower holes, quantity: 3, marking: S at right, status: unmatched}
- {item: Upper holes, quantity: 3, marking: Minus at right, status: unmatched}
- {item: Hall switch, quantity: 1, marking: 3144 series per seller, status: unmatched}
- {item: Indicator, quantity: 1, marking: L, status: unmatched}
- {item: Resistor, quantity: 1, marking: R1 102, status: unmatched}
interface:
  kind: mixed
  mask: Black
  orientation: Sensor at top, LED left, header below.
  numbering: Left to right on header then lower and upper open rows.
  row_order: MIN MID S then B1 to B3 and T1 to T3.
  placement: Rear joints viewed through front. Pitch assumed.
  mounting_note: Two estimated openings. Confirm webs and lead clearance.
  model_note: Nine markers and approximate bodies. No wiring, contact drills or bends.
  pinout_note: Verify MID before power. Extra holes use local names. Check sensor reach.
  survey:
  - [Header, S at lower right.]
  - [Open, Two spare rows.]
  - [Centre, Plus in gallery 2 only.]
  - [Check, Pitch and polarity.]
  pin_descriptions:
    MIN: Minus mark. Check return.
    MID: Possible supply. Verify first.
    S: Signal mark. Check pull-up.
    B1: Lower left. Net unknown.
    B2: Lower centre. Net unknown.
    B3: Lower right by S. Verify net.
    T1: Upper left. Net unknown.
    T2: Upper centre. Net unknown.
    T3: Upper right by minus. Verify.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_3, inventory_item: Bent header, location_only: true, face: rear, location_basis: Three rear joints. Bent header drill and pitch unknown., pad1_mm: [4.74,16.03], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3], signals: [MIN,MID,S], label_edge: bottom}
  - {ref: J2, family: contact_row, id: study_contact_row_3, inventory_item: Lower holes, location_only: true, location_basis: Unfilled triplet above header. Pitch assumed., pad1_mm: [4.74,11.25], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3], signals: [B1,B2,B3], label_edge: inline}
  - {ref: J3, family: contact_row, id: study_contact_row_3, inventory_item: Upper holes, location_only: true, location_basis: Three openings between switch leads and top. Pitch assumed., pad1_mm: [4.85,4.78], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3], signals: [T1,T2,T3], label_edge: top}
study_geometry:
  basis: >-
    Simplified envelopes from rear projection and component side.
    Header tails reach about 6 mm past lower edge. Switch extension
    estimated for rear photo only. Heights illustrative. Straight leads
    omit bends and fan-out to the Q1 and Q3 joints. Short feet
    illustrate spread only. Silver 0.05 mm relief for locations.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 7.28, 17.35, 0, 7.62, 2.54, 2.5]
  - [Pin1, silver, 4.74, 21.52, 1, 0.6, 5.8, 0.6]
  - [Pin2, silver, 7.28, 21.52, 1, 0.6, 5.8, 0.6]
  - [Pin3, silver, 9.82, 21.52, 1, 0.6, 5.8, 0.6]
  - [Hall, charcoal, 7.31, -3.6, 0, 3.8, 2.8, 1.6]
  - [Lead1, silver, 6, 2.8, 0.55, 0.35, 10, 0.35]
  - [Lead2, silver, 7.31, 2.8, 0.55, 0.35, 10, 0.35]
  - [Lead3, silver, 8.62, 2.8, 0.55, 0.35, 10, 0.35]
  - [Foot1, silver, 5.425, 7.8, 0.55, 1.5, 0.35, 0.35]
  - [Foot3, silver, 9.235, 7.8, 0.55, 1.58, 0.35, 0.35]
  - [LED, silver, 1.45, 6.3, 0, 1.6, 3, 1.1]
  - [R1, graphite, 1.8, 11.65, 0, 1.5, 2.8, 0.7]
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
| Bent header · Minus and S | unmatched |
| [Short candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Lower holes · S at right | unmatched |
| Upper holes · Minus at right | unmatched |
| Hall switch · 3144 series per seller | unmatched |
| Indicator · L | unmatched |
| Resistor · R1 102 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
