<!-- oomp:readme:start -->
# MAX3232 RS232 to TTL female DB9 adapter

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

RS232 Female option

15 rear markers only. Bodies, copper and drills omitted. Check DB9 overhang.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/serial/rs232_ttl/max3232/db9_female/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008264187706.html)

## Details

[oom.lt/3e3093](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress) · BIP39 **dilemma loyal world banner** · MD5-6 `3E3093`

PCB outline · 31.1 × 26.7 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: serial
taxonomy_5: rs232_ttl
taxonomy_6: max3232
taxonomy_7: db9_female
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 48
webpage_aliexpress: https://www.aliexpress.com/item/1005008264187706.html
part_number_aliexpress: '1005008264187706'
sources:
  listing: https://www.aliexpress.com/item/1005008264187706.html
title: MAX3232 RS232 to TTL female DB9 adapter
description: Blue RS232 to TTL serial converter with female right-angle DB9 connector.
variant: RS232 Female option
identity_evidence: Seller title identifies MAX3232 and option identifies female RS232;
  image shows blue PCB with right-angle D-sub connector facing outward and a header
  on the opposite edge.
breakout_pcb_width: 31.1
breakout_pcb_height: 26.7
geometry_evidence:
  prior: Seller image labels 31.3 by 28.0 mm. Arrows detached on assembly photo. Supersede old unconfirmed PCB values.
  scale: >-
    Rotate gallery 5 rear to TTL up and mirror X once. At three assumed 2.54 mm steps
    in 84.4 px, laminate estimates 31.05 x 26.71 mm. Reading allowances 2.96 and
    2.63 mm. Gallery 6 gives 31.19 x 27.26 mm with 3.56 and 3.20 mm uncertainty.
    Use larger gallery 5 and retain the other as a consistency check. Both may
    share artwork. Material unknown, square corners and 1.6 mm thickness assumed.
  bores: >-
    White apertures at both upper corners in gallery 5, bright cores equivalent to
    26.2 and 25.5 px above 218 on all RGB channels, approximately 2.36 and
    2.30 mm. Gallery 6 right aperture 19.4 px or about 2.5 mm. Estimate 2.4 mm
    for display, excluding silver surrounds. Verify plating and use. Projected
    centres rounded to [1.7,1.9] and [28.8,1.6] from upper left. Minimum nominal
    web 0.4 mm. All X and Y webs, host and lug edge margins are within photo
    uncertainty. No screw, drill or clearance recommendation.
  serial: >-
    Five-tail span 11.06 and 11.11 mm, four-tail span 8.45 and 8.47 mm.
    Estimate 3.05 mm between row axes. Two distinct retention joints about
    48 by 23 px in gallery 5, 25.08 mm between centres. No grounding assumed.
    Front header legends viewed directly. A and B indices describe solder
    positions left to right, not numbered sockets or signal assignments.
  projection: >-
    In gallery 5, shell lip endpoints near [495,596] and [604,506] project near
    Y 35 to 36 mm in the PCB frame, posts by [414,638] and [656,431] near
    Y 33 to 34 mm. Allow roughly 9 mm beyond bottom in this view. Gallery 6
    suggests less, about 7 mm. Off-plane parallax and height unknown. Socket
    faces outward parallel to board. Plug approaches from +Y. Verify complete
    envelope, jackscrews, TTL post length and cable clearance on a specimen.
listing_review:
  checked: '2026-12-22'
  item: '1005008264187706'
  store: HONGWEIWEI Factory Store
  selected_variant: RS232 Female
  source: Exact AliExpress listing in visible in-app browser, selected option image
    and seller specifications.
  observations:
  - DB9 is on one edge, projects outward parallel to the board, and the opposite edge
    carries the logic header.
  - Seller specifies 3.3 to 5 V supply.
  - Expanded seller description lists TTL signals TX RX VCC GND but does not establish
    their physical order; reverse image shows four header solder joints and nine D-sub
    solder joints.
  - A buyer review reports TX/RX labels may describe what to connect rather than signal
    direction; this is an unverified report.
  conflicts:
  - Title also mentions MAX232; verify the fitted chip marking.
  - Physical header signal order and DB9 contact mapping are not legible in the selected
    listing photos; TX/RX direction is disputed by a buyer.
