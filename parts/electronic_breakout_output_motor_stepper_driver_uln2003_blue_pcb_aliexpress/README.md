<!-- oomp:readme:start -->
# ULN2003 stepper motor driver board

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue driver board shown in 1set with 5 V 28BYJ-48 motor

23 estimated positions only. No copper, lead drills or fitted bodies.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/stepper/driver/uln2003/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008557661871.html)

## Details

[oom.lt/68062c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress) · BIP39 **gym cousin copper main** · MD5-6 `68062C`

PCB outline · 20 × 40 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: stepper
taxonomy_6: driver
taxonomy_7: uln2003
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 13
webpage_aliexpress: https://www.aliexpress.com/item/1005008557661871.html
part_number_aliexpress: '1005008557661871'
sources:
  listing: https://www.aliexpress.com/item/1005008557661871.html
  manual: https://ae-pic-a1.aliexpress-media.com/kf/S85f1a9277d4949ee9a08a499562f04dfb.pdf
  manual_status: Two-page generic integrated circuit notice. Blank model field. No PCB measurements or connector assignments.
title: ULN2003 stepper motor driver board
description: ULN2003 driver PCB supplied in a 28BYJ-48 stepper motor kit; the motor
  is a separate item.
variant: Blue driver board shown in 1set with 5 V 28BYJ-48 motor
identity_evidence: Selected 1set image shows a rectangular blue driver board with
  white motor connector, input header, LEDs and 16-pin IC next to the motor.
breakout_pcb_width: 20
breakout_pcb_height: 40
geometry_evidence:
  note: Seller description illustration marks the driver board 20 mm across the input
    header and 40 mm along its length. Confirm the bare board and connector overhangs
    on the actual item.
  orientation: Component side up, white P3 socket end at top, IN1 to IN7 left to right along bottom. Right side power row runs from capped pair down to VCC then GND. Same socket edge at top in rear view, mirror X once.
  registration: >-
    Gallery 5 shows all four bare corners. Gallery 4 has a hidden upper left corner.
    Use the left via near R2 in the front view (right of the pair on the reverse) as a fourth
    control with three visible front corners. Hold out the other via near R3 on both faces.
    The raw reverse prediction is (6.74,11.36) mm against (6.77,11.35) mm observed.
    A 0.65 mm registration allowance covers roughly four pixels on each face at about 0.08 mm/px.
    The residual checks alignment locally. It cannot validate seller scale or the hidden corner.
    Rear reading allowance about 0.93 mm excludes systematic error, lens distortion and uncertainty
    propagated through the front controls. Never use this for drilling.
  contacts: >-
    Four distinct rear fillet groups with 7, 7, 5 and 4 joints. Read the weighted centre of each solder base,
    excluding protruding tips. P3 has five joints between the end bank and paired vias. The side row
    corresponds to two linked posts and two exposed supply posts. No assertion about socket mating order,
    termination, link function or common nets. Use observed mean intervals for each row.
  limits: >-
    Estimates for a position drawing only. Unknown lens and seller tolerances. Check all centres, bores, body
    clearances and board size on a sample. Square corners and 1.6 mm thickness are illustrative. Material unknown.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, top-left origin in mm, X right and Y down. Bore offsets would use centre origin and Y up.
photo_metrology:
  views:
  - image: Gallery 5, reverse, 800 x 800 px
    source: Description panel 2 shows 20 x 40 mm along PCB edges. Two shared vias by P3 in gallery 4 and 5.
    option: 'Color: 1set'
    face: rear
    error_px: 4
    plane:
      px: &rear [[533,153],[752,353],[285,717],[60,490]]
      mm: [[0,0],[20,0],[20,40],[0,40]]
      transfer_px: [520,357]
      check_px: [480,312]
      max_error_mm: 0.65
      paired_front:
        image: Gallery 4, component side, 894 x 894 px
        option: 'Color: 1set'
        reflect: x
        replaced_corner: 0
        controls_px: [[547,386],[830,381],[344,841],[69,600]]
        check_px: [606,429]
        error_px: 4
    bounds_px: *rear
    points_px:
      J1.1: [279,679]
      J1.2: [250,650]
      J1.3: [220,619]
      J1.4: [192,591]
      J1.5: [163,562]
      J1.6: [135,534]
      J1.7: [107,506]
      J2.1: [712,343]
      J2.2: [683,318]
      J2.3: [655,291]
      J2.4: [628,266]
      J2.5: [598,240]
      J2.6: [571,215]
      J2.7: [544,190]
      J3.1: [609,380]
      J3.2: [581,353]
      J3.3: [553,327]
      J3.4: [525,300]
      J3.5: [497,274]
      J4.1: [285,390]
      J4.2: [254,411]
      J4.3: [223,434]
      J4.4: [192,457]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7]}
      J2: {axis: x, points: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6,J2.7]}
      J3: {axis: x, points: [J3.1,J3.2,J3.3,J3.4,J3.5]}
      J4: {axis: y, points: [J4.1,J4.2,J4.3,J4.4]}
