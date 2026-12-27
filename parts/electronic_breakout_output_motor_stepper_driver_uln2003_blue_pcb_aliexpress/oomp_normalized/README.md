# ULN2003 stepper motor driver board

Blue driver board shown in 1set with 5 V 28BYJ-48 motor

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
| Input header · IN1 to IN7 | unmatched |
| End header · Seven posts beside P3 | unmatched |
| Motor socket · P3 white five-way | unmatched |
| Power and link header · Four posts with GND VCC | unmatched |
| Removable shunt · Black cap | unmatched |
| Driver IC · ULN2003A appears on 16-lead package | unmatched |
| Indicators · D1 to D4 | unmatched |
| Resistors · R1 to R4 appear 102 | unmatched |

## Scope

Selected 1set image shows a rectangular blue driver board with white motor connector, input header, LEDs and 16-pin IC next to the motor.

Four distinct rear fillet groups with 7, 7, 5 and 4 joints. Read the weighted centre of each solder base, excluding protruding tips. P3 has five joints between the end bank and paired vias. The side row corresponds to two linked posts and two exposed supply posts. No assertion about socket mating order, termination, link function or common nets. Use observed mean intervals for each row.

Estimates for a position drawing only. Unknown lens and seller tolerances. Check all centres, bores, body clearances and board size on a sample. Square corners and 1.6 mm thickness are illustrative. Material unknown.

Seller description illustration marks the driver board 20 mm across the input header and 40 mm along its length. Confirm the bare board and connector overhangs on the actual item.

Component side up, white P3 socket end at top, IN1 to IN7 left to right along bottom. Right side power row runs from capped pair down to VCC then GND. Same socket edge at top in rear view, mirror X once.

Gallery 5 shows all four bare corners. Gallery 4 has a hidden upper left corner. Use the left via near R2 in the front view (right of the pair on the reverse) as a fourth control with three visible front corners. Hold out the other via near R3 on both faces. The raw reverse prediction is (6.74,11.36) mm against (6.77,11.35) mm observed. A 0.65 mm registration allowance covers roughly four pixels on each face at about 0.08 mm/px. The residual checks alignment locally. It cannot validate seller scale or the hidden corner. Rear reading allowance about 0.93 mm excludes systematic error, lens distortion and uncertainty propagated through the front controls. Never use this for drilling.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 23 estimated positions only. No copper, lead drills or fitted bodies. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress/working.yaml)
