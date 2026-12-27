<!-- oomp:readme:start -->
# INA219 current and voltage monitor breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

Red PCB with dual side connectors and R100 shunt

14 drawing-only positions. Copper, drills, fitted bodies and internal contacts omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina219/dual_side_connector/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007039602344.html)

## Details

[oom.lt/8b83af](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress) · BIP39 **merit buddy upper office** · MD5-6 `8B83AF`

PCB outline · 20 × 16.4 mm<br>
[Part folder](./) · `electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: power_monitor
taxonomy_5: current_voltage
taxonomy_6: ina219
taxonomy_7: dual_side_connector
taxonomy_8: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 40
webpage_aliexpress: https://www.aliexpress.com/item/1005007039602344.html
part_number_aliexpress: '1005007039602344'
sources:
  listing: https://www.aliexpress.com/item/1005007039602344.html
title: INA219 current and voltage monitor breakout
description: Red INA219 I2C power monitor with two side connectors and unpopulated two-pin terminal position.
variant: Red PCB with dual side connectors and R100 shunt
identity_evidence: Seller title identifies INA219; image shows red PCB, central R100 shunt, dual side
  sockets and two terminal holes. Description spells chip INA19, likely a typo, but chip marking is not
  independently legible.
breakout_pcb_width: 20
breakout_pcb_height: 16.4
geometry_evidence:
  initial: Seller dimension image gives 20 by 16 mm; description gives 20 by 16.4 mm. Verify physical
    board before modelling.
  estimate: Gallery 6 X 0.087 and Y 0.086 mm per pixel. About 0.3 to 0.4 mm reading uncertainty excluding
    distortion. Front top corners about 2 mm radius. Lower ear radii about 2.35 mm from 54 px. White bore
    openings about 33 px. Notches about 14 px wide with tops at Y348. Centre tongue spans X261 to 353
    and ends at Y380. Front host pitch about 2.55 mm, terminal span 2.6 mm, tail gaps 0.95 to 1.04 mm.
  limits: Check outline, bore diameter and web, socket retention pads, plug keying, power polarity, A0/A1
    state, pullups and shunt rating on specimen. Material, stack and tolerances unknown.
  profile: Illustrative symmetric circular fits through photographed tangencies. Ear radii 2.35 mm, notch
    return radius 0.65 mm and tongue fillets about 1 mm. Estimated 0.9 mm radial bore web. Verify before
    drilling.
listing_review:
  checked: '2026-12-22'
  item: '1005007039602344'
  store: HZWDONE Store
  selected_variant: Sole pictured red board
  source: Exact AliExpress listing in visible in-app browser, image gallery and expanded seller description.
  observations:
  - Image places the R100 shunt centrally between the side connectors and above the two terminal holes.
  - Seller says terminal block is not included and specifies a 0.1 ohm shunt.
  conflicts:
  - Height is 16 mm in image versus 16.4 mm in description; description says INA19 while title says INA219.
open_questions:
- Verify chip marking, terminal orientation, connector families and pitches, shunt, dimensions and ratings
  on a sample.
- Check outline, bore diameter and web, socket retention pads, plug keying, power polarity, A0/A1 state,
  pullups and shunt rating on specimen.
study_review:
  checked: '2026-12-23'
  option: Sole pictured red board
  evidence:
  - HZWDONE Store single board, gallery 1-6, expanded specifications and description. Front zoom reads
    A219 and R100. Rear reads INA219 Current Sensor v1.1. Seller text INA19 conflicts with title. Terminal
    block explicitly excluded. White sockets fitted, four-way strip loose.
  - Gallery 5 with ears up reads VCC GND SCL SDA across lower edge. Rotate 180 degrees then mirror X once.
    Rear A0/A1 link pairs and I2C pullup area are configuration features. No evidence of power polarity
    or mating pin order.
  - Front 6 and rear 5 give 230 px width and 190 or 191 px height. At 20 mm width this gives 16.52 or
    16.61 mm. Prefer 16.4 mm description over 16 mm graphic. Shorter alternative shifts bores about 0.34
    mm.
  uncertainty: Check outline, bore diameter and web, socket retention pads, plug keying, power polarity,
    A0/A1 state, pullups and shunt rating on specimen.
photo_metrology:
  views:
  - image: Gallery 6 front, 514 x 497 viewport
    option: Sole pictured red board
    source: 20 mm arrow, 16.4 mm description. Use outer extremities including ears.
    face: front
    straight_on: true
    size_mm:
    - 20
    - 16.4
    bounds_px:
    - 192
    - 192
    - 422
    - 382
    error_px: 1.5
    points_px:
      J1.1:
      - 263
      - 205
      J1.2:
      - 292
      - 205
      J1.3:
      - 322
      - 205
      J1.4:
      - 351
      - 205
      J2.1:
      - 292
      - 347
      J2.2:
      - 322
      - 347
      J3.1:
      - 249
      - 247
      J3.2:
      - 249
      - 259
      J3.3:
      - 249
      - 270
      J3.4:
      - 249
      - 282
      J4.1:
      - 365
      - 247
      J4.2:
      - 365
      - 259
      J4.3:
      - 365
      - 270
      J4.4:
      - 365
      - 282
      H1:
      - 219
      - 355
      H2:
      - 395
      - 355
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
      J2:
        axis: x
        points:
        - J2.1
        - J2.2
      J3:
        axis: y
        points:
        - J3.1
        - J3.2
        - J3.3
        - J3.4
      J4:
        axis: y
        points:
        - J4.1
        - J4.2
        - J4.3
        - J4.4
  - image: Gallery 5 rear, 514 x 497 viewport rotated 180 degrees
    option: Sole pictured red board
    source: Seller size 20 x 16.4 mm. Rotate by 180 using (514-x,497-y) before rear mirror.
    face: rear
    straight_on: true
    size_mm:
    - 20
    - 16.4
    bounds_px:
    - 92
    - 114
    - 322
    - 305
    error_px: 2
    points_px:
      J1.1:
      - 251
      - 128
      J1.2:
      - 222
      - 128
      J1.3:
      - 192
      - 128
      J1.4:
      - 163
      - 128
      J2.1:
      - 222
      - 269
      J2.2:
      - 192
      - 269
      H1:
      - 295
      - 277
      H2:
      - 119
      - 277
previous_study_review:
  checked: '2026-12-23'
  option: Sole pictured red board
  evidence:
  - Seller diagram shows 20 x 16 mm outline while description says 20 x 16.4 mm; board has two mounting
    bores with deep adjacent outline cut-ins, two four-position side sockets, an R100 shunt, four exposed
    host contacts and two exposed power-terminal contacts.
  - Rear image labels four host positions VCC GND SCL SDA in one viewing direction; seller says terminal
    block not included. A0/A1 address solder positions appear on reverse.
  - Photo does not establish side-socket family, internal contact order or continuity; the detailed notch,
    bore and power contact dimensions are not provided. Existing study outline generator is rectangular.
  blocker: Measure notched PCB and bore/contact coordinates; identify each socket and physical pin order,
    terminal polarity and A0/A1 contact construction; implement/test nonrectangular outline and socket
    support before study.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -7.65
  - -5.85
- - 7.65
  - -5.85
coordinate_system: Component face, four host positions above R100, ears below. Origin upper left, mm,
  X right, Y down. Bore offsets from centre, Y up.
electronics:
  function: INA219 current and voltage monitor breakout per seller.
  placement_assumption: Component face, four host positions above R100, ears below.
  matching_notes: OOMP four-way 2.54 mm through header has unsupported copper and is loose. JST SH SM04B-SRSS-TB
    candidate has 1 mm pads, symbol and model, but neither shell nor anchoring pattern verified. Keep
    solder tails only.
  unknowns: Check outline, bore diameter and web, socket retention pads, plug keying, power polarity,
    A0/A1 state, pullups and shunt rating on specimen.
components:
- item: Solder lands
  marking: Four host and two power locations
  status: unmatched
  quantity: 6
- item: Side sockets
  marking: White four-way, outward openings
  status: unmatched
  quantity: 2
- item: Loose pin header
  marking: Four-way
  status: unmatched
  quantity: 1
- item: Monitor IC
  marking: A219 marking, INA219 on rear
  status: unmatched
  quantity: 1
- item: Shunt
  marking: R100
  status: unmatched
  quantity: 1
- item: Configuration and passives
  marking: A0 A1 and pullup markings
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component face, four host positions above R100, ears below.
  numbering: Horizontal rows left to right, vertical rows top to bottom.
  row_order: J2 polarity unknown. J3 and J4 show tails only. Verify plug order.
  placement: Gallery 6 X 0.087 and Y 0.086 mm per pixel. About 0.3 to 0.4 mm reading uncertainty excluding
    distortion. Front top corners about 2 mm radius. Lower ear radii about 2.35 mm from 54 px. White bore
    openings about 33 px. Notches about 14 px wide with tops at Y348. Centre tongue spans X261 to 353
    and ends at Y380. Front host pitch about 2.55 mm, terminal span 2.6 mm, tail gaps 0.95 to 1.04 mm.
  mounting_note: Two estimated 2.9 mm bores. Check both ears and notches.
  model_note: 14 drawing-only positions. Copper, drills, fitted bodies and internal contacts omitted.
  pinout_note: J2 polarity unknown. J3 and J4 show tails only. Verify plug order.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Solder lands
    location_only: true
    location_basis: Exposed host holes, rear silk and loose header.
    pad1_mm:
    - 6.17
    - 1.15
    pitch_mm: 2.55
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - J1_1
    - J1_2
    - J1_3
    - J1_4
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solder lands
    location_only: true
    location_basis: Two exposed holes below shunt, terminal excluded.
    pad1_mm:
    - 8.7
    - 13.35
    pitch_mm: 2.6
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - J2_1
    - J2_2
    label_edge: bottom
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Side sockets
    location_only: true
    location_basis: Four PCB tails visible in gallery 1 and 6. Mating order unknown.
    pad1_mm:
    - 4.96
    - 4.75
    pitch_mm: 1.01
    marker_mm: 0.48
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - J3_1
    - J3_2
    - J3_3
    - J3_4
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Side sockets
    location_only: true
    location_basis: Four PCB tails visible in gallery 1 and 6. Mating order unknown.
    pad1_mm:
    - 15.04
    - 4.75
    pitch_mm: 1.01
    marker_mm: 0.48
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - J4_1
    - J4_2
    - J4_3
    - J4_4
  pin_names:
    J1_1: VCC
    J1_2: GND
    J1_3: SCL
    J1_4: SDA
    J2_1: P1
    J2_2: P2
    J3_1: L1
    J3_2: L2
    J3_3: L3
    J3_4: L4
    J4_1: R1
    J4_2: R2
    J4_3: R3
    J4_4: R4
  pin_descriptions:
    J1_1: Supply marking. Verify voltage.
    J1_2: Ground marking. Check continuity.
    J1_3: I2C clock marking.
    J1_4: I2C data marking.
    J2_1: Power contact. Polarity unknown.
    J2_2: Power contact. Polarity unknown.
    J3_1: Left socket tail 1. Function unknown.
    J3_2: Left socket tail 2. Function unknown.
    J3_3: Left socket tail 3. Function unknown.
    J3_4: Left socket tail 4. Function unknown.
    J4_1: Right socket tail 1. Function unknown.
    J4_2: Right socket tail 2. Function unknown.
    J4_3: Right socket tail 3. Function unknown.
    J4_4: Right socket tail 4. Function unknown.
  survey:
  - - Host
    - VCC GND SCL SDA on rear
  - - Power
    - Two contacts, polarity unknown
  - - Sockets
    - Four tails each, bodies omitted
  - - Outline
    - Check ears and 16.4 mm height
study_geometry:
  contact_relief_mm: 0.04
  basis: Marker diameter and 0.04 mm relief are illustrative. Assume 1.6 mm thickness. 14 drawing-only
    positions. Copper, drills, fitted bodies and internal contacts omitted.
hole_diameter_mm: 2.9
breakout_outline:
  outer:
  - - 2
    - 0
  - - 18
    - 0
  - via:
    - 19.414
    - 0.586
    to:
    - 20
    - 2
  - - 20
    - 14.05
  - via:
    - 17.65
    - 16.4
    to:
    - 15.3
    - 14.05
  - via:
    - 14.65
    - 13.4
    to:
    - 14
    - 14.05
  - - 14
    - 15.2
  - via:
    - 13.707
    - 15.907
    to:
    - 13
    - 16.2
  - - 7
    - 16.2
  - via:
    - 6.293
    - 15.907
    to:
    - 6
    - 15.2
  - - 6
    - 14.05
  - via:
    - 5.35
    - 13.4
    to:
    - 4.7
    - 14.05
  - via:
    - 2.35
    - 16.4
    to:
    - 0
    - 14.05
  - - 0
    - 2
  - via:
    - 0.586
    - 0.586
    to:
    - 2
    - 0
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
| Solder lands · Four host and two power locations | unmatched |
| Side sockets · White four-way, outward openings | unmatched |
| Loose pin header · Four-way | unmatched |
| Monitor IC · A219 marking, INA219 on rear | unmatched |
| Shunt · R100 | unmatched |
| Configuration and passives · A0 A1 and pullup markings | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
