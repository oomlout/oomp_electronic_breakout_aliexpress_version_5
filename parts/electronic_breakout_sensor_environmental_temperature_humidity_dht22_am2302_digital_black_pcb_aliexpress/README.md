<!-- oomp:readme:start -->
# DHT22 AM2302 temperature and humidity module

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

DHT22 AM2302 1PCS carrier and cable

Eight locations. Approximate case and tab. No wiring, contact drills or cable.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/dht22_am2302/digital/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012659003301.html)

## Details

[oom.lt/169c9f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress) · BIP39 **bird top useful project** · MD5-6 `169C9F`

PCB outline · 13.9 × 28.09 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: temperature_humidity
taxonomy_6: dht22_am2302
taxonomy_7: digital
taxonomy_8: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 90
webpage_aliexpress: https://www.aliexpress.com/item/1005012659003301.html
part_number_aliexpress: '1005012659003301'
sources:
  listing: https://www.aliexpress.com/item/1005012659003301.html
title: DHT22 AM2302 temperature and humidity module
description: DHT22 sensor on a black three-pin carrier with a three-wire lead.
variant: DHT22 AM2302 1PCS carrier and cable
identity_evidence: Seller title and image identify DHT22 AM2302 sensor on a three-pin
  black carrier.
listing_review:
  checked: '2026-12-22'
  item: '1005012659003301'
  store: Nextronics Store
  selected_variant: 1PCS
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - White vented sensor on a black PCB with three exposed header pins and a supplied
    three-wire cable.
  - A mounting hole is visible near the header end.
  - Seller description states overall size 38 x 15 x 10 mm and 3.3–5 V; whether length
    includes projecting sensor tab is unclear.
  - Seller names VCC, GND and Data but does not map them to the physical three-pin
    header.
  conflicts: []
open_questions:
- Verify PCB and sensor dimensions, mounting hole, cable connector and three signal
  labels.
- Separate bare PCB dimensions from overall 38 x 15 x 10 mm and establish physical
  header order.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1PCS
    images: 'Exact configured listing selected sensor and cable image and rear gallery view.'
    observations: 'The vented sensor housing projects beyond the black PCB; the reverse view shows its carrier footprint and a separate white housing tab. Three header pins and a carrier hole are visible. Seller 38 x 15 x 10 mm is an overall module size.'
    limits: 'The housing overhang prevents treating the overall length as bare PCB length; no independent bare-board scale or physical VCC/GND/data order is supplied.'
    needed: 'Measured bare PCB and sensor/tab overhang, header and mounting-hole centres and physical signal order.'
