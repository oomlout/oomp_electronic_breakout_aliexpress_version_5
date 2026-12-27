# KY-023 dual-axis joystick, black PCB

Black PCB KY-023 joystick from the 1pcs option, with black thumb cap.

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
| Bent header · Five projecting posts | unmatched |
| Joystick frame · Metal with pale green housings | unmatched |
| Thumb cap · Black | unmatched |
| Potentiometers · Seller claims 10K | unmatched |
| Push switch · White actuator | unmatched |
| R5 site · Rear pads appear empty | unmatched |
| [Pitch candidate · Assumed 2.54 mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin) | Candidate — unverified |

## Scope

Selected 1pcs option and gallery show a black joystick PCB with black thumb cap, four corner holes and five-pin side header; listing identifies KY-023.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

J1 on the left. Five joints in the rear view give provisional X about 2.1 mm and Y 7.3 to 17.46 mm. All X margins are below the reading uncertainty. The first and last pins have no verified land or drill. The projecting posts extend about 5 mm beyond the left edge in the face-on panel. Check lead bend and plug clearance.

Use the front inner opening centres clockwise from top left. Subtract (385.5,256.5) px and reverse Y for centre offsets. Round to tenths, giving X -11.8 and 14.1 mm, Y 9.9 and -9.6 mm. The four unused rear centres agree within 0.30 mm. Inner spans 3.45 to 3.52 mm give a provisional 3.5 mm diameter. Outer silk circles excluded. Nominal webs left 3.0, right 0.7, top 1.4 and bottom 1.7 mm are all within reading uncertainty. Verify diameters, centres and screw clearance before drilling. Model square corners, tiny corner relief unresolved. Nominal 1.6 mm display thickness only. Material and tolerances unknown.

The front cap silhouette is roughly 370 px across near (390,234) px, about 27 mm across on the nominal plane. It is raised and no valid height or sweep is available. The switch and metal frame are internal. R5 on the reverse appears to be an unpopulated component position. Check switch bias, travel, cap fit, stem height and mounting head access.

Estimate only. Use square pixels on the face-on front. Bare aspect 461/363 with the same four round inner openings, each 48 to 49 px on both axes. Rear corners projected onto this aspect and Y reflected give a 141.46 px equivalent length over four proposed 2.54 mm intervals. Factor 0.07182 mm per front pixel gives 33.11 by 26.07 mm. Rear gaps 2.74, 2.62, 2.41, 2.39 mm. Cross-axis spread 0.36 mm. A 2 mm pitch rescales every dimension by 2/2.54. The 35 by 32 and 34 by 26 mm pairs remain rejected. Allow about 5.8 mm in width and 4.9 mm in height from the conservative image readings alone. Sample required.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Five location markers. Joystick, cap, header body, contact copper and drills omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress/working.yaml)
