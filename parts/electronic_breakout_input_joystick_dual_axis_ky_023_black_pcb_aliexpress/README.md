<!-- oomp:readme:start -->
# KY-023 dual-axis joystick, black PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Black PCB KY-023 joystick from the 1pcs option, with black thumb cap.

Five location markers. Joystick, cap, header body, contact copper and drills omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/joystick/dual_axis/ky_023/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008086523681.html)

## Details

[oom.lt/50187c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress) · BIP39 **exotic sentence aware music** · MD5-6 `50187C`

PCB outline · 33.1 × 26.1 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: joystick
taxonomy_5: dual_axis
taxonomy_6: ky_023
taxonomy_7: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 28
webpage_aliexpress: https://www.aliexpress.com/item/1005008086523681.html
part_number_aliexpress: '1005008086523681'
sources:
  listing: https://www.aliexpress.com/item/1005008086523681.html
title: KY-023 dual-axis joystick, black PCB
description: Two-axis analog thumb joystick breakout with push switch and a five-pin
  side header.
variant: Black PCB KY-023 joystick from the 1pcs option, with black thumb cap.
identity_evidence: Selected 1pcs option and gallery show a black joystick PCB with
  black thumb cap, four corner holes and five-pin side header; listing identifies
  KY-023.
listing_review:
  checked: '2026-12-22'
  item: '1005008086523681'
  store: YX Electronic Components Store
  selected_variant: 1pcs
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Gallery shows black PCB, four corner mounting holes, side-facing five-pin header,
    joystick mechanism and cap.
  - Seller describes two analog axes and a digital push switch and claims 3.3 to 5
    V supply.
  - Selected image has partial pin legends; exact signal order requires confirmation.
  conflicts: []
open_questions:
- Measure PCB dimensions and hole centres, header pitch and overhang.
- Measure joystick height and full stick travel and cap clearance.
- Verify signal order and potentiometer and switch details on the actual board.
study_review:
  checked: '2026-12-27'
  option: 1pcs
  evidence:
  - YX Electronic Components Store. Verified 1pcs before and after the ten thumbnails. The video cover and gallery 2 show a group.
  - Gallery 3, 4, 6 and selected 8 show HW-504, green mechanism, switch and the five bent pins. Gallery 7 has rear R5 and five joints. Remaining options show packs.
  - Checked the four seller panels. Original first dimension panel and gallery 6 and 7 match the earlier 20261226T202348023563Z files byte for byte.
  - Seller claims 3.3 to 5 V and two 10K axes. Specifications give n/a. Partial legends in 4 and 6 support the likely ground to switch order only.
  uncertainty: All lengths depend on inferred 2.54 mm pitch and front aspect. Check the bore margins, pin map, voltage and mechanism on a sample.
previous_study_review:
  date: '2026-12-23'
  listing_url: https://www.aliexpress.com/item/1005008086523681.html
  selected_option: 1pcs
  observations:
  - Seller describes dual analog X/Y axes, a digital push switch, 10K potentiometers
    and 3.3–5 V supply.
  - Gallery shows a black square PCB, four corner holes and five-pin side-facing header,
    but the joystick and viewing angle obscure the header legends and hole centers.
  - No PCB dimensions or hole spacing are provided in the seller description.
  blocker: Obtain a straight-on bare-board image or physical measurements of the PCB,
    four holes and header, and verify physical pin order and joystick envelope.

recovery_attempts:
- checked: '2026-12-23'
  option: '1pcs'
  images: 'Selected option, gallery 1-6 and expanded description dimensioned HW-504 face.'
  observations: 'Seller dimension artwork labels PCB 3.5 cm horizontally and 3.2 cm vertically; the black carrier has four mounting openings, a five-position side header and joystick cap. Gallery underside shows the joystick solder joints.'
  limits: 'In a 1253 x 705 viewport the approximately face-on artwork board bounds are [198,207,650,563] pixels, giving 452 x 356 pixels. A 35 mm width predicts about 27.6 mm height, not 32 mm. photo_measure with 2 px edge error rejected the 35 x 32 mm fit for aspect mismatch. The hole centres and header are therefore not calibrated and the cap obscures the mechanism.'
  needed: 'Measure the selected HW-504 bare board width and height, four bore centres and diameter and five header centres; provide scaled straight-on both-face images.'
