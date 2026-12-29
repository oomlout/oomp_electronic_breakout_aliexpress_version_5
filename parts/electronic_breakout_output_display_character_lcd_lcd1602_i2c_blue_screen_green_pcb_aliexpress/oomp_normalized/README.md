# LCD1602 blue display with I2C backpack

Blue and module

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
| LCD strip · 16 soldered joints | unmatched |
| Host header · 4 bent posts | unmatched |
| Backlight link · LED shunt | unmatched |
| Solder lands · A / K by leads | unmatched |
| LCD and bezel · Blue 16 × 2 | unmatched |
| Adapter · MH, black | unmatched |
| Expander · PCF8574 family candidate | unmatched |
| Display ICs · U1 U2 under resin | unmatched |
| Trimmer · Blue, contrast | unmatched |
| Address pairs · A0 A1 A2 | unmatched |
| Indicator · POWER | unmatched |
| Passives and driver · Values unconfirmed | unmatched |

## Scope

Selected gallery 8 reads 5V (blue screen) and shows a soldered adapter with a blue trimmer and jumper on the rear. The historical PCF8574 entry covers only a loose adapter.

G7 separate option matched to fitted assembly by MH, trimmer, power indicator, shunt, three link pairs and right angle strip. Use as conditional carrier projection only. Full-size G7 saved at web_aliexpress/20261229_supplementary/G7-original.avif. G7 ±3 px at housing centre lines, no bent post tips used as PCB holes. Align middle two J1 positions, compare remaining 14. Worst shift 0.52 mm. Long header exit span about 7.65 mm and link pair 2.70. Offset X6.58 Y−0.09, projected from rear. Areas with obscured holes remain estimates. G8 folded tabs, backlight wires, A0–A2 open-looking pads and test vias are not added headers.

Front four edge corners ±2 px. Initial rough G8 strip pick 421,115 to 573,249 missed 38.10 by 1.306 mm. Re-read the solder centres in 4× crop from 388,86. Actual 423.5,117 to 571.5,247 gives 38.286 mm. Same 1.2 mm limit. Projection error about 1.60 mm including corner and solder reading. All J1 centre-to-edge estimates fall inside image uncertainty. Confirm on a sample. J1 on 2.54 pitch from x7.7 y1.4, centres only. No square first copper or verified drilling. Do not shift down to the AD156 drawing.

Four circular corner openings match nominal 75 × 31 pattern. G8 H3 near inner rim x556–576 at y503 and y494–513 at x566 project to 3.094 and 3.092 mm. Use 3.1 mm estimated for all four. Nominal 0.95 mm webs within photo uncertainty. Ring edges excluded. Verify before drilling or specifying screws.

D8 green artwork uses the identical G8 view shifted about -23,+35 px. Same 16 solder joints, right backlight leads, mounting and bezel tabs. Count once. Arrows end at long and short substrate edges, 80 × 36 mm. G8 perspective prevents direct aspect reading. G7 adapter width/height ratio 537/246 = 2.183 vs D2 black PCB 41.5/19 = 2.184. Thickness 1.6 illustrative. Square corners, material, stack and tolerances unconfirmed.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 24 markers only. Rear stack illustrative. Copper and contact drills unknown. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress/working.yaml)
