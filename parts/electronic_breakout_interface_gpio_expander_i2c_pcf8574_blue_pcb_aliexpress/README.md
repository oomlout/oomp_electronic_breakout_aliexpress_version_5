<!-- oomp:readme:start -->
# PCF8574 I2C GPIO expander, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Blue PCF8574 board from selected 5PCS pack; one board is the catalogued item.

26 contact markers only. Bodies, shunts, pin drills and copper omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/gpio_expander/i2c/pcf8574/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005011587328224.html)

## Details

[oom.lt/ffa543](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress) · BIP39 **zero claw version allow** · MD5-6 `FFA543`

PCB outline · 15.2 × 47.5 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: gpio_expander
taxonomy_5: i2c
taxonomy_6: pcf8574
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 27
webpage_aliexpress: https://www.aliexpress.com/item/1005011587328224.html
part_number_aliexpress: '1005011587328224'
sources:
  listing: https://www.aliexpress.com/item/1005011587328224.html
title: PCF8574 I2C GPIO expander, blue PCB
description: Eight-bit I2C GPIO expander with accessible port header, address jumpers
  and bus connectors.
variant: Blue PCF8574 board from selected 5PCS pack; one board is the catalogued item.
identity_evidence: Selected 5PCS option and gallery show a blue board marked PCF8574,
  yellow port header, address jumpers and four-pin bus connections.
listing_review:
  checked: '2026-12-22'
  item: '1005011587328224'
  store: Shop1104077326 Store
  selected_variant: 5PCS
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and seller description.
  observations:
  - Gallery shows long blue PCB with an eight-port side header, three yellow jumper
    shunts and end bus connectors.
  - Reverse image labels P0 through P7 and additional interface connections; photo
    order must be verified.
  - Seller describes I2C eight-bit expansion and bus cascading via header and socket.
  - The 1PCS option showed sold out; the 5PCS option was available at review.
  conflicts: []
open_questions:
- Measure PCB dimensions, header pitch, connector heights and edge clearances.
- Confirm PCF8574 marking, exact connector pin order and jumper address settings on
  the physical board.
- Confirm operating voltage and whether all headers are preinstalled.
study_review:
  checked: '2026-12-27'
  option: 5PCS
  evidence:
  - Shop1104077326 Store, item 1005011587328224. Selected pack confirmed before and after review. One board per study.
  - Gallery 1 group, 2 and 3 connector views, 4 underside, 5 straight front, 6 socket end. Gallery 7 five-pack, 8 to 10 other quantities.
  - Expanded description repeats gallery 5, claims eight-bit I2C cascading. No board size or voltage rating. Generic supply field n/a.
  - Rear shows P0 through P7 then INT, two four-way bus rows and all nine selector joints. Shunts obscure the upper selector positions on front.
  uncertainty: Pitch inferred only. Confirm all positions and margins, pin functions, voltage, shunt links and clearances on a sample.
previous_study_review:
  date: '2026-12-23'
  listing_url: https://www.aliexpress.com/item/1005011587328224.html
  selected_option: 5PCS
  observations:
  - Exact configured listing shows a narrow blue PCF8574 module, a 4-pin male bus
    header labelled VCC GND SDA SCL, a 4-position female socket at the opposite end,
    three address jumpers and a side contact strip.
  - Seller describes an I2C 8-bit parallel interface, cascaded using header/socket;
    images do not establish individual side-strip functions or all electrical continuity.
  - Listing description gives no board dimensions or measured connector positions.
  blocker: Board dimensions, contact centers and side-strip pin mapping are not supported
    by the listing. Obtain measured bare-board images and continuity/pin mapping before
    an interface study; distinguish the socket and jumper contacts.

recovery_attempts:
- checked: '2026-12-23'
  option: '5PCS'
  images: 'Selected pack, gallery front and reverse, enlarged front panel in expanded description.'
  observations: 'Both end bus rows have four positions; the enlarged component face labels VCC GND SDA SCL. Side strip has additional positions beyond the eight I/O channels. Three fitted yellow shunts are separate address-configuration features. The rear marks P0 through P7.'
  limits: 'Seller supplies no bare PCB dimensions or independently documented pin pitch; rear remains oblique and the caps and end socket hide some individual contacts. No supported pixel-to-mm calibration or complete contact correspondence.'
  needed: 'Measure bare board and all side/end contact centres, or provide ruler-scaled front and back images with shunts removed; verify continuity independently.'
