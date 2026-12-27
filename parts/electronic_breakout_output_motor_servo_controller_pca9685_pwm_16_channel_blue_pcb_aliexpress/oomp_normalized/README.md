# PCA9685 16-channel servo driver, blue PCB

Blue 16-channel board from selected 1 PCS option.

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
| Angled header · Six bent pins | unmatched |
| Open end row · Six plated positions | unmatched |
| Power terminal · Green two-way | unmatched |
| Servo banks · Yellow red and black rows of four | unmatched |
| Address links · I2C Address and paired silver lands | unmatched |
| PWM controller · PCA9685 on board | unmatched |
| Electrolytic capacitor · Black sleeve by header | unmatched |
| Power indicator · POWER | unmatched |
| Surface mount passives · Rows by address links and PWM outputs | unmatched |

## Scope

Selected 1 PCS image shows blue PCA9685-marked board with 16 grouped servo headers and a green two-screw terminal.

In gallery 5 fit the four straight portions of the rear outline. Start at the rightmost virtual corner and follow the terminal edge down to the left. Reflect X once to put the bent header at left. Seller states 0.1 inch pitch within each servo bank. J4 first to fourth tails span 7.65 mm against 7.62 mm expected. Allow 0.65 mm for two 3 px endpoint readings at about 0.12 mm per pixel. End rows measure 13.04 and 13.11 mm over five intervals against the stated nominal 12.70 mm. Use mean observed spacing within each row. Never extend the pitch across the unequal bank gaps.

Gallery 4 corroborates the four groups of twelve solder joints, angled header tails and two terminal joints. The other two large joints near the end belong to the capacitor position. The paired front panel resolves six side-by-side split lands at the upper right. Each has two silver areas separated by a darker gap. Use independent E and I labels for edge and inner halves in left to right order. Check actual bit order. The open end row on the front, servo edge rows and outer link halves are within reading uncertainty of the outline. No edge clearance, drill fit or solder bridge dimensions can be certified.

The four circular apertures have inner horizontal spans around 27 to 28 px in the rear panel, about 3.2 to 3.4 mm. Model 3.3 mm provisionally. The front annular outlines are larger. Use centres rounded to 0.1 mm before origin conversion. Edge margins around 1 mm need measurement. Four short rounded transitions appear within about 2 mm of the edge intersections. Illustrate 2 mm arcs explicitly in the outline. Confirm actual radii, 1.6 mm illustrative thickness and unknown material.

Seller gallery dimension diagram labels 62.18 mm along the servo header bank and 25.17 mm across it. Verify PCB outline and connector overhang on hardware.

Both panels share a photo frame. Match four mounting centres H1 to H4 clockwise from the terminal edge at the header end. Hold out all six contacts at the open end, never the holes used to fit the map. Maximum discrepancy 0.204 mm against a 0.5 mm allowance for centre selection on both images. The check tests local alignment, not absolute dimensions. Estimated reading allowances 1.16 mm rear and 2.08 mm front exclude optical distortion, control fit error and unknown seller tolerances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 74 estimated positions only. No lead drills, copper, mating bodies or wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/working.yaml)
