<!-- oomp:readme:start -->
# MQ-2 gas sensor module

AI-generated CAD images and instructions. Errors possible.

## Summary

MQ-2

Approximate bodies. Bent pins omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/gas/mq_2/flying_fish/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008229848760.html)

## Details

[oom.lt/1c6d95](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress) · BIP39 **broccoli hole false scare** · MD5-6 `1C6D95`

PCB outline · 20 × 32 mm<br>
[Part folder](./) · `electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: gas
taxonomy_5: mq_2
taxonomy_6: flying_fish
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 61
webpage_aliexpress: https://www.aliexpress.com/item/1005008229848760.html
part_number_aliexpress: '1005008229848760'
sources:
  listing: https://www.aliexpress.com/item/1005008229848760.html
title: MQ-2 gas sensor module
description: Blue MQ-2 gas sensor board with metal sensing can and four-pin header.
variant: MQ-2
identity_evidence: Single MQ-2 blue Flying Fish with four contact strip, corner bores and rear trim.
  Delivery colour remains unverified.
listing_review:
  checked: '2026-12-27'
  item: '1005008229848760'
  store: Realpoy Module Wholesale Store
  selected_variant: MQ-2
  source: Visible AliExpress item and selected option.
  observations:
  - MQ-2 marking on can. Gallery 1 and 3 with four joints, labelled reverse and four corner bores
    across both views. Description panel gives dimensions.
  conflicts:
  - Gallery 2 has a different via pattern. No mixing with first and third images.
open_questions:
- Confirm delivered colour, measured PCB, bores and sensor-can clearance. Check pin order on sample.
- Confirm sensor marking and electrical characteristics.
recovery_attempts:
- checked: '2026-12-23'
  option: MQ-2
  images: Exact configured listing selected option and seller description.
  observations: MQ-2 selection depicts a blue Flying Fish carrier with four header contacts, corner
    holes and raised sensing can; the seller explicitly says blue or green PCB is shipped randomly.
  limits: No selected blue PCB dimensions or independent header pitch are stated, and the elevated
    metal can is not a coplanar reference. Random colour also prevents assuming a delivered board
    matches the blue example.
  needed: Measured blue example with bare outline, holes, header centres and physical pin order,
    plus sensor-can envelope and confirmed supplied variant.
- checked: '2026-12-27'
  option: MQ-2 (requested, unavailable)
  images: Visible in-app browser on the configured item. No gallery or selectable option.
  observations: AliExpress reports item 1005006966187922 unavailable in the current UK location.
    No blue MQ-2 variant or gallery to verify.
  limits: Earlier observations cannot establish the current option or release the study.
  needed: Restore access to the original listing or provide scaled photos of the blue MQ-2, including
    all four joints, board edges and sensor height.
registration_history:
- title: MQ-2 gas sensor module
  description: Blue MQ-2 gas sensor board with metal sensing can and four-pin header.
  variant: MQ-2 option, Flying Fish blue PCB
  identity_evidence: Selected option is explicitly MQ-2 among multiple MQ sensor variants; selected
    image shows blue board marked Flying Fish, cylindrical metal sensor and four-pin header.
  listing_review:
    checked: '2026-12-22'
    item: '1005006966187922'
    store: Shop1103833384 Store
    selected_variant: MQ-2
    source: Exact AliExpress listing in visible in-app browser and selected option image.
    observations:
    - Photographs show the sensing can on one side and a potentiometer and comparator circuitry on
      the reverse.
    - Other MQ-series sensor variants share similar board photographs but have different sensing
      elements.
    - Expanded seller description says blue or green PCB is shipped at random and supplies no module
      dimensions or pin order.
    conflicts:
    - Blue PCB is pictured for the MQ-2 selection, but the description says board colour is shipped
      randomly blue or green.
  sources:
    listing: https://www.aliexpress.com/item/1005006966187922.html
  webpage_aliexpress: https://www.aliexpress.com/item/1005006966187922.html
  part_number_aliexpress: '1005006966187922'
  id: electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress
  changed: '2026-12-27'
  reason: Original unavailable in UK. Previous listing also warned of random board colour.
  comparison: Single MQ-2 blue Flying Fish with four contact strip, corner bores and rear trim. Delivery
    colour remains unverified.
study_review:
  checked: '2026-12-27'
  option: MQ-2
  evidence:
  - Realpoy Module Wholesale Store 1005008229848760. Single model. Gallery 1 shows MQ-2 and Flying Fish, blue carrier and solder joints. Gallery 2 shows a cleaner but different via pattern. Gallery 3 shows reverse pin order, bent strip and trim control.
  - Description panel 1 gives 32 L by 20 W by 22 H, four holes, 5 V and 150 mA, AO and active-low DO. Model field MQ-2. Generic regulator fields. Manual Sef0d57355284403fa8af49ba7e90f7d4m.pdf is generic compliance information.
  uncertainty: Confirm actual delivered colour, comparator marking, clearance both sides, heater current and output levels. No calibration or safety rating established.
breakout_pcb_width: 20
breakout_pcb_height: 32
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-7.63,13.56],[7.83,13.43],[-7.71,-13.86],[7.77,-13.97]]
hole_diameter_mm: 3.1
coordinate_system: Can up. Header along lower short edge. Millimetres right and down from upper left. Bores right and up from centre.
geometry_evidence:
  scale: >-
    Interpret product L and W as approximate PCB dimensions in mm.
    Front header span 7.55 mm vs 7.62 candidate confirms scale.
    Do not use raised can or free pin ends. Assume square corners,
    1.6 mm thickness. Unknown material and tolerances.
  check: >-
    Gallery 1 far corner estimated by extending [108,393] to
    [250,233] and [670,395] to [502,319]. Gallery 3 hidden corner
    estimated along edges through [286,131] [480,332] and
    [492,655] [519,596]. Reflect rear X once. Allow 0.8 mm for two
    readings at roughly 0.08 mm per pixel plus hidden corner error.
    H1 and H4 seen on both faces agree within 0.13 mm. Use H2 from
    rear only. Do not mix the different via pattern in gallery 2.
  bores: >-
    Front inner rim widths x135 to 183 at y385, 605 to 651 at
    404 and 497 to 545 at 559 give 3.08 to 3.16 mm. Assume fourth
    bore same size. Verify thin webs especially near header.
  contacts: >-
    Reverse AO DO GND VCC left to right, so VCC at left on can
    side. Marker positions show solder centres. Allow for bent pins
    below PCB projecting beyond lower edge and trim access on rear.
  clearance: >-
    Approximate base near [334,360] on gallery 1. Rear trim near
    [502,418] and IC near [442,493] on gallery 3. Height split
    uncertain. Do not use product height as bare can height.
photo_metrology:
  views:
  - image: Gallery 1 can face 800 square
    option: MQ-2
    face: front
    error_px: 4
    source: Product outline in description panel 1. Check exposed upper left bore from gallery 3.
    plane:
      px: [[108,393],[268,214],[670,395],[534,598]]
      mm: [[0,0],[20,0],[20,32],[0,32]]
      check_px: [159,385]
      check_mm: [2.37,2.56]
      max_error_mm: 0.8
    bounds_px: [[108,393],[268,214],[670,395],[534,598]]
    points_px:
      H1: [159,385]
      H3: [521,559]
      H4: [629,404]
      J1.1: [557,519]
      J1.2: [576,494]
      J1.3: [595,467]
      J1.4: [611,444]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4]}
  - image: Gallery 3 comparator face 800 square
    option: MQ-2
    face: rear
    error_px: 5
    source: Same outline. Check lower right front bore from gallery 1 after X reflection.
    plane:
      px: [[163,333],[286,131],[586,444],[492,655]]
      mm: [[0,0],[20,0],[20,32],[0,32]]
      check_px: [483,611]
      check_mm: [2.23,29.97]
      max_error_mm: 0.8
    bounds_px: [[163,333],[286,131],[586,444],[492,655]]
    points_px:
      H1: [298,180]
      H2: [205,337]
      H4: [483,611]
electronics:
  function: Gas sensor carrier with analogue output and adjustable threshold.
  placement_assumption: Metal mesh on front. Trim control and header body on rear.
  matching_notes: OOMP right-angle long and short four-position strips both have symbol, model and footprint on 2.54 mm pitch. Fitted length unknown.
  unknowns: Check comparator type, heater and supply, output levels and calibration.
components:
- {item: Bent header, quantity: 1, status: unmatched, marking: Four rear positions}
- {item: Sensor, quantity: 1, status: unmatched, marking: MQ-2}
- {item: Comparator, quantity: 1, status: unmatched, marking: Eight leads}
- {item: Trimmer, quantity: 1, status: unmatched, marking: Blue}
- {item: Indicators, quantity: 2, status: unmatched, marking: Rear LEDs}
- {item: Passives, status: unmatched, marking: Rear chip parts}
interface:
  kind: mixed
  mask: Blue
  orientation: Can facing up. Bent pins exit below lower edge.
  numbering: Left to right viewed from can side.
  row_order: VCC GND DO AO.
  placement: Read reverse legend then reflect once.
  mounting_note: Verify thin webs and access to rear adjuster.
  land_location_note: Solder locations only. Pin reach unverified.
  model_note: Approximate bodies. Bent pins omitted.
  pinout_note: Verify supply and logic levels. Check rear clearance.
  pin_descriptions:
    VCC: Supply and heater input.
    GND: Common return.
    DO: Threshold output.
    AO: Analogue output.
  survey:
  - [Strip, VCC at left on can side.]
  - [Rear, Check trim clearance.]
  - [Output, Verify levels.]
  - [Height, Check both faces.]
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Bent header, location_only: true, face: rear, location_basis: Four joints. Strip fitted on reverse., pad1_mm: [6.36,30.44], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3,4], signals: [VCC,GND,DO,AO], label_edge: bottom}
study_geometry:
  basis: Estimated body envelopes. Heights assumed. Illustrative marker relief.
  contact_relief_mm: 0.04
  cylinders:
  - [Sensor, silver, 10.2, 11.4, 0, 9.5, 14]
  boxes:
  - [Trim, blue, 4.5, 24, -8.1, 7.5, 7, 6.5]
  - [Comparator, charcoal, 13, 23.1, -3.1, 4, 5, 1.5]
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
| Bent header · Four rear positions | unmatched |
| Sensor · MQ-2 | unmatched |
| Comparator · Eight leads | unmatched |
| Trimmer · Blue | unmatched |
| Indicators · Rear LEDs | unmatched |
| Passives · Rear chip parts | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