- checked: '2026-12-27'
  option: 5PCS
  images: Primary capture 20261227T132934771435Z. Gallery 5 front repeated in description. Gallery 4 underside. Gallery 7 selected pack.
  observations: Front end joints and long straight bare edges are clear. Reverse shows all 26 solder joints. The bus ends have the same four labels and the port strip ends in INT.
  limits: Undocumented pitch. Use contact markers and keep mechanical and electrical checks open.
  needed: Confirm pitch across eight side intervals and measure the board, clipped corners, address settings and both bus envelopes.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005011587328224.html
  option: 5PCS
  question: Is there a matching bare board size or published connector pitch?
  sources:
  - url: https://www.open-electronics.org/product/in-out-expansion-board/
    status: candidate
    match: PCF8574, cascading male and female bus connectors. Revision and bare edges unknown.
    finding: 55 by 16 by 11 mm size. No bare PCB endpoints.
    use: Possible assembled envelope only. No dimensions transferred.
  - url: https://stack2learn.de/zusatzmodule/i2c-001-pcf8574-expander-modul/
    status: conflict
    match: PCF8574 with three address jumpers but I2C-001 V1.00 and different aspect ratio.
    finding: 30 by 51 mm board.
    use: Reject for this narrow carrier.
  - url: https://www.futurlec.com/mini-pcf8574.shtml
    status: conflict
    match: Same IC family on a different carrier.
    finding: 45 by 55 mm.
    use: Reject for different aspect ratio.
  next_check: Measure bare outline and P0 to INT on the selected board. Retain provisional scale.
geometry_evidence:
  scale: >-
    Front gallery 5. Four J3 solder joints span 101 px for three assumed 2.54 mm intervals.
    7.62/101 mm per px gives 15.24 by 47.53 mm for a 202 by 630 px laminate.
    Use 15.2 by 47.5 mm with four estimated 1 mm corner clips from the visible 13 to 15 px bevels.
    Board thickness 1.6 mm for display. Material and tolerances unknown.
    If pitch is 2 mm, rescale lengths by 2/2.54. Independently measure before use.
  registration: >-
    Rear gallery 4 socket at top. Fit four bare edge lines excluding the thickness shadow.
    Reflect X once. Eight bus joints in all four quadrants withheld from the edge fit agree
    to within 0.18 mm. This checks relative registration only. P0 to INT spans 20.5 mm
    against 20.32 expected. Selector span about 4.9 to 5.0 mm against 5.08 expected.
    No independent metric standard. Tiny vias at corners do not establish mounting bores.
  connectors: >-
    J1 P0 to P7 then INT. J3 male at bottom and J5 female at top both read VCC GND SDA SCL
    left to right. Three upright address columns share a 3 by 3 array. J2, J4 and J6 are
    local study references for left, middle and right. The minus, A2 and plus markings
    by the left bank do not establish bit order across the bank. Shunts appear over the
    top two rows. Keep nine separate positions. No continuity inferred.
    J1 centres are only about 1.3 mm from the left edge and J3 about 3 mm from the bottom.
    The 2.24 mm rear X reading allowance exceeds the J1 edge margin. J3 Y allowances of 3.48 mm front and 4.28 mm rear exceed its margin. Check all edge positions before fitting.
    The male pins project about 6 mm below the board and the socket mouth is near the
    top edge. Verify plug insertion, component heights and mating clearance physically.
electronics:
  function: Eight port lines and interrupt with two I2C bus connectors and three selectors.
  placement_assumption: Component side with female socket up, male header down and J1 at left.
  matching_notes: >-
    Local four-pin right-angle short and long headers have the observed count and plausible pitch.
    The short candidate has a horizontal 1x04 model, 1 mm drills and 1.7 mm pads. Pin length
    and hole geometry unverified. It cannot represent the female socket. Straight 1x09 and
    1x03 headers have the right nominal pitch but a single 1x03 cannot represent the selector
    assembly. No confirmed footprint. All locations are provisional.
  unknowns: Confirm chip suffix, supply, pull-ups, polarity, INT behaviour and all address settings.
