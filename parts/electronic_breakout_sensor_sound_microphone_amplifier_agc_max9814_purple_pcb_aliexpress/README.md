<!-- oomp:readme:start -->
# MAX9814 automatic gain microphone amplifier

AI-generated CAD images and instructions. Errors possible.

## Summary

MAX9814 option, purple PCB

Five position markers, rear microphone and amplifier envelopes. No contact drills or copper.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/sound/microphone_amplifier/agc/max9814/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006468621971.html)

## Details

[oom.lt/ff16e2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress) · BIP39 **yellow require rose turtle** · MD5-6 `FF16E2`

PCB outline · 25.4 × 14.097 mm<br>
[Part folder](./) · `electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: sound
taxonomy_5: microphone_amplifier
taxonomy_6: agc
taxonomy_7: max9814
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 62
webpage_aliexpress: https://www.aliexpress.com/item/1005006468621971.html
part_number_aliexpress: '1005006468621971'
sources:
  listing: https://www.aliexpress.com/item/1005006468621971.html
title: MAX9814 automatic gain microphone amplifier
description: Purple electret microphone amplifier breakout with automatic gain control
  and five signal pads.
variant: MAX9814 option, purple PCB
identity_evidence: Seller separates MAX9814 from MAX4466; selected option shows purple
  microphone board with MAX9814 marking and gain-related labels.
listing_review:
  checked: '2026-12-22'
  item: '1005006468621971'
  store: Realpoy Module Wholesale Store
  selected_variant: MAX9814
  source: Exact AliExpress listing in visible in-app browser, selected option and
    reverse image.
  observations:
  - Board has an electret microphone at one end, mounting holes and five header pads.
  - Images show gain and attack-release labelling; pin order and chip marking need
    close physical confirmation.
  - Selected MAX9814 photograph shows five unsoldered contacts labelled A/R, GAIN,
    OUT, VDD and GND, and a separate five-pin header.
  - Selected variant images are oblique and have no reliable board dimensions or microphone
    height; the listing also shows a physically different MAX4466 option.
  conflicts:
  - Platform AI overview implies one board supports both MAX4466 and MAX9814; seller
    actually offers distinct options.
open_questions:
- Measure the selected MAX9814 board outline, hole centres and microphone envelope,
  and verify fitted IC marking and gain and attack-release connections.
recovery_attempts:
  - checked: '2026-12-23'
    option: MAX9814
    images: 'Exact configured listing selected option photograph and description.'
    observations: 'Purple MAX9814 board is a different option from MAX4466 and shows five labelled pads, two mounting holes and a separate loose five-pin header. The visible description begins with MAX4466 artwork and cannot be assigned to MAX9814 solely by proximity.'
    limits: 'Selected MAX9814 carrier has no documented board dimension or independently verified pad pitch; the loose header and raised microphone are not established scales.'
    needed: 'Measured MAX9814 bare PCB, pad and mounting-hole centres, microphone envelope and confirmation of labelled functions.'
study_review:
  checked: '2026-12-27'
  option: MAX9814
  evidence: >-
    Realpoy Module Wholesale Store item 1005006468621971. Changed MAX4466
    to MAX9814 and read back. Seven gallery positions. First compares two
    boards. 2 and 7 show the selected microphone face and separate five-pin
    strip. 3 shows the amplifier face marked MAX9814, AGC Mic Amp and
    adafruit! with two large openings, two small gold discs, five round
    contacts and two solder joints at the microphone end. 4 to 6 are
    MAX4466. Read both expanded Description panels. The 20.8 x 13.8 x 7.5
    dimensions in panel 1 belong to MAX4466. Panel 2 gives MAX9814 chip
    claims including 3 x 3 mm TDFN14, 2.7 to 5.5 V and 40/50/60 dB gain.
    Specifications combine the variants and use generic regulator wording.
    Two-page manual lacks a model. No independent seller board dimensions.
  uncertainty: >-
    The layout matches an Adafruit design. Origin, revision and scale on the
    supplied copy are unverified. Verify the carrier, pin order, drills,
    capsule height, actual device, gain straps and supply limits before use.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006468621971.html
  option: MAX9814
  question: Which outline, hole and row geometry fit this specific amplifier layout?
  sources:
  - url: https://raw.githubusercontent.com/adafruit/Adafruit-MAX9814-AGC-Microphone-PCB/master/Adafruit%20MAX9814.brd
    status: matched
    match: >-
      Adafruit MAX9814 PCB linked by the manufacturer guide. Same amplifier
      face, adafruit! text, rounded corners, two right bores, five left
      contacts in matching order, ferrites by the row, three resistor
      locations, two offset fiducials and transverse microphone joints.
      Purple primary. No verified revision code or manufacturer on shipped part.
    finding: >-
      Eagle layer 20 spans 0 to 25.4 and 0 to 14.097 mm with R1.905.
      Flip CAD Y to top down. J2 R270 has five round lands, pitch 2.54,
      pad 1 at [1.397,2.159]. Two plated 2.2 mm drills at X 23.368,
      Y 2.032 and 12.065. Rear electret package 9.7ELECTRET.
    use: Reference geometry for a study only. Do not transfer origin, electrical ratings, copper, fabrication limits or BOM values.
  - url: https://learn.adafruit.com/adafruit-agc-electret-microphone-amplifier-max9814?view=all
    status: matched
    match: Same AGC microphone, loose strip, gain and attack to release controls. Guide links the Eagle design.
    finding: Gain control, analog output and A/R functions agree with selected option.
    use: Signal interpretation only. Verify the actual board independently.
  next_check: Measure bare outline, J1 span, two bore diameters, fastener clearance and rear projection on the ordered part.
breakout_pcb_width: 25.4
breakout_pcb_height: 14.097
corner_radius_mm: 1.905
thickness_mm: 1.6
mounting_holes: [[10.668,5.0165],[10.668,-5.0165]]
hole_diameter_mm: 2.2
coordinate_system: Amplifier up, J1 left, GND top. Millimetres right and down from top left. Hole offsets right and up from centre.
geometry_evidence:
  outline: >-
    Reference aspect 1.802. Gallery 3 projected edge lengths roughly 450 by
    218 px with greater foreshortening on the short axis. Intersect straight
    sections at [86,427], [440,149], [581,318], [208,607]. Exclude bevel,
    shadow and rounded corners. Both gold discs project to [5.41,12.58]
    and [15.76,1.64] against fiducials [5.461,12.192], [15.494,1.651].
    Projected solder pair at X 20.5 and Y 5.89/8.58 matches nominal
    X 20.161 and Y 5.685/8.285 within 0.5 mm each. Gallery 2 turns over
    about the long axis, reversing the row top to bottom. Capsule hides
    an edge there. No second calibration. Retain reference precision only
    for registration. Assumed 1.6 mm stock. Material and tolerances unknown.
  contacts: >-
    Independent row span 10.611 vs 10.16 mm. Residual 0.451 within 0.5 mm
    limit for two centres at about 16 px/mm and four pixels per reading.
    Intervals 2.68, 2.63, 2.68, 2.62. X spread 0.046. Last contact projects
    0.50 mm lower than nominal. Overall estimated reading uncertainty
    1.68 mm. Use documented layout only as a comparison model. Exclude
    elevated parts and loose strip as scales. Check possible board size
    difference before mating. The IC centre is above the calibration plane.
  holes: >-
    Projected [23.77,2.04], [23.66,12.45] vs nominal [23.368,2.032],
    [23.368,12.065]. Use reference drill as an estimated opening only.
    Edge web about 0.93 mm. Capsule to bore edge about 1.3 mm. Confirm
    plating, head, washer, nut, acoustic access and PCB edge clearances.
    Small gold discs are fiducials on reference, excluded from drilling.
photo_metrology:
  views:
  - image: Gallery 3, 800 x 800, amplifier face
    option: MAX9814
    source: Realpoy carrier, compare exposed laminate edges with Adafruit MAX9814 Eagle outline. Check full five-pad run independently.
    face: front
    error_px: 4
    plane:
      mm: [[0,0],[25.4,0],[25.4,14.097],[0,14.097]]
      edge_samples_px:
        top: [[127,395],[245,302],[315,247],[406,176]]
        right: [[466,182],[515,237],[552,282],[557,291]]
        bottom: [[245,578],[315,524],[400,457],[510,373]]
        left: [[105,456],[135,500],[159,535],[187,577]]
      check_span_px: [[121,441],[214,576]]
      check_span_mm: 10.16
      max_error_mm: 0.5
    points_px:
      J1.1: [121,441]
      J1.2: [144,474]
      J1.3: [167,507]
      J1.4: [190,542]
      J1.5: [214,576]
      H1: [436,191]
      H2: [538,317]
      FID1: [272,526]
      FID2: [319,275]
      MIC1: [426,273]
      MIC2: [453,305]
      IC: [324,405]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4,J1.5]}
electronics:
  function: Electret microphone with automatic gain control and analog output.
  placement_assumption: Amplifier face up. Microphone underneath. Loose straight strip omitted.
  matching_notes: >-
    OOMP five-pin straight header has a symbol, 1 x 5 machine-solder grid and
    model. Same 2.54 mm pitch and 1 mm drill as reference. OOMP uses 1.7 mm
    lands and rectangular pad 1 vs 1.9304 mm round reference lands. Seller
    shows round pads. Nominal OOMP copper to left edge 0.547 mm but
    rectangular GND at [1.397,2.159] leaves only 0.422 mm to the arc
    in DRC vs 0.5 mm rule. Straight side gap 0.37 to 0.41 mm over
    observed X, less for the corner. Reference round lands would leave
    just 0.432 mm nominal on the left. Photo cannot resolve actual copper,
    drill or web at this precision. Reject the rectangular pad and do
    not transfer a reference drill pattern to the pictured copy.
    Local J1 corresponds to Eagle J2. Right-angle alternatives conflict
    with straight strip. Pin length unknown.
  unknowns: Fitted device marking, control states, voltage, bias, continuity and exact connector dimensions.
components:
- {item: Microphone board contacts, quantity: 1, marking: Five round contacts, status: unmatched}
- {item: Loose five-pin strip, quantity: 1, marking: GND V+ G Out AR, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_5_pin}
- {item: Microphone, quantity: 1, marking: Electret capsule, status: unmatched}
- {item: Amplifier, quantity: 1, marking: MAX9814 per seller and silk, status: unmatched}
- {item: Resistors, quantity: 3, marking: 104 154 222 appear visible, status: unmatched}
- {item: Chip capacitors, quantity: 6, marking: Values unconfirmed, status: unmatched}
- {item: Ferrites, quantity: 2, marking: By GND and V+ per reference, status: unmatched}
interface:
  kind: mixed
  mask: Purple
  orientation: Amplifier face up. Five pads left, microphone underneath at right.
  numbering: From top to bottom on the left. Local pad 1 is GND.
  row_order: GND VDD GAIN OUT AR.
  placement: Estimated from matching reference layout. Loose strip omitted.
  mounting_note: Two estimated 2.2 mm openings. Check screw clearance to microphone.
  model_note: Five position markers, rear microphone and amplifier envelopes. No contact drills or copper.
  pinout_note: Positions only. Check edge clearance. V+ is VDD on the reverse.
  survey:
  - [Header, Five positions only. Strip loose.]
  - [Capsule, Rear face on right.]
  - [Control, Gain and attack to release ratio.]
  - [Check, Pitch and rear clearance.]
  pin_descriptions:
    GND: Supply and signal return.
    VDD: Supply input marked V+.
    GAIN: Gain select marked G.
    OUT: Analog microphone output.
    AR: Attack to release ratio select.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_5, inventory_item: Microphone board contacts, location_only: true, location_basis: Round contacts visible. Land diameter and drill unknown., pitch_mm: 2.54, marker_mm: 1.2, angle: 0, direction: 1, pad1_mm: [1.397,2.159], pads: [1,2,3,4,5], signals: [GND,VDD,GAIN,OUT,AR], label_edge: left}
study_geometry:
  basis: >-
    Reference Q1 and amplifier centres with seller panel 2 TDFN plan.
    Rear capsule about 9.7 mm across per reference. Illustrative heights
    only, 5 mm capsule including dark face and 0.8 mm amplifier. Confirm
    projection, acoustic clearance and actual screw fit. Omit solder,
    loose header, passives, fiducials and tracks. Five markers 1.2 mm
    across with 0.05 mm relief identify locations only.
  contact_relief_mm: 0.05
  boxes:
  - [Amplifier, charcoal, 11.811, 7.747, 0, 3, 3, 0.8]
  cylinders:
  - [Capsule, silver, 18.161, 6.985, -6.4, 4.85, 4.8]
  - [Screen, graphite, 18.161, 6.985, -6.6, 4.5, 0.2]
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
| Microphone board contacts · Five round contacts | unmatched |
| [Loose five-pin strip · GND V+ G Out AR](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Candidate — unverified |
| Microphone · Electret capsule | unmatched |
| Amplifier · MAX9814 per seller and silk | unmatched |
| Resistors · 104 154 222 appear visible | unmatched |
| Chip capacitors · Values unconfirmed | unmatched |
| Ferrites · By GND and V+ per reference | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
