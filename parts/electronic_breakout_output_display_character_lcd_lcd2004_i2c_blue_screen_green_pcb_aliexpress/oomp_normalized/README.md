# LCD2004A blue display with I2C backpack

Blue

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
| LCD strip · 16 joined | unmatched |
| Host header · 4 bent posts | unmatched |
| Backlight link · LED shunt | unmatched |
| Solder lands · Lamp tails | unmatched |
| LCD links · J1 J2 | unmatched |
| Address links · A0 A1 A2 | unmatched |
| Display · 2004A | unmatched |
| Resin packages · U1 to U5 | unmatched |
| Adapter · MH | unmatched |
| Expander · PCF8574 family candidate | unmatched |
| Indicator · POWER | unmatched |
| Transistor · 8050 | unmatched |
| Trimmer · Blue | unmatched |
| Passives · C and R references | unmatched |

## Scope

Selected Blue. Galleries 3 and 5 show the blue assembly. Gallery 4 and panel 6 show 2004A with five resin covers and rear adapter. Distinct from the 1602 and loose backpack.

Rear matching MH proxy, not an exact identity. D4 inset checked independently on 41.5 × 19 frame at 392,230 660,115 743,201 461,338. Left joint at 408,230 maps 1.74,1.04. A0 to A2 near 657,216 673,209 689,201 map x30.29 32.77 35.39 near y15.4, compared G7 x30.29 32.77 35.09 near y15.9. Host posts raised, trimmer masks several joints. G7 to D9 maximum joint discrepancy 0.405 mm. D8 J1/J2 centres roughly 9.22,52.05 and 8.47,54.42 after reflection. Each appears bisected so two estimated halves per disc. Unknown connection and function. D8 lamp tails on right. Polarity unresolved.

D9 connected white openings near four hole centres (all RGB >233 in 800 square, start 3 px below centres), projected horizontal extents 3.14,2.60,2.99,2.20 mm. D8 3.00,2.26,3.25,2.45. Obliquity hides part of each opening. Estimate 3.0 mm, not a drill specification. Check plating, rim, edge clearance and tab slots before mounting.

D4 MH address pairs A0, A1, A2. Expander logo visible, suffix too soft. POWER indicator, 8050, 3362 style trimmer and 16 leads. D8 J1 J2 test or solder links, U1–5 resin, R1–8 and RF sites, C1–4 positions and vacant IC pattern. Confirm values, population and internal links.

None

98 × 60 conditional on common 2004A outline in both reference drawings. D9 span 38.218 vs 38.1 and D8 left bore span within 0.292 of 55. Four 2.5 margins consistent. Front mean 2.548 over 15. First solder projection 9.65,2.69 and last 47.87,2.56. Use 9.7,2.6 and 2.54 pitch. 1.6 illustrative. PCB material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 34 markers only. Copper and contact drills unknown. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_character_lcd_lcd2004_i2c_blue_screen_green_pcb_aliexpress/working.yaml)
