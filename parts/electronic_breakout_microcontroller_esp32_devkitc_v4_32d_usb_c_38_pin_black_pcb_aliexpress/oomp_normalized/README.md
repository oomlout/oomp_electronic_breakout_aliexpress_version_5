# ESP32 DevKitC V4 32D with USB-C and CP2102

32D Type-C, 1pcs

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
| Header strips · 19 posts each, underside | unmatched |
| USB-C socket · 12 visible tails and four anchors | unmatched |
| Wireless module · 32D option with PCB antenna | unmatched |
| Serial bridge · SILABS CP2102 | unmatched |
| Regulator · 117C marking, rating unknown | unmatched |
| Push buttons · EN and Boot | unmatched |
| Indicator · Near EN button | unmatched |
| Three-lead packages · Near Boot side | unmatched |
| SMD passives · Various, values unknown | unmatched |

## Scope

Gallery 9 selected 32D Type-C, one board. Black PCB, two 19-way rows, metal shield, integral antenna, USB-C between two switches. Enlarged device reads SILABS CP2102.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

D7 J1 and J2 gaps 2.46–2.58 mm, lateral drift up to 0.12 mm. Row span 25.41–25.54 mm. Module width 290 px or 17.85 mm. G6 scaled independently from right strip gives 27.52 × 47.85 and 25.39–25.47 row spacing. Same photo artwork, not independent evidence. D7 module projects 100 px or 6.15 mm above substrate. USB projects about 21 px or 1.29 mm below it. Do not average with D4.

D7 left face, carrier only x30–478 y150–928. J1 spans 743 pixels. Assuming 18 × 2.54 mm gives 0.06153 mm/px and 27.57 × 47.87 mm. Three pixel centre and edge allowance for solder highlights and edge blur implies ±0.60 and ±0.76 mm respectively, excluding lens and pitch errors. Use 27.6 × 47.9 as provisional. Black finish, material unknown. R0.8 corner estimate from 12–14 px rounding. Thickness 1.6 mm is a display assumption, verify on hardware.

Gallery 5 shows Micro-USB sibling in portrait with port down. Its drawing gives 27.94 by 48.26 mm, 25.40 row span, 2.54 pitch, 18.00 antenna width and 6.04 projection. Comparison only. Verify matching Type-C substrate edges and header centres before use.

D7 left shows 2 wide, 8 narrow and 2 wide solder tails, centre line y816. Inner spacing 0.49 to 0.55 mm. Outer pairs 0.86 and 0.80 mm. Tail designators are locations only. D7 right four shell locks near (666,834), (805,834), (666,902), (805,902) px, antenna up. Mechanical features only. Retain in photo coordinates because post housings hide the rear edges. No footprint, tab bonding or mating pin assignments inferred.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 50 contact markers only. No copper, drilling, post bodies or routing. J3–J5 share one socket. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress/working.yaml)
