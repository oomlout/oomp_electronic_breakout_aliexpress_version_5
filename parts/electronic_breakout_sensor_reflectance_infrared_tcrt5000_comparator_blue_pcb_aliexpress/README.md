<!-- oomp:readme:start -->
# TCRT5000 infrared reflectance sensor module

AI-generated CAD images and instructions. Errors possible.

## Summary

1 piece option, blue PCB

Four rear markers and approximate bodies. No copper, contact drills or small passives.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/reflectance/infrared/tcrt5000/comparator/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006794737606.html)

## Details

[oom.lt/bcc56a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress) · BIP39 **rubber clip prefer broccoli** · MD5-6 `BCC56A`

PCB outline · 31 × 14 mm<br>
[Part folder](./) · `electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: reflectance
taxonomy_5: infrared
taxonomy_6: tcrt5000
taxonomy_7: comparator
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 50
webpage_aliexpress: https://www.aliexpress.com/item/1005006794737606.html
part_number_aliexpress: '1005006794737606'
sources:
  listing: https://www.aliexpress.com/item/1005006794737606.html
title: TCRT5000 infrared reflectance sensor module
description: Blue line-tracking reflectance module with sensor at one end and four-pin
  header at the other.
variant: 1 piece option, blue PCB
identity_evidence: Seller title identifies TCRT5000; selected option photograph shows
  elongated blue board, end-mounted optical sensor, adjustment potentiometer and four-pin
  header.
listing_review:
  checked: '2026-12-22'
  item: '1005006794737606'
  store: Kevixun Store
  selected_variant: 1 piece
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Photograph shows a screw hole near the header end, with the optical sensor projecting
    from the opposite end.
  - Seller offers different pack counts; the single-piece option is currently unavailable.
  - Expanded seller description claims an M3 mounting hole, LM393 comparator, VCC
    3.3 to 5 V, digital output low with sufficient reflection, and analog output proportional
    to the receiver circuit.
  - Seller schematic names VCC, GND, DO and AO, but its connector drawing does not
    specify an orientation relative to the selected board photo.
  conflicts:
  - Platform AI gives 2 x 2 x 2 cm, inconsistent with the elongated visible board
    and not a reliable PCB measurement; selected option photo does not clearly resolve
    header order.
open_questions:
- Measure sensor height, optical face orientation, board outline, mounting-hole position
  and header pitch; verify pin labels and comparator marking.
- Measure bare PCB and hole location, and obtain readable selected-board physical
  header labels before assigning signal positions.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1 piece
    images: 'Exact configured listing, selected one-piece option and enlarged front/rear option photograph.'
    observations: 'The enlarged view separates the single mounting bore near the header from four fitted contact joints; the optical assembly projects from the opposite end. Seller calls the mounting hole M3 but does not state its actual drilled diameter or a row pitch.'
    limits: 'M3 compatibility is not a precise bore measurement or independent scale. The physical four-pin signal order is not legible and the schematic does not orient it to this board.'
    needed: 'Measured bare PCB, actual mounting bore and centre, four contact centres and readable physical pin order.'
  - checked: '2026-12-27'
    option: 1 piece
    images: Description 1 includes a plan as well as the schematic. Selected 5 and 8 show the labelled reverse.
    observations: Bare 31 by 14 mm drawing, trimmer, header, bore, comparator and optical joints agree with the selected layout.
    limits: Carrier drill sizes and header bend unknown. Component heights illustrative.
    needed: Check H1, lead clearance, orientation, standoff, comparator and ratings.
study_review:
  checked: '2026-12-27'
  option: 1 piece
  cache: web_aliexpress/20261227T153942220002Z
  evidence:
  - Kevixun Store item 1005006794737606. Changed 5 pieces to 1 piece and confirmed the sold-out label. Photos still visible.
  - Ten positions. Gallery 1 to 4 are pack illustrations with repeated boards, 5 shows both faces of one piece, 6 the rear. Positions 7 to 10 repeat 3, 5, 2, 4.
  - Selected gallery 5 and 8 show blue MH-Sensor-Series, VCC GND D0 A0 beside four rear joints. Two indicators, trimmer and four bent pins on component side. Paired optics on reverse.
  - Seven Description panels. Panel 1 includes layout above schematic, 2 to 7 repeat gallery 1 to 6. Layout, gallery 4 silk and rear text support physical order, resolving prior unknown. Zero and letter O glyphs similar. Use DO and AO for named outputs.
  - Expanded specifications say analog sensor. Description and diagram name both outputs, LM393, TCRT5000, 3.3 to 5 V, DO low on adequate reflection, 1 to 25 mm and M3 fixing. Claims untested.
  - Generic one-page JYJD Series manual gives no carrier dimensions or pinout. IC suffix not securely legible.
  manual: https://ae-pic-a1.aliexpress-media.com/kf/Sc75cc69052524d96956d1ebec5a79c43Y.pdf
  uncertainty: Check physical pin order, voltages, hole fit, board thickness, bent header position and clearance. Verify lens standoff and actual operating distance.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006794737606.html
  option: 1 piece
  question: Does independent geometry support the bent row, optical orientation and fixing?
  sources:
  - url: https://electrica.com.pk/wp-content/uploads/2026/11/tcrt5000-sensor-module-dimensions-31x14mm.png
    status: matched
    match: Blue MH-Sensor-Series rear, bent header left, VCC to A0, one bore, offset trimmer triangle and reverse optics at right.
    finding: Bare edge dimensions 31 x 14 mm agree. Four centres span about 7.92 mm after projection.
    use: Check registration and order only. Local electrica.png. No drill or height transfer.
  - url: https://www.aksotronik.com.pl/modul-czujnika-odbiciowego-tcrt5000-4pin.html
    status: candidate
    match: TCRT5000 four-pin board. Exact revision unverified.
    finding: Retailer describes 2.54 mm pins.
    use: Plausibility of spacing only.
  - url: https://einstronic.com/product/infrared-line-tracking-sensor-module/
    status: conflict
    match: MH line tracking board. Endpoints unclear.
    finding: Gives 32 x 14 mm.
    use: Keep direct seller plan, do not average.
  - url: https://www.vishay.com/docs/83760/tcrt5000.pdf
    status: candidate
    match: Four leads in two pairs, two domes and central separator. No maker marking evident. Long or short lead variant unknown.
    finding: >-
      Document 83760 rev 1.7 p4 drawing 6.550-5096.01-4 and p5 long lead
      version. Body 10.2 (+0.1/-0.2) x 5.8 (+0.1/-0.2) x 7 (+/-0.2) mm.
      Footprint spans 5.5 and 2.54 mm. Component sheet range 0.2 to 15 mm
      at stated relative current threshold differs from board claim.
    use: Compare to carrier joint spans. Illustrative optical envelope only. No transfer of ratings, leads, fastening or drill pattern.
  next_check: Measure actual pitch, bore, post projection and height of the rear sensor from PCB.
breakout_pcb_width: 31
breakout_pcb_height: 14
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[8.5,0]]
hole_diameter_mm: 3
coordinate_system: Trimmer face with header right. Millimetres from top left, right and down. Bore offsets from centre right and up.
geometry_evidence:
  outline: >-
    Description 1 plan terminates at PCB, 527 x 240 px. Layout H1 at 24.03,6.94 mm.
    Same trimmer, comparator below it, paired LEDs, bore, right header and two
    pairs of optical joints identify the quantity illustration in gallery 4.
    One board only, 306 x 138 px, ratio 2.217 vs 2.214 nominal, H1 at 24.01,7.00.
    White core 29.36 px equivalent diameter above 180 on all channels, about
    3.0 mm. Across central row about 30 px. Plan circle about 51 px or 3 mm.
    Use 3 mm estimate, not a guaranteed clearance hole. Check plating, screw,
    head clearance to both indicators and nut. No part tolerances. Assume
    square corners and 1.6 mm stock. Material unknown.
  orientation: >-
    Gallery 6 shows rear solder side. Rotate so header left, VCC at top.
    Map four corners to seller dimensions and mirror X once. Hold out H1
    from the dimensioned plan. Limit 0.8 mm for 4 px of blur in a foreshortened
    image and drawing reading error. Residual about 0.42 mm. Electrica rear
    uses 0.6 mm at higher resolution, residual about 0.43 mm. These tests
    support correspondence, not fabrication accuracy.
  contacts: >-
    Gallery 6 projects X 29.71 to 29.83, Y 2.72 to 10.63, gaps 2.66, 2.57,
    2.68 mm. Electrica X 29.68 to 29.82, Y 3.24 to 11.16. Front gallery 4
    pin shafts at Y 593, 619, 645, 672 px support centred row but are above
    laminate. Use X 29.75 and centred illustrative 2.6 mm intervals. Header
    side margins about 1.25 mm within 2.05 and 1.43 mm reading allowances.
    Confirm drill, copper, pitch, edge margin and wire clearance. Do not
    derive X from elevated pin ends.
  optics: >-
    Gallery 4 four solder joints IR1 to IR4 about 2.64 by 5.28 mm across
    centred near [3.5,6.9]. Consistent with transverse sensor. Black dome
    toward VCC and blue toward AO as seen in gallery 5. Visible gap between
    reverse and sensor housing. Check optical axis, installed height and reach.
photo_metrology:
  views:
  - image: Description 1, 658 x 813, plan above schematic
    option: 1 piece
    source: Kevixun drawing across bare 31 and 14 mm edges.
    face: front
    straight_on: true
    size_mm: [31,14]
    bounds_px: [70,19,597,259]
    error_px: 2
    points_px: {H1: [478.5,138]}
  - image: Gallery 6, 1000 x 1000
    option: 1 piece
    source: MH-Sensor-Series rear. Use bare edges and reflect X. Optical head on rear.
    face: rear
    error_px: 4
    plane:
      px: [[414,401],[765,599],[560,683],[222,469]]
      mm: [[0,0],[31,0],[31,14],[0,14]]
      check_px: [389,473]
      check_mm: [6.97,6.94]
      max_error_mm: 0.8
    bounds_px: [[414,401],[765,599],[560,683],[222,469]]
    points_px:
      H1: [389,473]
      J1.1: [390,421]
      J1.2: [354,434]
      J1.3: [318,446]
      J1.4: [282,460]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4]}
  - image: Gallery 4, central face in 1000 x 1000
    option: 1 piece
    source: Matching board repeated in quantity image. Compare one board only to drawing and selected faces.
    face: front
    straight_on: true
    size_mm: [31,14]
    bounds_px: [329,564,635,702]
    error_px: 2
    points_px:
      H1: [566,633]
      IR1: [351,606]
      IR2: [377,606]
      IR3: [350,658]
      IR4: [376,658]
      VR1: [475,599]
  - image: Electrica MH-Sensor-Series rear, 1254 x 1254
    option: 1 piece
    source: Supplementary edge dimension photo. Same physical landmarks. Compare geometry separately.
    face: rear
    error_px: 4
    plane:
      px: [[288,599],[869,338],[981,603],[398,874]]
      mm: [[0,0],[31,0],[31,14],[0,14]]
      check_px: [468,678]
      check_mm: [6.97,6.94]
      max_error_mm: 0.6
    bounds_px: [[288,599],[869,338],[981,603],[398,874]]
    points_px:
      H1: [468,678]
      J1.1: [336,652]
      J1.2: [358,704]
      J1.3: [379,755]
      J1.4: [401,806]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4]}
electronics:
  function: Reflective infrared detector with adjustable comparator and analog output per seller.
  placement_assumption: Trimmer up, four bent posts exit right. Sensing direction out of reverse face.
  matching_notes: >-
    OOMP right_angle_short_pin and right_angle_long_pin 4-pin options both
    have four pads on a 2.54 mm pitch 1 x 4 grid
    (three intervals total), symbols and the same horizontal model extending
    10.04 mm from pad axis. Gallery 4 shows only about 7.5 mm from joint
    axis. Straight variant is upright. Candidate 1.7 mm pad with 1 mm drill
    would leave 0.40 mm nominal at the edge, 0.32 to 0.47 mm over observed
    centres, within measurement uncertainty. No supporting copper or drill
    dimensions. Represent four actual joint locations and a separate clearance
    envelope, not a matched connector.
  unknowns: Comparator suffix, optical part manufacturer, trigger threshold, digital and analog levels, actual lead length.
components:
- {item: Bent header, quantity: 1, marking: VCC GND D0 A0, status: unmatched}
- {item: Header candidate, marking: Grid comparison, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin}
- {item: Header alternative, marking: Same model, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin}
- {item: Optical sensor, quantity: 1, marking: TCRT5000 family per seller, status: unmatched}
- {item: Comparator, quantity: 1, marking: LM393 per diagram, status: unmatched}
- {item: Trimmer, quantity: 1, marking: VR1 10K per diagram, status: unmatched}
- {item: Indicator LEDs, quantity: 2, marking: Power and switch, status: unmatched}
- {item: Resistors, quantity: 5, marking: Values unverified, status: unmatched}
- {item: Capacitors, quantity: 2, marking: Diagram 104, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Trimmer face. Header right, optical head underneath.
  numbering: Top to bottom on the right.
  row_order: VCC through AO.
  placement: Bent posts exit right. Markers on reverse shown through front.
  mounting_note: One estimated 3 mm bore. Confirm M3 fit and LED clearance.
  model_note: Four rear markers and approximate bodies. No copper, contact drills or small passives.
  pinout_note: Estimated joint positions. Check output levels and pin order on the sample.
  survey:
  - [Header, VCC GND DO AO.]
  - [Sensing, Reverse face near left end.]
  - [Adjust, Trimmer on top.]
  - [Fit, Check bore and lens height.]
  pin_descriptions:
    VCC: Supply input. Verify range.
    GND: Supply return.
    DO: Digital comparator output.
    AO: Analog sensor output.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Bent header, location_only: true, face: rear, location_basis: Solder joints visible. Bend and copper uncertain., pad1_mm: [29.75,3.1], pitch_mm: 2.6, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4], signals: [VCC,GND,DO,AO], label_edge: right}
study_geometry:
  basis: >-
    Gallery 4 at about 9.86 px/mm. Black insulator about 28 x 103 px, ends
    of pins about 59 px past PCB. Use simple horizontal posts. No bend,
    solder fillets or mating plug. Blue trimmer about 74 px square and
    comparator moulding about 37 x 48 px. Illustrative Z heights from oblique
    gallery 5. Optical block on reverse centred on four joints. Split an
    illustrative 7 mm sensor into housing and two lens volumes, set 3 mm off
    rear with two simplified supports for visible legs. Verify board to lens
    distance and unobstructed view. Small parts omitted. Rear marker size
    and relief are display dimensions only.
  contact_relief_mm: 0.05
  boxes:
  - [Spacer, charcoal, 29.65, 7, 0, 2.6, 10.2, 2.5]
  - [Supply, silver, 33.95, 3.1, 1, 6, 0.6, 0.6]
  - [Return, silver, 33.95, 5.7, 1, 6, 0.6, 0.6]
  - [Digital, silver, 33.95, 8.3, 1, 6, 0.6, 0.6]
  - [Analog, silver, 33.95, 10.9, 1, 6, 0.6, 0.6]
  - [Adjust, blue, 14.8, 3.8, 0, 7.4, 7.4, 5]
  - [Comparator, charcoal, 14.8, 10.8, 0, 3.7, 4.8, 1.5]
  - [Housing, charcoal, 3.5, 7, -9.6, 5.8, 10.2, 5]
  - [Support1, silver, 3.5, 4.3, -4.6, 3.5, 0.5, 3]
  - [Support2, silver, 3.5, 9.6, -4.6, 3.5, 0.5, 3]
  cylinders:
  - [DarkLens, graphite, 3.5, 4.5, -11.6, 1.9, 2]
  - [BlueLens, blue, 3.5, 9.5, -11.6, 1.9, 2]
  - [Screw, silver, 14.8, 3.8, 5, 1.5, 0.25]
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
| Bent header · VCC GND D0 A0 | unmatched |
| [Header candidate · Grid comparison](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin) | Candidate — unverified |
| [Header alternative · Same model](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin) | Candidate — unverified |
| Optical sensor · TCRT5000 family per seller | unmatched |
| Comparator · LM393 per diagram | unmatched |
| Trimmer · VR1 10K per diagram | unmatched |
| Indicator LEDs · Power and switch | unmatched |
| Resistors · Values unverified | unmatched |
| Capacitors · Diagram 104 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
