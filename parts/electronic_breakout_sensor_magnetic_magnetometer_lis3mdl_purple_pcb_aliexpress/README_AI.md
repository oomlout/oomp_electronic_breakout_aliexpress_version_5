<!-- oomp:readme:start -->
# LIS3MDL three-axis magnetometer · AI notes

Part ID `electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/6a7e14](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress) · BIP39 **heavy vague appear horse** · MD5-6 `6A7E14`

[Exact item](https://www.aliexpress.com/item/1005010279889278.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25.4 × 17.8 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/magnetic/magnetometer/lis3mdl/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_magnetic_magnetometer_lis3mdl_purple_pcb_aliexpress`.

## Evidence and checks

Welded option gallery 8 shows LIS3MDL label, two holes, protruding pins and side connector. Distinct from LIS3DH accelerometer and integrated orientation units.

**Source** · Seller description 4 YRTEK-LIS3MDL V1.3 dimension view. Hole centres inset 2.54 mm on adjacent edges, symmetric. Header omitted from height.

**Height without header mm** · 4.1

**Height tolerance mm** · 0.1

**Estimated placement** · Header first contact x 3.81 y 16 mm, 2.54 mm pitch. Side socket solder contacts x 22.8 y 6.3 through 9.3 mm at 1 mm pitch, estimated from photo; socket shell and header envelope illustrative. Thickness and corner radius estimated. Confirm against sample.

Centre of PCB in mm, +X right +Y up. Front view with header below.

### Connector study · 2026-12-29 · welded

Welded option selected; seller YRTEK-LIS3MDL V1.3 drawing supplies PCB and hole dimensions and connector pinout. Front photo shows eight fitted pins at lower edge and four-way socket on right; reverse diagram is mirrored.

### Physical checks

- Verify connector placement, PCB thickness, corner arcs, solder protrusions, strap state, sensor marking and device axes.

Header left to right; socket top to bottom as viewed from component face. Component face, mounting holes above, header below, socket right. DRDY INT CS SDO SDA SCL GND VCC; socket SCL SDA VCC GND. Contact centres estimated; marker rows only, socket mating footprint not modelled.

Verify sensor marking, I2C strap setting, supply limits, axes and connector mating orientation.

### Seller gallery

- Panel 3 shows 0x1C default and 0x1E alternate. From front with header below, X points up and Y left. Panel 4 specifies sensor centred on PCB.

### Discrepancies

- Unwelded option also appears soldered. Panel 1 pin map viewed from reverse. Claimed Adafruit 4479 equivalence does not establish identical geometry.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
