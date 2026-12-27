<!-- oomp:readme:start -->
# DRV8825 StepStick stepper driver carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

DRV8825 StepStick with heatsink from five-piece lot

Eighteen drawing positions. Fitted sink example. No copper, contact drills or nets.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/stepper/driver/drv8825/stepstick/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006771742651.html)

## Details

[oom.lt/e0f992](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_drv8825_stepstick_purple_pcb_aliexpress) · BIP39 **thought smart rigid whisper** · MD5-6 `E0F992`

PCB outline · 15.2 × 20.3 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_stepper_driver_drv8825_stepstick_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: stepper
taxonomy_6: driver
taxonomy_7: drv8825
taxonomy_8: stepstick
taxonomy_9: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 96
webpage_aliexpress: https://www.aliexpress.com/item/1005006771742651.html
part_number_aliexpress: '1005006771742651'
sources:
  listing: https://www.aliexpress.com/item/1005006771742651.html
title: DRV8825 StepStick stepper driver carrier
description: Purple replaceable stepper motor driver carrier with dual pin rows and
  heatsink.
variant: DRV8825 StepStick with heatsink from five-piece lot
identity_evidence: Seller title specifies DRV8825 and listing specifies purple carrier.
listing_review:
  checked: '2026-12-22'
  item: '1005006771742651'
  store: YXD WISH Official Store
  selected_variant: 5pcs DRV8825 with heatsink
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Purple carrier has two pin rows, a small trimmer near one end, and a pictured
    finned heatsink.
  - Seller supplies five pieces; heatsink attachment and header assembly are to be
    confirmed.
  - Expanded text describes a similar DRV8825 carrier, claims 8.2–45 V and 1.5 A without
    heatsink, 2.2 A with cooling; applicability to the sold purple clone, thermal
    details and chip marking are unverified.
  conflicts: []
open_questions:
- Verify pin labels and ordering, trimmer position, PCB dimensions, chip marking and
  heatsink dimensions.
recovery_attempts:
  - checked: '2026-12-23'
    option: Five-piece DRV8825 with heatsinks
    images: 'Exact configured listing product gallery and description.'
    observations: 'Purple carrier shows two rows of eight contact positions and a trimmer. One gallery picture shows the finned heatsink separately; other product imagery depicts it fitted, so assembly state is not settled.'
    limits: 'No verified PCB dimensions, row pitch or sixteen-position physical signal map appears for this selected carrier; a similar StepStick shape cannot supply those values.'
    needed: 'Measured purple PCB, both rows and complete signal order, exact chip marking and heatsink dimensions/assembly.'
study_review:
  checked: '2026-12-27'
  option: 5pcs DRV8825 with heatsink
  evidence: >-
    YXD WISH Official Store 1005006771742651. Sole five-piece listing,
    no variant selector. Specifications PURPLE, DRV8825 and RAMPS 1.4.
    Gallery 1 video poster repeats 2. Gallery 2 and 3 show fitted
    finned heatsinks. Gallery 4 shows a loose sink, DRV8825 marking,
    upper left trimmer, twin R100 markings and eight solder bases each
    side. Gallery 5 shows fitted straight pins below, a small circular
    feature near GND, gold rectangle under the IC and a small ring
    partly obscured by a pin. Rear text after reflection suggests
    VMOT GND 2B 1B 1A 2A FLT GND down the right. Motor letters and
    left row mostly hidden. End fragment R on left cannot prove DIR.
    Four Description panels repeat the stills. Seller claims four
    layers, 2 oz copper, a ground pad, 1/32 stepping and similarity to
    A4988. Voltage and current claims in listing_review unverified.
  manual: https://ae-pic-a1.aliexpress-media.com/kf/S3f2b70e0f5aa44938e5018a820718a57R.pdf
  manual_review: Eight pages. Marketing text and repeated pictures including loose and installed sink. No measured drawing or full legend map.
  uncertainty: >-
    Estimated interface only. Confirm delivered revision, carrier width,
    both pitches and pin names, exposed pad, test ring, sink placement
    and underside clearance on sample. No wiring or current-setting advice.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006771742651.html
  option: 5pcs DRV8825 with heatsink
  question: Which mechanical dimensions can be supported independently of hidden legends and the loose heatsink?
  sources:
  - url: https://www.pololu.com/file/0J1075/drv8825-stepper-motor-driver-carrier-high-current-dimension-diagram.pdf
    status: matched
    match: >-
      Pololu 0J1075 dated 14 December 2015, md20b items 2133, 2977,
      2982 and 2987. Same two rows, top left trimmer, two sense parts
      and large capacitor across top, opposite passive pairs, lower
      wide driver, three small parts on bottom edge and offset ring.
      Rear branding and finish differ. No claim of Pololu manufacture.
    finding: >-
      Top dimensions 15.2 by 20.3 mm. Bottom row spacing 12.70 mm
      and pitch 2.54 mm. Profile with headers shows 6 mm tails and
      8.5 mm projection. Reference drawing only specifies 1.57 stock,
      1.02 connector bores and 0.51 small opening, drill +/-0.1 and
      edge +/-0.3 mm for the original.
    use: Estimate bare size after testing row spans and aspect. Compare profile only. Do not transfer drills, net assignments or manufacturing tolerances.
  - url: https://www.pololu.com/product/2982
    status: candidate
    match: Installed headers and trimmer position agree, pin finish and absence of heatsink differ.
    finding: Variant 2982 has straight 0.1 inch male headers.
    use: Compare candidate family only.
  - url: https://www.pololu.com/product/2133
    status: candidate
    match: 0J4231 and 0J4227 have the same two rows and rear thermal area but branded silk and different test feature detail.
    finding: >-
      With trimmer upper left the original left row is EN M0 M1 M2
      RST SLP STEP DIR. Right is VMOT GND B2 B1 A1 A2 FLT GND.
    use: Retain as comparison only. Never fill hidden markings or infer polarity from this carrier.
  - url: https://www.electrodragon.com/product/drv8825-stepper-drive-board-ramps-compatible/
    status: candidate
    match: Similar DRV8824 and DRV8825 comparison diagram with trim at upper left.
    finding: Repeats reference layout without confirming this clone.
    use: No independent identification or assembly evidence.
  next_check: Measure delivered carrier and both header offsets. Check heat pad, trimmer, ring and all sixteen connections with unpowered continuity tests.
