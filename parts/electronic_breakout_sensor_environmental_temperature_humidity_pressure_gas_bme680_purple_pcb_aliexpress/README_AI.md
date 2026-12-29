<!-- oomp:readme:start -->
# BME680 temperature, humidity, pressure and gas module · AI notes

Part ID `electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/6526f1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress) · BIP39 **gown daring fantasy want** · MD5-6 `6526F1`

[Exact item](https://www.aliexpress.com/item/1005010502150748.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18.5 × 16 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity_pressure_gas/bme680/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress`.

## Evidence and checks

Selected BME680 Board. Gallery 2 and 6 rear read BME680, matching the two-hole carrier with a sensor tongue in gallery 1. Different outline and model from GY-BME280-3.3.

**Registration** · Gallery 3 and identical panel 3. Sensor face up, header left, projection right. Overall 18.50 x 16.0 mm, main body extends 14.0 mm to shoulder and projection is 5.0 mm across. Seller nominal, no tolerance given.

**Shape** · G3 arrows nominal, tolerances and laminate unspecified. Thickness assumed. G2 400 px wide and 345 high after rotation, projection about 106 px across. Main shoulder near pixel y 289 implies 13.74 mm versus 14.0 arrow. Retain G3. Side clips estimated 1.50 and inner radii 1.05. Thickness shadow excluded.

**Holes** · G2 front white interior x 67 to 112 at y343 and x316 to 361 at y342 about 46 pixels or 2.13 mm. Rear openings about 45 to 48 px. Tentative 2.15 mm. Ring outer diameter about 3.1. Plating, ground connection and fastener head clearance unverified. Average front and mirrored rear centres. Check tip, airflow and mounting strain.

**Header** · G2 five gaps average 2.579 front, 2.586 rear. About 0.19 mm reading error on extents per face. Use 2.58 estimated for drawing only. 2.54 remains plausible. VCC interior 20–22 px about 1 mm and round outer near 1.6 mm. Local straight 6-way 2.54 has first square and 1.70 lands, would leave about 0.31 mm to edge at x1.16 against 0.50 target. Reject copper. Strip shown loose.

**Parts** · G2 silver square about 66 px at (211,227). Vent near (197,242) in G2 and toward top left in G3. Unreadable code. Three tan parts, three-terminal near VCC, six-terminal package and eight-terminal 103 plus two separate 103. 10 k interpretation provisional. Do not infer level shifter or pull-up nets.

G3 component face up. Header left, tongue right. Millimetres from upper left X right Y down. Mounting offsets from centre Y up.

### Connector study · 2026-12-29 · BME680 Board

Goodsinzone Store 1005010502150748 BME680 Board only. Rechecked selected G1 zoom, all seven gallery views, specifications and eight description panels. Capture 20261229T151916328444Z. G7 repeats G1, D1–6 repeat corresponding gallery and D7–8 store information. Manual repeats same photographs. Vented metal can with dark hole and faint code, tongue right, mounting rings yellow-white in glare. G2 and G6 BME680 rear silk. G3 apparent 662K or similar, unreadable six-terminal part.

### Physical checks

- Confirm bore pattern, chamfers, header pitch, gas port clearance, sensor ID, voltage translation and I2C address straps.

Read down the left edge from VCC. Sensor at right. Component side. VCC to CS. Local numbers. Loose strip omitted.

Sensor side up, six bare holes, loose header omitted. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin conflicts with first pad and edge web. OOMP BME680 LGA8 consistent with carrier label. No exposed underside. Three-lead body could match XC6206, code inconclusive. Bore fit, package codes, address, voltage and translation, passives and signal routing.

### Seller gallery

- Gallery 3 and panel 3 show two larger holes flanking the tongue, a three-lead package near VCC, two small packages and 103 markings. Galleries 4-5 show the loose strip. Sensor mark unreadable.
- Seller claims 3.3-5 V supply, I2C up to 3.4 MHz and three or four wire SPI up to 10 MHz with -40 to +85 degrees C operation. Not verified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