- checked: '2026-12-26'
  option: 1pcs
  images: >-
    YX Electronic Components Store, SZYTF. Exact item, option selected and magnified, video poster,
    six gallery photos, specifications and all four expanded description panels. Partial capture
    20261226T202348023563Z includes description 1, gallery 6 and 7 full size and two thumbnails.
    Rechecked the option after one reload. Some pack shots and gallery 3 read on screen only.
  observations: >-
    HW-504 black PCB with green joystick mechanism, black cap, white switch actuator at bottom,
    four corner bores and five bent posts exiting left. Gallery 4 and 6 together read GND, 5V,
    Rx, Ry, SW from top to bottom in this orientation. First letters and any supply sign are
    partly hidden. Treat ground, supply, X and Y analogue outputs and digital switch as likely
    functions only. Seller describes 10K, 3.3 to 5 V, but specifications list supply as n/a.
    Rear gallery 7 shows five tails and a separate R5 position. No manual seen.
  limits: >-
    Both arrows indicate the bare PCB, excluding the projecting pins and cap. The 836 x 576 original
    gives 461 x 363 pixels. A 35 mm width predicts 27.56 mm height and a 32 mm height predicts
    40.64 mm width. photo_measure.dimensioned rejects the pair at 2 px edge error. The horizontal
    and vertical scales also disagree for the apparently round bores. The separate reverse view
    agrees on bore pattern to 0.010 of either axis but has no independent metric reference.
    Header tips above the plane cannot calibrate this view. No accepted width, height or pitch.
  needed: >-
    Measure both bare edges on the same HW-504, or supply a calibrated perpendicular view of the underside.
    Check hole diameters, five solder centres, legends, switch polarity and stick travel before fit.
photo_alignment:
  rear_reflection: y
  orientation: >-
    Component side with header left and switch at bottom. Rear has header left and switch joints
    at top. Corners are intersections of adjacent bare edges in image order. H1 to H4 clockwise
    from front upper left. J1.1 to J1.5 top down in front coordinates. Pixel estimates only.
  front:
    option: 1pcs
    image: Description 1, original 836 x 576
    error_px: 2
    rejected_size_mm: [35, 32]
    corners_px: [[155,75],[616,75],[616,438],[155,438]]
    points_px: {H1: [221,119], H2: [582,119], H3: [583,390], H4: [222,390]}
  rear:
    option: 1pcs
    image: Gallery 7, original 800 x 800
    error_px: 4
    corners_px: [[93,285],[502,131],[733,337],[312,499]]
    points_px:
      H1: [345,450]
      H2: [676,324]
      H3: [506,168]
      H4: [178,292]
      J1.1: [274,428]
      J1.2: [254,404]
      J1.3: [233,382]
      J1.4: [211,363]
      J1.5: [190,344]