breakout_pcb_width: 15.2
breakout_pcb_height: 20.3
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Trimmer top left, IC below. Millimetres right and down from actual board upper left. Reflect rear X once.
geometry_evidence:
  scale: >-
    Pololu outside dimensions are a matched layout estimate only.
    Gallery 4 projected near and far row separations about 13.08 and
    12.96 mm versus 12.70. Seven intervals give 18.08 and 18.35 vs
    17.78 mm. At 3 px reading allowance about 0.28 mm per endpoint
    plus edge ambiguity, use 0.68 mm limit. Ratios of longitudinal
    to transverse pitch counts agree with seven to five. Top trimmer
    near [4.24,2.18] and offset ring [4.60,9.56] compare with trimmer
    near [4.3,2.9] and hole [4.06,9.02] in reference. Trimmer elevated
    and ring differs by about 0.76 mm. Retain sold board locations.
    Assume square corners, 1.6 mm laminate. Material and tolerances unknown.
  contacts: >-
    Gallery 4 gives left X 1.10 to 1.17 and right X 14.11 to 14.21.
    Use straight rows at 1.15 and 14.17 with rounded observed mean
    pitches 2.58 and 2.62. Edge margins near 1 mm are within reading
    uncertainty of 1.33 mm. Verify before fitting. No mounting holes.
    Small gold feature beside left passives marked TP locally. No drill
    or function asserted. Spot near GND on reverse appears below front
    capacitor. May be via or solder. No separate connector established.
  rear: >-
    Gallery 5 carrier edges partly covered by header plastic. Local
    registration uses two visible corners opposite trimmer, ViaA at
    end of the right-hand three-via line and partly exposed TP ring.
    Reserve two other vias and both ends of the six-via run near short
    edge. Allow 0.75 mm for picking on both oblique views. Held-out
    errors under 0.26 mm. Estimated centre of exposed rectangle inside
    control polygon at [7.23,14.02]. EdgeA to B and A to C about 5.8
    and 6.7 mm. Pins obscure one edge. Use smaller display rectangle.
    Reading allowance about 2.46 mm, excludes shared scale and control
    uncertainty. Do not extrapolate to hidden header positions.
  clearance: >-
    Fitted pins below board in gallery 3 and 5. Use illustrative
    profile from similar carrier. Gallery 4 loose sink shown separately
    on adhesive side. Reserve fitted envelope over IC as in gallery 3,
    omit adhesive and check thermal contact, trim access and overhang.
