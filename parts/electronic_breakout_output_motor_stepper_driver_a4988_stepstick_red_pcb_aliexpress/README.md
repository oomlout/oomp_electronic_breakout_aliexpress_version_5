<!-- oomp:readme:start -->
# A4988 StepStick stepper driver carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

A4988 Red option

Sixteen location markers. No bodies, copper, drills or sink.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/stepper/driver/a4988/stepstick/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005003985501966.html)

## Details

[oom.lt/9ce8b3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress) · BIP39 **ostrich easily test wall** · MD5-6 `9CE8B3`

PCB outline · 15.0 × 19.8 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: stepper
taxonomy_6: driver
taxonomy_7: a4988
taxonomy_8: stepstick
taxonomy_9: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 44
webpage_aliexpress: https://www.aliexpress.com/item/1005003985501966.html
part_number_aliexpress: '1005003985501966'
sources:
  listing: https://www.aliexpress.com/item/1005003985501966.html
title: A4988 StepStick stepper driver carrier
description: Red A4988 stepper motor driver carrier with two parallel eight-pin rows
  and separate heatsink.
variant: A4988 Red option
identity_evidence: Seller offers red and green variants; selected A4988 Red option
  shows red plug-in carriers and separate silver heatsinks.
listing_review:
  checked: '2026-12-22'
  item: '1005003985501966'
  store: Power Adapter Specialty Store
  selected_variant: A4988 Red
  source: Exact AliExpress listing in visible in-app browser and selected red option
    photographs.
  observations:
  - Selected offer is a five-piece pack with separate heatsinks.
  - Similar dual-row plug-in form to rank 041 TMC2209 V2.0, but component and pin
    compatibility remain unverified.
  conflicts: []
open_questions:
- Compare both eight-pin rows and pin functions against the existing breakout and
  confirm chip marking, dimensions, heatsink, pitch and current settings on a sample.
study_review:
  checked: '2026-12-27'
  option: A4988 Red
  cache: web_aliexpress/20261227T150551762650Z
  evidence:
  - Power Adapter Specialty Store 1005003985501966. Changed green default to A4988 Red. Seven gallery positions including repeated video cover and nine description panels. Linked PDF describes heat shrink tubing and is unrelated.
  - Gallery 1 and 2 show five red boards with separate sinks. Gallery 5 and 6 show before and after sink fitting. Gallery 7 and panel 5 show the underside with DIRECTION and GND at top. Rotate 180 degrees and reflect X once to align EN and VMOT at top on chip side.
  - Left row ENABLE MS1 MS2 MS3 RESET SLEEP STEP DIRECTION. Right VMOT GND 2B 2A 1A 1B VDD GND. MW or MH text near central vias unclear. No additional connector there.
  - Panel 6 shows HR4988 series marking despite A4988 title. Treat as mechanical comparison within red listing. Exclude green gallery 3 and 4 and panels 7 to 9.
  uncertainty: Assumed pitch and marker positions only. Edge margins comparable to reading uncertainty. Verify silicon, orientation, power and actual fit.
previous_study_review:
  checked: '2026-12-23'
  option: A4988 Red
  evidence:
  - Selected five-piece option shows red carrier boards with two fitted rows and separate
    silver heatsinks.
  - Seller describes A4988 step/direction motor control and an adjustable current-setting
    potentiometer, but selected photos and description do not map individual connector
    positions or provide carrier dimensions.
  - TMC2209 V2.0 has a similar dual-row form but a different listing and device; its
    pinout cannot be transferred without evidence.
  blocker: Obtain straight-on selected-board front and reverse images, verify both
    eight-pin rows and all functions, measure bare board, fitted pad centers and clearances,
    and confirm driver marking and heatsink fit.
