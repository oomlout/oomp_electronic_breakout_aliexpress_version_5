# ESP32-S3 N16R8 with dual USB-C

S3-N16R8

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
| Header strips · 22 ways each, loose | unmatched |
| USB-C sockets · 12 visible tails each | unmatched |
| Radio module · ESP32-S3, N16R8 suffix | unmatched |
| Serial bridge · CH343P | unmatched |
| Regulator · 1117 3.3 | unmatched |
| Buttons · RET and BOOT | unmatched |
| RGB package · WS2812 seller claim | unmatched |
| Indicators · PWR and serial per G3 | unmatched |
| Three-pin devices · Auto boot candidates | unmatched |
| Diodes · Near USB, type unknown | unmatched |
| SMD passives · Includes zero link and capacitors | unmatched |

## Scope

Gallery 9 shows the selected S3-N16R8 board alone with ESP32-S3 and N16R8 on the shield, two unpopulated 22-way rows and dual USB-C.

With centred rows at 1.27 and 26.67 mm, candidate 1.7 mm copper gives 0.42 mm on both sides vs 0.50 mm limit. All 44 pads failed copper_edge_clearance. At G9 measured centres the same assumed copper leaves roughly 0.21 mm left and right. No adjustment to outline, centres or rules. G9 top lands have rounded ends, roughly 29 by 24 px including highlights and white opening about 17 px across. D13 top symbols square. PDF p1 square pads on another version. Actual copper and drill dimensions unresolved. D13 still supports centre spacing.

G9 bare edges x82–479 y104–921. Allow 3 px per pick for blurred edge, hole reflections and slight roll. Transverse residual +0.429 mm, both length residuals +0.522 mm within combined two-axis allowance about 0.60 mm. This is not independent corroboration. The 2495.63 mil arrow reaches past the antenna to the substrate bottom (63.39 mm). Applying that overall height to the substrate would shift the last contact about 6 mm. G9 antenna projects about 6 mm, both shells about 1.4 mm. No separate bores visible. Square corners assumed from G9. Thickness 1.6 mm illustrative, material unknown.

D13 dimension sheet. 1100 × 2250 mil = 27.94 × 57.15 mm at the bare purple outline. Header spans 1000 × 2100 mil give 25.40 × 53.34 mm, 21 intervals of 2.54 mm. Centre both banks as drawn at x1.27 and 26.67, y1.905 to 55.245 mm. Width fraction by G9 is 397/817 vs 27.94/57.15. Seller arrow errors, edge offsets and laminate tolerances unspecified.

G9 two groups of twelve visible joints behind the mouths, each 2 wider, 8 fine and 2 wider. Outer pair intervals 0.77–0.85 mm, inner mean 0.50–0.51. Local identifiers describe physical positions only. On each socket the visible shell flanks near x140/269 and x297/424 at y838 and 900 px are separate mechanical anchors. No slot or bond model. G9 shows devices at the link areas. No exposed jumper pair confirmed on this option.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 68 positions only, including 24 USB tails. No copper, drilling, fitted strips or routing. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress/working.yaml)
