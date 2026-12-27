<!-- oomp:readme:start -->
# L298N dual H-bridge motor driver

AI-generated CAD images and instructions. Errors possible.

## Summary

L298N module, red PCB with heatsink; excludes Mini L298N board option

Candidate bodies with estimated fins, driver, capacitors, diodes, regulator and shunts. Check all overhangs and the mounting grid.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/driver/l298n/dual_h_bridge/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006208083845.html)

## Details

[oom.lt/bfd657](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress) · BIP39 **save razor width spot** · MD5-6 `BFD657`

PCB outline · 43 × 43 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: driver
taxonomy_7: l298n
taxonomy_8: dual_h_bridge
taxonomy_9: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 5
webpage_aliexpress: https://www.aliexpress.com/item/1005006208083845.html
part_number_aliexpress: '1005006208083845'
sources:
  listing: https://www.aliexpress.com/item/1005006208083845.html
title: L298N dual H-bridge motor driver
description: Dual H-bridge motor driver module with a heatsink, screw terminals and
  control headers.
variant: L298N module, red PCB with heatsink; excludes Mini L298N board option
identity_evidence: The selected L298N module option depicts a red HW-095 board with
  black heatsink, blue motor and supply screw terminals, and a control header.
listing_review:
  checked: '2026-12-22'
  item: '1005006208083845'
  store: AITEXM ROBOT Choice Store
  selected_variant: 'Color: L298N module'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and seller description.
  observations:
  - Selected option and gallery show a red HW-095 PCB, black heatsink, four mounting
    holes and blue screw terminals.
  - Seller identifies the selected full module as a dual H bridge with L298N control
    chip; mini-board claims describe a separate option.
  - Seller lists peripheral dimensions 43 x 43 x 27 mm without establishing whether
    the first two dimensions are the bare PCB outline.
  conflicts: []
open_questions:
- Measure the bare PCB and mounting-hole centres, heatsink height and terminal overhangs.
- Verify connector labels, fitted components and safe voltage and current for the
  selected board.
study_review:
  checked: '2026-12-22'
  option: 'Color: L298N module, actively changed from Mini L298N'
  evidence:
    - Gallery 1 and 2 compare two sizes. With fins up, gallery 2 reverse reads OUT4 above OUT3 on its left and OUT1 above OUT2 on its right. Supply reads +5V GND +12V on the rear. Mirror horizontally once.
    - Gallery 3 and selected option show HW-095, eight striped packages, two cans marked 220 35V VT, a part marked 102 and three shunts. Gallery 4 and 6 show the smaller board and are excluded.
    - Gallery 5 and the enlarged description photo show L298N, blue wire entries facing outward and ENA IN1 IN2 IN3 IN4 ENB. The inner contacts of the enable links have no legible label.
    - Seller describes a 78M05 and a 5V enable jumper. The horizontal pair behind the supply is a plausible candidate. Neither its orientation electrically nor the function of each post is established.
  uncertainty: Seller lists a 5 to 35 V drive range but separately limits its examples to 7 to 12 V and above 12 to 24 V with different regulator arrangements. The +5V direction depends on configuration. No operating limits or safe jumper states are established.
breakout_pcb_width: 43
breakout_pcb_height: 43
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3
mounting_holes: [[-18.5, 18.5], [18.5, 18.5], [-18.5, -18.5], [18.5, -18.5]]
coordinate_system: Component side, fins up. Holes from centre with +Y up. Pads and bodies from top left with +Y down. Units mm.
geometry_evidence:
  note: L298N module section gives 43 × 43 × 27 mm peripheral dimensions. Treat 43 mm square as a provisional PCB size only. The Mini dimensions and 2 mm holes do not apply.
  estimate: >-
    Gallery 3 near-normal view approximately 312 × 312 px. Scale each axis by 43/312.
    Hole centres span about 269 px horizontally and vertically, or 37 mm, bores about 22 px or 3 mm.
    Screw spacings about 37 px and inputs about 19 px support candidate pitches of 5 and 2.54 mm.
    Screw and post centres are rounded placements, independent of the unknown drill offsets.
  limits: Moderate confidence in proportions only. Assume square corners and 1.6 mm thickness. Sink top provisionally 25.4 mm above PCB, with 2 mm projection at the top. Check fins, rear tails, wire access, holes and tool clearance. Material and tolerances unknown.
