<!-- oomp:readme:start -->
# MCP23017 16-line I2C I/O expansion board

AI-generated CAD images and instructions. Errors possible.

## Summary

MCP23017 option, blue PCB

32 drawing-only centres. Copper, drills, socket body and links omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/gpio_expander/i2c/mcp23017/16_channel/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008105806886.html)

## Details

[oom.lt/165b51](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress) · BIP39 **bind surround innocent ensure** · MD5-6 `165B51`

PCB outline · 38 × 23 mm<br>
[Part folder](./) · `electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: gpio_expander
taxonomy_5: i2c
taxonomy_6: mcp23017
taxonomy_7: 16_channel
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 53
webpage_aliexpress: https://www.aliexpress.com/item/1005008105806886.html
part_number_aliexpress: '1005008105806886'
sources:
  listing: https://www.aliexpress.com/item/1005008105806886.html
title: MCP23017 16-line I2C I/O expansion board
description: Blue MCP23017 expansion board with two parallel port-header rows and a side cable socket.
variant: MCP23017 option, blue PCB
identity_evidence: Seller title identifies MCP23017 and 16 I/O lines; reverse photo is marked MCP23017
  IO Expansion Board.
listing_review:
  checked: '2026-12-22'
  item: '1005008105806886'
  store: SpotPear Electronics
  selected_variant: MCP23017
  source: Exact AliExpress listing in visible in-app browser, selected option and front and back photographs.
  observations:
  - Blue board has two long parallel header rows, corner mounting holes and a white side cable connector.
  - Gallery shows a separate multicolour cable and a board marked MCP23017 IO Expansion Board.
  - Expanded description says 38 x 23 mm, 2.0 mm mounting holes, 3.3/5 V operation and PH2.0 six-pin cable
    socket plus solder-pad interface; address configurable with A0/A1/A2 jumpers.
  - 'Dimensioned seller drawing shows two ten-position port rows: VCC GND PB7 PB6 PB5 PB4 PB3 PB2 PB1
    PB0, and VCC GND PA0 PA1 PA2 PA3 PA4 PA5 PA6 PA7, in opposite rows in drawing left-to-right orientation.
    It also shows a six-pad row and 2.54 mm pitch.'
  - Description identifies VCC GND SDA SCL INTA INTB functions but does not explicitly bind the cable
    socket contacts to their physical positions.
  conflicts:
  - The platform AI 10 x 10 x 10 cm is inconsistent with seller 38 x 23 mm and is not a board measurement.
open_questions:
- Confirm both port header signal orders, address configuration and whether jumpers are fitted; measure
  connector positions, mounting holes and board dimensions.
- Map six socket contacts and solder pads in a consistent board orientation, determine continuity and
  exact socket geometry, and confirm outline and hole coordinates before modelling.
- Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates on
  a specimen.
breakout_pcb_width: 38
breakout_pcb_height: 23
geometry_evidence:
  initial: Expanded seller specification and drawing state 38 x 23 mm, 2.0 mm mounting-hole size and 2.54
    mm row pitch. Verify whether extent includes cable socket or mounting outline; photo shows connector
    protrusion.
  estimate: Dimensions panel x175..672 and y262..563. Bore centres (201,288) and (201,537), headers centred
    about Y11.5. J3 at X1.35 and J4 at X30.6 estimated from drawing, both centred vertically. Allow about
    0.2 mm for picking centres. PH2.0 pitch agrees with visible spacing.
  limits: Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates
    on a specimen. Material, stack and tolerances unknown.
  corner_radius_mm: 1
  address_links:
    basis: Drawing estimates of bridge pair centres, mm. No claim of electrical state.
    A2:
    - 5.1
    - 7.8
    A1:
    - 5.1
    - 11.4
    A0:
    - 5.1
    - 15
geometry_recovery_evidence:
  source: Exact listing, selected MCP23017, seller Dimensions drawing and rear photograph.
  observations:
  - Drawing labels overall 38.00 x 23.00 mm, corner radius 1.00 mm and 2.54 mm port pitch.
  - Drawing indicates 19.00 mm centre spacing between the two bores at the end opposite the cable socket,
    and 20.32 mm between the long port rows. The dimension 5.96 mm is drawn from that end to the first
    port contact.
  - Rear photo shows a six-position exposed pad row and a separate white six-position socket. The accessible
    A0/A1/A2 links and socket mating geometry are not sufficiently resolved.
  uncertainty: Seller dimensions and identifications are unverified on a physical specimen; do not assume
    continuity from socket to exposed row.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -17
  - 9.5
- - -17
  - -9.5
coordinate_system: Component face, PB above PA, socket right. Origin upper left, mm, X right, Y down.
  Bore offsets from centre, Y up.
study_review:
  checked: '2026-12-23'
  option: 'Color: MCP23017'
  evidence:
  - Exact SpotPear MCP23017 option, gallery 1-6, expanded specs and Dimensions. Bare edges exclude socket.
    Dimensions show R1 corners, 38 x 23 mm, first header X 5.96, pitch 2.54 and 20.32 mm between rows.
    Seller states 2 mm bores, 19 mm spacing shown.
  - Rear silk with PB above PA mirrored once in X. Six legends at both ends read INTB to VCC. J4 indexes
    PCB tails only. Gallery 5 shows A2/A1/A0 link pairs, not external pins.
  - Seller manual linked at https://ae-pic-a1.aliexpress-media.com/kf/S626053ce9b6341f2b726e80171e2292ch.pdf
    (not used as a dimension source).
  uncertainty: Check socket overhang, mating order, link states, rail continuity, drill sizes and all
    estimates on a specimen.
electronics:
  function: MCP23017 16-line I2C I/O expansion board per seller.
  placement_assumption: Component face, PB above PA, socket right.
  matching_notes: OOMP 10-way 2.54 mm header with 1.7 mm pads leaves 0.49 mm at edge vs 0.50 mm rule.
    No verified copper, drill or socket footprint. Preserve all centres as drawing markers.
  unknowns: Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates
    on a specimen.
components:
- item: Solder lands
  marking: Two ten-way port rows and six exposed positions
  status: unmatched
  quantity: 26
- item: PH2.0 socket
  marking: White six-way cable socket
  status: unmatched
  quantity: 1
- item: Expander
  marking: MCP23017 per seller, package unconfirmed
  status: unmatched
  quantity: 1
- item: Address links
  marking: A2 A1 A0
  status: unmatched
  quantity: 3
- item: Passives
  marking: Markings unresolved
  status: unmatched
- item: Loose cable
  marking: Multicolour
  status: unmatched
  quantity: 1
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, PB above PA, socket right.
  numbering: Horizontal rows left to right, vertical rows top to bottom.
  row_order: J1 PB, J2 PA, J3 pads, J4 tails. Verify wiring and plug order.
  placement: Dimensions panel x175..672 and y262..563. Bore centres (201,288) and (201,537), headers centred
    about Y11.5. J3 at X1.35 and J4 at X30.6 estimated from drawing, both centred vertically. Allow about
    0.2 mm for picking centres. PH2.0 pitch agrees with visible spacing.
  mounting_note: Two 2 mm bores with 19 mm spacing. Estimated edge web 1 mm.
  model_note: 32 drawing-only centres. Copper, drills, socket body and links omitted.
  pinout_note: J1 PB, J2 PA, J3 pads, J4 tails. Verify wiring and plug order.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_10
    inventory_item: Solder lands
    location_only: true
    location_basis: Dimensioned 2.54 mm row. Actual pads and drill unknown.
    pad1_mm:
    - 5.96
    - 1.34
    pitch_mm: 2.54
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    - 9
    - 10
    signals:
    - J1_1
    - J1_2
    - J1_3
    - J1_4
    - J1_5
    - J1_6
    - J1_7
    - J1_8
    - J1_9
    - J1_10
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_10
    inventory_item: Solder lands
    location_only: true
    location_basis: Dimensioned 2.54 mm row. Actual pads and drill unknown.
    pad1_mm:
    - 5.96
    - 21.66
    pitch_mm: 2.54
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    - 9
    - 10
    signals:
    - J2_1
    - J2_2
    - J2_3
    - J2_4
    - J2_5
    - J2_6
    - J2_7
    - J2_8
    - J2_9
    - J2_10
    label_edge: bottom
  - ref: J3
    family: contact_row
    id: study_contact_row_6
    inventory_item: Solder lands
    location_only: true
    location_basis: Six exposed contacts on rear. Centres estimated from Dimensions.
    pad1_mm:
    - 1.35
    - 5.15
    pitch_mm: 2.54
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J3_1
    - J3_2
    - J3_3
    - J3_4
    - J3_5
    - J3_6
  - ref: J4
    family: contact_row
    id: study_contact_row_6
    inventory_item: PH2.0 socket
    location_only: true
    location_basis: Six socket tail locations on rear and seller PH2.0 designation.
    pad1_mm:
    - 30.6
    - 6.5
    pitch_mm: 2
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J4_1
    - J4_2
    - J4_3
    - J4_4
    - J4_5
    - J4_6
  pin_names:
    J1_1: VCC
    J1_2: GND
    J1_3: PB7
    J1_4: PB6
    J1_5: PB5
    J1_6: PB4
    J1_7: PB3
    J1_8: PB2
    J1_9: PB1
    J1_10: PB0
    J2_1: VCC
    J2_2: GND
    J2_3: PA0
    J2_4: PA1
    J2_5: PA2
    J2_6: PA3
    J2_7: PA4
    J2_8: PA5
    J2_9: PA6
    J2_10: PA7
    J3_1: INTB
    J3_2: INTA
    J3_3: SCL
    J3_4: SDA
    J3_5: GND
    J3_6: VCC
    J4_1: INTB
    J4_2: INTA
    J4_3: SCL
    J4_4: SDA
    J4_5: GND
    J4_6: VCC
  pin_descriptions:
    J1_1: Supply marking. Verify voltage.
    J1_2: Ground marking. Check continuity.
    J1_3: Port B digital I/O 7.
    J1_4: Port B digital I/O 6.
    J1_5: Port B digital I/O 5.
    J1_6: Port B digital I/O 4.
    J1_7: Port B digital I/O 3.
    J1_8: Port B digital I/O 2.
    J1_9: Port B digital I/O 1.
    J1_10: Port B digital I/O 0.
    J2_1: Supply marking. Verify voltage.
    J2_2: Ground marking. Check continuity.
    J2_3: Port A digital I/O 0.
    J2_4: Port A digital I/O 1.
    J2_5: Port A digital I/O 2.
    J2_6: Port A digital I/O 3.
    J2_7: Port A digital I/O 4.
    J2_8: Port A digital I/O 5.
    J2_9: Port A digital I/O 6.
    J2_10: Port A digital I/O 7.
    J3_1: Port B interrupt marking.
    J3_2: Port A interrupt marking.
    J3_3: I2C clock marking.
    J3_4: I2C data marking.
    J3_5: Ground marking. Check continuity.
    J3_6: Supply marking. Verify voltage.
    J4_1: Port B interrupt marking.
    J4_2: Port A interrupt marking.
    J4_3: I2C clock marking.
    J4_4: I2C data marking.
    J4_5: Ground marking. Check continuity.
    J4_6: Supply marking. Verify voltage.
  survey:
  - - Ports
    - J1 PB7 to PB0, J2 PA0 to PA7
  - - I2C
    - J3 pads and J4 socket tails
  - - Model
    - 32 markers only, socket omitted
  - - Check
    - Link states and plug order
study_geometry:
  contact_relief_mm: 0.04
  basis: Marker diameter and 0.04 mm relief are illustrative. Assume 1.6 mm thickness. 32 drawing-only
    centres. Copper, drills, socket body and links omitted.
hole_diameter_mm: 2
breakout_outline:
  outer:
  - - 1
    - 0
  - - 37
    - 0
  - via:
    - 37.707107
    - 0.292893
    to:
    - 38
    - 1
  - - 38
    - 22
  - via:
    - 37.707107
    - 22.707107
    to:
    - 37
    - 23
  - - 1
    - 23
  - via:
    - 0.292893
    - 22.707107
    to:
    - 0
    - 22
  - - 0
    - 1
  - via:
    - 0.292893
    - 0.292893
    to:
    - 1
    - 0
photo_metrology:
  views:
  - image: Seller Dimensions, 820 x 700 viewport crop
    option: 'Color: MCP23017'
    source: 2.54 mm port pitch over nine intervals
    face: front
    straight_on: true
    axis: x
    pitch_mm: 2.54
    reference_px:
    - - 253
      - 545
    - - 287
      - 545
    - - 320
      - 545
    - - 353
      - 545
    - - 386
      - 545
    - - 419
      - 545
    - - 452
      - 545
    - - 486
      - 545
    - - 519
      - 545
    - - 552
      - 545
    bounds_px:
    - 175
    - 262
    - 672
    - 563
    error_px: 2
    points_px:
      H1:
      - 201
      - 288
      H2:
      - 201
      - 537
      J2.1:
      - 253
      - 545
      J2.10:
      - 552
      - 545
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
| Solder lands · Two ten-way port rows and six exposed positions | unmatched |
| PH2.0 socket · White six-way cable socket | unmatched |
| Expander · MCP23017 per seller, package unconfirmed | unmatched |
| Address links · A2 A1 A0 | unmatched |
| Passives · Markings unresolved | unmatched |
| Loose cable · Multicolour | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
