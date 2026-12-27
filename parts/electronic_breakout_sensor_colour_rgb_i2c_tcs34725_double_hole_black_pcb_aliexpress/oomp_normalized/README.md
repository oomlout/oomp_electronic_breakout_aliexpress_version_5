# TCS34725 colour sensor double-hole module

Black Double Hole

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
| Header holes · VIN through LED | unmatched |
| Loose strips · Seven yellow positions each | unmatched |
| [Straight candidate · Check pitch](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| [Long candidate · Check reach](https://oom.lt/electronic_connector_header_long_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| Colour sensor · TCS3472 board text | unmatched |
| Illumination LEDs · Either side of sensor | unmatched |
| Rear devices · One multi-lead and three smaller packages | unmatched |
| Rear passives · About ten unidentified parts | unmatched |

## Scope

Seller title identifies TCS34725; selected Black Double Hole image shows rectangular LED-equipped board marked TCS3472.

Shoulder width 19.89 versus 20.4 mm on drawing. Below bore line 5.25 versus apparent 5.6 mm. Retain photo estimates for the complete contour, including roughly 10 px shoulder blends and 125.5 px ear diameters. Rear rotated and reflected, scaled to estimated bounds, confirms all nine centres within 0.06 mm but cannot prove scale.

Lights about 50 by 65 px and central sensor about 50 px square including leads. Reverse has four dark packages and about ten passives. Keep both faces and the sensor light path clear.

Gallery 9 row span 15.01 mm versus nominal header 15.24 mm. Rear span about 14.96. Model seven positions at 2.50 mm pitch. No fitted connector, land geometry or contact drill claimed.

Both inner widths about 67 px. Outer side webs about 1.27 and 1.34 mm. Check ear radius, plating and screw head clearance.

Description 1 right-hand two-ear drawing in 1253 by 706 viewport. 25.0 mm arrow on hole centres from x382 to 621 at y334. Overall label appears 3.13MM and is inconsistent. Bore callout unclear. Exclude left square dimensions. Scale selected front by 25 mm across 550.5 px. Three pixel reading allowance gives about 0.62 and 0.40 mm size uncertainty excluding optical and seller errors. Stack assumed 1.6 mm. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Seven markers and approximate bodies. Loose strips omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress/working.yaml)