components:
- {item: Port strip, quantity: 1, marking: Nine yellow posts P0 to INT, status: unmatched}
- {item: Address block, quantity: 1, marking: Three by three posts with three links, status: unmatched}
- {item: Male bus, quantity: 1, marking: J3 bent four-pin, status: unmatched}
- {item: Female bus, quantity: 1, marking: J5 four-way socket, status: unmatched}
- {item: Expander, quantity: 1, marking: PCF8574 board silk and 16 leads, status: unmatched}
- {item: Resistors, quantity: 2, marking: R1 and R2 values unverified, status: unmatched}
- {item: Pitch candidate, marking: Assumed 2.54 mm grid only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin}
breakout_pcb_width: 15.2
breakout_pcb_height: 47.5
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: [[1,0],[14.2,0],[15.2,1],[15.2,46.5],[14.2,47.5],[1,47.5],[0,46.5],[0,1]]
mounting_holes: []
coordinate_system: Socket up on component face. Positions in mm from top left, positive right and down.
interface:
  kind: mixed
  mask: Blue
  guide_layout: indexed_rows
  orientation: Chip side. Socket up, male pins down, port strip at left.
  numbering: J1 runs P0 to INT. Read down each selector and across each bus.
  row_order: Port, socket, male bus, then selectors from left to right.
  placement: J2, J4 and J6 are local column references for one address block.
  mounting_note: No mounting holes identified. Check bevels and edge gaps.
  model_note: 26 contact markers only. Bodies, shunts, pin drills and copper omitted.
  pinout_note: Estimated locations. Verify wiring, jumper settings and polarity.
  survey:
  - [Ports, J1 ends at INT after P7.]
  - [Selectors, Three links. Check bit order.]
  - [Bus, VCC to SCL at both ends.]
  - [Outline, Check pitch and clipped corners.]
  pin_names: {MV: VCC, MG: GND, MD: SDA, MC: SCL, FV: VCC, FG: GND, FD: SDA, FC: SCL}
  pin_descriptions:
    P0: Port 0 input or output.
    P1: Port 1 input or output.
    P2: Port 2 input or output.
    P3: Port 3 input or output.
    P4: Port 4 input or output.
    P5: Port 5 input or output.
    P6: Port 6 input or output.
    P7: Port 7 input or output.
    INT: Interrupt line.
    L1: Left selector, upper.
    L2: Left selector, centre.
    L3: Left selector, lower.
    M1: Middle selector, upper.
    M2: Middle selector, centre.
    M3: Middle selector, lower.
    R1: Right selector, upper.
    R2: Right selector, centre.
    R3: Right selector, lower.
    MV: Male bus supply.
    MG: Male bus ground.
    MD: Male bus data.
    MC: Male bus clock.
    FV: Socket supply.
    FG: Socket ground.
    FD: Socket data.
    FC: Socket clock.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_9
    inventory_item: Port strip
    location_only: true
    location_basis: Nine joints with port legends and final INT. Drill and copper unknown.
    pad1_mm: [1.3, 18.45]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    signals: [P0, P1, P2, P3, P4, P5, P6, P7, INT]
  - ref: J5
    family: contact_row
    id: study_contact_row_4
    inventory_item: Female bus
    location_only: true
    location_basis: Four socket tails from VCC to SCL. Drill and copper unknown.
    pad1_mm: [3.4, 10.1]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [FV, FG, FD, FC]
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Male bus
    location_only: true
    location_basis: Four bent posts from VCC to SCL. Drill and copper unknown.
    pad1_mm: [3.4, 44.5]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [MV, MG, MD, MC]
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Address block
    location_only: true
    location_basis: Left jumper column under the yellow shunt. Drill and copper unknown.
    pad1_mm: [7.7, 16]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [L1, L2, L3]
  - ref: J4
    family: contact_row
    id: study_contact_row_3
    inventory_item: Address block
    location_only: true
    location_basis: Middle jumper column in rear solder array. Drill and copper unknown.
    pad1_mm: [10.25, 16]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [M1, M2, M3]
  - ref: J6
    family: contact_row
    id: study_contact_row_3
    inventory_item: Address block
    location_only: true
    location_basis: Right jumper column in rear solder array. Drill and copper unknown.
    pad1_mm: [12.8, 16]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [R1, R2, R3]
