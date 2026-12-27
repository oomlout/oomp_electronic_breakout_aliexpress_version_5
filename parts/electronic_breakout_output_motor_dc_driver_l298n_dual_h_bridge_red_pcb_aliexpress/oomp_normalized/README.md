# L298N dual H-bridge motor driver

L298N module, red PCB with heatsink; excludes Mini L298N board option

AI-generated reference. Check the physical board before using the dimensions or pinout.

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="presentation/contact_sheet.png"><img src="presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](presentation/contact_sheet.png) · [Print A4](presentation/board_reference.pdf) | <a href="presentation/contact_sheet.pdf"><img src="presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](presentation/contact_sheet.pdf) · [Full image](presentation/survey.png) | <a href="presentation/images/pinout.png"><img src="presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](presentation/images/pinout.png) · [PDF](presentation/images/pinout.pdf) · [SVG](presentation/images/pinout.svg) · [CSV](presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="presentation/images/pcb_isometric.png"><img src="presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](presentation/images/pcb_isometric.png) · [STEP](oomp/interface.step) | <a href="presentation/images/pcb_front.png"><img src="presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](presentation/images/pcb_front.png) · [PCB](oomp/working.kicad_pcb) | <a href="presentation/images/pcb_back.png"><img src="presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="presentation/images/dimensions.png"><img src="presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](presentation/images/dimensions.png) · [SVG](presentation/images/dimensions.svg) · [Bare STEP](oomp/bare.step) | <a href="presentation/images/dimensions_a4.png"><img src="presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](presentation/images/dimensions_a4.png) · [SVG](presentation/images/dimensions_a4.svg) · [PDF](presentation/images/dimensions_a4.pdf) | <a href="presentation/images/schematic.png"><img src="presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](presentation/images/schematic.png) · [SVG](presentation/images/schematic.svg) · [KiCad](oomp/working.kicad_sch) |

[Component CSV](presentation/bom.csv) · [KiCad project](oomp/working.kicad_pro) · [Matches](oomp/matches.json) · [DRC](oomp/working.kicad.drc) · [ERC](oomp/working.kicad.erc)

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

## Scope

The selected L298N module option depicts a red HW-095 board with black heatsink, blue motor and supply screw terminals, and a control header.

{'estimate': 'Gallery 3 near-normal view approximately 312 × 312 px. Scale each axis by 43/312. Hole centres span about 269 px horizontally and vertically, or 37 mm, bores about 22 px or 3 mm. Screw spacings about 37 px and inputs about 19 px support candidate pitches of 5 and 2.54 mm. Screw and post centres are rounded placements, independent of the unknown drill offsets.', 'limits': 'Moderate confidence in proportions only. Assume square corners and 1.6 mm thickness. Sink top provisionally 25.4 mm above PCB, with 2 mm projection at the top. Check fins, rear tails, wire access, holes and tool clearance. Material and tolerances unknown.', 'note': 'L298N module section gives 43 × 43 × 27 mm peripheral dimensions. Treat 43 mm square as a provisional PCB size only. The Mini dimensions and 2 mm holes do not apply.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Candidate bodies with estimated fins, driver, capacitors, diodes, regulator and shunts. Check all overhangs and the mounting grid. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/working.yaml)
