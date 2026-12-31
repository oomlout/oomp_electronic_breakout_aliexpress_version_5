<!-- oomp:readme:start -->
# AMG8833 8 × 8 infrared array · AI notes

Part ID `electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b95f93](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress) · BIP39 **rich wish search grain** · MD5-6 `B95F93`

[Exact item](https://www.aliexpress.com/item/1005006574741252.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18 × 18 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/temperature/thermal_array/amg8833/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_temperature_thermal_array_amg8833_blue_pcb_aliexpress`.

## Evidence and checks

Single listing and description specify AMG8833. Gallery 2 can reads P and 33, gallery 7 has ink by AMG8833. Distinct from black MLX90640 board.

G4 arrows 18 mm on both axes. G3 face 305 x 313 px with roughly 2.5 px edge and centre uncertainty. Scale axes independently. Six-hole span 229 px gives 13.17 mm, 0.47 longer than a 2.54 header across five gaps. G6 shows the same arrangement. G3 clear openings about 49 px, radius corners about 39 px except 26 px AD0 chamfer. Custom profile contains all corner estimates. Thickness 1.6 mm and custom corner geometry are study assumptions. Verify on sample.

Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.

### Connector study · 2026-12-31 · Single AMG8833 8x8 sensor with separate six-pin strip

- Your Cee, single AMG8833 plus separate strip. Live G2-7 IDs match registration. G2 shows six holes and P/33 can, G7 identifies AMG8833 on shared AMG8831/33 silk. G4 repeated in description 2. Specifications list 3 to 5 V, description I2C and 64 readings.
- G3 left row VIN to AD0. Separate unlabelled silver dot within upper mask opening. G6 reverse reflected vertically to keep header left and chamfer by AD0, two 103 chips, 220, 103 array and active devices. No second external row.

### Physical checks

- Confirm sensor body and aperture offset, chamfer and radii, thickness, hole centres and drill sizes, header pitch and address selection.

Local positions in physical order. Window up, loose strip omitted, pin row at left. VIN down to AD0, then the isolated disc. Window up, loose strip omitted, pin row at left.

Window up, loose strip omitted, pin row at left. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin has shorter span and rectangular pad one. Survey actual centres only. No exact local sensor match. Verify pitch, disc function, address straps and levels.

### Seller gallery

- Seller specifies I2C, 64 readings, up to 10 Hz, 0 to 80 °C, ±2.5 °C and 3 to 5 V board supply.
- Gallery 3 front has chamfer at AD0 corner. Gallery 6 shows regulator-side parts.

### Discrepancies

- Shared board silk names AMG8831 and AMG8833. Gallery 3 boxes blank. Use marked example for model identity.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
