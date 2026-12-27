# MAX7219 four-module red LED matrix, blue PCB

MAX7219 4 in 1-Red option; one long four-tile PCB, with cable and loose header pictured separately.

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
| Input header · Bent five-pin | unmatched |
| Output row · Check loose header | unmatched |
| Cascade rows · Paired five-site groups | unmatched |
| LED tiles · 1088AS pictured | unmatched |
| Driver ICs · MAX7219 family | unmatched |
| Tile sockets · Check individual fit | unmatched |
| Other devices · Passives and loose lead | unmatched |

## Scope

Selected MAX7219 4 in 1-Red option shows four matrix tiles on a long blue PCB and separate five-wire cable.

Illustrative tiles centred over four socket banks. Leave end access for the lead. Check tile lift, input edge margin, socket height and access to the mounting holes beneath removable displays.

https://createlabz.store/cdn/shop/products/71FoqISFFhS._SL1500_1600x.jpg?v=1631005475

Read all eight columns independently. Centre each group from solder sites with nominal 2.54 mm spacing within each column only. Inter-tile marks at J2, J3 and J4 appear filled. J5 to J7 look open. They may be bridged. Preserve them separately. Do not infer continuity. Tile sockets are internal assembly interfaces.

Use primary panel 5 at 1024 square. Crop at [428,450] and enlarge twice. LED side with input right. Input tile bore centres [380,188] [674,325] [506,504] [206,352]. Register to full rear [582,484] [730,484] [729,371] [582,371] using the 128 by 32 projection with Y reversed for this comparison. Adjacent bores [315,161] [141,319] map to [93.21,6.25] [93.29,26.24]. Rear observations [548,484] and [548,371] give [93.09,5.96] [93.26,26.24]. Both within 0.32 mm. Allow 0.65 mm for about three enlarged pixels on primary and two on rear. Input edge corners [746,288] [486,575] resolve to [127.45,-0.02] [127.85,32.03]. Independent paired row endpoints near [320,211] [233,303] [290,200] [206,287] within about 1 mm. Do not use raised header tips. For the actual model rotate primary 180 degrees and reflect rear X once. The check_mm is the second adjacent bore in rear image coordinates.

https://createlabz.store/cdn/shop/products/71Bd8AXgXLS._SL1500_1600x.jpg?v=1631005475

Assume assembly L and W approximate bare PCB. Use 128 by 32 rather than square seller claim. Rear spans about 10.2 mm across four intervals, socket extremes [605,495] [706,495] about 17.8 across seven. Compare 10.16 and 17.78 at candidate pitch. Round bores about 17 to 18 pixels across for roughly 3 to 3.2 mm. Use 3 mm from earlier comparison. Treat small white dots as artwork pending verification. Assume square corners and 1.6 mm. Unknown material, drill finish, revision tolerances and individual socket overhang.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Approximate tiles. No internal wiring or header reach. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress/working.yaml)
