<!-- oomp:readme:start -->
# SSD1306 I2C white OLED module · AI notes

Part ID `electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/c770bb](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress) · BIP39 **shuffle magic welcome foster** · MD5-6 `C770BB`

[Exact item](https://www.aliexpress.com/item/1005006141235306.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 27.5 × 27.8 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/oled/ssd1306/i2c/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress`.

## Evidence and checks

Selected White 1pcs image shows a blue four-hole OLED carrier and four pads labelled GND VCC SCL SDA. Seller title and description identify SSD1306 and 128x64.

**Source** · Seller gallery dimension drawing; front view with header at top. Width is parallel to the header; height is perpendicular.

**Note** · Drawing claims PCB 27.500 +/- 0.5 mm wide and 27.800 +/- 0.2 mm high. Dimensions are seller claims, not physical measurements; confirm selected unit and mounting centres.

**Mounting** · Gallery 6 specifies 23.500 × 23.800 mm centres, 2 mm from edges, four R1.00 openings. Half spans give ±11.75 and ±11.90 mm. The 7.62 mm row is centred horizontally. The header inset is estimated at 1.5 mm by comparison with the 2 mm bore offset.

**Panel** · Gallery 6 shows 26.700 ±0.2 × 19.260 ±0.2 mm panel, 0.4 mm side inset and 4.27 mm top inset. Active area 21.744 × 10.864 mm starts at (2.878, 6.370) mm.

**Limits** · Rectangular clearance outline only. The drawing and photo show a bottom ribbon recess whose exact width and depth need measurement. Do not fill that space with a mounting feature. Thickness, square corners, panel depth, rear header and flex fold are assumptions. PCB material and mechanical stack tolerances unknown.

Display facing viewer and J1 at top. Hole centres in mm from PCB centre with +Y up. Connector and panel coordinates in mm from top left with +Y down.

### Connector study · 2026-12-22 · White 1pcs

- Option zoom and gallery 1 show GND VCC SCL SDA above the glass. Three display colours are illustrated. The selected white image has four round corner holes.
- Gallery 2 shows a rear four-pin header, IIC ADDRESS SELECT, a small three-lead package, passives and a folded copper flex. No readable controller code.
- Gallery 3 and 4 are wiring examples with elongated mounting slots. Their hole shape differs from the selected unit.
- Gallery 5 shows GND VCC SCL SDA. Gallery 6 numbers these 1 to 4 left to right. Remaining images illustrate display colours.
- Expanded description says SSD1306 and I2C. Specifications confirm 128 × 64. The seller voltage ranges still disagree.

### Physical checks

- Confirm actual PCB outline, hole centres, thickness and selected unit pin order by measurement.
- Verify the controller and safe supply and logic voltages for the supplied revision.

Left to right from GND as drawn by the seller. Display facing you, header at top and flex below. J1 GND VCC SCL SDA. Centred 7.62 mm span with provisional 1.5 mm top inset.

Rear header clearance based on gallery 2. Bare pads may be supplied instead. Four positions on the seller 2.54 mm pitch match the candidate header land pattern. No verified display assembly or controller package match. Verify strap setting, address, pull-ups, supply limits, fitted header and mechanical stack.

### Seller gallery

- The selected option image shows four pads labelled GND VCC SCL SDA from left to right with the display facing forward and header at the top.
- The seller description identifies SSD1306, 128 x 64 pixels and I2C/IIC; the option label is White 1pcs.
- The gallery diagram shows four corner holes, 2.54 mm header pitch, and a nominal 27.5 by 27.8 mm PCB.

### Discrepancies

- The interface diagram claims 2.2-5.5 V while sample wiring and description state 3.3-5 V; confirm the selected hardware before using either range.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