supplementary_reviews:
- checked: '2026-12-27'
  primary: '1005008086523681'
  option: 1pcs
  question: Can the five solder joints resolve the conflicting 35 x 32 mm artwork?
  sources:
  - url: https://hobbyrobotics.am/en/products/dual-axis-joystick/
    photo: https://hobbyrobotics.am/images/signature/dual-axis-joystick-640-v1.webp
    status: candidate
    match: >-
      HW-504 name, black board, four bores, five bent pins at left and lower push switch agree.
      The alternate photo has R5 beside the switch on the component side. AliExpress shows the
      HW-504 marking there and R5 on the reverse. Treat as a possible layout revision.
    finding: >-
      Reports 34 x 26 mm board, 32 mm capped height, 2.54 mm pitch. Left header top down
      GND, +5V, VRx, VRy, SW agrees with the partial original lettering.
    use: Pitch and legends as leads. Do not adopt the alternate width, switch wiring or cap clearance.
  - url: https://www.usinainfo.com.br/webstories/p/2305-joystick-ky023-3-eixos.html
    status: conflict
    match: Interchangeable KY023 or HW-504 stock. Exact revision unspecified.
    finding: Gives 34 x 26 x 31 mm with a different height. Lists functions without a reliable physical order.
    use: No separate confirmation of this layout.
  comparison: >-
    Rechecked primary option and used the existing photo_alignment coordinates. The documented
    34 x 26 mm alternative also fails the 461 x 363 px face at 2 px per edge. On the rear,
    project the four corners to a trial 34 x 26 mm rectangle and reflect Y. First to last
    joint spans 10.13 mm, close to four 2.54 mm intervals (10.16 mm). This supports a roughly
    26 mm short edge conditionally. It cannot determine the perpendicular width. At 32 mm
    the projected span would be 12.47 mm. No dimensions adopted.
  next_check: Measure bare width and height on the rear-R5 revision and check stick travel and hole diameters.
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008086523681.html
  option: 1pcs
  question: Can the aspect of the front and the reverse solder pitch support a conditional study?
  sources:
  - url: https://hobbyrobotics.am/en/products/dual-axis-joystick/
    status: candidate
    match: Five bent posts in the same order, black HW-504, four bores and switch. Earlier R5 location discrepancy remains.
    finding: Five pins at 2.54 mm. GND, +5V, VRx, VRy, SW. Board size 34 by 26 mm.
    use: Candidate pitch and interpretation of partial silk only. No outline, body dimensions or electrical ratings transferred.
  - url: https://www.aliexpress.com/item/1005008086523681.html
    status: conflict
    match: Selected HW-504. Rechecked original 836 by 576 front panel and 800 by 800 underside.
    finding: The marked 35 and 32 mm are still incompatible with round openings and the visible edges.
    use: Reject the arrow values. Retain aspect separately and test the correspondence on all four bores.
  next_check: Confirm 10.16 mm between outer joints and measure both board axes and holes on a rear-R5 sample.
geometry_evidence:
  scale: >-
    Estimate only. Use square pixels on the face-on front. Bare aspect 461/363 with the same
    four round inner openings, each 48 to 49 px on both axes. Rear corners projected onto this
    aspect and Y reflected give a 141.46 px equivalent length over four proposed 2.54 mm
    intervals. Factor 0.07182 mm per front pixel gives 33.11 by 26.07 mm. Rear gaps 2.74,
    2.62, 2.41, 2.39 mm. Cross-axis spread 0.36 mm. A 2 mm pitch rescales every dimension by
    2/2.54. The 35 by 32 and 34 by 26 mm pairs remain rejected. Allow about 5.8 mm in width
    and 4.9 mm in height from the conservative image readings alone. Sample required.
  holes: >-
    Use the front inner opening centres clockwise from top left. Subtract (385.5,256.5) px
    and reverse Y for centre offsets. Round to tenths, giving X -11.8 and 14.1 mm, Y 9.9 and
    -9.6 mm. The four unused rear centres agree within 0.30 mm. Inner spans 3.45 to 3.52 mm
    give a provisional 3.5 mm diameter. Outer silk circles excluded. Nominal webs left 3.0,
    right 0.7, top 1.4 and bottom 1.7 mm are all within reading uncertainty. Verify diameters,
    centres and screw clearance before drilling. Model square corners, tiny corner relief
    unresolved. Nominal 1.6 mm display thickness only. Material and tolerances unknown.
  connectors: >-
    J1 on the left. Five joints in the rear view give provisional X about 2.1 mm and
    Y 7.3 to 17.46 mm. All X margins are below the reading uncertainty. The first
    and last pins have no verified land or drill. The projecting posts extend about
    5 mm beyond the left edge in the face-on panel. Check lead bend and plug clearance.
  mechanism: >-
    The front cap silhouette is roughly 370 px across near (390,234) px, about 27 mm across
    on the nominal plane. It is raised and no valid height or sweep is available.
    The switch and metal frame are internal. R5 on the reverse appears to be an unpopulated
    component position. Check switch bias, travel, cap fit, stem height and mounting head access.
electronics:
  function: Two analogue axes and one press switch on a five-position header.
  placement_assumption: Header left and switch below the thumb cap. Reverse has the same header edge but switch joints at top.
  matching_notes: >-
    OOMP short and long horizontal five-pin headers are candidates. Short version uses the
    horizontal 1x05 model, five pads across 10.16 mm, 1.7 mm copper and 1 mm holes.
    The package length, header seating, drill sizes and pitch are unconfirmed. Use markers only.
  unknowns: Check the 5V legend, actual supply, axis polarity, resistance, switch behaviour and R5 before wiring.