open_questions:
- Confirm DB9 socket contacts and pin numbering, connector dimensions, hole centres,
  header signals and exact PCB dimensions on a physical sample.
- Obtain a clear selected-board pin map or physically trace all four TTL pins and
  the nine D-sub contacts; resolve the buyer-reported TX/RX direction ambiguity.

metrology_retry_2026_12_23:
  source: Exact RS232 Female listing, expanded seller description, front and reverse images.
  observations:
  - Enlarged component-side image with header above chip reads VCC, RXD, TXD, GND along the fitted four-pin row from left to right; RX/TX direction remains unverified.
  - Rear view distinguishes nine D-sub solder tails in two staggered rows from the four header tails; mating contacts and tail-to-socket numbering remain unverified.
  limits: Seller 31.3 by 28.0 mm arrows in the oblique image do not definitively terminate at both bare PCB edges; DB9 body and retaining hardware obscure the boundary. No independent reference span establishes that plane.
  needed: Bare PCB dimensions and perpendicular rear view or measured tail positions; verify socket mating order and TX/RX direction.
recovery_attempts:
  - checked: '2026-12-23'
    option: RS232 Female
    images: 'Exact configured listing and enlarged dimensioned option photograph.'
    observations: 'The 31.3 mm arrows run parallel to the rear PCB edge but are detached from it; the 28.0 mm arrow extends toward the DB9 shell and mounting hardware without witness lines isolating bare PCB edges. Rear image shows four host joints and nine staggered D-sub tails; front legends read VCC RXD TXD GND in the documented orientation.'
    limits: 'Neither arrow clearly defines an unobscured bare-board plane and there is no independent coplanar check; socket mating order and host RX/TX direction remain separate questions.'
    needed: 'Measured bare PCB and unoccluded reverse joint coordinates, with socket-to-tail mapping and verified host signal direction.'
  - checked: '2026-12-27'
    option: RS232 Female
    images: Gallery 1 and 7 dimension art, 2 to 4 chip face, 5 full rear, 6 both faces. Description repeats 1 to 6.
    observations: TTL row and two staggered rows plus separate shell attachments are measurable from below.
    limits: Front arrows have no witness lines. Provisional scale only. Unknown socket mating correspondence.
    needed: Measure the board alone, pitch, plated hole openings, shell projection and host direction.
