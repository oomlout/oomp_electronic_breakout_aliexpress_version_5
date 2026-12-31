<!-- oomp:readme:start -->
# VEML7700 ambient light sensor · AI notes

Part ID `electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b2af49](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress) · BIP39 **razor kid general fly** · MD5-6 `B2AF49`

[Exact item](https://www.aliexpress.com/item/1005009267990830.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 17 × 17 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/ambient_light/i2c/veml7700/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_ambient_light_i2c_veml7700_blue_pcb_aliexpress`.

## Evidence and checks

Single pictured module. G3 VEML 7700 silk and five positions, unlike the six-pin TSL2591 and distinct from GY-302. G7 reads I2C Lux Sensor.

G3 arrows nominal. Bounds 413 by 415 at 600. Apertures about 72 px and corner radius 53 px. Row span 261 px implies 10.74 mm vs 10.16 nominal for loose strip. Use 2.54 pitch about measured centre, check possible 16 mm actual width. Thickness 1.6 assumed. No stated tolerance.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- Great BOBOT 2 Store single VEML7700. G3 S3ed1b124c7a arrows and VEML 7700. G7 S884c20135a3 I2C Lux Sensor, VIN logic 3-5V. D5 S4427586f131 and title suggest 3.3 to 5. Ignore Hall and vibration fields. Generic PDF excluded.

### Physical checks

- Confirm optical part and support ICs, 3Vo role, voltage limits, pitch, hole centres and corner radii.

Local positions in physical order. Holes up, VIN left, optics face up. Bottom edge left to right. Holes up, VIN left, optics face up.

Holes up, VIN left, optics face up. Header loose. Five lead package likely regulates 3Vo. Six lead role inferred. Verify pitch, 3Vo role and voltage limits.

### Seller gallery

- G3 shows two large upper openings, a 103 array and a five-hole row. G5 and G6 show loose header and both faces. D7 and D8 split the dimensioned image.
- G7 reads Vin/logic 3-5V. Seller panels identify a digital light sensor.

### Discrepancies

- Generic fields describe Hall, vibration and temperature sensing. D5 gives 3.3–5 V. Actual level handling unverified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
