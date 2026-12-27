<!-- oomp:readme:start -->
# KY-022 infrared receiver module

AI-generated CAD images and instructions. Errors possible.

## Summary

KY-022 1PCS

Nine location markers and approximate bodies. No copper or contact drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/infrared/receiver/ky_022/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006238555332.html)

## Details

[oom.lt/14874c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_infrared_receiver_ky_022_black_pcb_aliexpress) · BIP39 **behind denial brick roof** · MD5-6 `14874C`

PCB outline · 14 × 17.9 mm<br>
[Part folder](./) · `electronic_breakout_sensor_infrared_receiver_ky_022_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: infrared
taxonomy_5: receiver
taxonomy_6: ky_022
taxonomy_7: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 92
webpage_aliexpress: https://www.aliexpress.com/item/1005006238555332.html
part_number_aliexpress: '1005006238555332'
sources:
  listing: https://www.aliexpress.com/item/1005006238555332.html
title: KY-022 infrared receiver module
description: Black three-pin infrared receiver board with a forward-facing receiver
  lens.
variant: KY-022 1PCS
identity_evidence: Seller identifies KY-022 receiver and shows the black three-pin
  module.
listing_review:
  checked: '2026-12-22'
  item: '1005006238555332'
  store: DIY-Victor Store
  selected_variant: 1PCS
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Black rectangular PCB has a three-pin header, two mounting holes and a metal-shielded
    infrared receiver.
  - Seller title lists both TL1838 and VS1838B names without identifying the installed
    receiver precisely.
  conflicts: []
open_questions:
- Verify receiver type, lens direction, PCB dimensions, hole spacing and header signals.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1PCS
    images: 'Exact configured listing selected option and reverse gallery photograph.'
    observations: 'Reverse shows two PCB mounting bores and three fitted header solder joints; the receiver leads are additional component joints, not the host header. Seller lists TL1838 and VS1838B names without uniquely identifying the fitted receiver.'
    limits: 'No independently documented PCB dimension or row pitch scales both bores and three host joints, and physical signal order remains incomplete.'
    needed: 'Measured bare PCB, two bores and three header centres, physical pin order and receiver marking.'
study_review:
  checked: '2026-12-27'
  option: 1PCS
  evidence: >-
    DIY-Victor Store 1005006238555332. Selected and read back Color
    1PCS. Gallery 8 is the selected view, repeated in 4. Gallery 1
    video poster repeats still 2. Gallery 3 and 7 rear show two bores,
    three header joints, two empty triplets and three fitted receiver
    joints. Gallery 5 shows R1 marked 331 and the LED. Gallery 6 shows
    the lens facing the edge with the two bores. Gallery 9 is a pack.
    With header down, minus left, plus middle, S right in 4 and 5.
    Both spare rows have square pads to right, minus near upper right
    and S near lower right. Do not infer continuity between rows.
    Expanded Description panels 1 to 10 are unrelated advertisements.
    Panel 11 has full dimension arrows, both faces and six more views.
    Seller says 1838, 37.9 kHz, 18 m, 1.8 g. Title names TL1838 and
    VS1838B. Angle field contains voltage, voltage field contains a
    power expression. Specifications list Voltage Regulator and -40-80
    without credible units. No manual seen.
  uncertainty: >-
    Check delivered package, receiver markings, supply, polarity, lens
    height, both hole webs and all contact positions. Verify spare nets.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006238555332.html
  option: 1PCS
  question: Does a matching shield and board establish which 1838 variant is fitted?
  sources:
  - url: https://epartners.co.nz/collections/esp32/products/sp3001
    status: candidate
    match: Metal housing, right-angle row, two openings and indicator. Silk, LED side and auxiliary detail differ.
    finding: Refers to an 1838-type receiver for 38 kHz without a unique fitted part.
    use: Family only. No transfer of footprint or limits.
  - url: https://sensorkit.joy-it.net/en/sensors/ky-022
    status: candidate
    match: Similar housing and S position. Joy-IT branding and plated openings differ.
    finding: 38 kHz receiver description does not establish the part on the selected PCB.
    use: No dimensional or electrical transfer.
  - url: https://arduinomodules.info/ky-022-infrared-receiver-module/
    status: conflict
    match: Similar shield but raised on longer wires with different board markings.
    finding: Receiver clearance varies across KY-022 assemblies.
    use: Reject height transfer.
  next_check: Read can and device markings and measure shield and lens height on delivered carrier.
breakout_pcb_width: 14
breakout_pcb_height: 17.9
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-5.61,7.15],[5.58,7.15]]
hole_diameter_mm: 2.12
coordinate_system: Receiver faces upward toward bore edge. Header below. Millimetres right and down from upper left, bores right and up from centre.
geometry_evidence:
  scale: >-
    Description 11 bare PCB arrows exclude pins. Front 412 by 527 px
    and reverse 413 by 526 px after rotation. Width predicts 17.91
    and 17.83 mm length. Four pixels allowed at edges and joints.
    Reading estimate 0.28 mm excludes lens distortion and seller error.
    Assume 1.6 mm laminate and square corners. Material and tolerances
    unknown. Use rear coordinates throughout. Mirror X once.
  check: >-
    Both bores and six empty positions match within 0.16 mm across
    straight views. Additional gallery 3 rear at 960 square with
    corners [181,274] [599,124] [774,663] [360,815] projects reflected
    H1 [574,197] and H2 [248,314] to [1.47,1.89] and [12.40,1.88].
    Header [629,650] [554,680] [480,707] gives X 4.27 to 9.33 at
    Y 15.93 to 16.00. Agreement within 0.21 mm. Four px reading allowance.
  contacts: >-
    Rear spans 5.12, 5.15 and 5.15 mm. Use half spans and first pad
    of each row. Compare to 5.08 mm on bent candidates. RX1 to RX3 at
    Y 7.38 are fitted shielded receiver joints, not external contacts.
  holes: >-
    Inner widths 62 to 63 px give 2.11 to 2.14 mm. Estimated side
    webs 0.33 and 0.36 mm are close to reading uncertainty. Top webs
    about 0.74 mm. Check both edges and fastener heads before mounting.
  clearance: >-
    Front shield body about 200 by 100 px and lens extends about
    70 px toward upper edge. Approximate 6 mm pin projection. Keep
    light path clear above spare row. Verify receiver and lead heights.
photo_metrology:
  views:
  - image: Description 11 front at 1000 by 7330
    option: 1PCS
    source: Seller arrows between laminate edges. Rotate clockwise. Omit header overhang. Measure visible auxiliary rows and holes only.
    face: front
    rotate_cw: 90
    straight_on: true
    size_mm: [14,17.9]
    bounds_px: [194,729,721,1141]
    error_px: 4
    points_px:
      H1: [246,1096]
      H2: [246,769]
      H1a: [215,1096]
      H1b: [277,1096]
      H2a: [215,769]
      H2b: [277,769]
      J2.1: [514,1009]
      J2.2: [514,934]
      J2.3: [514,858]
      J3.1: [306,1008]
      J3.2: [306,933]
      J3.3: [306,858]
      LED: [380,1097]
      R1: [546,1097]
    rows:
      J2: {axis: x, points: [J2.1,J2.2,J2.3]}
      J3: {axis: x, points: [J3.1,J3.2,J3.3]}
  - image: Description 11 reverse at 1000 by 7330
    option: 1PCS
    source: Same bore edge to top. Rotate clockwise and reflect X once. Check square pads and three receiver joints.
    face: rear
    rotate_cw: 90
    straight_on: true
    size_mm: [14,17.9]
    bounds_px: [193,1247,719,1660]
    error_px: 4
    points_px:
      H1: [246,1288]
      H2: [246,1618]
      H1a: [215,1288]
      H1b: [278,1288]
      H2a: [215,1618]
      H2b: [278,1618]
      J1.1: [663,1377]
      J1.2: [663,1453]
      J1.3: [663,1528]
      J2.1: [515,1377]
      J2.2: [515,1453]
      J2.3: [515,1529]
      J3.1: [306,1377]
      J3.2: [306,1453]
      J3.3: [306,1529]
      RX1: [410,1377]
      RX2: [410,1453]
      RX3: [410,1529]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3]}
      J2: {axis: x, points: [J2.1,J2.2,J2.3]}
      J3: {axis: x, points: [J3.1,J3.2,J3.3]}
electronics:
  function: Infrared receiver with indicator. Confirm fitted type and output behaviour.
  placement_assumption: Lens toward two openings. Header below. LED and R1 at left.
  matching_notes: >-
    OOMP short and long three-way bent headers have 2.54 mm footprints,
    symbols and STEP. Cannot confirm reach or drills. No local 1838
    match. Unpopulated rows have no confirmed attached parts.
  unknowns: Receiver type, height, spare connections, indicator circuit and supply limits.
components:
- {item: Bent header, quantity: 1, marking: Minus plus S, status: unmatched}
- {item: Short candidate, marking: Grid only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin}
- {item: Long candidate, marking: Verify length, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin}
- {item: Lower holes, quantity: 3, marking: S at right, status: unmatched}
- {item: Upper holes, quantity: 3, marking: Minus at right, status: unmatched}
- {item: IR receiver, quantity: 1, marking: Shielded 1838 family, status: unmatched}
- {item: Indicator, quantity: 1, marking: LED by left edge, status: unmatched}
- {item: Resistor, quantity: 1, marking: R1 331, status: unmatched}
interface:
  kind: mixed
  mask: Black
  orientation: Header down, LED left, lens toward upper edge.
  numbering: Left to right on header then lower and upper spare rows.
  row_order: MIN POS S then B1 to B3 and T1 to T3.
  placement: Rear joints and six open rings reflected to front.
  mounting_note: Two estimated bores. Verify thin outer webs.
  model_note: Nine location markers and approximate bodies. No copper or contact drills.
  pinout_note: Check supply and spare connections. Keep lens clear above upper row.
  survey:
  - [Header, Minus left and S right.]
  - [Open, Two spare triplets.]
  - [Lens, Toward upper edge.]
  - [Check, Shield and supply.]
  pin_names: {MIN: '-', POS: '+'}
  pin_descriptions:
    MIN: Minus mark. Check return.
    POS: Plus mark. Verify supply.
    S: Signal mark. Verify output.
    B1: Lower left. Net unknown.
    B2: Lower centre. Net unknown.
    B3: Lower right by S. Verify net.
    T1: Upper left. Net unknown.
    T2: Upper centre. Net unknown.
    T3: Upper right by minus. Verify.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_3, inventory_item: Bent header, location_only: true, face: rear, location_basis: Description 11 rear solder bases. Check bend., pad1_mm: [4.41,15.99], pitch_mm: 2.56, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3], signals: [MIN,POS,S], label_edge: bottom}
  - {ref: J2, family: contact_row, id: study_contact_row_3, inventory_item: Lower holes, location_only: true, face: front, location_basis: Open rings below receiver. Square at right., pad1_mm: [4.41,10.96], pitch_mm: 2.575, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3], signals: [B1,B2,B3], label_edge: inline}
  - {ref: J3, family: contact_row, id: study_contact_row_3, inventory_item: Upper holes, location_only: true, face: front, location_basis: Open rings by lens. Square at right., pad1_mm: [4.41,3.85], pitch_mm: 2.575, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3], signals: [T1,T2,T3], label_edge: top}
study_geometry:
  basis: >-
    Shield and axial lens envelope from Description 11. Assume height
    and lead standoff. Lens face simplified as flat. Approximate straight
    tails omit bends. Markers show location only.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 6.97, 15.99, 0, 7.62, 2.54, 2.5]
  - [Pin1, silver, 4.41, 20.58, 1, 0.6, 6.64, 0.6]
  - [Pin2, silver, 6.97, 20.58, 1, 0.6, 6.64, 0.6]
  - [Pin3, silver, 9.53, 20.58, 1, 0.6, 6.64, 0.6]
  - [Shield, silver, 6.98, 7.38, 1, 6.8, 3.4, 6.4]
  - [Lead1, silver, 4.41, 7.38, 0, 0.5, 0.5, 1]
  - [Lead2, silver, 6.98, 7.38, 0, 0.5, 0.5, 1]
  - [Lead3, silver, 9.56, 7.38, 0, 0.5, 0.5, 1]
  - [LED, ivory, 1.50, 6.32, 0, 1.5, 3.2, 1.1]
  - [R1, graphite, 1.50, 11.96, 0, 1.5, 3.2, 0.7]
  shafts:
  - [Lens, charcoal, 6.98, 5.68, 4.2, 2.35, 2.15]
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
| Bent header · Minus plus S | unmatched |
| [Short candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Lower holes · S at right | unmatched |
| Upper holes · Minus at right | unmatched |
| IR receiver · Shielded 1838 family | unmatched |
| Indicator · LED by left edge | unmatched |
| Resistor · R1 331 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