study_review:
  checked: '2026-12-27'
  option: RS232 Female
  cache: web_aliexpress/20261227T152039954363Z
  evidence:
  - Re-selected HONGWEIWEI Factory Store item 1005008264187706. Seven gallery positions and six description images, no further face views or manual.
  - Gallery 1 shows MAX3232 on U1, VCC RXD TXD GND with header above chip. Seller title also mentions MAX232. Verify fitted part and suffix.
  - The seller lists TX RX VCC GND as functions. Use physical silk order and keep RXD and TXD direction unresolved. Seller supply and output wording differs.
  - Images 5 and 6 show the four host joints, nine socket tails and two separate elongated shell fixings. All rear markers shown through the component side.
  uncertainty: Assumed scale. Verify both corner holes, header edge, lugs, mating contact mapping, voltage and signal direction on hardware.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008264187706.html
  option: RS232 Female
  question: Can socket spacing independently check the host grid and assembly depth?
  sources:
  - url: https://akizukidenshi.com/goodsaffix/DMR-09SGG.pdf
    status: candidate
    match: Right angle nine-way female staggered five and four tails with side screws. No exact vendor or tab match.
    finding: >-
      Akizuki C-00645 drawing DMR-09SGG shows 2.77 mm pitch, 2.84 mm between
      rows, 24.99 +/-0.25 mm screw span, shell width 30.80 +/-0.38 mm and
      8.08 mm to PCB edge from four-way row. Compare the observed 7.2 mm edge
      distance in gallery 5. Screw positions do not define rear lug dimensions.
    use: Plausibility check only. No socket pin, hole, body, or fastener transfer.
  - url: https://www.cybertice.com/product/548/max3232-rs232-to-ttl-serial-converter-module-%E0%B9%82%E0%B8%A1%E0%B8%94%E0%B8%B9%E0%B8%A5%E0%B9%81%E0%B8%9B%E0%B8%A5%E0%B8%87%E0%B8%AA%E0%B8%B1%E0%B8%8D%E0%B8%8D%E0%B8%B2%E0%B8%93-rs232-%E0%B9%80%E0%B8%9B%E0%B9%87%E0%B8%99-ttl-uart-3-3v-5-5v-%E0%B8%AB%E0%B8%B1%E0%B8%A7-db9-f
    status: candidate
    match: MAX3232 DB9 female module. Same bare edges and variant unconfirmed.
    finding: Approximate 31.3 x 28 mm repeated, without clear bare-board endpoints.
    use: No independent calibration.
  next_check: Confirm socket vendor, projection and tail map. Confirm the host pitch and bare board with a specimen.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    basis: Fitted straight four-pin TTL header. Compare with the staggered serial tails.
    limits: Assumed pitch only. If 2 mm, scale all lengths by 2/2.54. Measure the actual carrier.
  views:
  - image: Gallery 5, 800 x 800 rear
    option: RS232 Female
    source: HONGWEIWEI solder side. Host row uppermost, reflect X once.
    face: rear
    straight_on: true
    error_px: 3
    corners_px: [[166,372],[420,146],[619,364],[360,596]]
    axis: x
    pitch_points: [J1.1, J1.2, J1.3, J1.4]
    points_px:
      H1: [422,173]
      H2: [195,370]
      J1.1: [334,239]
      J1.2: [312,257]
      J1.3: [291,276]
      J1.4: [270,294]
      J2.1: [460,354]
      J2.2: [437,375]
      J2.3: [414,395]
      J2.4: [392,415]
      J2.5: [369,436]
      J3.1: [472,389]
      J3.2: [449,410]
      J3.3: [425,430]
      J3.4: [401,450]
      J4.1: [531,318]
      J5.1: [322,501]
    rows:
      J1: {axis: x, points: [J1.1, J1.2, J1.3, J1.4]}
      J2: {axis: x, points: [J2.1, J2.2, J2.3, J2.4, J2.5]}
      J3: {axis: x, points: [J3.1, J3.2, J3.3, J3.4]}
  - image: Gallery 6, 800 x 800 rear in lower half
    option: RS232 Female
    source: HONGWEIWEI solder side. Host row uppermost, reflect X once.
    face: rear
    straight_on: true
    error_px: 2.5
    corners_px: [[315,441],[544,365],[611,567],[378,644]]
    axis: x
    pitch_points: [J1.1, J1.2, J1.3, J1.4]
    points_px:
      H1: [538,384]
      H2: [335,448]
      J1.1: [461,400]
      J1.2: [442,407]
      J1.3: [423,413]
      J1.4: [405,420]
      J2.1: [510,514]
      J2.2: [490,521]
      J2.3: [470,527]
      J2.4: [450,534]
      J2.5: [428,542]
      J3.1: [509,541]
      J3.2: [488,547]
      J3.3: [467,554]
      J3.4: [446,561]
      J4.1: [569,510]
      J5.1: [381,570]
    rows:
      J1: {axis: x, points: [J1.1, J1.2, J1.3, J1.4]}
      J2: {axis: x, points: [J2.1, J2.2, J2.3, J2.4, J2.5]}
      J3: {axis: x, points: [J3.1, J3.2, J3.3, J3.4]}
  corroboration:
  - {option: RS232 Female, source: Compare DMR-09SGG four intervals only. No revision match., independent: false, mm: 11.08, error_mm: 0.3, span: [J2.1, J2.5]}
  - {option: RS232 Female, source: Compare DMR-09SGG three intervals only., independent: false, mm: 8.31, error_mm: 0.3, span: [J3.1, J3.4]}
  - {option: RS232 Female, source: Compare DMR-09SGG front fastener spacing with observed rear lug spacing., independent: false, mm: 24.99, error_mm: 0.25, span: [J4.1, J5.1]}
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.4
mounting_holes: [[-13.85,11.45],[13.25,11.75]]
coordinate_system: Chip face, TTL above, socket below. Millimetres right and down from upper left except bore offsets right and up from centre.
electronics:
  function: Level conversion between a TTL serial header and a female RS232 port.
  placement_assumption: TTL row along top, female connector opening out of bottom edge. View solder side through PCB.
  matching_notes: >-
    Local OOMP straight four-way header has symbol, four pads, 2.54 mm grid
    and model. Right angle alternatives disagree with upright strip. No matching
    OOMP D-sub found. No transfer of footprint, drill, or tail numbers.
  unknowns: Trace both serial directions, socket contacts, shell grounding, D1 function and logic levels. Verify actual IC.