components:
- {item: Bent header, quantity: 1, marking: Five projecting posts, status: unmatched}
- {item: Joystick frame, quantity: 1, marking: Metal with pale green housings, status: unmatched}
- {item: Thumb cap, quantity: 1, marking: Black, status: unmatched}
- {item: Potentiometers, quantity: 2, marking: Seller claims 10K, status: unmatched}
- {item: Push switch, quantity: 1, marking: White actuator, status: unmatched}
- {item: R5 site, quantity: 1, marking: Rear pads appear empty, status: unmatched}
- {item: Pitch candidate, marking: Assumed 2.54 mm, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin}
breakout_pcb_width: 33.1
breakout_pcb_height: 26.1
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-11.8,9.9],[14.1,9.9],[14.1,-9.6],[-11.8,-9.6]]
hole_diameter_mm: 3.5
coordinate_system: Front with header left. Contacts from top left right and down, bores from centre right and up in mm.
interface:
  kind: mixed
  mask: Black
  orientation: Cap side. Bent pins left and push switch at bottom.
  numbering: Top to bottom from the ground end to the switch.
  row_order: One five-position row at the left.
  placement: Solder joint centres from the reverse. Pin tips protrude to the left.
  mounting_note: Four provisional openings. Check all edge webs.
  model_note: Five location markers. Joystick, cap, header body, contact copper and drills omitted.
  pinout_note: Likely functions from partial legends. Verify before wiring.
  survey:
  - [Header, Ground at top and switch below.]
  - [Axes, Check X and Y polarity.]
  - [Cap, Verify full motion and height.]
  - [Bores, Measure all four before use.]
  pin_names: {SUPPLY: 5V, VRX: VRx, VRY: VRy}
  pin_descriptions:
    GND: Ground end. Confirm on sample.
    SUPPLY: Supply marking. Verify voltage.
    VRX: Likely X analogue output.
    VRY: Likely Y analogue output.
    SW: Push switch. Check polarity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Bent header
    location_only: true
    location_basis: Five rear solder joints visible. Copper and drills unresolved.
    pad1_mm: [2.1,7.3]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 0
    direction: 1
    pads: [1,2,3,4,5]
    signals: [GND,SUPPLY,VRX,VRY,SW]
study_geometry:
  basis: Five circular 1.4 mm markers with display relief only. Mechanism height and motion envelope unknown.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin
    pitch_mm: 2.54
    basis: Five bent posts. Gallery 7 exposes all solder bases. A comparable HW-504 lists this pitch.
    limits: Unverified grid and perpendicular face aspect. A 2 mm pitch would multiply lengths by 2/2.54. Measure both axes.
  views:
  - image: Gallery 7 original 800 by 800
    face: rear
    source: Reverse R5 at right, header left. Four PCB corners and all five solder bases. Front provides aspect only.
    option: 1pcs
    error_px: 4
    axis: y
    pitch_points: [J1.1, J1.2, J1.3, J1.4, J1.5]
    aspect_pair:
      reflect: y
      max_error_mm: 0.55
      corners_px: [[93,285],[502,131],[733,337],[312,499]]
      front:
        image: Description 1 original 836 by 576
        option: 1pcs
        straight_on: true
        error_px: 2
        bounds_px: [155,75,616,438]
        bores_px: {H1: [197,94,245,143], H2: [558,94,606,142], H3: [558,365,607,414], H4: [197,365,246,414]}
    points_px:
      H1: [345,450]
      H2: [676,324]
      H3: [506,168]
      H4: [178,292]
      J1.1: [274,428]
      J1.2: [254,404]
      J1.3: [233,382]
      J1.4: [211,363]
      J1.5: [190,344]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4,J1.5]}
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
| Bent header · Five projecting posts | unmatched |
| Joystick frame · Metal with pale green housings | unmatched |
| Thumb cap · Black | unmatched |
| Potentiometers · Seller claims 10K | unmatched |
| Push switch · White actuator | unmatched |
| R5 site · Rear pads appear empty | unmatched |
| [Pitch candidate · Assumed 2.54 mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
