<!-- oomp:readme:start -->
# MB102 HW-131 breadboard power supply, black PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

MB102 breadboard power supply, black PCB marked HW-131; single listing with no variant selector shown.

33 contact markers only. All bodies, copper, drills and internal circuit omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/breadboard_supply/mb102/hw_131/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007792148930.html)

## Details

[oom.lt/42aaf9](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress) · BIP39 **dress fit goat scorpion** · MD5-6 `42AAF9`

PCB outline · 51.9 × 30.8 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: breadboard_supply
taxonomy_5: mb102
taxonomy_6: hw_131
taxonomy_7: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 19
webpage_aliexpress: https://www.aliexpress.com/item/1005007792148930.html
part_number_aliexpress: '1005007792148930'
sources:
  listing: https://www.aliexpress.com/item/1005007792148930.html
  manual: https://ae-pic-a1.aliexpress-media.com/kf/Sf6eb3392d8b64778bf22707ede2b53df8.pdf
title: MB102 HW-131 breadboard power supply, black PCB
description: Breadboard power-rail supply with barrel jack, USB-A socket, power switch and selectable 3.3 V or 5
  V rails.
variant: MB102 breadboard power supply, black PCB marked HW-131; single listing with no variant selector shown.
identity_evidence: Exact listing calls the module MB102; seller images show black board marked HW-131 and a breadboard
  rail fit.
listing_review:
  checked: '2026-12-22'
  item: '1005007792148930'
  store: AOKIN Factory Store
  selected_variant: Single listed module; no variant selector shown.
  source: Exact AliExpress item in visible in-app browser, gallery, specifications and seller description.
  observations:
  - Images show black PCB, barrel socket, USB-A socket, push switch, LED, independent rail jumpers and downward
    rail pins.
  - Seller diagram labels overall dimensions 55 by 35 mm and height 20 mm; claims require confirmation.
  - Seller describes independent 5 V, off and 3.3 V selection for each rail.
  conflicts: []
open_questions:
- Measure PCB outline and rail-pin centre spacing and polarity against the actual breadboard.
- Confirm barrel connector size and polarity, power-path behaviour, voltage and current limits.
- Verify component and pin clearances and the seller dimension claims on the exact HW-131 board.
study_review:
  checked: '2026-12-27'
  option: Single item, no selector
  evidence:
  - Rechecked exact AOKIN item and all six distinct gallery photos. The enlarged front and rear resolve 33 external locations.
  - DC-in at left, HW-131 at right, 5V OFF 3.3 above each selector. Lower rail pairs show + then - on both sides.
  - The 950 px rear resolves both selector strips and port terminals. Earlier low-resolution limitations are retained below.
  - Gallery 1 and 2 show black HW-131 with barrel socket, USB-A socket, switch, capacitor and jumper posts; gallery
    3 marks 55 x 35 x 20 mm overall and shows a stepped board edge.
  - Gallery 4 and 5 show the underside with four separate two-pin breadboard contact groups. The angled face and
    low-resolution reverse do not reliably establish each pin centre or polarity; selector shunts also obscure posts.
    Gallery 6 shows board fitted to a breadboard.
  - Seller describes independent 5 V / OFF / 3.3 V selection and 1117 regulators. The listing-linked one-page PDF
    is a generic safety notice and does not give geometry or pin wiring.
  uncertainty: Measure bare stepped outline, rear rail pin centres and polarities, selector contacts, barrel-jack
    pins and dimensions, USB direction and electrical limits.
  investigation_2026_12_23: Earlier mixed PCB generation and pin and dimension guides assumed a rectangular board outline. The
    four separate breadboard contact groups and obscured selector posts require physical evidence for fit and safe
    assignment; seller envelope cannot resolve them.

recovery_attempts:
- checked: '2026-12-23'
  option: 'Single item; no selector'
  images: 'Gallery 1-6, especially face-on dimension panel and rear view; enlarged panel in expanded seller description.'
  observations: 'The black HW-131 has stepped lower corners, four separate two-position breadboard rail contact groups, two capped selectors, USB-A and barrel connectors. Drawing labels 55 x 35 mm and 20 mm assembly height.'
  limits: 'In the 1253 x 705 viewport of the enlarged panel the apparent PCB bounds are about [145,300,667,611], width 522 px and height 311 px. A 55 mm width predicts about 32.8 mm height, not 35 mm; the upper 35 mm arrow extends above the visible board and the drawing may include projecting hardware or be distorted. Reject calibration. Rear joints and capped selector positions are not all individually assignable.'
  needed: 'Measure bare stepped outline and rail/jumper contact centres on the exact board; provide straight-on scaled reverse and uncapped selector views.'
