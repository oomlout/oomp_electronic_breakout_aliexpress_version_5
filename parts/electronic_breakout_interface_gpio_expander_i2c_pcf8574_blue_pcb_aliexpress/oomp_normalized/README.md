# PCF8574 I2C GPIO expander, blue PCB

Blue PCF8574 board from selected 5PCS pack; one board is the catalogued item.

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
| Port strip · Nine yellow posts P0 to INT | unmatched |
| Address block · Three by three posts with three links | unmatched |
| Male bus · J3 bent four-pin | unmatched |
| Female bus · J5 four-way socket | unmatched |
| Expander · PCF8574 board silk and 16 leads | unmatched |
| Resistors · R1 and R2 values unverified | unmatched |
| [Pitch candidate · Assumed 2.54 mm grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin) | Candidate — unverified |

## Scope

Selected 5PCS option and gallery show a blue board marked PCF8574, yellow port header, address jumpers and four-pin bus connections.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

J1 P0 to P7 then INT. J3 male at bottom and J5 female at top both read VCC GND SDA SCL left to right. Three upright address columns share a 3 by 3 array. J2, J4 and J6 are local study references for left, middle and right. The minus, A2 and plus markings by the left bank do not establish bit order across the bank. Shunts appear over the top two rows. Keep nine separate positions. No continuity inferred. J1 centres are only about 1.3 mm from the left edge and J3 about 3 mm from the bottom. The 2.24 mm rear X reading allowance exceeds the J1 edge margin. J3 Y allowances of 3.48 mm front and 4.28 mm rear exceed its margin. Check all edge positions before fitting. The male pins project about 6 mm below the board and the socket mouth is near the top edge. Verify plug insertion, component heights and mating clearance physically.

Rear gallery 4 socket at top. Fit four bare edge lines excluding the thickness shadow. Reflect X once. Eight bus joints in all four quadrants withheld from the edge fit agree to within 0.18 mm. This checks relative registration only. P0 to INT spans 20.5 mm against 20.32 expected. Selector span about 4.9 to 5.0 mm against 5.08 expected. No independent metric standard. Tiny vias at corners do not establish mounting bores.

Front gallery 5. Four J3 solder joints span 101 px for three assumed 2.54 mm intervals. 7.62/101 mm per px gives 15.24 by 47.53 mm for a 202 by 630 px laminate. Use 15.2 by 47.5 mm with four estimated 1 mm corner clips from the visible 13 to 15 px bevels. Board thickness 1.6 mm for display. Material and tolerances unknown. If pitch is 2 mm, rescale lengths by 2/2.54. Independently measure before use.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 26 contact markers only. Bodies, shunts, pin drills and copper omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress/working.yaml)
