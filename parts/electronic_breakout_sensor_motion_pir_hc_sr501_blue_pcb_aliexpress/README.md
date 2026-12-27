<!-- oomp:readme:start -->
# HC-SR501 adjustable PIR motion sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

HC-SR501-BLUE, 1PCS

Ten positions only. No copper, lead drills or fitted parts.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/pir/hc_sr501/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009308670108.html)

## Details

[oom.lt/15216a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress) · BIP39 **benefit area mountain family** · MD5-6 `15216A`

PCB outline · 32 × 24 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: pir
taxonomy_6: hc_sr501
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 12
webpage_aliexpress: https://www.aliexpress.com/item/1005009308670108.html
part_number_aliexpress: '1005009308670108'
sources:
  listing: https://www.aliexpress.com/item/1005009308670108.html
title: HC-SR501 adjustable PIR motion sensor
description: PIR motion sensor board with a domed lens, three-pin output and adjustable
  sensitivity and delay controls.
variant: HC-SR501-BLUE, 1PCS
identity_evidence: Selected blue option shows a white Fresnel dome on a blue PCB with
  two orange trimmers; gallery shows the blue reverse marked HW-416.
breakout_pcb_width: 32
breakout_pcb_height: 24
geometry_evidence:
  note: Seller description claims board dimensions 32 x 24 mm; width is tentatively
    assigned along the edge with two trimmers based on the photographed board proportions.
    Verify orientation and dimensions on the selected unit.
  frame: >-
    HW-416 electronics face up, trimmers along the 32 mm top edge, yellow cap upper right and host at bottom.
    On the lens photo start at the corner beside the cap and follow the trimmer edge to the left in the raw image.
    This rotates that view half a turn before the single X reflection. Two trimmers, selector and both bores agree.
  calibration: >-
    Provisional rectangular bare outline from the seller description. Four lens-side corners set the scale.
    H2 replaces the front corner hidden by the cap. Reserve H1 on both faces as a check.
    Front H1 at (1.63,12.05) mm is 0.11 mm from (1.53,12.09) on the lens side.
    Allow 0.6 mm for two centre readings of roughly 5 px each at about 0.05 mm per pixel.
    This checks local alignment only. Upper edge observations can differ by 0.8 mm.
    Reading allowances are 0.99 mm rear and 1.35 mm front (9 px for partly hidden seats). Front control propagation, distortion
    and seller tolerance are unknown. Material and true thickness unknown. Square corners and 1.6 mm illustrative.
  bores: >-
    Two open holes show the background on both faces. Near inner rims across the lens image
    at y 598 from x 202 to 249 and y 336 from x 739 to 786 give 2.15 and 2.21 mm.
    Front vertical spans at x 265 from y 757 to 806 and x 738 from y 275 to 323 give 2.25 and 2.20 mm.
    Illustrate both at 2.2 mm using the lens-side centres rounded to 0.1 mm. About 0.4 mm of edge
    material remains in the drawing, within the reading error. Verify both diameters and webs before drilling.
  contacts: >-
    Host estimates use the centres of the three insulator seats at PCB level, excluding raised tips.
    The cap hides two selector posts. Three distinct solder bases along the lens-side edge project
    to the two capped positions followed by the exposed post. The electronics face also has two
    separate pairs of silver contacts with white outlines, one pair near the left edge and one
    just inside the host. Their holes, copper sizes, purpose and continuity are unknown.
    Use mean measured intervals within each row. No assumed standard pitch.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.2
mounting_holes: [[-14.5,-0.1],[14.5,-0.2]]
coordinate_system: Electronics face, top left in mm, X right and Y down. Bore offsets from centre, Y up.
photo_metrology:
  views:
  - image: Gallery 2, blue lens face, 1000 x 1000 px
    option: &selected 'Color: HC-SR501-BLUE; Model Number: 1PCS'
    source: Seller Board Dimensions 32mm*24mm and two common holes in gallery 2 and 3.
    face: rear
    error_px: 5
    plane:
      px: &rear [[928,505],[330,803],[69,433],[659,152]]
      mm: [[0,0],[32,0],[32,24],[0,24]]
      transfer_px: [763,337]
      check_px: [226,600]
      max_error_mm: 0.6
      paired_front:
        image: Gallery 3, blue HW-416 electronics, 1000 x 1000 px
        option: *selected
        reflect: x
        replaced_corner: 1
        controls_px: [[18,640],[738,299],[987,439],[460,977]]
        check_px: [265,781]
        error_px: 9
        points_px:
          H1: [265,781]
          H2: [738,299]
          J1.1: [650,716]
          J1.2: [693,670]
          J1.3: [736,625]
          J3.1: [304,708]
          J3.2: [347,665]
          J4.1: [566,714]
          J4.2: [608,670]
        rows:
          J1: {axis: x, points: [J1.1,J1.2,J1.3]}
          J3: {axis: x, points: [J3.1,J3.2]}
          J4: {axis: x, points: [J4.1,J4.2]}
    bounds_px: *rear
    points_px:
      H1: [226,600]
      H2: [763,337]
      J2.1: [892,494]
      J2.2: [858,455]
      J2.3: [829,416]
    rows:
      J2: {axis: y, points: [J2.1,J2.2,J2.3]}