study_review:
  checked: '2026-12-27'
  option: 1PCS
  evidence: >-
    Nextronics Store 1005012659003301. Selected and read back Color 1PCS,
    a quantity selector. This study covers the single PCB bore version
    in gallery 2 to 6 and all six expanded Description panels. Gallery 2
    and panel 1 show the vented white sensor and separate jumper sockets.
    With sensor up the front marks are + I/O - and the rear reads + OUT -
    after reflection. Gallery 3, 4 and 6 show three header joints, C1,
    R1, four sensor joints, a row of three unused rings, a pair flanking
    a square window inside a circular outline with plus at left, empty R2
    and a vacant three-pad component site. Gallery 5 shows bent pins.
    Gallery 1 cover has OUT on front, a red wire and an EXTRA opening
    beside minus. Do not combine it with the detailed photos. No revision
    choice offered. Description panel 3 confirms no extra corner opening.
    Gallery 3 to 6 repeat in panels 2 and 4 to 6. No manual seen.
    Seller gives 38 by 15 by 10 mm, 3.3 to 5 V, 0 to 100 percent RH
    within 2 percent RH and -40 to 80 C within 0.5 C. Response claims
    under 5 and 20 seconds respectively. Hall Sensor and Metal entries
    do not identify this sensor or the laminate.
  uncertainty: >-
    Check received revision before use. Cover differs. Verify pitch,
    opening, window, tab, supply order and unused contacts on sample.
    Seller figures are claims only. Cable colours do not establish mapping.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005012659003301.html
  option: 1PCS
  question: Is the body size also the bare board size, and does the rear support a separate window?
  sources:
  - url: https://3dandy.com/product/1836/dht22-digital-temperature-and-humidity-sensor-am2302-modulepcb-with-cable-for-arduino
    status: candidate
    match: sin1653 reverse shows a similar square window, circular outline, three rings, bent header and one opening. Passive positions differ.
    finding: Picture shows 43 by 15 including header and tab, text 28.2 by 13.1 by 10 mm with no bare endpoints.
    use: Support separation of assembly and PCB only. Do not transfer dimensions.
  - url: https://www.blue-pcb.com/products/dht22-am2302-digital-temperature-and-humidity-sensor-module
    status: candidate
    match: SainSmart 10588217 and 10588218 rear show a window, two flanking rings, three unused contacts and the same polarity. Square header pads and silk differ.
    finding: Sensor backing visible through square window. Carrier shorter than body plus tab.
    use: Interpret window and extra contacts only. No dimension or electrical transfer.
  - url: https://pcbkit.io/parts/dht22_module
    status: conflict
    match: Similar three pins but different perimeter and no matching rear shown.
    finding: Lists a 2.54 mm header and a 37 by 16 mm board, inconsistent with primary bare aspect.
    use: Pitch lead only. Reject outline transfer.
  - url: https://www.satistronics.com/shop/180814-dht22-am2302-digital-temperature-and-humidity-sensor-pcb-module-with-cable-for-arduino-2231
    status: candidate
    match: Same advertised DHT22 cable module family, exact revision unresolved.
    finding: 28.2 by 13.1 by 10 mm and 2.6 mm hole claimed. Endpoints uncertain.
    use: Plausibility comparison only. Dimensions may share a source with 3DAndy.
  next_check: Confirm one-hole version and window, measure the board and housing independently, check header and spare pad connectivity.
breakout_pcb_width: 13.9
breakout_pcb_height: 28.09
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: [[0,0],[13.9,0],[13.9,28.09],[0,28.09]]
  cutouts:
  - [[4.23,3.27],[8.90,3.27],[8.90,8.20],[4.23,8.20]]