recovery_attempts:
  - checked: '2026-12-23'
    option: A4988 Red
    images: 'Exact configured listing selected red pack and expanded description photographs and text.'
    observations: 'The five red boards have fitted rows and the silver heatsinks are separate. The seller gives operating features but no explicit row pitch, row spacing or bare PCB size; the oblique images do not show an unambiguous full pin legend.'
    limits: 'The shape of the insulators and similarity to another stepper carrier do not establish metric pitch, board edges or signal mapping for this exact board.'
    needed: 'Measured bare red carrier, both row centres and pitch, legible physical pin legends and heatsink clearance.'
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005003985501966.html
  option: A4988 Red
  question: Can a straight-on view check the two red carrier rows, board proportions and trimmer end?
  sources:
  - url: https://www.nznelectronics.co.nz/products/a4988-stepper-motor-driver-module-with-heatsink-2a-bipolar-microstepping-stepstick-3d-printer-cnc-compatible-red
    image: https://www.nznelectronics.co.nz/cdn/shop/files/A4988-DRV-HS-top.png?v=1793252885&width=600
    status: matched
    match: >-
      Physical interface only. Red board with two soldered eight-way headers, trimmer
      between DIR and GND, large capacitor at VMOT, paired R100 positions by motor
      outputs and matching sixteen rear legends. NZ top shows SA4988. NZ rear has
      four central vias versus nine on the seller rear. Not an identical circuit revision.
    finding: >-
      Live dimension panel arrows indicate 15.2 x 20.5 mm, height with pins about
      11.5 mm and loose sink 9 x 9.5 x 5 mm. Older indexed caption differs on width.
      Top photo and dimension panel use the same artwork. Thumbnail archived in
      web_aliexpress/20261227_supplementary/A4988-DRV-HS-top.png at 144 by 144.
    use: Provisional row reference only, cross-checked at every solder joint on panel 6. Do not transfer dimensions, heatsink or silicon.
  - url: https://pi-electronic.com/products/a4988-stepper-motor-driver-module-red
    status: candidate
    match: Red StepStick form, two rows of eight. Exact revision uncertain.
    finding: Lists 2.54 mm and 15.2 x 20.3 mm.
    use: Pitch hypothesis only. Not a measurement of this option.
  - url: https://hobbyrobotics.am/en/products/a4988-stepper-motor-driver/
    status: conflict
    match: Green carrier in photo despite HR4988 title. Two eight-way rows.
    finding: Claims 15 x 20 mm and similar legends.
    use: Exclude geometry and ratings.
  - url: https://www.pololu.com/product/1182
    status: conflict
    match: Green PCB with loose header rather than selected red assembly.
    finding: 0.1 inch pitch on original carrier.
    use: No size or package transfer.
  - url: https://www.avmarket.eu/moduly-do-maszyn-cnc-drukarek-3d/3785-modul-driver-silnika-krokowego-hr4988-a4988-czerwony-5903772301267.html
    status: candidate
    match: Red HR4988 search lead only. No usable page.
    finding: Could not confirm either face.
    use: None.
  next_check: Measure red board pitch, offset and row separation on a sample. Check actual chip, sense parts and sink.
geometry_evidence:
  reference: >-
    NZ top photo displayed in the 655 by 720 browser crop with EN at top left.
    At seven assumed 2.54 mm steps in 363 px, 306 by 404 px implies 14.99 by 19.79 mm.
    Other row also spans 363 px. Row separation about 264 px or 12.9 mm.
    Archived 144 px copy has about 104 px between first and last joints, and
    88 by 116 px outline. These observations are not independent.
  transfer: >-
    Panel 6 in original 1000 by 1000 coordinates. Map four bare edge fits onto
    unrounded provisional rectangle. Reserve all sixteen observed joints. Limit
    0.50 mm from +/-4 px at 0.049 mm/px plus +/-3 px near 0.08 mm/px and edge
    reading. Largest difference about 0.48 mm at EN. Upper left solder centre
    projected at [1.38,0.82], lower left [1.26,18.67], upper right [14.01,0.92],
    lower right [14.09,18.80]. Use rounded primary row positions, not reference board offsets.
    No sample or tolerance data. The 1.91 mm horizontal reading error exceeds
    the edge distance on both rows. The 2.02 mm vertical error also exceeds
    the end margins at positions 1 and 8 on each side. Verify all sixteen centres.
  check: >-
    Independent of the bare edge fit, map four end joints in panel 6 to the
    assumed 17.78 by 12.91 mm header rectangle. Projected intermediate centres
    deviate under 0.2 mm. Approximate outer corners in local clockwise order
    [[344,644],[211,514],[409,347],[546,470]] give widths around 15.16 and 14.89 mm,
    sides 19.6 to 20.0 mm. Shares assumed grid. No fit claim.
  limits: >-
    Thickness 1.6 mm and square corners illustrative. Check material, radius,
    laminate edge, drills, pin length, socket clearance, heat flow and all component heights.
    No confirmed mounting holes. Do not use thermal vias as mechanical holes.
breakout_pcb_width: 15.0
breakout_pcb_height: 19.8
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, trimmer down. Millimetres from upper left, +X right and +Y down.
electronics:
  function: Step and direction carrier for a bipolar stepper motor.
  placement_assumption: Trimmer at bottom. Large capacitor at upper right. Pins behind.
  matching_notes: >-
    Local straight eight-position symbol, machine solder pads at 0 to 17.78 mm and
    upright model support testing 2.54 mm spacing. Neither 1.7 mm pads nor 1 mm
    drills verified. Long post version possible. Elbow versions disagree with photos.
  unknowns: Confirm actual silicon and pin functions, current limit, sense values, ground continuity, supply ranges and cooling.