- checked: '2026-12-27'
  option: Single item, no selector
  images: >-
    AOKIN Factory Store, exact seller page in the visible in-app browser. Capture
    20261227T004703326009Z. Gallery 1 to 6 at 950 px. Description 1-6 repeat gallery
    1, 2, 3, 6, 4 and 5. Gallery 7 is a Brand+ slide. One-page PDF is a general notice.
  observations: >-
    Gallery 3 shows four rail pairs from the exposed solder side. Gallery 5 reveals
    both four-post selector rows under the jumpers, two columns of four auxiliary
    joints, four USB tails between two shell tabs and three jack terminals. Gallery 4
    distinguishes these from the switch, capacitor and LED. Gallery 6 shows installation.
  limits: >-
    The upper arrow extends above the PCB. Both seller dimensions conflict with the
    provisional scale. No current rating, fit, wiring or connector footprint confirmed.
  needed: Check both PCB dimensions, rail spacing, selector wiring, USB direction and jack on a sample.
geometry_evidence:
  scale: >-
    Provisional. Gallery 5 auxiliary column J7 spans 77 px over three assumed 2.54 mm
    intervals, giving 7.62/77 mm per pixel. Rear bare bounds 524 by 311 px imply
    51.86 by 30.78 mm. Use 51.9 by 30.8 mm. The second column and the two four-post
    selectors span about 77, 80 and 78 px. These support regularity only.
    Check actual pitch, thickness and full outline before use.
  discrepancy: >-
    Gallery 3 bare face about 536 by 320 px. The 55 by 35 mm claim has a different
    aspect and exceeds the conditional dimensions by 3.1 and 4.2 mm. The vertical
    arrow starts above the laminate. Keep 55 by 35 by 20 mm as a disputed assembly
    claim. Do not use it for the PCB, height clearance or connector overhang.
  profile: >-
    Rear edge x214 to 738 and y320 to 631. The bottom recess reaches y601 from
    x308 to 642. Lower feet run from x227 to 278 and x673 to 722. Outer corners turn
    at y614. Approximate straight diagonals and ignore tiny edge radii. No mounting
    bores seen. Assume 1.6 mm for display. Tolerances and substrate unknown.
  frame: >-
    Gallery 5 reflected horizontally with jack and USB at the top. Gallery 3 is
    face-on with the same top. Register by bare bounds, checking both step shoulders,
    outer turns and the midpoint of the USB shield joint pair. Use the front solder centres for downward rail pins,
    never the tips above the plastic in the rear view. J1-J4 are shown on the rear.
    Their apparent spans of 28 to 29 px correspond to about 2.7 to 2.8 mm. Use
    centred pairs at the candidate 2.54 mm pitch with physical spacing unconfirmed.
  reading_limits: >-
    Five shared checks agree within 0.31 mm. Reading bounds about 5.03 by 3.25 mm rear
    and 5.92 by 4.13 mm front from a 3 px allowance and short reference. Pitch and
    lens errors additional. The uncertainty reaches past edges for rail pairs J1-J4,
    outer selector joints J5.1-2 and J6.3-4, and jack J15. Check all edge margins,
    especially the lower feet, on a sample. This drawing cannot establish fit.
  rejected_registration: >-
    With initial rear left edge at 215 px the front USB flanks at [437,240] and [583,240] disagree with the
    rear tab centres by 0.416 and 0.730 mm. The latter exceeds the 0.7 mm alignment
    check. The shell hides the inside of each joint and the separation appears too
    wide. Use only the exposed rear joint centres to locate J9. Compare the front
    midpoint at [510,240] with [341.5,430] on the rear as an axis check. The midpoint
    cannot establish tab spacing. Use x214 for the leftmost rear edge at the outer turn.
  connectors: >-
    Rear joints determine J5-J8 at an assumed 2.54 mm pitch. The two auxiliary columns
    are approximately 2.7 mm apart. Physical labels 5V OFF 3.3 span each four-pin
    selector. The two middle posts are separate positions. Do not infer the link
    wiring. J9 is the pair of USB tabs. The nonuniform USB tails and jack terminals
    use individual contacts. The three USB intervals between adjacent positions
    are not assumed equal. Both ports face out across the top. Gallery 3 suggests
    about 14 by 15 mm for USB and 10 by 15 mm for the jack in plan. Heights, setbacks,
    cutouts, protrusion past the laminate and plug clearances need measurement.
    No actual copper, drill or slot sizes inferred from solder.
  scope: >-
    The six switch joints, LED and capacitor are internal component connections.
    No connectivity implied. Confirm wiring including rail plus/minus, auxiliary
    voltages, barrel polarity and USB power path on this board before use.