mounting_holes: [[0.12,-8.095]]
hole_diameter_mm: 2.65
coordinate_system: Sensor tab at top, plus left. Millimetres right and down from bare upper left. Bore right and up from centre.
geometry_evidence:
  scale: >-
    Gallery 3 rear, face-on within two pixels. Edges near 99 and 100 px
    across and 201 px long. Header joints project to 2.47 and 2.61 mm
    gaps using assumed 2.54 mm pitch. Three empty rings span 5.15 mm,
    outer sensor leads 7.91 mm. Reading allowance 2.35 by 4.10 mm before
    pitch error. Stock 1.6 and square corners assumed. Material, router
    radius and tolerances unknown. Verify 1.16 mm header to edge.
  check: >-
    Gallery 4 rear 800 square corners [538,384] [472,493] [243,365]
    [309,258] mapped to this rectangle then mirrored once. Solder bases
    [275,334] [287,316] [300,296], H1 [326,337], open triplet [374,397]
    [386,377] [398,357], flanking pair [436,439] [472,378] differ by
    under 0.2 mm from gallery 3. Allow 3 px for oblique reading.
    Checks position and revision only, not absolute scale.
  openings: >-
    H1 inner width 19 px gives 2.65 mm excluding annular metal. No
    second PCB bore in the detail series. A to D trace square window
    inside white silk. Straighten opposite sides. Gallery 4 bright
    opening [485,401] [462,439] [422,417] [446,379] gives about 4.9 by
    4.8 mm displaced up to 0.9 mm, possibly parallax to the white body.
    Verify router corners and roughly 1 mm from left ring centre to cut.
    Circular silk around the window is not a circular board cut.
  clearance: >-
    Gallery 3 tab opening near [398,515], end near [398,537]. Apparent
    extension about 9.6 mm. Gallery 2 body about 244 px across vs
    222 px PCB at double zoom. Approximate width 15 mm. Assume centred
    case and allow lateral offset. Reserve room for tab above, grille,
    rear passives and projecting pins. Tab bore is in plastic. Omit it
    from PCB and do not locate a fastener from the housing estimate.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin
    pitch_mm: 2.54
    basis: Bent three-way header and separate jumper sockets on the detail photos. Use rear solder bases only. Compare the triplet, sensor row and second rear photo.
    limits: A 2 mm pitch would shrink both axes by 21 percent and imply a much narrower sensor assembly. Multiply lengths by true pitch divided by 2.54. Check on sample.
  views:
  - image: Gallery 3 rear at 800 square
    option: 1PCS
    source: Near normal black PCB face. Start at lower right so header ends below. Mirror X once. Exclude white sensor and edge shadow.
    face: rear
    straight_on: true
    axis: x
    error_px: 2
    corners_px: [[453,460],[354,474],[326,275],[424,261]]
    pitch_points: [J1.1,J1.2,J1.3]
    points_px:
      J1.1: [359.5,278.6]
      J1.2: [377,276.1]
      J1.3: [395.5,273.5]
      H1: [382,310]
      H1a: [372.5,310]
      H1b: [391.5,310]
      J2.1: [367.5,368.5]
      J2.2: [385.6,366]
      J2.3: [404,363.4]
      J3.1: [370,426.4]
      J3.2: [424.5,418.2]
      A: [380.6,446.6]
      B: [413.6,442]
      C: [409.2,407]
      D: [376,411.5]
      Sensor1: [357.5,353]
      Sensor2: [376,351]
      Sensor3: [394.5,348]
      Sensor4: [413.5,345]
      C1: [351,318.5]
      R1: [410,311.5]
      R2: [351,382]
      Unfilled: [426,370]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3]}
      J2: {axis: x, points: [J2.1,J2.2,J2.3]}
      J3: {axis: x, points: [J3.1,J3.2]}
electronics:
  function: Seller identifies digital humidity and temperature sensing. Verify protocol and pull-up.
  placement_assumption: Vents up, bent pins below. Cable shown separately. Keep housing and tab unobstructed.
  matching_notes: >-
    Short and long OOMP three-way right-angle headers have matching
    candidate grid, symbols and STEP. Bend and drills unknown. No local
    DHT22 match. The two spare groups look like alternate component
    sites. Record as locations only. R2 and unpopulated three-land
    pattern are component pads, no evidence of user jumpers.
  unknowns: Sensor revision, R1 value, C1 value, spare nets, polarity and cable wiring.
