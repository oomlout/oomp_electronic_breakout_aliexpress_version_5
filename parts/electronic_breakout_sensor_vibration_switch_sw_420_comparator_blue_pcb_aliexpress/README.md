<!-- oomp:readme:start -->
# SW-420 vibration switch module

AI-generated CAD images and instructions. Errors possible.

## Summary

Normally closed SW-420 blue PCB

Five markers and major bodies. No wiring, contact drills, bends or passives.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/vibration/switch/sw_420/comparator/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008554781036.html)

## Details

[oom.lt/600e97](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress) · BIP39 **gas input shoe romance** · MD5-6 `600E97`

PCB outline · 32 × 14 mm<br>
[Part folder](./) · `electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: vibration
taxonomy_5: switch
taxonomy_6: sw_420
taxonomy_7: comparator
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 70
webpage_aliexpress: https://www.aliexpress.com/item/1005008554781036.html
part_number_aliexpress: '1005008554781036'
sources:
  listing: https://www.aliexpress.com/item/1005008554781036.html
title: SW-420 vibration switch module
description: Blue vibration detector with SW-420 switch, comparator and adjustable
  sensitivity trimmer.
variant: Normally closed SW-420 blue PCB
identity_evidence: Seller title identifies normally closed SW-420 vibration module;
  photo shows blue PCB with cylindrical vibration switch, trimmer and three-pin header.
listing_review:
  checked: '2026-12-22'
  item: '1005008554781036'
  store: HONGWEIWEI Factory Store
  selected_variant: Sole pictured SW-420 module
  source: Exact AliExpress listing in visible in-app browser and product images.
  observations:
  - Top-adjust trimmer sits between the vibration switch and header and requires screwdriver
    clearance.
  - The board has one visible mounting hole near the header end.
  - Expanded description lists VCC, GND and DO and states 3.3-5 V, but does not relate
    its numbered list to the physical orientation of the fitted header.
  - No PCB dimensions are supplied; selected gallery photos are oblique and connector
    silkscreen is not reliably legible.
  conflicts: []
open_questions:
- Obtain a clear physical header pin order and measure PCB outline, mounting hole,
  sensor height and trimmer access clearance.
recovery_attempts:
  - checked: '2026-12-23'
    option: Sole pictured SW-420 module
    images: 'Exact configured listing enlarged front and reverse product photographs.'
    observations: 'Reverse shows three fitted header joints at one short edge and a separate mounting bore. Enlarged front suggests DO, + and GND beside the three header positions in that pictured orientation; verify the small silkscreen against a physical sample. Seller text names VCC, GND and DO but does not relate its list to physical order.'
    limits: 'No bare PCB dimensions or independently verified row pitch establish metric joint and bore positions. Local positional labels can preserve the three contacts, but do not supply scale.'
    needed: 'Measured bare PCB, bore and three joint centres, confirmed physical silkscreen and sensor/trimmer clearances.'
study_review:
  checked: '2026-12-27'
  option: Sole pictured SW-420 module
  evidence: >-
    HONGWEIWEI Factory Store item 1005008554781036. No variant selector.
    Five gallery images. Composite 1, fronts 2 and 3, reverse 4 and
    paired views 5. Blue SBX with horizontal SW-420 and three bent pins.
    Expanded Description 1 gives 32 and 14 mm arrows. Panel 2 assigns
    digital output, negative and positive from top down with posts left.
    Gallery 3 reads DO, ground symbol and VCC in this orientation.
    Panel 3 shows the same sequence left to right with pins down.
    This corrects the earlier provisional reading of + in the middle.
    Seller prose is a function list only. Panel 4 shows an LM393,
    output pull-up to supply and switch input. Panels 5 to 8 repeat
    gallery 1, 2, 4 and 5. Specifications and prose give 3.3 to 5 V.
  uncertainty: >-
    Five drawing positions. Verify supply compatibility, DO idle state,
    pull-up, fitted pitch and switch-end pair. Check board size and
    hole on sample before using the outline or placing hardware.
breakout_pcb_width: 32
breakout_pcb_height: 14
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-8.7,0.25]]
hole_diameter_mm: 3.5
coordinate_system: Component side up with posts left, trimmer below comparator. X right, Y down in mm from top left. Mount offset right and up from centre.
geometry_evidence:
  outline: >-
    Description 1 horizontal dimension from x139 to 670 excludes pins.
    Vertical y26 to 254 reaches just above the laminate, potentially
    including the sensor lead. Blue extents x141 to 669 and y32 to 254
    give 13.45 mm at 32 mm length. Keep seller nominal 14 with about
    0.6 mm height uncertainty. Rear aspect ratios about 2.36 also suggest
    nearer 13.5. Corners treated as square. Stock 1.6 assumed, material
    and tolerances unknown.
  check: >-
    Allow 3 px for solder centres and edges, about 0.25 mm per pick.
    Check outer joints within 0.55 mm of the 5.08 candidate, or H1 within
    0.65 mm including the front reading. Rear gallery 4 and 5 spans
    5.37 and 5.42 mm. Both are long against the candidate. At 13.45
    height they would become 5.16 and 5.21. Panel 1 projects post centres
    y103 to 188 at about 5.15 mm by horizontal scale. Keep 2.70 mm
    nominal image spacing for markers only. Never use as a drill grid.
    Rear switch joints S1 and S2 and trimmer triangle P1 to P3 agree
    between views within about 0.25 mm. Masked vias excluded.
  opening: >-
    Description 1 centre [260,140] and white inner x231 to 288 at
    y140, about 3.45 mm. Do not measure the grey wall. Front at
    7.2 right and 6.8 down agrees with both rear estimates near
    [7.3,6.75]. Estimated opening, confirm function and screw head
    clearance to both LED packages, leads and traces.
  auxiliary: >-
    Two extra round lands between the switch ends. Gallery 5 at
    [195,403] and [213,428] appear unfilled, gallery 4 may have
    solder at one or both. Mark as possible alternate switch seats,
    distinct from the outer fitted switch leads. Unknown net and drill.
    No external connections inferred from schematic.
photo_metrology:
  views:
  - image: Gallery 4 rear, 800 x 800
    option: Sole pictured SW-420 module
    source: Bare edges scaled from Description 1. Reflect X. Test two candidate intervals between outer header joints.
    face: rear
    error_px: 3
    plane:
      px: [[623,306],[335,596],[211,475],[499,183]]
      mm: [[0,0],[32,0],[32,14],[0,14]]
      check_span_px: [[314,546],[266,500]]
      check_span_mm: 5.08
      max_error_mm: 0.55
    bounds_px: [[623,306],[335,596],[211,475],[499,183]]
    points_px:
      J1.1: [314,546]
      J1.2: [290,522]
      J1.3: [266,500]
      H1: [340,472]
      J2.1: [560,271]
      J3.1: [537,249]
      S1: [599,311]
      S2: [496,210]
      P1: [426,324]
      P2: [426,370]
      P3: [380,371]
      VIA: [386,477]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3]}
  - image: Gallery 5 rear panel, 800 x 800
    option: Sole pictured SW-420 module
    source: Bare board corners. Compare bore position with front drawing at 7.2 right and 6.8 down, 24.8 from sensor edge in rear view.
    face: rear
    error_px: 3
    plane:
      px: [[143,365],[446,133],[543,261],[241,493]]
      mm: [[0,0],[32,0],[32,14],[0,14]]
      check_px: [423,247]
      check_mm: [24.8,6.8]
      max_error_mm: 0.65
    bounds_px: [[143,365],[446,133],[543,261],[241,493]]
    points_px:
      J1.1: [458,182]
      J1.2: [477,206]
      J1.3: [495,232]
      H1: [423,247]
      J2.1: [195,403]
      J3.1: [213,428]
      S1: [163,364]
      S2: [245,468]
      P1: [324,373]
      P2: [330,330]
      P3: [373,335]
      VIA: [382,237]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3]}
electronics:
  function: Normally closed vibration detector with adjustable threshold and digital output.
  placement_assumption: Header projects left. Leave access above trimmer. Keep sensor body clear.
  matching_notes: >-
    OOMP right-angle short and long pin candidates have symbols, machine
    solder footprints and STEP. Both give 2.54 spacing. Image estimates
    of 2.63 to 2.75, unverified edge offset, bends, overhang and hidden
    drills do not distinguish the variants. Retain drawing positions only.
  unknowns: Actual switch and comparator variants, polarity, thresholds and output high voltage.
components:
- {item: Bent header, quantity: 1, marking: DO ground VCC, status: unmatched}
- {item: Header candidate, status: candidate, marking: Pitch comparison, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin}
- {item: Header alternative, status: candidate, marking: Length unknown, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin}
- {item: Solder lands, quantity: 2, marking: Between switch leads, status: unmatched}
- {item: Switch, quantity: 1, marking: SW-420 per listing, status: unmatched}
- {item: Comparator, quantity: 1, marking: LM393 per schematic, status: unmatched}
- {item: Trimmer, quantity: 1, marking: 3362 and seller schematic 10k, status: unmatched}
- {item: LEDs, quantity: 2, marking: Signal and power, status: unmatched}
- {item: Resistors, quantity: 4, marking: Two 102 and two 103, status: unmatched}
- {item: Capacitors, quantity: 2, marking: 104 per schematic, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Component side up, pins left, trimmer below IC.
  numbering: Left header top to bottom. Rear lands seen through front.
  row_order: DO GND VCC then A1 A2.
  placement: Posts project left. Check actual pitch.
  mounting_note: Estimated 3.5 mm opening. Check head against LEDs.
  model_note: Five markers and major bodies. No wiring, contact drills, bends or passives.
  pinout_note: Confirm DO voltage and header pitch. A1 and A2 are local labels only.
  land_location_note: Two rear lands below switch. Check population and function.
  survey:
  - [Header, Three posts face left.]
  - [Extra, Two lands under switch.]
  - [Access, Allow tool above trim.]
  - [Check, DO level and pitch.]
  pin_descriptions:
    DO: Digital output. Check high level.
    GND: Ground and supply return.
    VCC: Supply. Seller states 3.3 to 5 V.
    A1: Upper rear land. Net unknown.
    A2: Lower rear land. Net unknown.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_3, inventory_item: Bent header, location_only: true, face: rear, location_basis: Joint centres only. Pitch and bore unknown., pad1_mm: [1.67,4.04], pitch_mm: 2.7, marker_mm: 1.25, angle: 0, direction: 1, pads: [1,2,3], signals: [DO,GND,VCC], label_edge: left}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [30.48,5.46], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [A1], label_edge: right}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, face: rear, outline: circle, size_mm: [1.3,1.3], pad1_mm: [30.5,8.08], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [A2], label_edge: right}
study_geometry:
  basis: >-
    Panel 1 top projection at 16.5 px/mm gives about 7 mm exposed
    posts, 7 mm square trimmer and switch body 5.6 across by 11 long.
    Body positions from front, supported by rear leads. Simplified
    envelopes with illustrative heights. Check edge overhang, bend
    radius and insertion. Rear markers 0.05 high for display only.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 0.9, 6.74, 0, 3, 8, 2.5]
  - [Post1, silver, -3.8, 4.04, 1, 6.4, 0.6, 0.6]
  - [Post2, silver, -3.8, 6.74, 1, 6.4, 0.6, 0.6]
  - [Post3, silver, -3.8, 9.44, 1, 6.4, 0.6, 0.6]
  - [Trim, blue, 17.65, 10.6, 0, 7.1, 7.2, 4.8]
  - [Comparator, charcoal, 17.8, 2.8, 0, 4, 5, 1.7]
  - [SignalLED, silver, 6.3, 1.45, 0, 3.2, 1.6, 1.2]
  - [PowerLED, silver, 6.3, 12.1, 0, 3.2, 1.6, 1.2]
  cylinders:
  - [Adjust, silver, 17.6, 10.6, 4.8, 1.5, 0.25]
  shafts:
  - [Switch, blue, 29.8, 12.2, 2.9, 2.8, 11]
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
| Bent header · DO ground VCC | unmatched |
| [Header candidate · Pitch comparison](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Header alternative · Length unknown](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Solder lands · Between switch leads | unmatched |
| Switch · SW-420 per listing | unmatched |
| Comparator · LM393 per schematic | unmatched |
| Trimmer · 3362 and seller schematic 10k | unmatched |
| LEDs · Signal and power | unmatched |
| Resistors · Two 102 and two 103 | unmatched |
| Capacitors · 104 per schematic | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