listing_review:
  checked: '2026-12-22'
  item: '1005008557661871'
  store: Realpoy Electronic Components Wholesale Store
  selected_variant: 'Color: 1set'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Selected kit image shows a blue driver board and separate motor; only the driver
    PCB is registered here.
  - Board gallery and description illustration show a white motor socket, LEDs, a
    16-pin IC and a header labelled IN1 through IN7; no mounting holes are apparent
    in those views.
  - Seller description illustration labels the driver PCB 20 x 40 mm and names ULN2003;
    a user manual PDF is linked on the item page but has not been reviewed.
  conflicts: []
open_questions:
- Confirm the supplied driver revision, actual connector and header pinout, mounting
  provisions and board dimensions.
- Verify the ULN2003 marking, jumper function and motor connection on a physical board.
earlier_study_review:
  checked: '2026-12-23'
  option: 'Color: 1set'
  evidence:
  - The selected image includes a separate 28BYJ-48 motor and a blue rectangular driver. Seller description diagram labels the board 20 by 40 mm; this is a claim requiring measurement.
  - The component face shows seven contacts marked IN1 through IN7, a separate seven-pin row beside the white five-position motor socket, and an adjacent covered link with GND and VCC text nearby. Four indicators and a 16-lead driver package are visible.
  - The reverse shows rows of solder joints, but the photo does not unambiguously identify every motor socket and covered-link contact location or their functions. Do not assume two rows share nets from appearance.
  - The item-linked two-page PDF was downloaded and read. It is a generic component notice with an empty model field and no board pinout, dimensions or jumper diagram.
  uncertainty: Obtain an unobstructed straight-on view of both PCB faces, motor socket contacts and the link with its cap removed. Determine each contact centre and function, row pitch, mating connector geometry and PCB outline on the selected board.

recovery_attempts:
- checked: '2026-12-23'
  option: '1set'
  images: 'Selected kit; gallery 2-5 component and reverse; expanded description driver dimension artwork.'
  observations: 'Blue rectangular board has a seven-contact IN1 to IN7 edge row, another seven-position row beside a white motor socket, and a covered link. Rear shows separate rows of joints; motor is separate.'
  limits: 'Rear photograph is oblique; overlapping solder groups cannot be confidently assigned to the socket and link, and covered link centres are not individually visible. The 20 x 40 mm artwork does not provide an independently checked perspective fit or pin geometry.'
  needed: 'Straight-on scaled front and reverse views with link cap removed, establishing each socket and header tail group and bare outline.'
study_review:
  checked: '2026-12-26'
  option: 'Color: 1set'
  evidence:
  - Realpoy Electronic Components Wholesale Store. Selected 1set instead of ULN2003 Board, rechecked after reload. Gallery 1 and 7 show the kit. The motor in 2 and 8 is separate.
  - Gallery 3 and 6 show the opposite angle. Gallery 4 and seller panel 2 show ULN2003A, IN1 through IN7, D1 to D4, R1 to R4, P3, GND and VCC. Resistors appear marked 102. The rear in 5 shows all 23 tails.
  - Four positions run along the power edge. The cap spans the pair nearest P3. Only the exposed pair has clear power legends. The opposite seven-way row has a partly visible G near one end. Keep local aliases for the whole row.
  - Seller panel 2 labels the driver dimensions. The specifications instead contain Step Down Module and Voltage Regulator, inconsistent with the pictured driver. Image panels inspected on screen. Local capture lacks those two panels.
  uncertainty: Confirm header and socket mapping, voltage, chip, link state and function, clearances and dimensions on a sample. No electrical test.
electronics:
  function: ULN2003 stepper driver for a separate motor as described by seller.
  placement_assumption: Component face with socket above the input row.
  matching_notes: >-
    Local electronic_connector_header_2_54_mm_pitch_through_hole_7_pin,
    electronic_connector_header_2_54_mm_pitch_through_hole_4_pin and
    electronic_connector_jst_xh_2_5_mm_pitch_through_hole_5_pin_jst_b5b_xh_a
    have symbols, machine solder footprints and models. The measured photo intervals cannot establish
    nominal pitch, housing family, mating order, drill sizes or copper. No candidate fitted.
  unknowns: Confirm jumper function, power polarity, lead order and driver ratings before connection.