components:
- {item: Bent header, quantity: 1, marking: Plus I/O minus, status: unmatched}
- {item: Short candidate, marking: Assumed grid, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin}
- {item: Long candidate, marking: Verify reach, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin}
- {item: Spare row, quantity: 3, marking: Below window, status: unmatched}
- {item: Spare pair, quantity: 2, marking: Plus at left, status: unmatched}
- {item: Sensor, quantity: 1, marking: DHT22 per seller, status: unmatched}
- {item: Rear passives, quantity: 2, marking: R1 C1, status: unmatched}
- {item: Empty sites, quantity: 2, marking: R2 and three pads, status: unmatched}
- {item: Jumper cable, quantity: 1, marking: Three wires, status: unmatched}
interface:
  kind: mixed
  mask: Black
  orientation: Sensor up, plus left. One-bore detail version.
  numbering: Header then empty triplet then window pair, each left to right.
  row_order: POS DATA NEG then A1 to A3 and B1 B2.
  placement: Rear solder joints and open rings reflected to front.
  mounting_note: One PCB bore. Plastic tab projects above the board.
  model_note: Eight locations. Approximate case and tab. No wiring, contact drills or cable.
  pinout_note: One-bore version only. Check revision and polarity. Spare rings may be component sites.
  survey:
  - [Version, Cover has extra hole.]
  - [Header, Plus at left.]
  - [Data, I/O or OUT.]
  - [Spare, Five unused rings.]
  pin_names: {POS: '+', DATA: OUT, NEG: '-'}
  pin_descriptions:
    POS: Plus mark. Check supply.
    DATA: I/O front. OUT on rear.
    NEG: Minus mark. Check return.
    A1: Spare left. Net unknown.
    A2: Spare centre. Net unknown.
    A3: Spare right. Net unknown.
    B1: Left of window by plus.
    B2: Right of window. Check net.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_3, inventory_item: Bent header, location_only: true, face: rear, location_basis: Gallery 3 solder joints. Pitch assumed., pad1_mm: [4.57,26.93], pitch_mm: 2.54, marker_mm: 1.1, angle: 90, direction: 1, pads: [1,2,3], signals: [POS,DATA,NEG], label_edge: bottom}
  - {ref: J2, family: contact_row, id: study_contact_row_3, inventory_item: Spare row, location_only: true, face: rear, location_basis: Gallery 3 three empty rings below window., pad1_mm: [3.92,14.32], pitch_mm: 2.575, marker_mm: 1.05, angle: 90, direction: 1, pads: [1,2,3], signals: [A1,A2,A3], label_edge: inline}
  - {ref: J3, family: contact_row, id: study_contact_row_2, inventory_item: Spare pair, location_only: true, face: rear, location_basis: Gallery 3 rings either side of window., pad1_mm: [3.13,6.3], pitch_mm: 7.7, marker_mm: 1.05, angle: 90, direction: 1, pads: [1,2], signals: [B1,B2], label_edge: top}
study_geometry:
  basis: >-
    Approximate 15 mm vented body and solid tab with illustrative ribs.
    Assume 8.3 mm overall sensor height from seller assembly size.
    Tab hole, rear parts and grille detail omitted. Bent pins simplified.
    Rear silver marks locate contacts only.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 7.11, 26.93, 0, 7.62, 2.54, 2.5]
  - [Pin1, silver, 4.57, 31.2, 1, 0.6, 6, 0.6]
  - [Pin2, silver, 7.11, 31.2, 1, 0.6, 6, 0.6]
  - [Pin3, silver, 9.65, 31.2, 1, 0.6, 6, 0.6]
  - [Sensor, ivory, 6.95, 5.8, 0, 15, 20, 7.5]
  - [Tab, ivory, 6.95, -6.9, 0, 12, 5.4, 2]
  - [Grille, graphite, 6.95, 5.8, 7.5, 12, 14, 0.05]
  - [Rib1, ivory, 6.95, -0.8, 7.55, 12, 0.75, 0.75]
  - [Rib2, ivory, 6.95, 1.4, 7.55, 12, 0.75, 0.75]
  - [Rib3, ivory, 6.95, 3.6, 7.55, 12, 0.75, 0.75]
  - [Rib4, ivory, 6.95, 5.8, 7.55, 12, 0.75, 0.75]
  - [Rib5, ivory, 6.95, 8, 7.55, 12, 0.75, 0.75]
  - [Rib6, ivory, 6.95, 10.2, 7.55, 12, 0.75, 0.75]
  - [Rib7, ivory, 6.95, 12.4, 7.55, 12, 0.75, 0.75]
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
| Bent header · Plus I/O minus | unmatched |
| [Short candidate · Assumed grid](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify reach](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Spare row · Below window | unmatched |
| Spare pair · Plus at left | unmatched |
| Sensor · DHT22 per seller | unmatched |
| Rear passives · R1 C1 | unmatched |
| Empty sites · R2 and three pads | unmatched |
| Jumper cable · Three wires | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
