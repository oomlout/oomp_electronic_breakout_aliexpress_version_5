# 4 by 4 tactile matrix keypad

Single pictured module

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
| Straight header · 1 to 8 | unmatched |
| Tactile pushbutton · S1 to S16 | unmatched |

## Scope

Galleries 1 and 2 show physical plungers and S1 through S16 in four rows. Gallery 3 confirms through-hole joints and a square pad behind pin 1. No membrane tail.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

D2 inner spans 3.57 × 3.47 mm conditional. Use 3.5 diameter, D1 projected centres 3.32,3.16 and 36.06,3.06. Plating, clearance and usable fastener size unknown.

None

D2 straight within edge reading uncertainty, small residual tilt near S13. D1 widths 308 and 317 px. Rear corners projected into D2 aspect then scaled using J1.1 to J1.8. Conditional 39.16 × 41.30. Compare full header to local 17.78 mm row. Worst of ten independent checks 0.614 mm at S13.1. No seller dimensions, material or tolerances. D2 corner extent about 20 px, radius 2 illustrative. Assume 1.6 thickness.

Rear top joint spans 6.58–6.95 mm. Left joint spans 4.21–4.51 mm. OOMP electronic_switch_tactile_through_hole_omron_b3f_1000 machine footprint 6.5 × 4.5, two pairs of same-number pins across. Broadly compatible, whereas 2 mm header would imply spans of about 5.3 and 3.5 mm. Neither proves scale or manufacturer. D1 average centres used for regularized grid, X 9.66 and Y 8.77. D2 cases about 60 px and buttons 36 px. Height and lead protrusion illustrative.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Eight position markers. No contact drills or switch copper. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress/working.yaml)
