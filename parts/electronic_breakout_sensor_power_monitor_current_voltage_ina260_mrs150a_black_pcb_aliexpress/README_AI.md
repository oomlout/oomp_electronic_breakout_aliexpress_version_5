<!-- oomp:readme:start -->
# INA260 MRS150A power monitor · AI notes

Part ID `electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/cf92e3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress) · BIP39 **sort novel timber torch** · MD5-6 `CF92E3`

[Exact item](https://www.aliexpress.com/item/1005009749471993.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23 × 23 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina260/mrs150a/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_power_monitor_current_voltage_ina260_mrs150a_black_pcb_aliexpress`.

## Evidence and checks

Sole board. Gallery 2 rear reads INA260 and MRS150A, gallery 3 front shows 16 leads and no external shunt. Distinct from red INA219 and CJMCU-226.

Seller product size 23 x 23 x 2 mm. Square outline consistent with gallery 3, loose header excluded. No tolerance specified. G3 443 x 434 and G2 444 x 456, about 3 px uncertainty from edges, slight rotation and glare. Rotate G2 270 clockwise then reflect X. Top openings near 52 px or 2.7 mm clear, outer ring excluded. Corners about 45 px. Header spans 344 px across seven gaps. Top pair spans 98 px. Thickness 1.6 mm and corner radius 2.3 mm are study assumptions. Verify on sample.

Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.

### Connector study · 2026-12-31 · Single INA260 Power Sensor with loose eight-pin header

- Shenzhen icstation Co. Ltd., sole INA260 item. Expanded seller description states 23.00 x 23.00 x 2.00 mm and repeats all five gallery IDs. G3 front has 16 leads, A1, A0, VB links, loose eight-way strip and vacant two-way terminal pattern. G2 MRS150A rear confirms bus and logic legends.
- G2 two unlabelled discs on back, G3 two small isolated silver dots in halos. Link continuity unknown including possible trace under VB. No power or current rating verified.

### Physical checks

- Check IC marking, VB connection, address defaults, current routing and ratings, pitch, thickness, corner radii, mounting geometry and terminal footprint.

Local positions in physical order. IC facing up, large terminal pads at top. Both connectors unpopulated. Top then bottom rows left to right, A1 and A0 pairs, VB, dots and rear discs. IC facing up, large terminal pads at top. Both connectors unpopulated.

IC facing up, large terminal pads at top. Both connectors unpopulated. OOMP straight 8-way 2.54 mm header and 2-way 5.08 mm terminal candidates fit spacing approximately. Header has round first pad and terminal lands are elongated. Copper and drill dimensions unknown. Verify current path, link states and both supply limits.

### Seller gallery

- Gallery 3 shows two mounting holes flanking Vin+ and Vin-, solder links A0, A1 and VB, and separate eight-pin strip. Rear specifies 0 to 36 V bus and 15 A max, unverified connector and trace capability.

### Discrepancies

- Rear reads 3 to 5 V logic, seller specifies 3.3 to 5 V. Product height 2 mm is not established PCB thickness.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
