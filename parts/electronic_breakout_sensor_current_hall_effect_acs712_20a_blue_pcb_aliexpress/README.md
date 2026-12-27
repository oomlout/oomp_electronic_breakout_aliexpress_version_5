<!-- oomp:readme:start -->
# ACS712 20 A current sensor module

AI-generated CAD images and instructions. Errors possible.

## Summary

ACS712-20A option

Five drawing-only positions. No copper, lead drills or bodies. Heights unknown.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/current/hall_effect/acs712/20a/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009250838607.html)

## Details

[oom.lt/1350b4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress) · BIP39 **battle mad casual lobster** · MD5-6 `1350B4`

PCB outline · 31 × 13 mm<br>
[Part folder](./) · `electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: current
taxonomy_5: hall_effect
taxonomy_6: acs712
taxonomy_7: 20a
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 80
webpage_aliexpress: https://www.aliexpress.com/item/1005009250838607.html
part_number_aliexpress: '1005009250838607'
sources:
  listing: https://www.aliexpress.com/item/1005009250838607.html
  seller_manual: https://ae-pic-a1.aliexpress-media.com/kf/S4328a7da3d6e4e1c8339db4414a1e2b9H.pdf
  manual_status: Three-page generic JAV-01 module guide. No ACS712 layout or range confirmation.
title: ACS712 20 A current sensor module
description: Blue Hall-effect current sensor board with two-position screw terminal
  and three-pin signal header.
variant: ACS712-20A option
identity_evidence: Selected ACS712-20A option is distinct from 5A and 30A options;
  photo shows blue board with green terminal and three-pin header. Chip range marking
  is not legible.
listing_review:
  checked: '2026-12-22'
  item: '1005009250838607'
  store: Weinuo Module Store
  selected_variant: ACS712-20A
  source: Exact AliExpress listing in visible in-app browser and selected option photograph.
  observations:
  - High-current terminal is at one end and VCC, OUT and GND signal header is at the
    other.
  - Range selection is based on seller option, not independently verified chip marking.
  - Seller description for the selected ACS712-20A claims a 31 x 13 mm PCB, 5 V supply,
    100 mV/A sensitivity and VCC/2 output at zero current; these are seller claims.
  - Selected image shows fitted three-pin header labelled GND OUT VCC and a two-position
    high-current screw terminal. Chip marking, terminal direction and ratings require
    confirmation.
  conflicts:
  - The selected text is ACS712-20A but the shared front image appears marked ACS712T ELC-30A. Do not infer the fitted range or sensitivity from selection alone.
open_questions:
- Check fitted device marking and sensitivity for the 20 A range, terminal current
  rating, isolation, board dimensions and pin order.
- Measure the PCB, five joint centres and hole sizes, header overhang and terminal envelope. Confirm current direction and continuity before connection.

metrology_retry_2026_12_23:
  option: ACS712-20A
  evidence: >-
    Expanded seller imagery includes an enlarged rear view with both power-terminal solder
    joints and three host joints; component-side host silk reads GND OUT VCC. The board is
    oblique and its front connector bodies hide the pad centres. Seller text states 31 x
    13 mm but supplies no independent plane reference. The generic enlarged device marking
    appears to contain 30A, so it cannot establish the selected 20A device; check on a sample.
  unresolved: >-
    Obtain straight-on front and rear photos with a ruler or measure board dimensions,
    all five contact centres and terminal envelope. Confirm chip marking and high-current
    terminal ratings; output polarity and electrical characteristics are unverified.
recovery_attempts:
  - checked: '2026-12-23'
    option: ACS712-20A
    images: 'Exact configured listing selected 20 A option, enlarged front and reverse gallery and seller description.'
    observations: 'Description claims 31 x 13 mm PCB for the selected family. Reverse shows three host joints and two separated current-terminal joints; front host silk reads GND OUT VCC. Generic enlarged chip image appears to contain 30A despite the 20A selection.'
    limits: 'Oblique board view lacks an independent coplanar check span for the five centres; selected chip range and terminal direction/current rating cannot be established from generic imagery.'
    needed: 'Measured bare PCB, five joint centres and terminal envelope, plus physical 20A chip marking and terminal ratings.'

breakout_pcb_width: 31
breakout_pcb_height: 13
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, green terminal left and black header right. Upper left origin in mm, X right and Y down. Bore offsets would be centre relative with Y up.
geometry_evidence:
  scale: Seller states the same 31 x 13 mm PCB in all three range sections. No instrument measurement or tolerance. Square corners and 1.6 mm thickness are illustrative. Material unknown.
  registration: >-
    Gallery 2 front and gallery 4 rear are distinct oblique views at 800 x 800 px. Use the near PCB surface in each.
    Project the front independently from its four blue corners to the stated rectangle using a planar homography.
    The isolated plated via between the IC and passives is excluded from both fits. It is not a mounting hole or a connector.
    In the raw front image it projects to (12.96,6.95) mm. Both photos show the terminal on the right, so reflect Y
    for the rear check (12.96,6.05). The observed rear position gives (13.06,5.95), about 0.14 mm apart.
    Allow 0.6 mm for two views with roughly 3 to 4 px corner ambiguity at up to 0.1 mm/px.
    This tests registration independently of the rear corner fit, not the absolute seller dimensions.
  front_reference:
    image: Gallery 2, as supplied, header left
    corners_px: [[177,194], [762,402], [657,605], [48,371]]
    corners_mm: [[0,0], [31,0], [31,13], [0,13]]
    via_px: [349,375]
    via_mm: [12.96,6.95]
  orientation: Turn gallery 2 through 180 degrees for the study. Keep gallery 4 upright and mirror X once. The header then lies on the right. The D1 end is above the C2 end.
  contacts: >-
    Use solder fillet bases, not projecting tips. J1 gaps 2.72 and 2.56 mm with 0.11 mm X spread.
    Average to 2.64 mm for the three-pin drawing. J2 gap 5.45 mm with 0.12 mm X spread.
    Estimate centres only. Solder obscures drills and copper boundaries. The nominal 1.1 mm J1 centre-to-edge distance
    is not a copper clearance. Repeated photos do not add independent measurements.
  limits: Photo estimates only. The calculator gives a 1.21 mm reading allowance before lens distortion or reference tolerances. This exceeds the narrowest header edge margin. Verify joint centres, PCB dimensions, clearances and heights on a sample.
photo_metrology:
  views:
  - image: Gallery 4 rear, 800 x 800 px
    option: ACS712-20A
    source: Seller PCB size for all ranges, held-out plated via located independently in front gallery 2. See geometry_evidence.front_reference.
    face: rear
    plane:
      px: &rear_corners [[212,142], [765,326], [616,478], [48,264]]
      mm: [[0,0], [31,0], [31,13], [0,13]]
      check_px: [358,273]
      check_mm: [12.96,6.05]
      max_error_mm: 0.6
    bounds_px: *rear_corners
    error_px: 4
    points_px:
      J1.1: [184,181]
      J1.2: [152,207]
      J1.3: [118,231]
      J2.1: [642,343]
      J2.2: [576,404]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3]}
      J2: {axis: y, points: [J2.1, J2.2]}
study_review:
  checked: '2026-12-26'
  option: ACS712-20A
  evidence:
  - Selected ACS712-20A in place of the default 5A at Weinuo Module Store. Four full-size gallery images and two relevant description photos. The selector is text only.
  - Gallery 1 and 2 show GND OUT VCC with the black header at left. In study orientation the order from top is VCC OUT GND. Green terminal has two unlabelled positions.
  - Gallery 3 and 4 show five rear solder joints and one small plated via. Description pictures repeat the two views. No mounting pattern visible.
  - Front U1 appears ACS712T ELC-30A. R1 appears marked 102. D1 and C1/C2 are visible. Expanded specification describes an analog Hall sensor. The 20A description supplies the PCB size but the JAV-01 manual is generic.
  uncertainty: Sample needed for actual range, current direction, supply, isolation, fit and terminal ratings. Five positions are estimates only.
electronics:
  function: Hall-effect current sensor with analog output per seller.
  placement_assumption: Component face up, terminal left, header right.
  matching_notes: >-
    Local electronic_connector_header_2_54_mm_pitch_through_hole_3_pin and
    electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
    have symbols, 1x3 and 2x1 machine-solder footprints and STEP models. Estimated gaps do not establish
    2.54 or 5.00 mm pitch, terminal family, pin numbering, drills or body fit. Neither candidate is fitted in CAD.
  unknowns: Verify range, component values, current direction, isolation, screw rating and wiring on the actual board.
components:
- {item: Signal header, quantity: 1, marking: Black three-pin male, status: unmatched}
- {item: Current terminal, quantity: 1, marking: Green two-position screw block, status: unmatched}
- {item: Hall sensor, quantity: 1, marking: U1 appears ACS712T ELC-30A on shared photo, status: unmatched}
- {item: Indicator, quantity: 1, marking: D1, status: unmatched}
- {item: Resistor, quantity: 1, marking: R1 appears 102, status: unmatched}
- {item: Capacitors, quantity: 2, marking: C1 and C2, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, green terminal left and header right.
  numbering: Header first, then terminal. Each row reads top to bottom.
  row_order: J1 VCC OUT GND at right. J2 T1 T2 at left, direction unknown.
  placement: Seller PCB dimensions and projected rear solder joints. Check against a sample.
  mounting_note: No mounting bores visible. Small central via excluded.
  model_note: Five drawing-only positions. No copper, lead drills or bodies. Heights unknown.
  pinout_note: Verify the fitted range and terminal direction. Positions are estimates.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Signal header
    location_only: true
    location_basis: Gallery 4 rear joint centres, matched to front legends after rotation.
    pad1_mm: [29.9,3.7]
    pitch_mm: 2.64
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads: [1,2,3]
    signals: [VCC, OUT, GND]
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Current terminal
    location_only: true
    location_basis: Gallery 4 solder fillet centres. Direction and current rating unknown.
    pad1_mm: [4.0,4.0]
    pitch_mm: 5.45
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads: [1,2]
    signals: [T1,T2]
  pin_descriptions:
    VCC: Supply marking. Verify voltage.
    OUT: Analog output. Verify sensitivity and offset.
    GND: Ground marking. Verify continuity.
    T1: Upper current terminal. Direction unknown.
    T2: Lower current terminal. Direction unknown.
  survey:
  - [Header, VCC / OUT / GND]
  - [Current path, Direction unverified]
  - [Range, 20 A option / 30 A photo]
  - [Model, Five estimated positions]
study_geometry:
  contact_relief_mm: 0.04
  basis: Illustration only. Marker diameter 0.7 mm and relief 0.04 mm. Assume 1.6 mm PCB. No fitted bodies or lead holes.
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
| Signal header · Black three-pin male | unmatched |
| Current terminal · Green two-position screw block | unmatched |
| Hall sensor · U1 appears ACS712T ELC-30A on shared photo | unmatched |
| Indicator · D1 | unmatched |
| Resistor · R1 appears 102 | unmatched |
| Capacitors · C1 and C2 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