components:
- {item: TTL header, quantity: 1, marking: VCC RXD TXD GND, status: unmatched}
- {item: Female D-sub, quantity: 1, marking: 9P, status: unmatched}
- {item: Solder lands, quantity: 2, marking: Shell retention joints, status: unmatched}
- {item: Converter, quantity: 1, marking: U1 MAX3232 family, status: unmatched}
- {item: Capacitors, quantity: 5, marking: C1 to C5, status: unmatched}
- {item: Diode and resistor, marking: D1 and R1, status: unmatched}
- {item: Pitch comparison, marking: Grid only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
interface:
  kind: mixed
  mask: Blue
  guide_layout: indexed_rows
  key_columns: 1
  orientation: Chip face. TTL above, socket below.
  numbering: Left to right by row, then left and right shell joints.
  row_order: TTL, five tails, four tails, then lugs.
  placement: J2 and J3 share one DB9 socket. Rear joints through front.
  mounting_note: Two estimated holes. Verify webs, shell and fasteners.
  land_location_note: Two oblong retention joints. Construction and grounding unknown.
  model_note: 15 rear markers only. Bodies, copper and drills omitted. Check DB9 overhang.
  pinout_note: Rear joints only. Tail IDs are local. Verify RXD and TXD direction.
  survey:
  - [Host, VCC RXD TXD GND.]
  - [Socket, Five plus four tails.]
  - [Lugs, Two separate anchors.]
  - [Check, Host direction and shell fit.]
  pin_descriptions:
    VCC: Supply. Check voltage.
    RXD: RXD silk. Check flow.
    TXD: TXD silk. Check flow.
    GND: Ground marking.
    A1: Inner tail 1. Untraced.
    A2: Inner tail 2. Untraced.
    A3: Inner tail 3. Untraced.
    A4: Inner tail 4. Untraced.
    A5: Inner tail 5. Untraced.
    B1: Outer tail 1. Untraced.
    B2: Outer tail 2. Untraced.
    B3: Outer tail 3. Untraced.
    B4: Outer tail 4. Untraced.
    LUGL: Left shell anchor.
    LUGR: Right shell anchor.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: TTL header, location_only: true, face: rear, location_basis: Four TTL solder joints. Pad geometry unknown., pad1_mm: [11.55,1.05], pitch_mm: 2.54, marker_mm: 1.3, angle: 90, direction: 1, pads: [1,2,3,4], signals: [VCC,RXD,TXD,GND]}
  - {ref: J2, family: contact_row, id: study_contact_row_5, inventory_item: Female D-sub, location_only: true, face: rear, location_basis: Inner five solder joints of the socket., pad1_mm: [10,16.45], pitch_mm: 2.76, marker_mm: 1.5, angle: 90, direction: 1, pads: [1,2,3,4,5], signals: [A1,A2,A3,A4,A5]}
  - {ref: J3, family: contact_row, id: study_contact_row_4, inventory_item: Female D-sub, location_only: true, face: rear, location_basis: Outer four solder joints on same socket., pad1_mm: [11.25,19.5], pitch_mm: 2.81, marker_mm: 1.5, angle: 90, direction: 1, pads: [1,2,3,4], signals: [B1,B2,B3,B4]}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, outline: rect, face: rear, size_mm: [4.3,2.1], pitch_mm: 2.1, angle: 0, direction: 1, pad1_mm: [3,18.3], pads: [1], signals: [LUGL]}
  - {ref: J5, family: solder_land, id: study_solder_land, location_only: true, outline: rect, face: rear, size_mm: [4.3,2.1], pitch_mm: 2.1, angle: 0, direction: 1, pad1_mm: [28.1,18.1], pads: [1], signals: [LUGR]}
study_geometry:
  basis: Illustrative contacts and approximate bounding boxes of shell solder. No physical pad sizes. Relief for display only.
  contact_relief_mm: 0.05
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
| TTL header · VCC RXD TXD GND | unmatched |
| Female D-sub · 9P | unmatched |
| Solder lands · Shell retention joints | unmatched |
| Converter · U1 MAX3232 family | unmatched |
| Capacitors · C1 to C5 | unmatched |
| Diode and resistor · D1 and R1 | unmatched |
| [Pitch comparison · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
