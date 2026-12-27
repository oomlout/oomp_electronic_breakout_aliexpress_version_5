<!-- oomp:readme:start -->
# LM2596 adjustable step-down converter

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS LM2596

Estimated bodies with eleven markers. No copper, contact drills or routing.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/dc_to_dc/step_down/lm2596/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010001439374.html)

## Details

[oom.lt/3d2ea7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress) · BIP39 **diamond inside switch garage** · MD5-6 `3D2EA7` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_power_dc_to_dc_step_down_lm2596_48_mm_width_25_mm_height_blue_pcb_aliexpress)

PCB outline · 43.3 × 21.2 mm<br>
[Part folder](./) · `electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: dc_to_dc
taxonomy_5: step_down
taxonomy_6: lm2596
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
webpage_aliexpress: https://www.aliexpress.com/item/1005010001439374.html
title: LM2596 adjustable step-down converter
description: Blue LM2596 adjustable buck module with direct input and output solder
  contacts.
variant: 1PCS LM2596
sources:
  listing: https://www.aliexpress.com/item/1005010001439374.html
listing_review:
  checked: '2026-12-23'
  store: Shenzhen Yuxinxin Electronic Technology Co., Ltd Store
  selected_variant: 1PCS LM2596
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Seller describes IN+, IN−, OUT+, OUT− direct-solder contacts and an adjustable
    trimmer.
  - Seller claims 3–40 V input, 1.5–35 V output and recommends up to 2.5 A continuous
    with cooling above about 10 W; electrical limits are not verified.
  conflicts:
  - Title and description give different voltage endpoints and instructions; confirm
    device and actual operating limits.
  item: '1005010001439374'
open_questions:
- Measure board outline and four contact locations and dimensions; verify polarity,
  component marking, mounting and safe current.
part_number_aliexpress: '1005010001439374'
identity_evidence: Selected LM2596 option is described as an adjustable buck module
  and photographed as a blue PCB with a trimmer and input/output contacts.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1PCS LM2596
    images: 'Exact configured listing selected option, polarity diagram and rear gallery photograph.'
    observations: 'Blue converter shows four direct-solder power lands labelled IN+, IN-, OUT+, OUT- and two larger mounting holes; additional small holes are visible on the reverse. The adjustment trimmer and tall components are on the other face.'
    limits: 'Listing does not supply an independently verified PCB size, land dimensions, centres or mounting-hole measurements; polarity labels alone do not establish metric copper geometry.'
    needed: 'Measured selected PCB, four land centres and copper/drills, mounting holes and component envelope; verify chip marking and electrical ratings.'
study_review:
  checked: '2026-12-27'
  option: 1PCS LM2596
  evidence: >-
    Shenzhen Yuxinxin Electronic Technology Co., Ltd Store 1005010001439374.
    Read back Color 1PCS and Model Number LM2596. Gallery 1 shows two
    faces. Gallery 2, 3 and 4 show the component side with input at
    left. Gallery 3 and description 2 have 43.3 by 21.2 mm PCB arrows
    and 11.20 g, resolving the earlier scale gap. Gallery 5 has input
    at right with polarity, light and screw labels. Gallery 6 reverse
    has LM2596 DC-DC text, arrow, four corner lands, two large bores,
    two smaller pairs near the ends, trimmer joints and via arrays.
    Expanded Description 1 shows the front, 2 to 4 repeat gallery 3,
    4 and 6. Panel 5 shows the 100 50V and 220 35V cans, 470 inductor,
    five-lead IC with apparent LM2596S, trimmer, indicator and 102.
    Panel 6 repeats gallery 5. No manual seen.
  uncertainty: >-
    Title and description say 3 to 40 V, 1.5 to 35 V, description
    claims 2.5 A continuous, 3 A peak and no short protection. Adjustment
    guide says 4 to 35 V. Specification fields give 3.2 to 40 V, 1.25 to
    35 V and 2 A continuous. Graphics claim 96 percent versus 92 in
    text. Verify all ratings, polarity, isolation, thermal design,
    trimmer direction and IC before use. Check land sizes, drill and fit.
breakout_pcb_width: 43.3
breakout_pcb_height: 21.2
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-15.23,8.38],[15,-8.10]]
hole_diameter_mm: 3.3
coordinate_system: Component side, input left and positives up. Millimetres right and down from upper left. Mounting offsets right and up from centre.
geometry_evidence:
  front_reference:
    image: Gallery 3 at 800 square. Use input-side bore for registration.
    corners_px: [[252,239],[702,424],[595,612],[144,421]]
    corners_mm: [[0,0],[43.3,0],[43.3,21.2],[0,21.2]]
    via_px: [307,285]
    via_mm: [6.49,2.20]
    error_px: 4
  scale: >-
    Gallery 3 arrows run parallel to the two outside laminate edges
    below and at right. The light grey corner lands end at board edges.
    Exclude laminate thickness. Four pixels on front and three on rear.
    Allow 0.55 mm for registration, about one diagonal reading in
    the less clear front view. Rear reading uncertainty about 1.03 mm
    excludes seller tolerance and lens errors. Stack assumed 1.6 mm,
    square corners. Material and actual tolerances unknown.
  check: >-
    Mirror rear X only. Held-out H1 residual 0.071 mm. Front H2
    [541,564] maps to [37.13,18.93], 0.53 mm from reverse. Front
    input minus [167,413], output plus [679,431] and minus [591,593]
    give [1.43,19.56], [41.85,1.52], [42.18,19.64], within 0.36 mm
    of rear. Input plus obscured on front in 3 but named in 5. Use
    all rear centres. Both views use the same scale. Reproduce with
    kicad_agents.photo_measure and --via-reflection x.
  holes: >-
    Rear near-plane widths 35 and 36 px give 3.30 and 3.32 mm.
    Front at y285 x288 to 326 and y564 x522 to 561 give 3.33 and
    3.32 mm. Estimated upper and lower webs 0.57 and 0.85 mm within
    uncertainty. Verify both and screw head clearance by capacitors.
  contacts: >-
    Four light corner patches about 30 px wide or 3 mm. Centres
    measured on bright openings. Illustrate with inset 2.6 mm squares,
    actual edge gaps unresolved. Rear open pairs by cans about 15 px
    across and three filled joints about 17 px. Use 1.5 and 1.6 mm
    discs. Trimmer joints span 5.09 mm. Keep nets and drills unknown.
    Tiny regular via arrays excluded. No connector pitch assumed.
  clearance: >-
    Approximate centres from solder bases. Capacitors over rear pairs,
    trimmer over three rear joints, IC and inductor near front printed
    boxes. Inductor frame from about [371,506] to [499,566] on lower
    edge and [560,460] at right in gallery 3. Check component heights,
    underside solder, brass screw access and thermal clearance.
photo_metrology:
  views:
  - image: Gallery 6 rear at 800 square
    option: 1PCS LM2596
    source: Gallery 3 edge arrows. Hold out input-side bore. IN at right on rear, reflect X once.
    face: rear
    error_px: 3
    plane:
      px: [[146,372],[584,257],[658,442],[212,561]]
      mm: [[0,0],[43.3,0],[43.3,21.2],[0,21.2]]
      check_px: [527,293]
      check_mm: [36.81,2.20]
      max_error_mm: 0.55
    bounds_px: [[146,372],[584,257],[658,442],[212,561]]
    points_px:
      H1: [527,293]
      H2: [273,520]
      H1a: [509.5,293]
      H1b: [544.5,293]
      H2a: [255,520]
      H2b: [291,520]
      J1.1: [574.5,274.5]
      J2.1: [637,432]
      J3.1: [165,381]
      J4.1: [222,542]
      J5.1: [573,346]
      J6.1: [584,378]
      J7.1: [219,439]
      J8.1: [230,472]
      J9.1: [334,358]
      J10.1: [308,365]
      J11.1: [282,371]
electronics:
  function: Adjustable DC step-down module with four direct solder points.
  placement_assumption: Component side up. Input at left, adjuster toward upper edge.
  matching_notes: >-
    No fitted headers. No LM2596 or 3296 local match. OOMP SS34
    has a two-pad 4 mm footprint, symbol and model but diode code and
    package not verified. Do not substitute based on function alone.
  unknowns: Chip identity, diode type, ratings, feedback circuit, rear connections and thermal limits.
components:
- {item: Solder lands, quantity: 11, marking: Four power and seven rear positions, status: unmatched}
- {item: Regulator, quantity: 1, marking: Apparent LM2596S, status: unmatched}
- {item: Inductor, quantity: 1, marking: '470', status: unmatched}
- {item: Input capacitor, quantity: 1, marking: 100 50V, status: unmatched}
- {item: Output capacitor, quantity: 1, marking: 220 35V, status: unmatched}
- {item: Trimmer, quantity: 1, marking: Blue with brass screw, status: unmatched}
- {item: Diode, quantity: 1, marking: Dark body by lower edge, status: unmatched}
- {item: Indicator, quantity: 1, marking: By OUT positive, status: unmatched}
- {item: Passives, marking: Includes 102 by LED, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Input left, output right. Both positives up. Rear shown through PCB.
  numbering: Input and output pairs then rear pairs top down and rear triplet left to right.
  row_order: IN pair, OUT pair, A pair, B pair, T triplet.
  placement: All centres from underside reflected to component view.
  mounting_note: Thin edge webs at both bores. Check fastener clearance.
  land_location_note: Corner marks and rear discs show locations only. Copper and drill sizes unknown.
  model_note: Estimated bodies with eleven markers. No copper, contact drills or routing.
  pinout_note: Locations only. Check polarity and bore webs. Rear marks are not verified terminals.
  survey:
  - [Power, Four corner locations.]
  - [Rear, Two pairs and a triplet.]
  - [Check, Polarity and thin webs.]
  - [Markers, No copper or drills.]
  pin_names: {IN_POS: IN+, IN_NEG: IN-, OUT_POS: OUT+, OUT_NEG: OUT-}
  pin_descriptions:
    IN_POS: Positive input mark.
    IN_NEG: Input return mark.
    OUT_POS: Positive output mark.
    OUT_NEG: Output return mark.
    A1: Rear upper hole by input.
    A2: Rear lower hole by input.
    B1: Rear upper hole by output.
    B2: Rear lower hole by output.
    T1: Rear trimmer joint at left.
    T2: Rear centre trimmer joint.
    T3: Rear trimmer joint at right.
  connectors:
  - {ref: J1, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [2.6,2.6], pad1_mm: [1.49,1.58], pitch_mm: 2.6, angle: 0, direction: 1, pads: [1], signals: [IN_POS], ref_side: left}
  - {ref: J2, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [2.6,2.6], pad1_mm: [1.51,19.61], pitch_mm: 2.6, angle: 0, direction: 1, pads: [1], signals: [IN_NEG], ref_side: left}
  - {ref: J3, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [2.6,2.6], pad1_mm: [41.88,1.46], pitch_mm: 2.6, angle: 0, direction: 1, pads: [1], signals: [OUT_POS], ref_side: right}
  - {ref: J4, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [2.6,2.6], pad1_mm: [41.83,19.55], pitch_mm: 2.6, angle: 0, direction: 1, pads: [1], signals: [OUT_NEG], ref_side: right}
  - {ref: J5, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.5,1.5], pad1_mm: [4.17,9.02], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [A1], label_edge: left}
  - {ref: J6, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.5,1.5], pad1_mm: [4.32,12.64], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [A2], label_edge: left}
  - {ref: J7, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.5,1.5], pad1_mm: [38.88,8.96], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [B1], label_edge: right}
  - {ref: J8, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.5,1.5], pad1_mm: [38.94,12.65], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [B2], label_edge: right}
  - {ref: J9, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.6,1.6], pad1_mm: [25.99,3.71], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [T1], label_edge: top, ref_side: left}
  - {ref: J10, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.6,1.6], pad1_mm: [28.55,3.72], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [T2], label_edge: top}
  - {ref: J11, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.6,1.6], pad1_mm: [31.07,3.63], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [T3], label_edge: top, ref_side: right}
study_geometry:
  basis: >-
    Marker relief 0.04 mm for display only. Body footprints estimated
    from visible bases and rear registration. All heights assumed.
    Small passives, leads and underside solder relief omitted.
  contact_relief_mm: 0.04
  boxes:
  - [Regulator, charcoal, 13.9, 4.9, 0, 9.6, 8, 4.5]
  - [Tab, silver, 13.9, 0.65, 0, 8.8, 1.2, 0.5]
  - [Inductor, graphite, 27.8, 14.4, 0, 11.5, 11.4, 6.2]
  - [Trimmer, blue, 28.55, 3.72, 0, 9.2, 4.7, 9]
  - [Diode, charcoal, 12.27, 18.77, 0, 5.2, 2.7, 2.1]
  - [LED, ivory, 38.35, 1.58, 0, 1.5, 2.5, 0.8]
  cylinders:
  - [InputCap, silver, 4.25, 10.83, 0, 4, 10]
  - [OutputCap, silver, 38.91, 10.80, 0, 4, 10]
  - [Screw, yellow, 25.4, 3.72, 9, 1, 1]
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
| Solder lands · Four power and seven rear positions | unmatched |
| Regulator · Apparent LM2596S | unmatched |
| Inductor · 470 | unmatched |
| Input capacitor · 100 50V | unmatched |
| Output capacitor · 220 35V | unmatched |
| Trimmer · Blue with brass screw | unmatched |
| Diode · Dark body by lower edge | unmatched |
| Indicator · By OUT positive | unmatched |
| Passives · Includes 102 by LED | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
