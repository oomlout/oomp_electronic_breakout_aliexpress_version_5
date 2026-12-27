# KY-003 Hall magnetic switch module

1pcs option, black PCB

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
| Bent header · Minus and S | unmatched |
| [Short candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Lower holes · S at right | unmatched |
| Upper holes · Minus at right | unmatched |
| Hall switch · 3144 series per seller | unmatched |
| Indicator · L | unmatched |
| Resistor · R1 102 | unmatched |

## Scope

Seller title identifies KY-003 Hall sensor; image shows a black PCB with three-pin header and a three-lead sensor package extending from the opposite edge.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Rear package about 66 px wide and 51 long. Outermost edge about 90 px past laminate. Other views show different lead lengths. Reserve more room until measured. Three fitted joints between the unfilled rows are component leads. No extra header inferred.

Gallery 1 front corners [448,230] [602,444] [334,610] [180,389] projected onto the rear estimate. Bore centres [442,279] [547,426] give [2.19,2.03] [12.19,2.05]. Open lower row [337,393] [363,431] [390,469] gives X 4.63 to 9.71 near Y 11.1. Upper row [433,338] [459,374] [486,413] gives X 4.76 to 9.83 near Y 4.55. Within 0.4 mm of reflected positions. Allow 4 px on oblique face. Header seats concealed on front. Use rear only for model.

Gallery 3 bright inner widths near y292 x429 to 469 and y364 x264 to 306. About 2.3 mm ignoring wall and glint. Estimated outer webs near 1.2 mm. Both webs of each hole fall inside the 1.38 and 1.65 mm reading allowances. Measure before drilling. Check fastener, head and lead clearance physically.

Gallery 3 almost normal rear face, rotate then reflect X once. Approximately 264 by 334 px excluding edge thickness. Rear header intervals 45.7 and 46.1 px with under 1 px drift. 2.54 assumption yields 14.62 by 18.49 mm, reading allowances 1.38 and 1.65 mm excluding scale and distortion. Auxiliary spans project to 4.98 and 5.03 versus 5.08 nominal. Assume square corners, 1.6 stock, laminate and tolerances unconfirmed.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Nine markers and approximate bodies. No wiring, contact drills or bends. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress/working.yaml)
