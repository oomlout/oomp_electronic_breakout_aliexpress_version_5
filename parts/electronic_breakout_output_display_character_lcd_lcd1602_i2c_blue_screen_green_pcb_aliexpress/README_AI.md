<!-- oomp:readme:start -->
# LCD1602 blue display with I2C backpack · AI notes

Part ID `electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/20a600](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress) · BIP39 **camera copy clog silent** · MD5-6 `20A600`

[Exact item](https://www.aliexpress.com/item/32763867041.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 80 × 36 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/character_lcd/lcd1602/i2c/blue_screen/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress`.

## Evidence and checks

Selected gallery 8 reads 5V (blue screen) and shows a soldered adapter with a blue trimmer and jumper on the rear. The historical PCF8574 entry covers only a loose adapter.

**Scale** · D8 green artwork uses the identical G8 view shifted about -23,+35 px. Same 16 solder joints, right backlight leads, mounting and bezel tabs. Count once. Arrows end at long and short substrate edges, 80 × 36 mm. G8 perspective prevents direct aspect reading. G7 adapter width/height ratio 537/246 = 2.183 vs D2 black PCB 41.5/19 = 2.184. Thickness 1.6 illustrative. Square corners, material, stack and tolerances unconfirmed.

**Checks** · Front four edge corners ±2 px. Initial rough G8 strip pick 421,115 to 573,249 missed 38.10 by 1.306 mm. Re-read the solder centres in 4× crop from 388,86. Actual 423.5,117 to 571.5,247 gives 38.286 mm. Same 1.2 mm limit. Projection error about 1.60 mm including corner and solder reading. All J1 centre-to-edge estimates fall inside image uncertainty. Confirm on a sample. J1 on 2.54 pitch from x7.7 y1.4, centres only. No square first copper or verified drilling. Do not shift down to the AD156 drawing.

**Mounting** · Four circular corner openings match nominal 75 × 31 pattern. G8 H3 near inner rim x556–576 at y503 and y494–513 at x566 project to 3.094 and 3.092 mm. Use 3.1 mm estimated for all four. Nominal 0.95 mm webs within photo uncertainty. Ring edges excluded. Verify before drilling or specifying screws.

**Adapter** · G7 separate option matched to fitted assembly by MH, trimmer, power indicator, shunt, three link pairs and right angle strip. Use as conditional carrier projection only. Full-size G7 saved at web_aliexpress/20261229_supplementary/G7-original.avif. G7 ±3 px at housing centre lines, no bent post tips used as PCB holes. Align middle two J1 positions, compare remaining 14. Worst shift 0.52 mm. Long header exit span about 7.65 mm and link pair 2.70. Offset X6.58 Y−0.09, projected from rear. Areas with obscured holes remain estimates. G8 folded tabs, backlight wires, A0–A2 open-looking pads and test vias are not added headers.

G8 display facing viewer with 16 joints up. X right, Y down from top left in mm. Hole offsets X right Y up from centre. Rear reflected once.

### Connector study · 2026-12-29 · Blue and module

WAVGAT Official Store 32763867041, selected Blue and module from five. Checked all 11 galleries, enlarged G8 front and reverse, expanded LCD1602 16*2 specification and D1–13. Receipt 20261229T133410329966Z. G8 says 5V blue screen and shows 16 top joints, two right edge pads flanking the attached backlight leads, four bores, two resin packages and QAPASS. Black MH backpack carries an LED shunt, 16-lead package, blue trimmer, four side posts and three link pairs. G3 and D10 appear to read RG1602A on enlargement (initial RC reading uncertain). G6 and D13 are a bare display with different model text. G7 separate MH adapter reads PCF8574AT, not a conclusive chip ID for G8. D2 says 0x27 but D3 explicitly warns about different batches. D4–7 software instructions do not verify the address. Verify supply, levels and links on the actual board.

### Physical checks

- Confirm the selected LCD and adapter outlines, bore pattern, solder row and adapter offset, trimmer and jumper access, connector direction and bezel clearance.
- Read expander marking and address links, verify signal order from both sides and record which display controller is fitted.

LCD left to right. Host then link down. Two edge lands. Display up. Rear J2 and J3 seen through board. 16 solder joints, 4 host pins, 2 shunt posts, 2 lands. Rear header opens left. Link projects right.

J1 joins both boards. Rear J2 exits to display left, J3 to right. J4 and J5 are two opposite backlight lands on the right edge. Checked electronic_connector_header_2_54_mm_pitch_through_hole_16_pin and electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin and electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_2_pin. Local symbols, 1-row machine footprints and models exist. Straight J1 pitch plausible, but solder shape, offset and drill differ or remain hidden. Tall posts and bent tails on a separate board cannot be assigned to LCD holes. G7 does not confirm post reach. 24 surveyed positions only. Electrical mapping, controller, pull-ups, voltage limits, adapter address and link state. Measure display aperture, PCB thickness, fixing holes, cable projection and underside clearance.

### Seller gallery

- Gallery 1 shows two screen colours. Galleries 2–4 show the assembled versions, 5–6 are bare LCDs. Slot 7 is the adapter alone. Options 9–11 are green assembly or bare displays. Specifications say WAVGAT 16 by 2.
- Selected front has four corner bores and a solder row ending in 16. Rear shows QAPASS, U1 and U2 resin covers, A and K pads, folded tabs and a black MH backpack marked LED with three address links and a 16-lead IC. Four-pin legends appear GND, VCC, SDA, SCL from the LCD solder row outward.

### Discrepancies

- Gallery 3 appears to read RC1602A. The selected photo does not clearly establish that code, chip suffix or I2C address.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
