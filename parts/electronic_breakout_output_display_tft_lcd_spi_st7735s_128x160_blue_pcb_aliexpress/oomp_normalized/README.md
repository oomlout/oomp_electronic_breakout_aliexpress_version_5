# ST7735S 128 by 160 TFT display module

1pcs blue PCB, seller described 1.8 inch display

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
| Display bank · GND through BL | unmatched |
| Loose header · Straight eight positions | unmatched |
| [Header candidate · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Display · RGB TFT LCD | unmatched |
| Controller · ST7735 silk vs ST7735S title | unmatched |
| Rear device · U4 | unmatched |
| Resistors · R1 R5 R6 | unmatched |
| Capacitor · C2 | unmatched |

## Scope

Seller title identifies ST7735S 128x160 SPI TFT; selected image shows blue PCB, rectangular display window, four corner holes and a pad row on one short edge.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Frame x218 to 781 in raw front spans y4.67 to 50.8 on study. Dark glass bounds and inner dark area tracked separately. Window [1.88,6.39] to [33.18,44.33] about 31.3 x 37.94. Optical border estimate only. No active pixel rectangle established. Flex near raw y171 to 400 at x218 to 255. Rear component positions reflected.

Bright opening about 27 px at x176 to 203 on upper photo y87. Exclude metal ring. Use front centres and nominal 2.2 mm. Front H1 to H2 29.99 and rear 29.90 vs drawing 31.00. H1 to H3 50.80 front and 50.72 rear vs 50.93. Top webs near 1.19, side webs near 1.35 mm. Top, bottom and pad edge distances near or within reading error. Verify all holes, edge clearances and fastener heads before fit.

Upper photo corners clipped about 10 to 12 px. Left edge starts at y68 vs y57 extremum and top at x170 vs x160. Right edge similarly clipped to x828. Use 0.9 mm chamfers. Check screw seating on sample.

Panel 2 at 1000 square, seven intervals of 31 px in each face give 217 px. Front straight row, rear 3 px total drift. Inferred front 34.99 x 55.55, rear 34.99 x 55.63. Reading allowances 0.99 and 1.38 mm exclude pitch, lens and artwork error. Repeated images share scale. Ignore advertised diagonal. No independent measurement. Stock 1.6 assumed, unknown material and tolerances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Eight markers, frame, window, flex and U4. No copper, contact drills or loose header. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress/working.yaml)
