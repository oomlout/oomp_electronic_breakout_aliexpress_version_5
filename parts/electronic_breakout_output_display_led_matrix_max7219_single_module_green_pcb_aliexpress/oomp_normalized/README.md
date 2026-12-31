# MAX7219 single 8×8 LED matrix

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
| Angle strips · Two fitted five-way banks | unmatched |
| Driver · MAX7219CNG 24 leads | unmatched |
| Socket · DIP24 | unmatched |
| Display · 8 by 8 common cathode per listing, unlit | unmatched |

## Scope

Only product shown. G1 and G4 read MAX7219CNG and show one 8×8 matrix on green PCB with loose cable in G1. Separate design from the long blue four-tile MAX7219 and seven-segment carrier.

Seller states 5 × 3.2 × 1.5 cm module and four 3 mm bores. G1 shows the display extending past the PCB, so the overall module dimensions are not yet a bare-board reference. G6 bare corner projection supports using these as provisional PCB dimensions. Bore spans 3.21 at H2 and 3.17 at H3 between (261,628) and (298,628). Allow 0.55 mm diameter discrepancy from 3 px per rim at about 11 px/mm. Retain stated 3. Driver joints (171,365) to (242,325) give 7.63 mm across socket, long span 28.32 over 11 intervals. Header spans 10.27 and 10.34, use nominal 10.16 centred. H3 web 0.61 mm, check. G1 display about 32 mm square, offset left, G6 matrix joints span about 24.2 by 17.8 mm. Assume 1.6 mm board, square edges. Verify tile and pin overhangs.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Drawing only. Verify footprint, drills and clearance on a sample. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress/working.yaml)
