<!-- oomp:readme:start -->
# GY-68 BMP180 double-hole pressure sensor · AI notes

Part ID `electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/3a0d64](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress) · BIP39 **deliver hen buffalo venue** · MD5-6 `3A0D64`

[Exact item](https://www.aliexpress.com/item/1005007935373624.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 13.5 × 15 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/pressure_temperature/bmp180/gy_68/double_hole/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_pressure_temperature_bmp180_gy_68_double_hole_blue_pcb_aliexpress`.

## Evidence and checks

GY68 Double hole selected, G7. Blue five-hole signal row, two large bores flanking the metal sensor and loose strip. G4 rear confirms two distinct layouts. Exclude G8 single-hole four-contact carrier and the purple BMP280 family.

G6 seller arrows along the two-hole edge 13.5 mm and from sensor to header 15 mm. Orient five pads at top. Tolerance unlisted. G6 rectified. Header span 10.56 versus nominal 10.16 for loose strip. Keep centred nominal pitch and seller outline, check fit. Inner white bore width about 82 px equivalent to 3.22 mm. Sharp corners, assumed 1.6 mm laminate.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · GY68 Double hole

- NUORMK Wholesale Store, GY68 Double hole selected G7 S04c391541c9. G6 S4c17d2855e5 size, G4 Sba0bbe368e8 left rear. No extra rear contacts. Seller calls BMP180 digital I2C, 300 to 1100 hPa. Chip supply figures do not establish board input limits. D1 four-pin layout excluded.
- G7 order confirmed by G6. Loose straight 5P. Two 472 parts beside three small capacitors and three-terminal device. Vented package between large holes.

### Physical checks

- Check sensor marking, regulator and 3.3 contact role, pitch and bore locations, thickness and component clearance.

Local positions in physical order. Row uppermost, vent below. Keep both screw heads away from the sensor. VCC at left, 3.3 at right. Row uppermost, vent below. Keep both screw heads away from the sensor.

Row uppermost, vent below. Keep both screw heads away from the sensor. Strip pitch plausible but end residual 0.2 mm. Location only. Verify sensor ID, VCC limits and 3.3 rail direction.

### Seller gallery

- Gallery 6 dimensions apply to the same five-hole face as G7. Two 472 resistors, SOT-style three-lead package and a vented metal case.
- Seller names BMP180. The can suffix is indistinct. Gallery 4 GY-68 rear silk is on the other board.

### Discrepancies

- Description 1 shows only four J1 contacts and VIN. Double-hole silk shows five including VCC and 3.3. Do not transfer the drawing or assume power direction.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
