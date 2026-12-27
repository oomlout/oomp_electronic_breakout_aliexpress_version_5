<!-- oomp:readme:start -->
# KY-024 linear Hall sensor module

AI-generated CAD images and instructions. Errors possible.

## Summary

KY-024 red PCB

Twelve markers. No contact drills, copper, LEDs or resistors.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/magnetic/linear_hall/ky_024/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007037199663.html)

## Details

[oom.lt/487284](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress) · BIP39 **embody neither around scout** · MD5-6 `487284`

PCB outline · 35.1 × 15 mm<br>
[Part folder](./) · `electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: magnetic
taxonomy_5: linear_hall
taxonomy_6: ky_024
taxonomy_7: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 73
webpage_aliexpress: https://www.aliexpress.com/item/1005007037199663.html
part_number_aliexpress: '1005007037199663'
sources:
  listing: https://www.aliexpress.com/item/1005007037199663.html
title: KY-024 linear Hall sensor module
description: Red linear Hall detector with adjustable threshold and four-pin header.
variant: KY-024 red PCB
identity_evidence: Seller identifies four-pin KY-024 linear Hall module; image shows
  red fork-ended board with Hall package, blue trimmer and four-pin header.
listing_review:
  checked: '2026-12-22'
  item: '1005007037199663'
  store: Realpoy Electronic Components Wholesale Store
  selected_variant: Sole pictured KY-024 board
  source: Exact AliExpress listing in visible in-app browser and product photograph.
  observations:
  - Sensor projects between the forked end tabs opposite the header; a top-adjust
    trimmer and central mounting hole are visible.
  - Header image includes analog and digital output labels.
  - Seller photo shows the fitted four-pin row labelled AO, G, +, DO, in order.
  - The Hall package protrudes between two forked PCB tabs; the current generator
    cannot model this outline.
  conflicts: []
open_questions:
- Measure forked outline, sensor overhang and sensing face, mounting hole and trimmer
  clearance; implement validated non-rectangular board support.
- Confirm sensor marking and supply range.
recovery_attempts:
  - checked: '2026-12-23'
    option: Sole pictured KY-024 board
    images: 'Exact configured listing front and rear gallery photographs.'
    observations: 'The red PCB has two fork tabs, a Hall package on leads between them, a central mounting bore and four header joints. Front row is labelled AO, G, +, DO. The rear makes the internal fork edge visible, but the package and board have separate extents.'
    limits: 'No verified PCB dimension or pitch establishes the fork width, depth and hole centres in millimetres; the overall sensor projection cannot calibrate the bare outline.'
    needed: 'Measured fork outline and inner contour, PCB bore and four contact centres, Hall projection and sensing face.'
study_review:
  checked: '2026-12-27'
  option: Sole pictured KY-024 board
  manual: https://ae-pic-a1.aliexpress-media.com/kf/S2a85723612434a6998f3c4adc9705ec4g.pdf
  evidence: >-
    Realpoy Electronic Components Wholesale Store 1005007037199663.
    No variant selector. Six photos. Gallery 1 and 6 show same oblique
    assembly. 2 and 4 show front rotated, 3 shows HW-484 rear and 5
    exposes the comparator marked LM393. Upper VR1 W 104 trimmer, L2
    above L1 with header left. Silk AO G + DO. S and G on fork and plus
    near top. No reliable sensor marking. Expanded Description sole
    panel labelled KY-024 shows 35.1 and 15 mm and claims single active
    low output despite both AO and DO labels. Generic KY Sensor Module
    supply entry and Voltage Regulator type do not resolve this.
    Linked two-page manual checked. Generic integrated circuit module
    with empty model field. Earlier outline limitation now resolved.
  uncertainty: >-
    Twelve drawing-only positions. Check supply range, functions, sensor
    marking, field polarity, projection, header pitch, edge webs and fit.
    No internal connections assigned.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005007037199663.html
  option: Sole pictured KY-024 board
  question: Can the header and adjuster spans test the seller dimensions?
  sources:
  - url: https://digitaldevices.digital/index.php?controller=product&id_lang=1&id_product=259&rewrite=ky-024-linear-magnetic-hall-module
    status: candidate
    match: KY-024 with four male pins, six resistors and two LEDs. HW-484 revision unknown.
    finding: 2.54 mm pin spacing and 15 x 36 mm module size.
    use: Compare three intervals. No transfer of module dimensions without endpoints.
  - url: https://www.bourns.com/docs/Product-Datasheets/3296.pdf
    status: candidate
    match: W 104 blue rectangular top trimmer and three inline joints. Maker unknown.
    finding: 3296W candidate gives 5.08 mm outer terminal span.
    use: Cross-check on the other axis. No identification by appearance.
  - url: https://www.joy-it.net/en/products/SEN-KY024LM
    status: conflict
    match: KY-024 module family only.
    finding: 45 x 15 x 14 mm. Unclear inclusion of leads and sensor.
    use: Exclude from bare PCB dimensions.
  next_check: Verify aperture, switch reach, row pitch and lands on the actual HW-484 before fitting.
breakout_pcb_width: 35.1
breakout_pcb_height: 15
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer:
  - [0,0]
  - [35.1,0]
  - [35.1,2.8]
  - [30.9,2.8]
  - {via: [30.405,3.005], to: [30.2,3.5]}
  - [30.2,11.6]
  - {via: [30.405,12.095], to: [30.9,12.3]}
  - [35.1,12.3]
  - [35.1,15]
  - [0,15]
mounting_holes: [[-9.1,-0.1]]
hole_diameter_mm: 3.8
coordinate_system: Pins left and trimmer above IC. X right Y down from upper left in mm. Bore offset right and up from centre.
geometry_evidence:
  dimensions: >-
    Red arrows span left edge to fork tips and between their outer
    edges. Ignore header pins, Hall body and top screw. Nominal 35.1
    by 15. Assume square external corners and 1.6 stock. Unknown
    laminate and tolerances. Allow 4 px each for solder blur and sidewall
    at about 17 px/mm, 0.65 mm for span comparison including rounding.
    Rear header 7.95 vs candidate 7.62. VR1 to VR3 joints span about
    5.11 vs 5.08. Front plus opening [27.93,0.87] vs rear [27.89,0.87].
    Reading allowances about 1.34 rear and 0.77 front excluding scale.
  fork: >-
    A to B opening 9.57 rear and 9.45 front. Return at C and D
    near X 30.2. Estimate internal R0.7 on rounded transitions,
    leaving 4.9 mm recess. Straight tips. Verify radius, web around
    S and G, and sensor projection before fit.
  opening: >-
    Rear H1 at [8.35,7.43] vs front [8.58,7.76]. Near aperture
    spans about 3.8 by 4.1 rear, 3.56 by 3.81 front. Model nominal
    3.8 at [8.45,7.6]. Check drill, fastener purpose and head
    clearance to L1, L2 and trimmer. No mounting hardware assumed.
  contacts: >-
    Rear intervals about 2.63, 2.71, 2.61. Use 2.65 markers. J2 and
    J3 fork S and G, J4 plus. J5 hole beside R3, J6 rear by trimmer.
    J7 and J8 lie in upper and lower elongated sensor lands, lower
    appears soldered. Q1 and Q2 dark rear features between them
    align with sensor footprint. Verify switch connections from sample.
    J9 bright disc at lower left may be a fiducial. No contact inferred
    for small masked vias. J2, J3, J4, J6 and J9 within rear edge
    uncertainty. Check clearances before drilling.
photo_metrology:
  views:
  - image: Gallery 3 HW-484 rear, 800 square
    option: Sole pictured KY-024 board
    source: Seller dimension arrows for both axes. Check three candidate header intervals independently. Reflect X for header at left.
    face: rear
    error_px: 4
    plane:
      mm: [[0,0],[35.1,0],[35.1,15],[0,15]]
      px: [[69,505],[633,166],[740,404],[186,745]]
      check_span_px: [[627,241],[681,369]]
      check_span_mm: 7.62
      max_error_mm: 0.65
    bounds_px: [[69,505],[633,166],[740,404],[186,745]]
    points_px:
      J1.1: [627,241]
      J1.2: [644,284]
      J1.3: [662,328]
      J1.4: [681,369]
      J2.1: [118,501]
      J3.1: [218,699]
      J4.1: [194,448]
      J5.1: [271,538]
      J6.1: [368,345]
      J7.1: [219,486]
      J8.1: [282,615]
      J9.1: [721,393]
      H1: [556,364]
      A: [91,549]
      B: [166,702]
      C: [174,505]
      D: [243,649]
      Q1: [230,538]
      Q2: [251,579]
      VR1: [345,411]
      VR2: [386,388]
      VR3: [428,364]
      RimLeft: [527,381]
      RimRight: [587,346]
      RimTop: [541,332]
      RimBottom: [573,396]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4]}
  - image: Gallery 2 red front, 800 square
    option: Sole pictured KY-024 board
    source: Four exposed corners with sidewall excluded. Check plus opening transferred from reflected rear.
    face: front
    error_px: 4
    plane:
      mm: [[0,0],[35.1,0],[35.1,15],[0,15]]
      px: [[129,326],[742,326],[752,572],[129,574]]
      check_px: [618,340]
      check_mm: [27.89,0.87]
      max_error_mm: 0.65
    bounds_px: [[129,326],[742,326],[752,572],[129,574]]
    points_px:
      H1: [281,453]
      J2.1: [700,346]
      J3.1: [707,549]
      J4.1: [618,340]
      J5.1: [593,447]
      J7.1: [615,382]
      J8.1: [619,513]
      J9.1: [143,558]
      A: [743,372]
      B: [750,527]
      C: [660,378]
      D: [664,516]
      RimLeft: [312,453]
      RimRight: [249,453]
      RimTop: [280,421]
      RimBottom: [281,484]
      IC: [449,511]
      TRIM: [439,366]
electronics:
  function: Linear Hall detector with analog and digital markings.
  placement_assumption: Blue adjuster up. Bent four-pin strip exits left. Hall sensor at right.
  matching_notes: >-
    OOMP four-way short and long right-angle headers have symbols and
    1 x 4 grids, 2.54 mm pitch, 1.7 mm lands and 1 mm drill. Both use
    the same horizontal STEP projecting 10.04 mm from the axis. Rear
    photo suggests roughly 7 to 8 mm from joints to post ends. Pin length,
    bend, pitch and drill uncertain. Candidate left clearance 1.15 to
    1.37 mm across observed centres. Straight header is upright. Retain
    surveyed row and independent display bodies. No verified land pattern.
  unknowns: Auxiliary functions, LED states, pin levels, comparator identity, voltage and fit.
components:
- {item: Bent header, quantity: 1, marking: AO G + DO, status: unmatched}
- {item: Header candidate, status: candidate, marking: Grid only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin}
- {item: Header alternative, status: candidate, marking: Same model, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin}
- {item: Solder lands, quantity: 8, marking: S G plus and five uncertain, status: unmatched}
- {item: Hall sensor, quantity: 1, marking: Three leads, status: unmatched}
- {item: Comparator, quantity: 1, marking: LM393 in gallery 5, status: unmatched}
- {item: Trimmer, quantity: 1, marking: W 104, status: unmatched}
- {item: LEDs, quantity: 2, marking: L1 L2, status: unmatched}
- {item: Resistors, quantity: 6, marking: R1 to R6, status: unmatched}
interface:
  kind: mixed
  mask: Red
  orientation: Trimmer up. Pins left, sensor right.
  numbering: J1 top to bottom. Separate positions J2 through J9.
  row_order: AO G + DO. Auxiliary positions independent.
  placement: Estimated from both faces. Rear positions shown through board.
  mounting_note: Estimated 3.8 mm opening. Check bore, webs and slot.
  model_note: Twelve markers. No contact drills, copper, LEDs or resistors.
  pinout_note: Position study only. Verify extra lands and sensor projection.
  land_location_note: Extra openings and solder points visible. Copper and drill sizes unknown.
  survey:
  - [Header, Bent posts left.]
  - [Extra, Eight extra positions.]
  - [Fork, Check slot and bore.]
  - [Power, Verify supply limits.]
  pin_descriptions:
    AO: Analog mark. Verify response.
    GND: Return marked G.
    VCC: Supply marked +. Check limits.
    DO: Comparator output.
    S: Upper fork S. Check function.
    G: Lower fork G. Check function.
    PLUS: Upper +. Check continuity.
    P5: Near R3. Verify function.
    P6: Rear by trim. Function unknown.
    P7: Upper sensor land. Verify.
    P8: Lower sensor land. Verify.
    P9: Disc. Possible fiducial.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Bent header, location_only: true, face: rear, location_basis: Rear joints seen. Pin bend and drill unknown., pad1_mm: [2.13,3.5], pitch_mm: 2.65, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4], signals: [AO,GND,VCC,DO], label_edge: left}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [32.66,1.23], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [S], label_edge: right}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [32.56,13.67], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [G], label_edge: right}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [27.9,0.87], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [PLUS], label_edge: top}
  - {ref: J5, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.2,1.2], pad1_mm: [26.28,7.45], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P5], label_edge: right}
  - {ref: J6, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.2,1.2], pad1_mm: [17.17,0.95], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P6], label_edge: top}
  - {ref: J7, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [27.63,3.44], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P7], label_edge: right}
  - {ref: J8, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [27.59,11.49], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P8], label_edge: right}
  - {ref: J9, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [0.85,0.85], pad1_mm: [0.75,13.96], pitch_mm: 1.2, angle: 0, direction: 1, pads: [1], signals: [P9], label_edge: left}
study_geometry:
  basis: >-
    Gallery 2 approximate projections from x708 to 773 for device
    and x36 to 129 for exposed posts. Allow extra space beyond fork
    and above adjustment screw. Three straight lead envelopes omit
    bends and lead spreading. Heights illustrative. Contact markers
    and 0.05 relief for display only. No passives or contact drills.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 2.13, 7.475, 0, 2.6, 10.4, 2.5]
  - [Post1, silver, -2.27, 3.5, 1, 6.2, 0.6, 0.6]
  - [Post2, silver, -2.27, 6.15, 1, 6.2, 0.6, 0.6]
  - [Post3, silver, -2.27, 8.8, 1, 6.2, 0.6, 0.6]
  - [Post4, silver, -2.27, 11.45, 1, 6.2, 0.6, 0.6]
  - [Trim, blue, 17.35, 3.4, 0, 9.5, 4.8, 9.5]
  - [Comparator, charcoal, 18.03, 11.28, 0, 4, 5, 1.6]
  - [Sensor, charcoal, 34.7, 7.6, 0.3, 3.6, 4.1, 1.6]
  - [Lead1, silver, 30.55, 6.3, 0.8, 4.7, 0.4, 0.35]
  - [Lead2, silver, 30.55, 7.6, 0.8, 4.7, 0.4, 0.35]
  - [Lead3, silver, 30.55, 8.9, 0.8, 4.7, 0.4, 0.35]
  cylinders:
  - [Adjust, silver, 13.9, 3.4, 9.5, 1.1, 0.8]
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
| Bent header · AO G + DO | unmatched |
| [Header candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin) | Candidate — unverified |
| [Header alternative · Same model](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin) | Candidate — unverified |
| Solder lands · S G plus and five uncertain | unmatched |
| Hall sensor · Three leads | unmatched |
| Comparator · LM393 in gallery 5 | unmatched |
| Trimmer · W 104 | unmatched |
| LEDs · L1 L2 | unmatched |
| Resistors · R1 to R6 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