photo_metrology:
  views:
  - image: Gallery 4 at 800 square
    option: 5pcs DRV8825 with heatsink
    source: Matched carrier layout on Pololu 0J1075. Test both eight-way spans and row separation against front solder bases.
    face: front
    error_px: 3
    plane:
      px: [[383.5,267.75],[577.25,281.75],[559.25,498.25],[360.5,485.5]]
      mm: [[0,0],[15.2,0],[15.2,20.3],[0,20.3]]
      check_span_px: [[396.5,279.5],[377,473.25]]
      check_span_mm: 17.78
      max_error_mm: 0.68
    bounds_px: [[383.5,267.75],[577.25,281.75],[559.25,498.25],[360.5,485.5]]
    points_px:
      J1.1: [396.5,279.5]
      J1.2: [394.25,306.5]
      J1.3: [391.75,333.5]
      J1.4: [388.5,361.25]
      J1.5: [386,387.5]
      J1.6: [382.75,415.75]
      J1.7: [380.25,444.25]
      J1.8: [377,473.25]
      J2.1: [563.5,291]
      J2.2: [561.5,318.25]
      J2.3: [559.25,345.75]
      J2.4: [556.25,374]
      J2.5: [554.5,401.75]
      J2.6: [551.25,430]
      J2.7: [548.5,458.5]
      J2.8: [546,486.75]
      J3.1: [432.5,373]
      CornerL: [360.5,485.5]
      CornerR: [559.25,498.25]
      ViaA: [494,359.75]
      ViaB: [492.5,376.25]
      ViaC: [476,376.5]
      ViaD: [500.75,473.25]
      ViaE: [448.25,469.5]
      Trim: [435.5,294.5]
      Driver: [466,415]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]}
      J2: {axis: y, points: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6,J2.7,J2.8]}
  - image: Gallery 5 at 800 square
    option: 5pcs DRV8825 with heatsink
    source: Register only the rear pad region. Use the visible component end corners, small ring and via at the end of the right front triplet. Reserve other vias.
    face: rear
    error_px: 3
    registration:
      front: Gallery 4 at 800 square
      controls: [ViaA,J3.1,CornerL,CornerR]
      checks: [ViaB,ViaC,ViaD,ViaE]
      max_error_mm: 0.75
    points_px:
      J3.1: [434,416.33]
      CornerL: [357,516.67]
      CornerR: [233.33,409.67]
      ViaA: [409.67,374]
      ViaB: [395,383.67]
      ViaC: [405.67,394.33]
      ViaD: [291.67,429.33]
      ViaE: [324.33,458]
      J4.1: [361.67,425.67]
      EdgeA: [301.67,415.67]
      EdgeB: [363,381.33]
      EdgeC: [357.67,462.67]
electronics:
  function: Replaceable stepper motor driver per seller. Confirm device, orientation and electrical limits.
  placement_assumption: Top trimmer, lower IC and optional heatsink. Header plastic and tails underneath.
  matching_notes: >-
    Both straight OOMP eight-way candidates have 2.54 mm grids, symbols
    and STEP. Housing, spacing, drilling and rear mounting unresolved.
    Bent headers conflict. No local DRV8825 match. Use estimated locations.
  unknowns: Control order, motor phases, pad and ring functions, current limit, cooling and clone revision.
components:
- {item: Straight strips, quantity: 2, marking: Eight posts each, status: unmatched}
- {item: Standard candidate, marking: Pitch check only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin}
- {item: Long candidate, marking: Check length, status: candidate, oomp: electronic_connector_header_long_2_54_mm_pitch_through_hole_8_pin}
- {item: Solder lands, quantity: 2, marking: Ring and rear pad, status: unmatched}
- {item: Driver, quantity: 1, marking: DRV8825, status: unmatched}
- {item: Trim, quantity: 1, marking: Top left, status: unmatched}
- {item: Sense parts, quantity: 2, marking: R100 apparent, status: unmatched}
- {item: Passives, marking: Values unverified, status: unmatched}
- {item: Heatsink, quantity: 1, marking: Loose or fitted, status: unmatched}
interface:
  kind: mixed
  mask: Purple
  orientation: Chip side up, trimmer top left. Pins below.
  numbering: Down left row then right row, small ring then rear pad.
  row_order: L1 to L8 then R1 to R8, TP and PAD.
  placement: Front solder positions. Rear pad viewed through board.
  mounting_note: No mounting holes seen. Check socket and sink clearance.
  model_note: Eighteen drawing positions. Fitted sink example. No copper, contact drills or nets.
  pinout_note: Position guide only. Verify all pins, orientation and pad before use.
  land_location_note: Display ring and rear pad indicate centres. Extents and copper unverified.
  survey:
  - [Header, Two rows of eight.]
  - [Rear, Pad below driver.]
  - [Sink, Attachment unknown.]
  - [Check, Verify every signal.]
  pin_descriptions:
    L1: Left 1. Mark obscured.
    L2: Left 2. Mark obscured.
    L3: Left 3. Mark obscured.
    L4: Left 4. Mark obscured.
    L5: Left 5. Mark obscured.
    L6: Left 6. Mark obscured.
    L7: Left 7. Mark obscured.
    L8: Left 8. Partial R. Verify.
    R1: Apparent VMOT. Verify.
    R2: GND mark. Check return.
    R3: Motor mark 2. Check phase.
    R4: Motor mark 1. Check phase.
    R5: Motor mark 1. Check phase.
    R6: Motor mark 2. Check phase.
    R7: Apparent FLT. Verify.
    R8: GND mark. Check return.
    TP: Small ring. Net unknown.
    PAD: Rear pad. Verify ground.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_8, inventory_item: Straight strips, location_only: true, face: front, location_basis: Gallery 4 left solder bases. Verify pitch., pad1_mm: [1.15,1.02], pitch_mm: 2.58, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4,5,6,7,8], signals: [L1,L2,L3,L4,L5,L6,L7,L8], label_edge: left, ref_pin: 3}
  - {ref: J2, family: contact_row, id: study_contact_row_8, inventory_item: Straight strips, location_only: true, face: front, location_basis: Gallery 4 right solder bases. Verify pitch., pad1_mm: [14.17,0.98], pitch_mm: 2.62, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4,5,6,7,8], signals: [R1,R2,R3,R4,R5,R6,R7,R8], label_edge: right}
  - {ref: J3, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: circle, size_mm: [0.9,0.9], pad1_mm: [4.6,9.56], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [TP], label_edge: top, ref_side: right}
  - {ref: J4, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [5.8,5.0], pad1_mm: [7.23,14.02], pitch_mm: 5.0, angle: 0, direction: 1, pads: [1], signals: [PAD], label_edge: bottom}