electronics:
  function: Breadboard supply with two rail selectors, auxiliary posts, USB-A socket and DC jack.
  placement_assumption: Top view with DC jack upper left, USB upper right and stepped feet down.
  matching_notes: >-
    Local OOMP straight 1x4 and 1x2 headers have credible counts and pitch. Exact
    product, row spacing, tail length and drills unresolved. The pictured auxiliary
    block has two columns. Neither generic single row identifies it. No confirmed
    USB-A or barrel footprint. All locations are drawing markers only.
  unknowns: Verify every terminal, switch function, controller markings, output limits and short protection.
components:
- {item: Rail pairs, quantity: 4, marking: Rear posts with front solder joints, status: unmatched}
- {item: Selector strips, quantity: 2, marking: Four posts each with yellow shunt, status: unmatched}
- {item: Auxiliary header, quantity: 1, marking: Two columns of four posts, status: unmatched}
- {item: USB-A socket, quantity: 1, marking: Four tails and two tabs, status: unmatched}
- {item: Barrel jack, quantity: 1, marking: DC-in with three terminals, status: unmatched}
- {item: Solder lands, quantity: 7, marking: USB tails and jack locations only, status: unmatched}
- {item: Push switch, quantity: 1, marking: Six joints apparent, status: unmatched}
- {item: Regulators, quantity: 2, marking: Seller describes 1117-5.0V and 1117-3.3V, status: unmatched}
- {item: Indicator, quantity: 1, marking: Green LED, status: unmatched}
- {item: Capacitor, quantity: 1, marking: Upright can, status: unmatched}
- {item: Small passives, marking: Values unknown, status: unmatched}
- {item: Selector pitch candidate, marking: Assumed 2.54 mm, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
breakout_pcb_width: 51.9
breakout_pcb_height: 30.8
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: [[0,0],[51.9,0],[51.9,29.1],[50.6,30.8],[45.5,30.8],[42.6,27.8],[9.5,27.8],[6.4,30.8],[1.6,30.8],[0,29.1]]
mounting_holes: []
coordinate_system: Component face. Top left origin. All XY in mm, positive right and down.
interface:
  kind: mixed
  mask: Black
  guide_layout: indexed_rows
  orientation: Component face. DC jack at top left, USB at top right.
  numbering: Physical positions only. Read left to right or down a column.
  row_order: Rear rail pairs, selectors, auxiliary posts, USB shell tabs, USB tails and DC terminals.
  placement: J1 to J4 rear viewed through board. Remaining markers on front. Jack side is left.
  land_location_note: Seven separate tail locations. Copper and drill shapes unknown.
  mounting_note: No mounting holes seen. Check the stepped feet and rail spacing.
  model_note: 33 contact markers only. All bodies, copper, drills and internal circuit omitted.
  pinout_note: Locations only. Check polarity and wiring. No copper or drills.
  survey:
  - [Breadboard, Four rear pairs. Check rail polarity.]
  - [Jumpers, Two selectors. Confirm link positions.]
  - [Outline, Provisional. Verify both stepped feet.]
  - [Ports, USB and DC joints only. Verify wiring.]
  pin_names: {LBP: LB+, LBM: LB-, RBP: RB+, RBM: RB-}
  pin_descriptions:
    LA1: Left rear pair, first post.
    LA2: Left rear pair, second post.
    RA1: Right rear pair, first post.
    RA2: Right rear pair, second post.
    LBP: Left lower rail, + mark.
    LBM: Left lower rail, - mark.
    RBP: Right lower rail, + mark.
    RBM: Right lower rail, - mark.
    LS1: Left selector, 5V end.
    LS2: Left selector, inner 1.
    LS3: Left selector, inner 2.
    LS4: Left selector, 3.3 end.
    RS1: Right selector, 5V end.
    RS2: Right selector, inner 1.
    RS3: Right selector, inner 2.
    RS4: Right selector, 3.3 end.
    A5_1: Aux 5V mark, post 1.
    A5_2: Aux 5V mark, post 2.
    A3_1: Aux 3.3V mark, post 1.
    A3_2: Aux 3.3V mark, post 2.
    AG1: Aux GND mark, post 1.
    AG2: Aux GND mark, post 2.
    AG3: Aux GND mark, post 3.
    AG4: Aux GND mark, post 4.
    UA: USB shell, left tab.
    UB: USB shell, right tab.
    U1: USB tail 1, net unknown.
    U2: USB tail 2, net unknown.
    U3: USB tail 3, net unknown.
    U4: USB tail 4, net unknown.
    DC1: Jack, upper joint.
    DC2: Jack, outer joint.
    DC3: Jack, lower joint.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Rail pairs
    location_only: true
    location_basis: Upper left rear pair in gallery 3. Land geometry unknown.
    face: rear
    pad1_mm: [2.64, 17.2]
    pitch_mm: 2.54
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [LA1, LA2]
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Rail pairs
    location_only: true
    location_basis: Upper right rear pair in gallery 3. Land geometry unknown.
    face: rear
    pad1_mm: [46.3, 17.2]
    pitch_mm: 2.54
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [RA1, RA2]
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Rail pairs
    location_only: true
    location_basis: Lower left rear pair in gallery 3. Land geometry unknown.
    face: rear
    pad1_mm: [2.64, 27.22]
    pitch_mm: 2.54
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [LBP, LBM]
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Rail pairs
    location_only: true
    location_basis: Lower right rear pair in gallery 3. Land geometry unknown.
    face: rear
    pad1_mm: [46.3, 27.22]
    pitch_mm: 2.54
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [RBP, RBM]
  - ref: J5
    family: contact_row
    id: study_contact_row_4
    inventory_item: Selector strips
    location_only: true
    location_basis: Left selector joints in gallery 5. Land geometry unknown.
    pad1_mm: [1.87, 23.35]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [LS1, LS2, LS3, LS4]
  - ref: J6
    family: contact_row
    id: study_contact_row_4
    inventory_item: Selector strips
    location_only: true
    location_basis: Right selector joints in gallery 5. Land geometry unknown.
    pad1_mm: [42.3, 23.16]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [RS1, RS2, RS3, RS4]
  - ref: J7
    family: contact_row
    id: study_contact_row_4
    inventory_item: Auxiliary header
    location_only: true
    location_basis: Left auxiliary column joints in gallery 5. Land geometry unknown.
    pad1_mm: [17.02, 17.12]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [A5_1, A5_2, A3_1, A3_2]
  - ref: J8
    family: contact_row
    id: study_contact_row_4
    inventory_item: Auxiliary header
    location_only: true
    location_basis: Right auxiliary column joints in gallery 5. Land geometry unknown.
    pad1_mm: [19.74, 17.12]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [AG1, AG2, AG3, AG4]
  - ref: J9
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-A socket
    location_only: true
    location_basis: Two distinct shell joints in gallery 5. Land geometry unknown.
    pad1_mm: [32.76, 10.89]
    pitch_mm: 12.96
    marker_mm: 2.1
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [UA, UB]
  - {ref: J10, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.3, 1.3], pitch_mm: 1.3, angle: 0, direction: 1, pad1_mm: [35.73, 13.56], pads: [1], signals: [U1]}
  - {ref: J11, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.3, 1.3], pitch_mm: 1.3, angle: 0, direction: 1, pad1_mm: [38.3, 13.56], pads: [1], signals: [U2]}
  - {ref: J12, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.3, 1.3], pitch_mm: 1.3, angle: 0, direction: 1, pad1_mm: [40.28, 13.56], pads: [1], signals: [U3]}
  - {ref: J13, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.3, 1.3], pitch_mm: 1.3, angle: 0, direction: 1, pad1_mm: [42.85, 13.56], pads: [1], signals: [U4]}
  - {ref: J14, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [2, 2], pitch_mm: 2, angle: 0, direction: 1, pad1_mm: [7.22, 7.62], pads: [1], signals: [DC1]}
  - {ref: J15, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [2, 2], pitch_mm: 2, angle: 0, direction: 1, pad1_mm: [2.28, 10.79], pads: [1], signals: [DC2]}
  - {ref: J16, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [2, 2], pitch_mm: 2, angle: 0, direction: 1, pad1_mm: [7.22, 14.05], pads: [1], signals: [DC3]}
