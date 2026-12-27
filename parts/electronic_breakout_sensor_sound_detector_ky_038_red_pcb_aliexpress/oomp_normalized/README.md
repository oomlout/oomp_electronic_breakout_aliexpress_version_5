# KY-038 microphone sound detector

KY-038 option, red PCB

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
| Bent header · AO G + DO | unmatched |
| [Header candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin) | Candidate — unverified |
| [Header alternative · Same model](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin) | Candidate — unverified |
| Solder lands · S G plus and four uncertain | unmatched |
| Electret capsule · Small top-facing | unmatched |
| Comparator · LM393 per seller | unmatched |
| Trimmer · W 104 | unmatched |
| LEDs · Power and sensor per seller | unmatched |
| Resistors · R1 to R6 | unmatched |

## Scope

Seller offers distinct KY-038 and KY-037 options; selected KY-038 image shows a red board with small microphone, trimmer and four-pin header.

Rear row projects X 2.45 to 2.53 and Y 3.78 to 11.71 at intervals 2.65, 2.63, 2.65. Use 2.65 for observed centres. At the fork S and G flank the opening, plus lies inward on top edge. Keep isolated from header nets. Additional rear circle by mic joints, bright junction above trimmer and two small openings in oblong lands near capsule retained as unknowns. Upper oblong partly hidden on front. J4 and J6 close to top, J3 close to bottom within rear reading error. Verify all edge clearances. No traces or hidden contacts inferred.

Panel 2 arrows stop at the laminate short edges excluding posts and across the fork tips. Use the stated 35.5 x 15 as a provisional box. Compare independently in 800 px square originals. Gallery 5 4 px allowance at about 17 px/mm supports a 0.6 mm limit between picked joints including solder blur. Rear four contacts span 7.93 vs 7.62 mm. Trimmer joints span 5.15 vs 5.08 in the other direction. Registration checked on the asymmetric top land J4. Rear reflected X gives [28.57,0.99] vs [28.47,0.97] on front. H1 differs by about 0.1. Reading estimates 1.36 mm rear and 0.94 front, excluding reference uncertainty. Material and tolerances unknown. Assume 1.6 mm stock.

Reject printed 8.5 mm as a calibration check. Rear inner tips [98,225] and [43,372] project to a 9.32 mm mouth, off by 0.82. Front [751,529] and [672,665] give 9.39, off by 0.89. Both exceed 0.6. Both agree on a wider opening. Use rear traced outline only, Y 3.1 to 12.4, inset to X 30.8. AT BT AB BB mark transitions, model about R1 internal corners and square tips. Check before fit. Capsule hides the upper return on front. No rectangular substitute.

Bright aperture inside metal rim, opposite edges on each near surface. Rear spans about 4.03 and 4.19, front about 4.12 mm. Estimate 4.1 at [8.8,7.7]. Check ring plating, actual drill, screw purpose, nut and head near strip. Least straight web about 5.25 mm. No hardware assumed.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Eleven markers only. No contact drills, copper, LEDs or resistors. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_sound_detector_ky_038_red_pcb_aliexpress/working.yaml)
