<!-- oomp:readme:start -->
# BMP280 3.3 V pressure sensor breakout · AI notes

Part ID `electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/07877a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress) · BIP39 **always design ring avocado** · MD5-6 `07877A`

[Exact item](https://www.aliexpress.com/item/1005008455214772.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 11 × 14.7 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/pressure_temperature/bmp280/3_3v/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_pressure_temperature_bmp280_3_3v_purple_pcb_aliexpress`.

## Evidence and checks

Selected BMP280 3.3V option is distinct from BMP280 5V; image shows purple board with two mounting holes and six pads. This is separate from rank 039 BME280 humidity-capable option.

**Seller dimensions** · Selected 3.3 V option image labels 11 by 14.7 mm; orientation here uses 11 mm width, 14.7 mm height.

**Estimate** · Straight-on gallery labels face: outline approximately x137..289, y175..381 pixels; hole centres x164, y201 and 348; contact row x274. Scaling the outline independently to seller size gives hole centres x1.95 y1.85/12.35 and contact row x9.9 mm. Contact y positions estimated from 2.54 mm pitch beginning y0.8 mm.

**Limits** · Hole diameter 3.2 mm and centres are photo estimates. Pitch 2.54 mm and PCB thickness 1.6 mm are assumed. Markers are illustrative locations, not copper or drills; verify on sample.

Labelled face up; contact row right, VCC at top. Contacts from upper left (+Y down); holes from board centre (+Y up), mm.

### Connector study · 2026-12-23 · BMP280 3.3V purple

- Seller gives 11 x 14.7 mm and labels VCC GND SCL SDA CSB SDD; two mounting holes visible.
- Description specifies 3.3 V and I2C/SPI for selected variant, distinct from 5 V variant.

Photo-derived hole and contact locations, pitch, drills and component identity need sample verification.

### Physical checks

- Verify fitted BMP280, pad/drill geometry, actual pitch, two hole centres and sensor placement on a measured sample.
- Confirm SDD mapping and I2C/SPI configuration; seller warns 3.3 V board is not 5 V tolerant.

Independent locations; physical pad numbering unverified. Labelled face up; contact row right, VCC at top. VCC GND SCL SDA CSB SDD top to bottom. Hole and contact centres estimated from straight-on selected image.

Labelled face up, six contacts on right, VCC at top. Loose six-pin header candidate only; individual contact markers have no assumed copper geometry. Confirm chip marking, pad/drill geometry, hole centres and sensor position on reverse.

### Seller gallery

- Purple board and six-pad row are shown with loose header; seller image gives 14.7 by 11 mm.
- The seller offers a different 5 V board as a separate option.
- Straight-on selected option image labels six contacts VCC GND SCL SDA CSB SDD in order; header is loose.
- Expanded seller text states the 3.3 V board supports I2C/SPI and warns against 5 V.

### Discrepancies

- Platform AI overview claims both voltages while seller distinguishes voltage variants.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
