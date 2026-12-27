# SSD1306 I2C white OLED module

White 1pcs, four-pin I2C display on blue PCB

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
| [I2C row · GND VCC SCL SDA](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1) | Candidate — unverified |
| OLED glass · White 128 × 64 option | unmatched |
| Flex tail · Folded beneath display | unmatched |
| Controller · SSD1306 seller claim only | unmatched |
| Address link · IIC ADDRESS SELECT | unmatched |
| Rear device · Three leads with unreadable code | unmatched |
| Resistors and capacitors · Rear R and C references | unmatched |

## Scope

Selected White 1pcs image shows a blue four-hole OLED carrier and four pads labelled GND VCC SCL SDA. Seller title and description identify SSD1306 and 128x64.

{'limits': 'Rectangular clearance outline only. The drawing and photo show a bottom ribbon recess whose exact width and depth need measurement. Do not fill that space with a mounting feature. Thickness, square corners, panel depth, rear header and flex fold are assumptions. PCB material and mechanical stack tolerances unknown.', 'mounting': 'Gallery 6 specifies 23.500 × 23.800 mm centres, 2 mm from edges, four R1.00 openings. Half spans give ±11.75 and ±11.90 mm. The 7.62 mm row is centred horizontally. The header inset is estimated at 1.5 mm by comparison with the 2 mm bore offset.', 'note': 'Drawing claims PCB 27.500 +/- 0.5 mm wide and 27.800 +/- 0.2 mm high. Dimensions are seller claims, not physical measurements; confirm selected unit and mounting centres.', 'panel': 'Gallery 6 shows 26.700 ±0.2 × 19.260 ±0.2 mm panel, 0.4 mm side inset and 4.27 mm top inset. Active area 21.744 × 10.864 mm starts at (2.878, 6.370) mm.', 'source': 'Seller gallery dimension drawing; front view with header at top. Width is parallel to the header; height is perpendicular.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Glass, active area, flex and rear pins are clearance estimates. The bounding rectangle encloses the unmeasured flex recess. Verify the actual connector before use. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/working.yaml)