study_geometry:
  basis: Thin display markers only. Diameters 1.3 to 2.1 mm distinguish posts, tabs and jack.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    basis: Two 1x4 jumper strips and two auxiliary columns each have four visible joints. Test one column.
    limits: Pitch inferred only. A 2 mm alternative scales lengths by 2/2.54. Check both axes on a sample.
  views:
  - image: Gallery 5 rear 950px
    source: HW-131 underside with USB at left. Measure the solder joints, excluding elevated rail tips.
    option: Single item, no selector
    face: rear
    error_px: 3
    straight_on: true
    axis: y
    pitch_points: [J7.1, J7.2, J7.3, J7.4]
    bounds_px: [214,320,738,631]
    points_px:
      J5.1: [720, 556]
      J5.2: [695, 556]
      J5.3: [670, 556]
      J5.4: [640, 556]
      J6.1: [311, 554]
      J6.2: [285, 554]
      J6.3: [260, 554]
      J6.4: [233, 554]
      J7.1: [566, 493]
      J7.2: [566, 519]
      J7.3: [566, 544]
      J7.4: [566, 570]
      J8.1: [538.5, 493]
      J8.2: [538.5, 519]
      J8.3: [538.5, 544]
      J8.4: [538.5, 570]
      J9.1: [407, 430]
      J9.2: [276, 430]
      J10.1: [377, 457]
      J11.1: [351, 457]
      J12.1: [331, 457]
      J13.1: [305, 457]
      J14.1: [665, 397]
      J15.1: [715, 429]
      J16.1: [665, 462]
      inset_L: [642,601]
      inset_R: [308,601]
      outer_L: [738,614]
      outer_R: [214,614]
      shell_axis: [341.5,430]
    rows:
      J5: {axis: x, points: [J5.1, J5.2, J5.3, J5.4]}
      J6: {axis: x, points: [J6.1, J6.2, J6.3, J6.4]}
      J7: {axis: y, points: [J7.1, J7.2, J7.3, J7.4]}
      J8: {axis: y, points: [J8.1, J8.2, J8.3, J8.4]}
      J9: {axis: x, points: [J9.1, J9.2]}
  - image: Gallery 3 upper panel 950px
    source: Front view of the eight rail solder joints and USB shell tabs. Exclude raised pin tips.
    option: Single item, no selector
    face: front
    error_px: 3
    straight_on: true
    paired_bounds:
      image: Gallery 5 rear 950px
      checks: [inset_L, inset_R, outer_L, outer_R, shell_axis]
      max_error_mm: 0.7
    bounds_px: [102,126,638,446]
    points_px:
      J1.1: [128, 305]
      J1.2: [157, 305]
      J2.1: [580, 305]
      J2.2: [609, 305]
      J3.1: [128, 409]
      J3.2: [157, 409]
      J4.1: [581, 409]
      J4.2: [609, 409]
      outer_L: [104,426]
      outer_R: [637,428]
      shell_axis: [510,240]
      inset_L: [198,413]
      inset_R: [542,413]
    rows:
      J1: {axis: x, points: [J1.1, J1.2]}
      J2: {axis: x, points: [J2.1, J2.2]}
      J3: {axis: x, points: [J3.1, J3.2]}
      J4: {axis: x, points: [J4.1, J4.2]}
  corroboration:
  - {option: "Single item, no selector", source: Same candidate pitch over three intervals in the opposite column, independent: false, mm: 7.62, error_mm: 0.6, span: [J8.1, J8.4]}
  - {option: "Single item, no selector", source: Three intervals on the left selector, independent: false, mm: 7.62, error_mm: 0.6, span: [J5.1, J5.4]}
  - {option: "Single item, no selector", source: Three intervals on the right selector, independent: false, mm: 7.62, error_mm: 0.6, span: [J6.1, J6.4]}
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
| Rail pairs · Rear posts with front solder joints | unmatched |
| Selector strips · Four posts each with yellow shunt | unmatched |
| Auxiliary header · Two columns of four posts | unmatched |
| USB-A socket · Four tails and two tabs | unmatched |
| Barrel jack · DC-in with three terminals | unmatched |
| Solder lands · USB tails and jack locations only | unmatched |
| Push switch · Six joints apparent | unmatched |
| Regulators · Seller describes 1117-5.0V and 1117-3.3V | unmatched |
| Indicator · Green LED | unmatched |
| Capacitor · Upright can | unmatched |
| Small passives · Values unknown | unmatched |
| [Selector pitch candidate · Assumed 2.54 mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
