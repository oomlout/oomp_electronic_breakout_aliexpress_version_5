# PC817 four-channel optocoupler isolation module

PC817 4 Channel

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
| Screw pair · Green, two ways | unmatched |
| Link strip · Two posts | unmatched |
| Jumper cap · Yellow fitted | unmatched |
| Photocoupler · EL 817 visible, check all | unmatched |
| Indicator · White SMD, polarity unclear | unmatched |
| Resistor · 302 appears on both banks, likely 3 kΩ | unmatched |

## Scope

Selected PC817 4 Channel instead of default dual. Gallery 3 and 9 match panels 8-10 with 817 Module, 4 Channel Isolation and four corner holes.

**Provisional scale · 7.62 mm DIP span assumed. Verify on a sample before use.**

D9 four inner rims about 44–47 px, D10 about 50–52 px, estimate 3.1 mm. D9 coordinates rounded 0.01 to preserve placement. Plating and clearances unresolved.

None

D9 conditional on U1 lands 1 and 4 measured 112 px apart. Local EL817 machine footprint 7.62 across, 2.54 down. Predicted offsets of remaining lands across four packages differ by up to 0.173 mm. 35.106 × 43.407. D10 same test 128 px, max 0.159, outline 34.766 × 43.041. Retain clearer D9. Difference up to 1.024 mm on raised screw axes. Perspective, refraction, illustration resizing and pitch uncertainty not tolerances. No width from two or eight channel pictures. Assume 1.6 thickness, square corners, material unknown.

D9 and D10 screw head centres only, display projection. D9 two-way gaps 3.26–3.41, D10 3.16–3.28. Estimate with D9. No tail locations. Shunts shown fitted at all four black bases, contact positions inferred from two footprint halves. D9 first cap appears at x705 versus base x678 on D9. D10 shows much less lateral shift. Reject raised cap as joint reference. D9 pair span about 2.45 and D10 2.32–2.44. No isolation slot inferred. Main groups indexed separately.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 24 projected markers. No verified copper or connector drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress/working.yaml)