components:
- {item: Control strip, quantity: 1, marking: EN through DIR, status: unmatched}
- {item: Motor strip, quantity: 1, marking: VMOT through GND, status: unmatched}
- {item: Driver, quantity: 1, marking: A4988 claim and HR4988 variant photo, status: unmatched}
- {item: Trimmer, quantity: 1, marking: Between DIR and GND, status: unmatched}
- {item: Passives, marking: Paired R100 and large capacitor, status: unmatched}
- {item: Heatsink, quantity: 1, marking: Separate silver fins, status: unmatched}
- {item: Grid comparison, marking: Pitch candidate only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin}
interface:
  kind: mixed
  mask: Red
  guide_layout: indexed_rows
  key_columns: 1
  orientation: Chip face. Trimmer down, large capacitor upper right.
  numbering: Down the left side from EN, then down the right from VMOT.
  placement: Solder joints above rear strips.
  row_order: J1 control and J2 motor side.
  mounting_note: No mounting holes identified. Check socket clearance.
  model_note: Sixteen location markers. No bodies, copper, drills or sink.
  pinout_note: Verify chip and current setting. Pin locations only.
  survey:
  - [Left, EN down to DIR.]
  - [Right, VMOT down to GND.]
  - [Heatsink, Separate in red pack.]
  - [Check, Driver marking and pitch.]
  pin_names: {GM: GND, GL: GND, M2B: 2B, M2A: 2A, M1A: 1A, M1B: 1B}
  pin_descriptions:
    EN: Enable input.
    MS1: Step mode bit 1.
    MS2: Step mode bit 2.
    MS3: Step mode bit 3.
    RST: Reset input.
    SLP: Sleep input.
    STEP: Step pulse input.
    DIR: Direction input.
    VMOT: Motor supply.
    GM: Ground by VMOT.
    M2B: Coil 2 end B.
    M2A: Coil 2 end A.
    M1A: Coil 1 end A.
    M1B: Coil 1 end B.
    VDD: Logic supply.
    GL: Ground by VDD.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_8, inventory_item: Control strip, location_only: true, location_basis: Eight control joints with unknown copper., pad1_mm: [1.3,0.95], pitch_mm: 2.54, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4,5,6,7,8], signals: [EN,MS1,MS2,MS3,RST,SLP,STEP,DIR]}
  - {ref: J2, family: contact_row, id: study_contact_row_8, inventory_item: Motor strip, location_only: true, location_basis: Eight supply and coil joints with unknown drills., pad1_mm: [14.1,0.95], pitch_mm: 2.54, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4,5,6,7,8], signals: [VMOT,GM,M2B,M2A,M1A,M1B,VDD,GL]}
study_geometry:
  basis: Thin 1.2 mm illustrative markers over the chip face. Relief for display only.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    pitch_mm: 2.54
    basis: Both eight-way strips fitted. Check every joint in seller panel 6 against the straight reference.
    limits: Red StepStick physical interface only. Different IC and thermal vias. Check pitch on sample. A 2 mm grid scales lengths by 2/2.54.
  views:
  - image: NZ Electronics A4988-DRV-HS top, browser crop 655 by 720
    option: A4988 Red
    face: front
    source: Straight comparison view. Trimmer below and EN upper left. Top left of browser is origin. Archive thumbnail at 144 px separately.
    error_px: 4
    straight_on: true
    bounds_px: [209,236,515,640]
    axis: y
    pitch_points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]
    points_px:
      J1.1: [228, 256]
      J1.2: [229, 307]
      J1.3: [229, 359]
      J1.4: [228, 410]
      J1.5: [228, 462]
      J1.6: [228, 514]
      J1.7: [229, 566]
      J1.8: [228, 619]
      J2.1: [491, 256]
      J2.2: [491, 308]
      J2.3: [492, 359]
      J2.4: [492, 411]
      J2.5: [492, 462]
      J2.6: [492, 515]
      J2.7: [493, 566]
      J2.8: [493, 619]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]}
      J2: {axis: y, points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8]}
  - image: Power Adapter Specialty Store description panel 6, 1000 square
    option: A4988 Red
    face: front
    source: Trimmer at upper right in raw pixels. EN at lower corner. Use bare edge intersections, not header tips.
    error_px: 3
    edge_samples_px:
      top: [[329,627],[302,602],[268,567],[224,528]]
      right: [[234,493],[274,460],[325,416],[377,373],[389,363]]
      bottom: [[425,362],[453,386],[488,419],[523,451],[531,459]]
      left: [[523,492],[482,526],[430,572],[377,617],[365,627]]
    paired_bounds:
      image: NZ Electronics A4988-DRV-HS top, browser crop 655 by 720
      same_face: true
      checks: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8]
      max_error_mm: 0.50
    points_px:
      J1.1: [342, 624]
      J1.2: [369, 601]
      J1.3: [395, 580]
      J1.4: [421, 559]
      J1.5: [445, 537]
      J1.6: [473, 514]
      J1.7: [498, 492]
      J1.8: [523, 471]
      J2.1: [228, 514]
      J2.2: [254, 492]
      J2.3: [281, 470]
      J2.4: [305, 448]
      J2.5: [329, 426]
      J2.6: [356, 405]
      J2.7: [380, 383]
      J2.8: [407, 362]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8]}
      J2: {axis: y, points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8]}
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
| Control strip · EN through DIR | unmatched |
| Motor strip · VMOT through GND | unmatched |
| Driver · A4988 claim and HR4988 variant photo | unmatched |
| Trimmer · Between DIR and GND | unmatched |
| Passives · Paired R100 and large capacitor | unmatched |
| Heatsink · Separate silver fins | unmatched |
| [Grid comparison · Pitch candidate only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