electronics:
  function: Dual motor bridge with two screw output pairs, supply block, four control inputs and three removable links.
  placement_assumption: Fins point up, supply at lower left. Each shunt spans a pair of independent contacts. The study labels positions without connecting pads internally.
  matching_notes: 5 mm Phoenix terminal candidates approximate the blue blocks. Verify 5 versus 5.08 mm. J4 to J6 abut on a 2.54 mm grid. Local courtyards meet at the housing edges on the shared faces. No exact local L298N match.
  unknowns: Check the fitted terminals, regulator, shunt functions, power direction, thermal limits and all internal connections on a sample.
components:
  - {item: J1 J2 motor terminals, quantity: 2, marking: Two screws each, status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm}
  - {item: J3 supply terminals, quantity: 1, marking: Three screws, status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm}
  - {item: J4 J6 J7 link headers, quantity: 3, marking: Two posts each, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin}
  - {item: J5 control header, quantity: 1, marking: IN1 to IN4, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
  - {item: Removable shunts, quantity: 3, marking: Black, status: unmatched}
  - {item: Driver, quantity: 1, marking: L298N with 15 visible joints, status: unmatched}
  - {item: Heatsink, quantity: 1, marking: Black fins with central screw, status: unmatched}
  - {item: Regulator candidate, quantity: 1, marking: 78M05 per seller only, status: unmatched}
  - {item: Capacitors, quantity: 2, marking: 220 35V VT, status: unmatched}
  - {item: Diode candidates, quantity: 8, marking: Two banks of four, status: unmatched}
  - {item: Chip resistor, quantity: 1, marking: '102', status: unmatched}
  - {item: Indicator candidate, quantity: 1, marking: Near resistor, status: unmatched}
interface:
  kind: mixed
  mask: Red
  body_rgb: [0.08, 0.36, 0.83]
  orientation: Component side, heatsink up and supply at lower left.
  numbering: Count vertical pairs top to bottom and horizontal rows left to right. J2 pad 1 is at the bottom.
  row_order: Left motor, right motor, supply, left link, inputs, right link, supply link.
  placement: Terminal pitch assumed 5 mm. Control and shunt pitch assumed 2.54 mm.
  model_note: Candidate bodies with estimated fins, driver, capacitors, diodes, regulator and shunts. Check all overhangs and the mounting grid.
  pinout_note: Positions only. Check jumper wiring and the direction of the +5V terminal before use.
  connectors:
    - {ref: J1, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm, pitch_mm: 5, angle: 270, direction: 1, pad1_mm: [3.6, 26], pads: [1, 2], signals: [OUT1, OUT2]}
    - {ref: J2, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm, pitch_mm: 5, angle: 90, direction: -1, pad1_mm: [39.4, 31], pads: [2, 1], signals: [OUT4, OUT3]}
    - {ref: J3, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 0, direction: 1, pad1_mm: [8.4, 39], pads: [1, 2, 3], signals: [V12, GND, V5]}
    - {ref: J4, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin, pitch_mm: 2.54, angle: 0, direction: 1, pad1_mm: [23.55, 38.06], pads: [1, 2], signals: [AUXA, ENA], label_edge: split, bank_faces: right}
    - {ref: J5, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [26.09, 40.6], pads: [1, 2, 3, 4], signals: [IN1, IN2, IN3, IN4], bank_faces: ends}
    - {ref: J6, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin, pitch_mm: 2.54, angle: 0, direction: 1, pad1_mm: [36.25, 38.06], pads: [1, 2], signals: [AUXB, ENB], label_edge: split, bank_faces: left}
    - {ref: J7, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [10.1, 32.3], pads: [1, 2], signals: [LNK1, LNK2], label_edge: top}
  pin_names: {V12: '+12V', V5: '+5V'}
  pin_descriptions:
    OUT1: Left motor output, upper terminal.
    OUT2: Left motor output, lower terminal.
    OUT4: Right motor output, upper terminal.
    OUT3: Right motor output, lower terminal.
    V12: Motor supply label. Rating unverified.
    GND: Supply return, centre terminal.
    V5: Logic supply. Direction depends on link.
    AUXA: Inner post of A link. Net unknown.
    ENA: A enable position, outer post.
    IN1: First motor control input.
    IN2: Second motor control input.
    IN3: Third motor control input.
    IN4: Fourth motor control input.
    AUXB: Inner post of B link. Net unknown.
    ENB: B enable position, outer post.
    LNK1: Link behind supply, left post. Net unknown.
    LNK2: Link behind supply, right post. Net unknown.
  survey:
    - [Orientation, Fins up. Read each side from top to bottom.]
    - [Right output, OUT4 is above OUT3 on the component face.]
    - [Power, Check regulator link and +5V direction.]
    - [Mounting, Confirm hole grid and fin overhang.]
study_geometry:
  basis: Approximate bounding solids from gallery 3 and 5. Heights estimated from seller envelope and oblique view. Driver leg envelopes follow two rows of 8 and 7 joints at about 9 px stagger or 1.27 mm. These omit solder tails, electrical pads and wiring.
  boxes:
    - [SinkPlate, charcoal, 21.5, 7, 2, 25, 2, 23.4]
    - [Fin1, charcoal, 9.5, 2, 2, 0.9, 8, 23.4]
    - [Fin2, charcoal, 14.3, 2, 2, 0.9, 8, 23.4]
    - [Fin3, charcoal, 19.1, 2, 2, 0.9, 8, 23.4]
    - [Fin4, charcoal, 23.9, 2, 2, 0.9, 8, 23.4]
    - [Fin5, charcoal, 28.7, 2, 2, 0.9, 8, 23.4]
    - [Fin6, charcoal, 33.5, 2, 2, 0.9, 8, 23.4]
    - [Tab, silver, 21.5, 8.6, 7, 20, 1.2, 15]
    - [Driver, graphite, 21.5, 11.2, 5, 20, 4, 12]
    - [Lead1, silver, 12.61, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend1, silver, 12.61, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem1, silver, 12.61, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Lead2, silver, 13.88, 13.7, 0, 0.65, 0.6, 4]
    - [Bend2, silver, 13.88, 12.85, 4, 0.65, 2.3, 0.55]
    - [Stem2, silver, 13.88, 12, 4.55, 0.65, 0.6, 0.45]
    - [Lead3, silver, 15.15, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend3, silver, 15.15, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem3, silver, 15.15, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Lead4, silver, 16.42, 13.7, 0, 0.65, 0.6, 4]
    - [Bend4, silver, 16.42, 12.85, 4, 0.65, 2.3, 0.55]
    - [Stem4, silver, 16.42, 12, 4.55, 0.65, 0.6, 0.45]
    - [Lead5, silver, 17.69, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend5, silver, 17.69, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem5, silver, 17.69, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Lead6, silver, 18.96, 13.7, 0, 0.65, 0.6, 4]
    - [Bend6, silver, 18.96, 12.85, 4, 0.65, 2.3, 0.55]
    - [Stem6, silver, 18.96, 12, 4.55, 0.65, 0.6, 0.45]
    - [Lead7, silver, 20.23, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend7, silver, 20.23, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem7, silver, 20.23, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Lead8, silver, 21.5, 13.7, 0, 0.65, 0.6, 4]
    - [Bend8, silver, 21.5, 12.85, 4, 0.65, 2.3, 0.55]
    - [Stem8, silver, 21.5, 12, 4.55, 0.65, 0.6, 0.45]
    - [Lead9, silver, 22.77, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend9, silver, 22.77, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem9, silver, 22.77, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Lead10, silver, 24.04, 13.7, 0, 0.65, 0.6, 4]
    - [Bend10, silver, 24.04, 12.85, 4, 0.65, 2.3, 0.55]
    - [Stem10, silver, 24.04, 12, 4.55, 0.65, 0.6, 0.45]
    - [Lead11, silver, 25.31, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend11, silver, 25.31, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem11, silver, 25.31, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Lead12, silver, 26.58, 13.7, 0, 0.65, 0.6, 4]
    - [Bend12, silver, 26.58, 12.85, 4, 0.65, 2.3, 0.55]
    - [Stem12, silver, 26.58, 12, 4.55, 0.65, 0.6, 0.45]
    - [Lead13, silver, 27.85, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend13, silver, 27.85, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem13, silver, 27.85, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Lead14, silver, 29.12, 13.7, 0, 0.65, 0.6, 4]
    - [Bend14, silver, 29.12, 12.85, 4, 0.65, 2.3, 0.55]
    - [Stem14, silver, 29.12, 12, 4.55, 0.65, 0.6, 0.45]
    - [Lead15, silver, 30.39, 18.2, 0, 0.65, 0.6, 3.1]
    - [Bend15, silver, 30.39, 15.1, 3.1, 0.65, 6.8, 0.55]
    - [Stem15, silver, 30.39, 12, 3.6500000000000004, 0.65, 0.6, 1.35]
    - [Regulator, charcoal, 27, 25, 0, 7, 6, 2.4]
    - [RegTab, silver, 31.2, 25, 0, 1.4, 6, 0.5]
    - [LinkA, charcoal, 23.55, 39.33, 2.54, 2.5, 5, 6]
    - [LinkB, charcoal, 36.25, 39.33, 2.54, 2.5, 5, 6]
    - [SupplyLink, charcoal, 11.37, 32.3, 2.54, 5, 2.5, 6]
    - [Diode1, charcoal, 3.6, 9, 0, 4.4, 2.5, 2.2]
    - [Diode2, charcoal, 3.6, 12.5, 0, 4.4, 2.5, 2.2]
    - [Diode3, charcoal, 3.6, 16, 0, 4.4, 2.5, 2.2]
    - [Diode4, charcoal, 3.6, 19.5, 0, 4.4, 2.5, 2.2]
    - [Diode5, charcoal, 39.4, 9, 0, 4.4, 2.5, 2.2]
    - [Diode6, charcoal, 39.4, 12.5, 0, 4.4, 2.5, 2.2]
    - [Diode7, charcoal, 39.4, 16, 0, 4.4, 2.5, 2.2]
    - [Diode8, charcoal, 39.4, 19.5, 0, 4.4, 2.5, 2.2]
    - [Resistor, graphite, 16.6, 32.3, 0, 2.4, 1.3, 0.7]
    - [Indicator, ivory, 19.2, 32.5, 0, 1.3, 2.4, 0.8]
  cylinders:
    - [CapLeft, silver, 14.5, 25.3, 0, 4.3, 10]
    - [CapRight, silver, 28.5, 33.3, 0, 4.2, 10]
board_revision: null
measurements: null
component_review: null
connections: null
continuity_review: null
pinout_review: null
schematic_review: null
verification: null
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
| [J1 J2 motor terminals · Two screws each](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm) (J1, J2) | Candidate — unverified |
| [J3 supply terminals · Three screws](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J3) | Candidate — unverified |
| [J4 J6 J7 link headers · Two posts each](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) (J4, J6, J7) | Candidate — unverified |
| [J5 control header · IN1 to IN4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J5) | Candidate — unverified |
| Removable shunts · Black | unmatched |
| Driver · L298N with 15 visible joints | unmatched |
| Heatsink · Black fins with central screw | unmatched |
| Regulator candidate · 78M05 per seller only | unmatched |
| Capacitors · 220 35V VT | unmatched |
| Diode candidates · Two banks of four | unmatched |
| Chip resistor · 102 | unmatched |
| Indicator candidate · Near resistor | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