study_geometry:
  basis: All 26 contacts are drawing markers of 1.2 mm diameter only. Relief for display.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin
    pitch_mm: 2.54
    basis: J3 has four solder positions in the straight-on view. Compare spacing with the mating bus socket and nine-way side header.
    limits: Candidate grid only. A 2 mm header would scale lengths by 2/2.54. Check the board and every row on a sample.
  views:
  - image: Gallery 5, front 960 px
    source: Bare edges excluding projecting connector bodies. Read both four-position bus rows at laminate level.
    option: 5PCS
    face: front
    error_px: 3
    bounds_px: [374,199,576,829]
    straight_on: true
    axis: x
    pitch_points: [J3.1, J3.2, J3.3, J3.4]
    points_px:
      J3.1: [419,789]
      J3.2: [453,789]
      J3.3: [487,789]
      J3.4: [520,789]
      J5.1: [419,333]
      J5.2: [453,333]
      J5.3: [487,333]
      J5.4: [521,333]
    rows:
      J3: {axis: x, points: [J3.1, J3.2, J3.3, J3.4]}
      J5: {axis: x, points: [J5.1, J5.2, J5.3, J5.4]}
  - image: Gallery 4, rear 960 px
    source: Joint centres at PCB. Socket end up. Reflect X once after intersecting the straight edge segments.
    option: 5PCS
    face: rear
    error_px: 3
    paired_bounds:
      image: Gallery 5, front 960 px
      checks: [J3.1, J3.2, J3.3, J3.4, J5.1, J5.2, J5.3, J5.4]
      max_error_mm: 0.65
    edge_samples_px:
      top: [[110,376],[185,326],[266,273]]
      right: [[300,276],[530,478],[794,712]]
      bottom: [[631,858],[717,794],[793,736]]
      left: [[112,404],[337,610],[603,855]]
    points_px:
      J1.1: [462,446]
      J1.2: [490,469]
      J1.3: [518,493]
      J1.4: [547,518]
      J1.5: [576,544]
      J1.6: [604,569]
      J1.7: [633,596]
      J1.8: [662,621]
      J1.9: [691,649]
      J2.1: [358,478]
      J2.2: [385,501]
      J2.3: [413,525]
      J3.1: [732,727]
      J3.2: [700,750]
      J3.3: [667,773]
      J3.4: [635,797]
      J4.1: [326,500]
      J4.2: [354,524]
      J4.3: [381,548]
      J5.1: [347,382]
      J5.2: [316,404]
      J5.3: [284,426]
      J5.4: [252,448]
      J6.1: [294,522]
      J6.2: [321,546]
      J6.3: [348,571]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9]}
      J2: {axis: y, points: [J2.1, J2.2, J2.3]}
      J3: {axis: x, points: [J3.1, J3.2, J3.3, J3.4]}
      J4: {axis: y, points: [J4.1, J4.2, J4.3]}
      J5: {axis: x, points: [J5.1, J5.2, J5.3, J5.4]}
      J6: {axis: y, points: [J6.1, J6.2, J6.3]}
  corroboration:
  - {option: 5PCS, source: Female socket J5 spans three intervals on both faces, independent: false, mm: 7.62, error_mm: 0.45, span: [J5.1, J5.4]}
  - {option: 5PCS, source: J1 P0 through INT on the rear spans eight intervals, independent: false, mm: 20.32, error_mm: 0.55, span: [J1.1, J1.9]}
  - {option: 5PCS, source: Three exposed joints under the left selector, independent: false, mm: 5.08, error_mm: 0.45, span: [J2.1, J2.3]}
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
| Port strip · Nine yellow posts P0 to INT | unmatched |
| Address block · Three by three posts with three links | unmatched |
| Male bus · J3 bent four-pin | unmatched |
| Female bus · J5 four-way socket | unmatched |
| Expander · PCF8574 board silk and 16 leads | unmatched |
| Resistors · R1 and R2 values unverified | unmatched |
| [Pitch candidate · Assumed 2.54 mm grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
