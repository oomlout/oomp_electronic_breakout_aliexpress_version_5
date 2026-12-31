<!-- oomp:readme:start -->
# INA3221 three-channel current and voltage monitor · AI notes

Part ID `electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b67d49](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress) · BIP39 **reopen tumble fantasy funny** · MD5-6 `B67D49`

[Exact item](https://www.aliexpress.com/item/1005006386402576.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 32 × 38 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina3221/3_channel/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress`.

## Evidence and checks

INA3221 Black, 1PCS in gallery 7 and 9. Three R100 shunts with CH1–CH3 and three unplated-looking holes distinguish this from the INA219 and INA226 boards.

**Registration** · Seller PCB size 38 × 32 mm, oriented as gallery 7 with CH1 upper left and header right. Shared listing size, aspect matches selected option. Tolerance unknown.

**Estimate** · Coordinates approximated from the black option photograph using the 32 by 38 mm seller outline and candidate 2.54 mm loose header pitch. Connector centres and larger contact pitches are approximate and require checking. The 1.6 mm thickness and square corners are illustrative. Visible round openings are omitted pending identification and measurement.

Component side up, CH1 top left and small header at right; +X right, +Y down.

### Connector study · 2026-12-29 · INA3221 Black, 1PCS

Live SZHAD listing was set to INA3221 Black and 1PCS. The selected image shows three R100 shunts, three pairs of channel connections, an eight-position header row and a separate three-position group. The header is pictured loose.

### Physical checks

- Obtain matching reverse for eight-way order, channel polarity and shared nets. Verify hole centres, sizes, shunt specifications and manual.

Each vertical group top to bottom, lower row left to right. Component face up, channels left, header right. CH1, CH2, CH3, header, lower supply. Loose header excluded.

Loose header excluded. Three R100 markings visible. Seller identifies INA3221. Channel polarity, power wiring, header functions and resistor ratings require verification.

### Seller gallery

- Selected face with CH1 through CH3 down left shows GND GND VPU along bottom, eight small pads on right and A0 jumper pads labelled GND SDA SCL VS across top. Loose straight header.
- Seller states 0.1 ohm 1% 2 W shunts, address choices 0x40, 0x41, 0x44, 0x45 and board mass 4.4 g without connectors.

### Discrepancies

- Description mentions separate bus voltages but wiring panel 1 depicts a common rail. Confirm traces before assuming independence.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
