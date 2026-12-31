# SGP30 eCO2 and TVOC module

1PC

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
| Gas sensor · SGP30 silk, vented six-lead package | unmatched |
| Regulator candidate · 65ML, three leads | unmatched |
| Six-lead IC · Code unreadable, possible level translator | unmatched |
| Resistor array · 103 | unmatched |
| Chip capacitor · Tan, no readable value | unmatched |
| Angled header · Four rear posts, solder joints on front | unmatched |

## Scope

1PC selected. Gallery 5 to 7 and panel 7 show SGP30 on front, SENSIRION and eCO2 & TVOC on rear. Single sensor with four pins and two holes differs from dual ENS160/AHT21.

D7 front clear openings roughly 70 px horizontally, about 2.1 mm. Rear view suggests slightly larger openings. Left web only about 0.24 mm and subject to image and drill uncertainty. Confirm mounting suitability before use.

D7 front scale 12/401 by 12/394 mm per pixel. Rear 12/399 by 12/392. Allow 3 px for edge blur, watermark and joint centres. Rear mirrored once after rotation, bore centres agree within 0.06 mm.

D4 nominal 12 x 12 x 1.6 mm. Treat thickness as a seller estimate and corners as square per D7. D4 17 mm arrow includes projecting pins. The 11 mm width would shift the rightmost joint about 0.82 mm left and implies 2.37 mm mean pitch. Prefer the nominal square and check on a sample.

D7 front solder joints give a 259 px span across three intervals, 7.75 mm with nominal width. Conditional OOMP 2.54 mm pitch gives 11.80 x 11.59 mm with about 0.46 mm reading uncertainty. A 2 mm row predicts only 9.29 mm width. Use the 2.54 mm candidate for placement only. Fit first centre to all four observed joints. Verify on a sample.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Four solder centre markers. Rear strip is an estimated envelope only. No copper or drills for contacts. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress/working.yaml)
