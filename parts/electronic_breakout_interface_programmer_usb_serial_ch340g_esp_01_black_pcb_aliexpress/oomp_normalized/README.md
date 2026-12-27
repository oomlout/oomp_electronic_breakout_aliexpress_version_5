# CH340G USB programmer adapter for ESP-01

USB TO ESP8266 adapter-only option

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
| ESP socket · Yellow 2 x 4 female | unmatched |
| USB-A plug · Four tails and two tabs | unmatched |
| Solder lands · USB joints and two possible locators | unmatched |
| Serial bridge · CH340G per listing | unmatched |
| Electrolytic · 1000 6.3V VT | unmatched |
| Crystal · Frequency unknown | unmatched |
| Small device · Three terminals | unmatched |
| Resistors and capacitors · Values unknown | unmatched |
| Indicator · Verify population | unmatched |

## Scope

Seller title identifies CH340G ESP-01 programmer; selected option shows black USB-A adapter with yellow 2 by 4 socket, without the ESP module.

Panel 1 identifies the socket and its pitch in the selected adapter. Use gallery 3 through joints at the laminate, not tips or yellow rim. Map plane.px in order to unit corners [0,0] [1,0] [1,1] [0,1] via photo_measure.plane_projector. With rear X still unreflected, differences J1 minus J2 at levels 2 and 3 are 0.077950 and 0.077592 of board length. Divide 2.54 by their mean for 32.66 mm. J2.4 minus J2.1 is 0.470928 of board height. Divide 7.62 by that fraction for 16.18. These are inferred controls, no measured outline. Hold out both J1 endpoints. Their distance is 7.79 vs 7.62 mm, within a 0.55 mm allowance for two 3 px solder readings at about 12 px/mm. Row separation at these ends projects to about 2.71 and 2.57 mm.

Rear nearest edge row J1 at X 1.01 to 1.19, inner J2 at 3.72 to 3.76 after reflection. J2.4 has the square land. Use common grid X 1.18 and 3.72, Y 4.22 through 11.84. No marked pin one verified. Dark features under USB cannot be identified as accessible contacts.

Display precision preserves the projection. Reading bound about 1.04 mm excludes scale error. Sensitivity check with numpy default_rng(69), 2000 draws of independent uniform +/-3 px per axis on corners then eight joints in order. Refit as above each draw. 5th to 95th percentiles 30.05 to 35.79 by 15.44 to 16.97 mm. Illustrative, not tolerance or confidence interval. Assume square corners and 1.6 mm stock. Material and tolerances unknown. J1.1 margin 1.01 within reading error.

Rear four joint gaps 2.35, 2.13 and 2.41, span about 6.89 mm. Dark pair J7 J8 about 4.44 apart may be locators. End features J9 J10 are shield solder, projected separation 11.56. Foil obscured by solder, solder mask and watermark. None identified as a free mounting bore. Keep J3 to J10 separate. No mating-number inference. Lip [64,517] to [147,637] projects about 11.2 wide and 14.7 out from PCB. Different Z from rear, envelope only. Compare nominal total 47.36 with 48.7 mm lead. Verify insertion space.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Sixteen markers. Approximate bodies. No contact drills, copper, radio or small parts. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress/working.yaml)
