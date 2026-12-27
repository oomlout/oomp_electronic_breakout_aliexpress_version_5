<!-- oomp:readme:start -->
# XY-MOS V921 MOSFET trigger switch

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs MOSFET Trigger

Terminal blocks omitted. Approximate switch bodies.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/switch/mosfet/pwm_trigger/xy_mos_v921/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009684335384.html)

## Details

[oom.lt/96e92f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_switch_mosfet_pwm_trigger_xy_mos_v921_blue_pcb_aliexpress) · BIP39 **notice enact security situate** · MD5-6 `96E92F`

PCB outline · 17 × 34 mm<br>
[Part folder](./) · `electronic_breakout_output_switch_mosfet_pwm_trigger_xy_mos_v921_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: switch
taxonomy_5: mosfet
taxonomy_6: pwm_trigger
taxonomy_7: xy_mos_v921
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 78
webpage_aliexpress: https://www.aliexpress.com/item/1005009684335384.html
part_number_aliexpress: '1005009684335384'
sources:
  listing: https://www.aliexpress.com/item/1005009684335384.html
title: XY-MOS V921 MOSFET trigger switch
description: Blue MOSFET PWM switch with four power positions and two control patterns. Verify fitted
  terminals.
variant: 1pcs MOSFET Trigger
identity_evidence: Both legible reverse images show XY-MOS V921, with two power pairs, four small
  control sites and two large control holes.
listing_review:
  checked: '2026-12-27'
  item: '1005009684335384'
  store: Jujiasheng Electronics Co., Ltd. Store
  selected_variant: 1pcs MOSFET Trigger
  source: Visible AliExpress item and selected option.
  observations:
  - Selected image shows two terminal blocks. Rear clearly reads V921 with four soldered power contacts.
  conflicts:
  - Earlier report of open output holes. Verify delivered terminal population.
  - Manual lacks revision and disagrees with seller dimensions.
open_questions:
- Verify MOSFET markings, switching topology, terminal labels and polarity, thermal limits, dimensions
  and mounting-hole positions.
recovery_attempts:
- checked: '2026-12-23'
  option: 1pcs MOSFET Trigger
  images: Exact configured listing selected image, rear artwork, wiring diagram and selected-option
    buyer review.
  observations: Selected image and wiring diagram depict two two-position fitted blocks, labelled
    DC+ DC- and OUT+ OUT-. Rear artwork marks XY-MOS V2.1 and distinct input/output positions plus
    control pads. A buyer of the same option reports output solder holes instead of a screw interface;
    another listing depiction has that alternate construction.
  limits: The actual delivered terminal construction is therefore unresolved and no verified dimensions
    calibrate all four power positions and control pads. No fitted-block model can be selected confidently.
  needed: A physical selected-option specimen or seller-confirmed assembly, measured board and all
    input/output/control contact centres and terminal construction.
- checked: '2026-12-27'
  option: 1pcs MOSFET Trigger
  images: Gallery 1 to 9 and all twelve expanded panels. Manual rendered as image.
  observations: Selected image 7 shows two blocks. Rear clearly marked XY-MOS V921 in 2, 3 and 6.
    This corrects the earlier V2.1 reading. No V2.1 equivalence established.
  limits: Registration calls for V2.1. Neither the pack title nor the generic manual identifies it.
    Two-block V921 geometry cannot be transferred on the basis of product family alone.
  needed: Identify the delivered revision and confirm whether the target is the pictured V921 with
    two blocks or a separate V2.1.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005009684335384.html
  option: 1pcs MOSFET Trigger
  question: Does XY-MOS evidence establish V2.1 and calibrated terminal spacing?
  sources:
  - url: https://tipa.eu/en-en/products/power-switch-mosfet-pwm-15a-400w-xymos-module
    status: candidate
    match: XY-MOS family. Exact revision unconfirmed.
    finding: 34 x 17 x 12 mm and 5.08 mm terminal spacing.
    use: Plausibility only. No revision transfer.
  - url: https://forum.fritzing.org/t/xy-mos-d4184-dual-mosfet/12920
    status: conflict
    match: Dual FET family and two control patterns. Multiple revisions discussed.
    finding: Separate photo and SVG patterns differ on terminals despite agreeing on header spacing.
    use: Reject copied footprint. No proof of V2.1 equivalence.
  comparison:
    image: Gallery 6 rear 862 x 862, XY-MOS V921. Control end down. No reflection applied.
    corners_px:
    - - 705
      - 121
    - - 836
      - 377
    - - 69
      - 679
    - - 20
      - 405
    error_px: 4
    vin_out_px:
    - - 667
      - 201
    - - 560
      - 245
    - - 738
      - 351
    - - 622
      - 397
    labels: VIN+ VIN- OUT+ OUT-. GND by square and TRIG/PWM by other end. No continuity assigned.
    control_px:
    - - 111
      - 445
    - - 119
      - 485
    - - 128
      - 527
    - - 138
      - 569
    - - 64
      - 487
    - - 79
      - 570
    bores_px:
    - - 56
      - 418
    - - 99
      - 642
    projection: On hypothetical 17 by 34 rectangle, input and output intervals 5.02 and 5.08, four-way
      span 7.76, control pair 5.14 mm. On 18 by 35 they are 5.17, 5.23, 8.22 and 5.44 respectively.
      First agrees better with candidate 5.08 and three 2.54 intervals. No 5.08 two-pole OOMP candidate
      found locally. Neither scale identifies revision, PCB bounds or fitted terminals. Do not promote
      to CAD.
  next_check: Check both faces, bore sizes, output hardware and revision on the actual 1pcs board.
registration_history:
- title: XY-MOS V2.1 MOSFET trigger switch
  description: Blue MOSFET PWM switch board with two two-position screw terminal blocks.
  variant: 1pcs MOSFET Trigger, XY-MOS V2.1 blue PCB
  identity_evidence: Seller identifies MOSFET trigger module; reverse photo is marked XY-MOS V2.1
    and selected option shows two pairs of screw terminals.
  listing_review:
    checked: '2026-12-22'
    item: '1005009684335384'
    store: Jujiasheng Electronics Co., Ltd. Store
    selected_variant: 1pcs MOSFET Trigger
    source: Exact AliExpress listing in visible in-app browser and selected option images.
    observations:
    - Input and output screw terminal blocks are adjacent at one end; trigger and ground pads are
      at the other.
    - Seller advertises 15 A and 400 W; these ratings and thermal conditions are unverified.
    - 'The selected 1pcs option has conflicting listing photos: one depicts one screw terminal and
      output solder holes; another depicts two fitted screw terminals. A buyer reports solder holes
      at the output.'
    - Seller claims 5–36 V operation and 15 A / 400 W; these ratings and the physical contact mapping
      remain unverified.
    conflicts: []
  sources:
    listing: https://www.aliexpress.com/item/1005009684335384.html
  webpage_aliexpress: https://www.aliexpress.com/item/1005009684335384.html
  part_number_aliexpress: '1005009684335384'
  study_review:
    checked: '2026-12-27'
    option: 1pcs MOSFET Trigger
    manual: https://ae-pic-a1.aliexpress-media.com/kf/Sb3d431beba8e44b8874f898469119726u.pdf
    evidence: Jujiasheng Electronics Co., Ltd. Store item 1005009684335384. Actively selected 1pcs.
      Gallery 1 video cover repeats still 2, gallery 3 angled pair, 4 wiring, 5 front and 6 rear.
      Gallery 7 selected, 8 and 9 larger packs. Current fronts consistently depict two fitted blocks.
      No current single-block seller photo found. Earlier delivery concern retained. All readable
      reverses say XY-MOS V921, not V2.1. Specifications JUJIASHENG SMD Module. Description 1 repeats
      paired image, 2 states 34 x 17 x 12 mm assembly, 3 repeats wiring, 4 gives PWM and applications,
      5 to 7 repeat front, reverse and pair. 8 to 12 store and handling panels. Generic one-page
      manual shows 18 x 35 mm with one block obscured and no revision. Conflicting dimensions.
    uncertainty: No build. Confirm registration, supplied variant, all bores and screw terminal population.
      Voltage, current, thermal and PWM claims untested.
  id: electronic_breakout_output_switch_mosfet_pwm_trigger_xy_mos_v2_1_blue_pcb_aliexpress
  changed: '2026-12-27'
  reason: Rechecked exact one-piece selection. V2.1 was a misreading of the rear silkscreen.
  comparison: Both legible reverse images show XY-MOS V921, with two power pairs, four small control
    sites and two large control holes.
study_review:
  checked: '2026-12-27'
  option: 1pcs MOSFET Trigger
  manual: https://ae-pic-a1.aliexpress-media.com/kf/Sb3d431beba8e44b8874f898469119726u.pdf
  evidence:
  - Jujiasheng Electronics Co., Ltd. Store 1005009684335384. One-piece option. Front and reverse show V921 and four power posts. Rechecked the active option. See the archived review for the full panel list.
  - Selected picture shows two terminals. Earlier buyer report of missing output block retained. Represent the solder sites only. JUJIASHENG SMD Module. Seller ratings untested.
  uncertainty: Confirm delivered PCB revision, output hardware, bore clearance, control nets, terminal orientation and electrical limits on a sample.
breakout_pcb_width: 17
breakout_pcb_height: 34
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-7.18,-15.39],[6.73,-15.39]]
hole_diameter_mm: 2.4
coordinate_system: FETs facing up. Terminal end at top. Millimetres right and down from upper left. Bores right and up from centre.
geometry_evidence:
  scale: >-
    Use assembly width and length from description 2 as an estimated PCB
    outline. See supplementary comparison for the 18 by 35 mm manual
    alternative and pitch checks. Prefer 17 by 34 mm from the selected
    listing because both intervals near 5.08 and control row near 2.54
    agree better. Assume 1.6 thickness and square corners. Material and
    tolerances unknown.
  check: >-
    Gallery 1 rear 816 by 862, duplicated in still 2. Corners [455,151]
    [701,151] [720,641] [465,642]. Before reflection, square control
    [538,583] at 4.96 by 30.06. Allow 0.65 mm for two readings within
    4 pixels. Gallery 6 residual 0.144 mm. Other points [516,194]
    [517,266] [658,194] [661,265] [577,583] [615,583] [654,583]
    [558,621] [635,621] [495,618] [697,618]. All twelve positions
    within 0.29 mm. Reflect X once for front. Do not reflect signs.
  bores: >-
    Rear gallery 6 x36 to 79 at y418 and x75 to 124 at y642 give
    2.32 and 2.37 mm. Gallery 1 x475 to 514 and x678 to 716 at y618
    imply 2.60 and 2.54. Use 2.4 estimate. Minimum web about 0.12 mm,
    below photo uncertainty. Check both edges before mounting.
  clearance: >-
    Reserve top 12 mm for possible paired screw blocks. Verify wire
    entry direction, screwdriver clearance and height. Rear VIN at left
    projects to front right. TRIG/PWM and GND legends are group hints,
    no continuity assumed between the four small and two large sites.
photo_metrology:
  views:
  - image: Gallery 6 V921 reverse 862 square
    option: 1pcs MOSFET Trigger
    face: rear
    error_px: 4
    source: Description panel 2 with rear gallery 1 square control pad as check. Reflect X.
    plane:
      px: [[705,121],[836,377],[69,679],[20,405]]
      mm: [[0,0],[17,0],[17,34],[0,34]]
      check_px: [111,445]
      check_mm: [4.96,30.06]
      max_error_mm: 0.65
    bounds_px: [[705,121],[836,377],[69,679],[20,405]]
    points_px:
      H1: [99,642]
      H2: [56,418]
      J1.1: [738,351]
      J1.2: [622,397]
      J2.1: [667,201]
      J2.2: [560,245]
      J3.1: [138,569]
      J3.2: [128,527]
      J3.3: [119,485]
      J3.4: [111,445]
      J4.1: [79,570]
      J4.2: [64,487]
    rows:
      J1: {axis: y, points: [J1.1,J1.2]}
      J2: {axis: y, points: [J2.1,J2.2]}
      J3: {axis: x, points: [J3.1,J3.2,J3.3,J3.4]}
      J4: {axis: x, points: [J4.1,J4.2]}
electronics:
  function: Dual MOSFET trigger switch.
  placement_assumption: Power connections at top. LED near control pads.
  matching_notes: No confirmed local terminal match. Control pattern is unpopulated.
  unknowns: Verify device markings, control circuit, ratings and channel topology.
components:
- {item: Output sites, quantity: 2, status: unmatched, marking: OUT pair}
- {item: Supply sites, quantity: 2, status: unmatched, marking: VIN pair}
- {item: Small holes, quantity: 4, status: unmatched, marking: Control row}
- {item: Large holes, quantity: 2, status: unmatched, marking: Control pair}
- {item: Switch devices, quantity: 2, status: unmatched, marking: Check markings}
- {item: Terminal blocks, status: unmatched, marking: Check fitted count}
- {item: Other devices, status: unmatched, marking: LED and passives}
interface:
  kind: mixed
  mask: Blue
  orientation: FETs up. Terminal end at top. Output at left.
  numbering: Power pairs top down then each control row left to right.
  row_order: Output then input. C4 is square on reverse.
  placement: Reverse marks reflected once onto front.
  mounting_note: Very thin webs. Verify bore sizes and centres.
  land_location_note: Only joint positions. Confirm fitted terminals.
  model_note: Terminal blocks omitted. Approximate switch bodies.
  pinout_note: Check terminal fit and control nets on a sample.
  pin_descriptions:
    OUT+: Output positive marking.
    OUT-: Output negative marking.
    VIN+: Input positive marking.
    VIN-: Input negative marking.
    C1: Small hole at trigger end.
    C2: Inner control position.
    C3: Inner control position.
    C4: Square pad by GND.
    P1: Large hole at trigger end.
    P2: Large hole at GND end.
  survey:
  - [Power, Check fitted hardware.]
  - [Control, Unverified mapping.]
  - [Bores, Very thin webs.]
  - [Mark, V921 on reverse.]
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_2, inventory_item: Output sites, location_only: true, face: front, location_basis: Two pictured joints., pad1_mm: [3.29,3.04], pitch_mm: 5.08, marker_mm: 1.35, angle: 0, direction: 1, pads: [1,2], signals: [OUT+,OUT-], label_edge: left}
  - {ref: J2, family: contact_row, id: study_contact_row_2, inventory_item: Supply sites, location_only: true, face: front, location_basis: Two pictured joints., pad1_mm: [13.15,3.02], pitch_mm: 5.02, marker_mm: 1.35, angle: 0, direction: 1, pads: [1,2], signals: [VIN+,VIN-], label_edge: right}
  - {ref: J3, family: contact_row, id: study_contact_row_4, inventory_item: Small holes, location_only: true, face: front, location_basis: Four visible control sites., pad1_mm: [4.42,30.07], pitch_mm: 2.59, marker_mm: 1.1, angle: 90, direction: 1, pads: [1,2,3,4], signals: [C1,C2,C3,C4], label_edge: bottom}
  - {ref: J4, family: contact_row, id: study_contact_row_2, inventory_item: Large holes, location_only: true, face: front, location_basis: Two separate open sites., pad1_mm: [5.68,32.65], pitch_mm: 5.14, marker_mm: 1.4, angle: 90, direction: 1, pads: [1,2], signals: [P1,P2], label_edge: bottom}
study_geometry:
  basis: Front gallery 1. Approximate envelopes and heights. Illustrative marker relief.
  contact_relief_mm: 0.04
  boxes:
  - [SwitchA, charcoal, 4.2, 17.2, 0, 7, 10, 2.5]
  - [SwitchB, charcoal, 12.6, 17.2, 0, 7, 10, 2.5]
  - [LED, ivory, 12.2, 27, 0, 2, 1.2, 0.8]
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
| Output sites · OUT pair | unmatched |
| Supply sites · VIN pair | unmatched |
| Small holes · Control row | unmatched |
| Large holes · Control pair | unmatched |
| Switch devices · Check markings | unmatched |
| Terminal blocks · Check fitted count | unmatched |
| Other devices · LED and passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