study_geometry:
  basis: >-
    Fitted arrangement for clearance only. Two 2.5 mm rear housings
    with assumed 6 mm exposed pins. Illustrative 9 by 9 mm five-fin
    sink over driver. Simplified IC, trimmer and sense parts. Other
    passives and adhesive omitted. Markers and relief illustrative.
  contact_relief_mm: 0.05
  boxes:
  - [LeftStrip, charcoal, 1.15, 10.05, -4.1, 2.5, 20.3, 2.5]
  - [RightStrip, charcoal, 14.17, 10.15, -4.1, 2.5, 20.6, 2.5]
  - [Post1, silver, 1.15, 1.02, -10.1, 0.64, 0.64, 6]
  - [Post2, silver, 1.15, 3.6, -10.1, 0.64, 0.64, 6]
  - [Post3, silver, 1.15, 6.18, -10.1, 0.64, 0.64, 6]
  - [Post4, silver, 1.15, 8.76, -10.1, 0.64, 0.64, 6]
  - [Post5, silver, 1.15, 11.34, -10.1, 0.64, 0.64, 6]
  - [Post6, silver, 1.15, 13.92, -10.1, 0.64, 0.64, 6]
  - [Post7, silver, 1.15, 16.5, -10.1, 0.64, 0.64, 6]
  - [Post8, silver, 1.15, 19.08, -10.1, 0.64, 0.64, 6]
  - [Post9, silver, 14.17, 0.98, -10.1, 0.64, 0.64, 6]
  - [Post10, silver, 14.17, 3.6, -10.1, 0.64, 0.64, 6]
  - [Post11, silver, 14.17, 6.22, -10.1, 0.64, 0.64, 6]
  - [Post12, silver, 14.17, 8.84, -10.1, 0.64, 0.64, 6]
  - [Post13, silver, 14.17, 11.46, -10.1, 0.64, 0.64, 6]
  - [Post14, silver, 14.17, 14.08, -10.1, 0.64, 0.64, 6]
  - [Post15, silver, 14.17, 16.7, -10.1, 0.64, 0.64, 6]
  - [Post16, silver, 14.17, 19.32, -10.1, 0.64, 0.64, 6]
  - [Driver, charcoal, 7.6, 13.3, 0, 9.8, 4.4, 1.2]
  - [Trim, silver, 4.24, 2.4, 0, 3.2, 3.6, 1.8]
  - [Sense1, graphite, 7.35, 2.3, 0, 1.5, 3, 0.7]
  - [Sense2, graphite, 9.55, 2.3, 0, 1.5, 3, 0.7]
  - [Cap, ivory, 11.55, 2.3, 0, 1.6, 3.2, 1.5]
  - [SinkBase, silver, 7.6, 13.3, 1.2, 9, 9, 1]
  - [Fin1, silver, 3.6, 13.3, 2.2, 1, 9, 4]
  - [Fin2, silver, 5.6, 13.3, 2.2, 1, 9, 4]
  - [Fin3, silver, 7.6, 13.3, 2.2, 1, 9, 4]
  - [Fin4, silver, 9.6, 13.3, 2.2, 1, 9, 4]
  - [Fin5, silver, 11.6, 13.3, 2.2, 1, 9, 4]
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
| Straight strips · Eight posts each | unmatched |
| [Standard candidate · Pitch check only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| [Long candidate · Check length](https://oom.lt/electronic_connector_header_long_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Solder lands · Ring and rear pad | unmatched |
| Driver · DRV8825 | unmatched |
| Trim · Top left | unmatched |
| Sense parts · R100 apparent | unmatched |
| Passives · Values unverified | unmatched |
| Heatsink · Loose or fitted | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