listing_review:
  checked: '2026-12-22'
  item: '1005009308670108'
  store: SAILBOT Choice Store
  selected_variant: 'Color: HC-SR501-BLUE; Model Number: 1PCS'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Selected blue board has a domed white lens and two orange trimmer controls; the
    gallery includes both blue and green variants.
  - Seller description claims 32 x 24 mm board dimensions and 23 mm lens diameter;
    these are not measurements of the received unit.
  - The green variant diagram labels power, ground and output and the two adjustments;
    do not assume its orientation matches the selected blue PCB.
  conflicts: []
open_questions:
- Measure the blue PCB, lens protrusion and trimmer and mounting-hole positions, and
  verify the three-pin order.
- Confirm supply range, trigger jumper and adjustment behaviour on the selected board.
earlier_study_review:
  checked: '2026-12-23'
  option: 'Color: HC-SR501-BLUE; Model Number: 1PCS'
  evidence:
  - The selected blue option has a white domed lens and two orange adjustments. The blue reverse photo shows HW-416, a three-pin host header, two exposed unlabelled circular areas near it and a yellow-covered jumper.
  - The gallery's annotated power-minus, output and power-plus diagram shows the different green PCB. It does not establish individual contacts or jumper settings on the selected blue PCB.
  - The seller text claims a 32 by 24 mm board, 23 mm lens diameter and 4.5 to 20 V supply; none has been physically verified.
  uncertainty: The blue-board host signals, the number and centres of the posts hidden by the jumper cap, the purpose of the exposed circular areas and mounting locations are not reliably established. A clear straight-on photograph of both blue faces with the jumper cap removed, plus measured connector and hole positions, is needed.

recovery_attempts:
- checked: '2026-12-23'
  option: 'HC-SR501-BLUE, 1PCS'
  images: 'Selected option, gallery 1-6 and expanded description including enlarged blue HW-416 reverse and green labelled panels.'
  observations: 'Blue reverse shows a three-position host, two trimmers, mounting openings, BISS0001 marking and a yellow-capped selector; description states 32 x 24 mm board and 23 mm lens.'
  limits: 'Blue reverse is oblique with selector posts and some board edges obscured; no labelled pitch, usable independent plane check or complete blue host legends. Enlarged signal diagram is green, not selected blue. No reliable calibrated pixel frame was available.'
  needed: 'Straight-on scaled images of both blue faces with selector cap removed, showing all contacts and bare edges; confirm host order and selector post positions.'
- checked: '2026-12-26'
  option: *selected
  images: Blue gallery 2 and 3, repeated as seller panels 5 and 3. Partial local capture.
  observations: Both bores agree across the two faces. Three selector joints on the lens face resolve the post count. Four separate silver positions on the electronics face.
  limits: The two faces constrain positions only. The green pin diagram cannot establish blue-board wiring.
  needed: Check a sample for all legends, post pitches, four contact functions, bore webs, thickness and lens clearance.
study_review:
  checked: '2026-12-26'
  option: *selected
  evidence:
  - SAILBOT Choice Store. Selected HC-SR501-BLUE and 1PCS and rechecked after reload. Zoomed option and gallery 2 and 7 show a blue board with a white faceted dome. Gallery 1 shows several pack quantities.
  - Gallery 3 shows HW-416, BISS0001, two orange trimmers, yellow link beside L, three host posts and two other pairs of exposed contacts. No clear mapping for the three host signals.
  - Gallery 4 to 6 and 8 show green hardware. The signal and adjustment diagram belongs to that version. The six expanded panels repeat gallery 4, 5, 3, 6, 2 and 1 in order.
  - Specifications say Biosensor. Seller claims 4.5 to 20 V DC, below 50 uA quiescent, adjustable delay, L and H trigger modes, 32 x 24 mm PCB and 23 mm lens. No manual seen.
  uncertainty: Verify supply, ground, output, polarity, adjustments, link function, timing and clearances on a sample before use. No electrical checks.