components:
- {item: Input header, quantity: 1, marking: IN1 to IN7, status: unmatched}
- {item: End header, quantity: 1, marking: Seven posts beside P3, status: unmatched}
- {item: Motor socket, quantity: 1, marking: P3 white five-way, status: unmatched}
- {item: Power and link header, quantity: 1, marking: Four posts with GND VCC, status: unmatched}
- {item: Removable shunt, quantity: 1, marking: Black cap, status: unmatched}
- {item: Driver IC, quantity: 1, marking: ULN2003A appears on 16-lead package, status: unmatched}
- {item: Indicators, quantity: 4, marking: D1 to D4, status: unmatched}
- {item: Resistors, quantity: 4, marking: R1 to R4 appear 102, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up. P3 at top and inputs at bottom.
  numbering: Horizontal rows left to right. Side row top to bottom.
  row_order: Bottom input, top header, motor socket tails, right power and link row.
  placement: Rear solder centres projected to seller outline and mirrored once.
  mounting_note: No mounting holes visible. Small plated vias excluded.
  model_note: 23 estimated positions only. No copper, lead drills or fitted bodies.
  pinout_note: Positions only. Verify socket order, supply and jumper before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_7
    inventory_item: Input header
    location_only: true
    location_basis: Bottom seven rear joints aligned to front IN1 to IN7.
    pad1_mm: [2.1,38.6]
    pitch_mm: 2.55
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6,7]
    signals: [IN1,IN2,IN3,IN4,IN5,IN6,IN7]
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_7
    inventory_item: End header
    location_only: true
    location_basis: Seven rear joints along edge beyond P3.
    pad1_mm: [2.2,1.5]
    pitch_mm: 2.54
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6,7]
    signals: [E1,E2,E3,E4,E5,E6,E7]
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_5
    inventory_item: Motor socket
    location_only: true
    location_basis: Five rear joints inboard of end header. Board tails only.
    pad1_mm: [4.4,8.5]
    pitch_mm: 2.56
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads: [1,2,3,4,5]
    signals: [M1,M2,M3,M4,M5]
    label_edge: inline
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Power and link header
    location_only: true
    location_basis: Four side joints matched to cap and two exposed posts.
    pad1_mm: [16.7,24.8]
    pitch_mm: 2.54
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads: [1,2,3,4]
    signals: [L1,L2,VCC,GND]
  pin_descriptions:
    IN1: Input 1 marking. Verify routing.
    IN2: Input 2 marking. Verify routing.
    IN3: Input 3 marking. Verify routing.
    IN4: Input 4 marking. Verify routing.
    IN5: Input 5 marking. Verify routing.
    IN6: Input 6 marking. Verify routing.
    IN7: Input 7 marking. Verify routing.
    E1: End header position 1. Function unknown.
    E2: End header position 2. Function unknown.
    E3: End header position 3. Function unknown.
    E4: End header position 4. Function unknown.
    E5: End header position 5. Function unknown.
    E6: End header position 6. Function unknown.
    E7: End header position 7. Function unknown.
    M1: P3 tail 1. Verify motor lead order.
    M2: P3 tail 2. Verify motor lead order.
    M3: P3 tail 3. Verify motor lead order.
    M4: P3 tail 4. Verify motor lead order.
    M5: P3 tail 5. Verify motor lead order.
    L1: Upper link post. Function unknown.
    L2: Lower link post. Function unknown.
    VCC: Supply marking. Verify voltage.
    GND: Ground marking. Verify continuity.
  survey:
  - [Input, IN1 to IN7]
  - [Motor, P3 tails only]
  - [Shunt, Verify link and supply]
  - [Model, 23 estimated positions]
study_geometry:
  contact_relief_mm: 0.04
  basis: Illustrative 0.7 mm markers with 0.04 mm relief. No bodies or lead holes.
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
| Input header · IN1 to IN7 | unmatched |
| End header · Seven posts beside P3 | unmatched |
| Motor socket · P3 white five-way | unmatched |
| Power and link header · Four posts with GND VCC | unmatched |
| Removable shunt · Black cap | unmatched |
| Driver IC · ULN2003A appears on 16-lead package | unmatched |
| Indicators · D1 to D4 | unmatched |
| Resistors · R1 to R4 appear 102 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
