<!-- oomp:readme:start -->
# KY-038 microphone sound detector

AI-generated CAD images and instructions. Errors possible.

## Summary

KY-038 option, red PCB

Eleven markers only. No contact drills, copper, LEDs or resistors.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/sound/detector/ky_038/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007037346128.html)

## Details

[oom.lt/15a3f2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_sound_detector_ky_038_red_pcb_aliexpress) · BIP39 **between buzz outside replace** · MD5-6 `15A3F2`

PCB outline · 35.5 × 15 mm<br>
[Part folder](./) · `electronic_breakout_sensor_sound_detector_ky_038_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: sound
taxonomy_5: detector
taxonomy_6: ky_038
taxonomy_7: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 63
webpage_aliexpress: https://www.aliexpress.com/item/1005007037346128.html
part_number_aliexpress: '1005007037346128'
sources:
  listing: https://www.aliexpress.com/item/1005007037346128.html
title: KY-038 microphone sound detector
description: Red sound detector board with electret microphone, threshold trimmer
  and four-pin header.
variant: KY-038 option, red PCB
identity_evidence: Seller offers distinct KY-038 and KY-037 options; selected KY-038
  image shows a red board with small microphone, trimmer and four-pin header.
listing_review:
  checked: '2026-12-22'
  item: '1005007037346128'
  store: Realpoy Electronic Components Wholesale Store
  selected_variant: KY-038
  source: Exact AliExpress listing in visible in-app browser and selected KY-038 option
    image.
  observations:
  - The selected image is explicitly captioned KY-038 and shows a forked microphone
    end and a central mounting hole.
  - Header labels include analog and digital outputs; actual order and comparator
    operation need verification.
  - The seller KY-038 description image labels physical header order AO, G, +, DO
    and identifies an LM393 and a 3 mm positioning hole.
  - The selected board has a forked microphone end; the existing mixed-study outline
    generator represents rectangles only.
  conflicts:
  - Seller image claims 4-6 V working voltage in one place and VCC input 3-24 V elsewhere;
    actual supported supply is unresolved.
open_questions:
- Measure forked outline, mounting-hole centre and microphone height; add verified
  non-rectangular board support before building.
- Confirm actual supply range and delivered comparator marking.
recovery_attempts:
  - checked: '2026-12-23'
    option: KY-038
    images: 'Exact configured listing selected option front and rear gallery.'
    observations: 'Selected front shows red forked microphone end, central mounting hole and four fitted header positions; seller KY-038 graphic labels AO, G, +, DO and calls the positioning hole 3 mm. Rear image is oblique and the microphone and header obscure parts of the outline.'
    limits: 'No bare PCB dimensions or verified pitch independently calibrate the slot, central hole and contact row in one plane. Seller supply claims conflict and must remain separate.'
    needed: 'Measured forked PCB outline and slot, bore and four contact centres with an independently verified scale; resolve supply limits.'
study_review:
  checked: '2026-12-27'
  option: KY-038
  evidence: >-
    Realpoy Electronic Components Wholesale Store item 1005007037346128.
    Selected KY-038. Seven gallery positions. 1 compares two sensors, 2, 3
    and 7 show the larger end-facing KY-037 with HW-484 rear. 4 and 6
    repeat the selected small top-facing capsule, W 104 trimmer, eight-pin
    package and AO G + DO by a bent strip. 5 shows matching underside with
    fork, metal rim, four solder joints, white sticker and trimmer trio.
    Specifications generic KY Sensor Module and Voltage Regulator. Manual
    has no model. Read both expanded seller panels at full resolution.
    Correction to the December reviews above. Panel 1 and its 3 mm bore,
    34.6 mm length and 5 V claim describe KY-037. Panel 2 labels KY-038
    and shows 35.5 x 15 mm PCB with 8.5 mm opening and LM393 claim.
    The 4 to 6 V and 3 to 24 V claims conflict. Neither verified.
  uncertainty: >-
    Study only. Eleven drawing positions. Verify fork width and radius,
    bore size and purpose, header pitch and reach, extra land functions,
    microphone height, actual marking, output behaviour and supply before use.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005007037346128.html
  option: KY-038
  question: Can the two axes and fork on this red layout be checked independently?
  sources:
  - url: https://voltdocs.dev/components/sensor.acoustic.ky038/
    status: candidate
    match: Same four functions in order and comparator family. Exact revision unknown.
    finding: Four-way 2.54 mm header. Three intervals span 7.62 mm.
    use: Cross-check rear row with observed fitted strip and local grid. Do not assume the electrical limits.
  - url: https://www.bourns.com/docs/Product-Datasheets/3296.pdf
    status: candidate
    match: Blue rectangular W 104 style top adjuster with three inline pins. Maker unknown.
    finding: 3296W terminal pitch 2.54 mm. Two intervals span 5.08 mm.
    use: Independent long-axis comparison at trimmer solder joints only.
  - url: https://okystar.com/wp-content/uploads/2017/07/OKY3135.pdf
    status: conflict
    match: Same KY-038 name. Exact fork and rim not established.
    finding: Approximate 3 mm hole conflicts with both primary images.
    use: No transfer of drill, body sizes or ratings.
  - url: https://www.beemong.com/product/small-microphone-sound-sensor-module
    status: candidate
    match: KY-038 small microphone family. No measured cutout endpoints.
    finding: General product comparison only.
    use: Excluded from calibration.
  next_check: Measure the fork and plated opening, header and auxiliary contacts on the exact board.
breakout_pcb_width: 35.5
breakout_pcb_height: 15
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer:
  - [0,0]
  - [35.5,0]
  - [35.5,3.1]
  - [31.8,3.1]
  - {via: [31.093,3.393], to: [30.8,4.1]}
  - [30.8,11.4]
  - {via: [31.093,12.107], to: [31.8,12.4]}
  - [35.5,12.4]
  - [35.5,15]
  - [0,15]
mounting_holes: [[-8.95,-0.2]]
hole_diameter_mm: 4.1
coordinate_system: Trimmer face. Pins exit left, fork right. Top left in mm, right and down. Bore offset from centre right and up.
geometry_evidence:
  dimensions: >-
    Panel 2 arrows stop at the laminate short edges excluding posts and
    across the fork tips. Use the stated 35.5 x 15 as a provisional box.
    Compare independently in 800 px square originals. Gallery 5 4 px
    allowance at about 17 px/mm supports a 0.6 mm limit between picked
    joints including solder blur. Rear four contacts span 7.93 vs 7.62 mm.
    Trimmer joints span 5.15 vs 5.08 in the other direction. Registration
    checked on the asymmetric top land J4. Rear reflected X gives
    [28.57,0.99] vs [28.47,0.97] on front. H1 differs by about 0.1.
    Reading estimates 1.36 mm rear and 0.94 front, excluding reference
    uncertainty. Material and tolerances unknown. Assume 1.6 mm stock.
  fork: >-
    Reject printed 8.5 mm as a calibration check. Rear inner tips
    [98,225] and [43,372] project to a 9.32 mm mouth, off by 0.82.
    Front [751,529] and [672,665] give 9.39, off by 0.89. Both exceed
    0.6. Both agree on a wider opening. Use rear traced outline only,
    Y 3.1 to 12.4, inset to X 30.8. AT BT AB BB mark transitions,
    model about R1 internal corners and square tips. Check before fit.
    Capsule hides the upper return on front. No rectangular substitute.
  opening: >-
    Bright aperture inside metal rim, opposite edges on each near surface.
    Rear spans about 4.03 and 4.19, front about 4.12 mm. Estimate 4.1
    at [8.8,7.7]. Check ring plating, actual drill, screw purpose, nut and
    head near strip. Least straight web about 5.25 mm. No hardware assumed.
  contacts: >-
    Rear row projects X 2.45 to 2.53 and Y 3.78 to 11.71 at intervals
    2.65, 2.63, 2.65. Use 2.65 for observed centres. At the fork S and G
    flank the opening, plus lies inward on top edge. Keep isolated from
    header nets. Additional rear circle by mic joints, bright junction
    above trimmer and two small openings in oblong lands near capsule
    retained as unknowns. Upper oblong partly hidden on front. J4 and
    J6 close to top, J3 close to bottom within rear reading error. Verify
    all edge clearances. No traces or hidden contacts inferred.
photo_metrology:
  views:
  - image: Gallery 5, 800 x 800, underside
    option: KY-038
    source: Seller panel 2 PCB edges. Match fork to small capsule, white label and plated bore. Check 3 candidate header intervals.
    face: rear
    error_px: 4
    plane:
      mm: [[0,0],[35.5,0],[35.5,15],[0,15]]
      px: [[118,176],[676,494],[565,737],[28,412]]
      check_span_px: [[607,533],[549,661]]
      check_span_mm: 7.62
      max_error_mm: 0.6
    bounds_px: [[118,176],[676,494],[565,737],[28,412]]
    points_px:
      J1.1: [607,533]
      J1.2: [587,576]
      J1.3: [567,618]
      J1.4: [549,661]
      H1: [475,537]
      J2.1: [139,217]
      J3.1: [65,412]
      J4.1: [215,251]
      J5.1: [197,372]
      J6.1: [378,346]
      AT: [152,256]
      BT: [162,278]
      AB: [100,404]
      BB: [117,396]
      J7.1: [202,298]
      J8.1: [152,425]
      MIC1: [175,334]
      MIC2: [158,376]
      POT1: [320,366]
      POT2: [360,388]
      POT3: [400,412]
      RIGHT: [443,521]
      LEFT: [509,554]
      TOPRIM: [491,504]
      BOTRIM: [458,569]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4]}
  - image: Gallery 4, 800 x 800, component side
    option: KY-038
    source: Same picture as selected option and seller panel 2. Bare PCB corner intersections only.
    face: front
    error_px: 4
    plane:
      mm: [[0,0],[35.5,0],[35.5,15],[0,15]]
      px: [[215,231],[774,486],[650,704],[78,430]]
      check_px: [651,447]
      check_mm: [28.57,0.99]
      max_error_mm: 0.6
    bounds_px: [[215,231],[774,486],[650,704],[78,430]]
    points_px:
      H1: [281,394]
      J2.1: [727,489]
      J3.1: [624,667]
      J4.1: [651,447]
      LEFT: [249,379]
      RIGHT: [313,409]
      IC: [397,509]
      J8.1: [556,596]
      TRIM: [438,417]
electronics:
  function: Microphone level detector with analog and threshold outputs per seller.
  placement_assumption: Blue adjuster up. Bent four-pin strip exits left. Small capsule at right.
  matching_notes: >-
    OOMP four-way short and long right-angle headers have symbols and
    1 x 4 grids, 2.54 mm pitch, 1.7 mm lands and 1 mm drill. Both use
    the same horizontal STEP projecting 10.04 mm from the axis. Rear
    photo suggests roughly 8 to 9 mm from joints to post ends. Pin length,
    bend, pitch and drill uncertain. Candidate left clearance 1.6 to
    1.68 mm across observed centres. Straight header is upright. Retain
    surveyed row and independent display bodies. No verified land pattern.
  unknowns: Auxiliary functions, LED states, pin levels, comparator identity, voltage and fit.
components:
- {item: Bent header, quantity: 1, marking: AO G + DO, status: unmatched}
- {item: Header candidate, status: candidate, marking: Grid only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin}
- {item: Header alternative, status: candidate, marking: Same model, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin}
- {item: Solder lands, quantity: 7, marking: S G plus and four uncertain, status: unmatched}
- {item: Electret capsule, quantity: 1, marking: Small top-facing, status: unmatched}
- {item: Comparator, quantity: 1, marking: LM393 per seller, status: unmatched}
- {item: Trimmer, quantity: 1, marking: W 104, status: unmatched}
- {item: LEDs, quantity: 2, marking: Power and sensor per seller, status: unmatched}
- {item: Resistors, quantity: 6, marking: R1 to R6, status: unmatched}
interface:
  kind: mixed
  mask: Red
  orientation: Trimmer up. Pins left, microphone right.
  numbering: J1 top to bottom. Separate positions J2 through J8.
  row_order: AO G + DO. Auxiliary positions independent.
  placement: Estimated from both faces. Rear positions shown through board.
  mounting_note: Estimated 4.1 mm opening. Confirm fit and disputed fork width.
  model_note: Eleven markers only. No contact drills, copper, LEDs or resistors.
  pinout_note: Position study only. Verify extra lands and conflicting supply claims.
  land_location_note: Extra openings and solder points visible. Copper and drill sizes unknown.
  survey:
  - [Header, Bent posts left.]
  - [Extra, Seven uncertain lands.]
  - [Fork, Check slot and bore.]
  - [Power, Seller voltages conflict.]
  pin_descriptions:
    AO: Analog microphone output.
    GND: Return marked G.
    VCC: Supply marked +. Check limits.
    DO: Comparator output.
    S: Upper fork S. Check function.
    G: Lower fork G. Check function.
    PLUS: Upper +. Check continuity.
    P5: Rear by mic. Function unknown.
    P6: Rear by trim. Function unknown.
    P7: Upper mic land. Check function.
    P8: Lower mic land. Check function.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Bent header, location_only: true, face: rear, location_basis: Rear joints seen. Pin bend and drill unknown., pad1_mm: [2.5,3.8], pitch_mm: 2.65, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4], signals: [AO,GND,VCC,DO], label_edge: left}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [33.4,1.45], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [S], label_edge: right}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [33.4,13.8], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [G], label_edge: right}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [28.5,1], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [PLUS], label_edge: top}
  - {ref: J5, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.2,1.2], pad1_mm: [26.95,7.65], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P5], label_edge: right}
  - {ref: J6, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.2,1.2], pad1_mm: [17.9,1.1], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P6], label_edge: top}
  - {ref: J7, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [28.25,3.75], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P7], label_edge: right}
  - {ref: J8, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [28.25,11.75], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P8], label_edge: right}
study_geometry:
  basis: >-
    Approximate outlines only. Place trimmer over rear joint group and
    comparator near projected body centre. Heights illustrative. Small
    capsule about 110 px wide at about 17 px/mm, projecting over the
    cutout. Rear mic joints at X 29. No wires, solder, bend, resistors or
    LEDs. Simplified insulator and straight projecting sections of bent
    posts. Verify access, post height and clearance to fork. All marker
    diameters and 0.05 relief are display only.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 1.3, 7.775, 0, 2.6, 10.5, 2.5]
  - [Post1, silver, -3, 3.8, 1, 6, 0.6, 0.6]
  - [Post2, silver, -3, 6.45, 1, 6, 0.6, 0.6]
  - [Post3, silver, -3, 9.1, 1, 6, 0.6, 0.6]
  - [Post4, silver, -3, 11.75, 1, 6, 0.6, 0.6]
  - [Trim, blue, 17.9, 3.7, 0, 9.5, 4.8, 9.5]
  - [Comparator, charcoal, 18, 11, 0, 5, 4, 1.6]
  cylinders:
  - [Adjust, silver, 14.4, 3.7, 9.5, 1.1, 0.8]
  - [Mic, silver, 30.65, 7.7, 0, 3.1, 3]
  - [Mesh, graphite, 30.65, 7.7, 3, 2.8, 0.15]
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
| Solder lands · S G plus and four uncertain | unmatched |
| Electret capsule · Small top-facing | unmatched |
| Comparator · LM393 per seller | unmatched |
| Trimmer · W 104 | unmatched |
| LEDs · Power and sensor per seller | unmatched |
| Resistors · R1 to R6 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
