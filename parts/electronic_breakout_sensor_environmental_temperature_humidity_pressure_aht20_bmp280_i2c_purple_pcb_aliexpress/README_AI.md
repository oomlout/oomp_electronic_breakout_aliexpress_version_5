<!-- oomp:readme:start -->
# AHT20 and BMP280 environmental sensor module · AI notes

Part ID `electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a70fdf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress) · BIP39 **poem leave spider post** · MD5-6 `A70FDF`

[Exact item](https://www.aliexpress.com/item/1005007702473893.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15 × 15 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity_pressure/aht20/bmp280/i2c/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress`.

## Evidence and checks

Selected Module image shows two metal sensor packages and two mounting holes on a purple PCB; reverse gallery photograph is marked AHT20+BMP280.

**Note** · Seller gallery 1 explicitly labels both board edges 15 mm; description says 1.5 x 1.5 mm. Use the dimensioned image provisionally, not a silent unit conversion.

**Estimate** · Gallery 2 straight-on component face spans x=238..363 and y=163..289 pixels. Scaling X and Y separately by 15/125 and 15/126, apparent hole centres (253,223) and (348,223) are approximately (1.8,7.14) and (13.2,7.14) mm from upper left. Hole bores appear about 23 px across, approximately 2.8 mm. Pad centres span about 66 px, consistent with three assumed 2.54 mm intervals. Square first pad is approximately &#91;3.7,13.2&#93;. All dimensions and photo estimates need physical verification.

**Limits** · Seller outline is unverified; board thickness 1.6 mm, square corners and sensor clearance heights are assumptions. No tolerance or material is established.

Component face up with sensor packages above and header row along bottom. Hole pairs relative to centre, +Y up; connector and clearance coordinates from upper left, +Y down, mm.

### Connector study · 2026-12-22 · Color: Module

- Gallery 1 dimensioned component face shows 15 mm by 15 mm, two bores and four pads labeled VDD SDA GND SCL.
- Gallery 2 shows component face with header along bottom, sensor packages at top and a separate straight four-pin strip. Square pad at VDD on the left.
- Gallery 3 oblique view and gallery 5 selected option show two metal packages, three small devices and unsoldered pads.
- Gallery 4 reverse is marked AHT20+BMP280. Its header edge is at the top in the image; front and reverse must be mirrored with the same physical edge held fixed.
- Seller text states 1.5*1.5mm, says I2C and 4P GROVE cable, and separately gives 2.8–5 V and 2.0–5 V; generic specification says analog.

15 mm image and 1.5 mm text conflict; 15 mm is a provisional seller graphic, not a measurement. Actual sensor markings, fitted header, routing and voltage limits are unverified.

### Physical checks

- Confirm actual sensor identities, board and hole dimensions and header order on the supplied board.
- Verify the voltage range and electrical interface independently on the physical unit.

Board positions left to right; local pad 1 is square VDD at left. Component face up, sensors above and header at bottom. VDD SDA GND SCL left to right. Four pads at assumed 2.54 mm pitch, first pad estimated at &#91;3.7,13.2&#93; mm. Header is supplied separately.

Use gallery 2 orientation, component face up and host row along bottom. Header shown loose, so no fitted body is asserted. Local four-pin straight header provides candidate 2.54 mm land pattern and symbol only. Both metal sensor packages are unmatched: labels on reverse establish board designation, not chip markings or package assignment. Actual sensor part codes, electrical limits, component heights, mounting geometry and any rear routing require a physical sample.

### Seller gallery

- Selected image depicts two sensor packages, two mounting holes and four header pads on a purple board; reverse image says AHT20+BMP280.
- Front gallery view labels the four positions VDD SDA GND SCL; seller description identifies I2C output.
- Seller text gives size as 1.5 x 1.5 mm, which is implausible for the pictured board and requires clarification.

### Discrepancies

- Seller description states both 2.8-5 V and 2.0-5 V; a generic specification calls the output analog despite the I2C description.
- Gallery 1 labels 15 mm by 15 mm whereas seller text states 1.5 x 1.5 mm; dimensions require measurement.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
