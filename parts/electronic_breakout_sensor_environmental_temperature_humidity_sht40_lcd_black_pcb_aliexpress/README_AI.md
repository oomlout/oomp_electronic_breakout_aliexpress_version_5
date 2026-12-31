<!-- oomp:readme:start -->
# SHT40 LCD temperature and humidity module · AI notes

Part ID `electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/7c7b23](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress) · BIP39 **ladder suit toddler bitter** · MD5-6 `7C7B23`

[Exact item](https://www.aliexpress.com/item/1005012865543976.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 75 × 31 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/sht40/lcd/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_temperature_humidity_sht40_lcd_black_pcb_aliexpress`.

## Evidence and checks

Changed Color from Acrylic accessories to SHT40 Module and read back. G2 and G8 explicitly caption SHT40. G3 and G7 specify SHT45. The display, coin-cell clip and 136 legend distinguish it from the smaller SHT31 carrier.

D4 LCD upright, battery to right. Arrows across the board. Seller warns of 1–2 cm manual error. Nominal only, check with a sample. G2 nominal calibration: cell spans about 175 px, 20.25 mm vs nominal 20. Component-side only. Estimate 27 px bores. Corner bevels and battery-side recess approximated. Around sensor at (9.95,5) outer air gap radius 4.4 and tongue end radius 1.85, neck 2.1. Thin top web roughly 0.6. Assumed 1.6 laminate.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · SHT40 Module

- YUXINJIE Store. Changed Acrylic accessories to SHT40 Module, selected S84495f20d98. G2 and G8 same. All five description images match. D4 S56ed4dcee46 75 by 31, CR2032, four second refresh. D5 S9458fd69599 sensor at left, LCD centre, no switch.
- G2 enlarged. Four lower and two upper unlabelled positions, rightmost square in each bank. LCD has ten folded leads at each edge. Bottom leads have small adjacent dots, relationship unverified. Separate clip joints and hidden battery contact. SHT40 per selection only. No rear photo.

### Physical checks

- Confirm actual sensor grade, purpose of the pad groups, rear geometry, battery clearance and mounting pattern.

Local positions in physical order. LCD readable. Sensor left, coin cell right. Keep upper left cutout clear. Pads and LCD leads left to right, then both clip joints. LCD readable. Sensor left, coin cell right. Keep upper left cutout clear.

LCD readable. Sensor left, coin cell right. Keep upper left cutout clear. No bus identified. Unverified lead and pad style. Hidden return under cell excluded. Check rear, sensor grade, pad roles and clip polarity.

### Seller gallery

- G2 front shows four corner holes, a four-pad group below sensor and two pads above the LCD at right. Square pad at right of both groups.
- D4 specifies CR2032. D5 locates sensor, LCD and battery. G4 through G6 include acrylic parts outside the chosen option.

### Discrepancies

- Both sensor choices reuse the board photograph. Choice verified by SKU and caption only. D5 calls the part SHT4X. No labelled host interface or verified I2C access.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