electronics:
  function: Adjustable passive infrared motion detector as advertised.
  placement_assumption: Electronics up with orange trimmers at top and white dome on reverse.
  matching_notes: >-
    Local electronic_connector_header_2_54_mm_pitch_through_hole_3_pin has a symbol, 1 by 3 through-hole
    footprint and model. Neither the long nor the socket version is supported. Host intervals 2.65 to 2.69 mm
    and selector intervals 2.60 to 2.70 mm from photos cannot establish nominal pitch, post length,
    drill, copper or orientation of pin one. No fitted library parts.
  unknowns: Check functions, link positions, voltage and all mating clearances on hardware.
components:
- {item: Host header, quantity: 1, marking: Three posts, status: unmatched}
- {item: Selector, quantity: 1, marking: L beside capped end, status: unmatched}
- {item: Side contacts, quantity: 1, marking: Two unlabelled silver positions, status: unmatched}
- {item: Inner contacts, quantity: 1, marking: Two unlabelled silver positions, status: unmatched}
- {item: Shunt, quantity: 1, marking: Yellow, status: unmatched}
- {item: PIR assembly, quantity: 1, marking: White dome, status: unmatched}
- {item: Trimmers, quantity: 2, marking: Orange wheels, status: unmatched}
- {item: Controller, quantity: 1, marking: BISS0001 appears on package, status: unmatched}
- {item: Cylindrical capacitors, quantity: 4, marking: Black sleeves, status: unmatched}
- {item: Diode, quantity: 1, marking: Red glass body, status: unmatched}
- {item: Three-lead device, quantity: 1, marking: Near HW-416, status: unmatched}
- {item: Surface mount passives, marking: Various codes including 103, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Electronics up. Trimmers at top and host at bottom.
  numbering: Read across from left. Read selector from top.
  row_order: Host, selector, left pair and inner pair.
  placement: Estimated from blue PCB faces. Seller size unverified.
  mounting_note: Both webs about 0.4 mm. Verify before drilling.
  model_note: Ten positions only. No copper, lead drills or fitted parts.
  pinout_note: Local names only. Check wiring and link on the blue unit.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Host header
    location_only: true
    location_basis: Three insulator seats on bottom edge.
    pad1_mm: [13.9,21.9]
    pitch_mm: 2.67
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3]
    signals: [P1,P2,P3]
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Selector
    location_only: true
    location_basis: Three rear joints beside yellow link.
    pad1_mm: [30.8,1.4]
    pitch_mm: 2.65
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads: [1,2,3]
    signals: [S1,S2,S3]
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Side contacts
    location_only: true
    location_basis: Two centres inside left white outline.
    pad1_mm: [5.2,11.1]
    pitch_mm: 2.61
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2]
    signals: [A1,A2]
    label_edge: inline
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Inner contacts
    location_only: true
    location_basis: Two centres just inside the host.
    pad1_mm: [11.8,19.3]
    pitch_mm: 2.6
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2]
    signals: [B1,B2]
    label_edge: inline
  pin_descriptions:
    P1: Left host post. Check signal.
    P2: Centre host post. Check signal.
    P3: Right host post. Check signal.
    S1: Top selector post by L. Check mode.
    S2: Middle selector post. Check link.
    S3: Lower exposed post. Check mode.
    A1: Left of side pair. Function unknown.
    A2: Right of side pair. Function unknown.
    B1: Left of inner pair. Function unknown.
    B2: Right of inner pair. Function unknown.
  survey:
  - [Host, Verify all three pins]
  - [Selector, Check link setting]
  - [Auxiliary, Two unknown pairs]
  - [Model, 10 estimated positions]
study_geometry:
  contact_relief_mm: 0.04
  basis: Illustrative 0.7 mm markers raised 0.04 mm. No lens, component bodies, copper or lead drills.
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
| Host header · Three posts | unmatched |
| Selector · L beside capped end | unmatched |
| Side contacts · Two unlabelled silver positions | unmatched |
| Inner contacts · Two unlabelled silver positions | unmatched |
| Shunt · Yellow | unmatched |
| PIR assembly · White dome | unmatched |
| Trimmers · Orange wheels | unmatched |
| Controller · BISS0001 appears on package | unmatched |
| Cylindrical capacitors · Black sleeves | unmatched |
| Diode · Red glass body | unmatched |
| Three-lead device · Near HW-416 | unmatched |
| Surface mount passives · Various codes including 103 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
