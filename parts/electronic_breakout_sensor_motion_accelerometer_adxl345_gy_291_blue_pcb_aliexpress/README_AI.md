<!-- oomp:readme:start -->
# GY-291 ADXL345 three-axis accelerometer · AI notes

Part ID `electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/848182](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress) · BIP39 **loyal army orphan dignity** · MD5-6 `848182`

[Exact item](https://www.aliexpress.com/item/1005006861300476.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.5 × 20.6 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/accelerometer/adxl345/gy_291/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_accelerometer_adxl345_gy_291_blue_pcb_aliexpress`.

## Evidence and checks

Seller title and selected option identify GY-291 ADXL345; image shows blue board with sensor, two mounting holes and a single header row.

**Estimate** · Selected front image outline approximately x148..251, y232..369 px; eight contacts span y242..360 px over seven intervals. Assuming 2.54 mm pitch gives 6.64 px/mm, yielding approximately 15.5 x 20.6 mm. Bore centres x234 y249/352 correspond to x13.0 y2.6/18.1 mm; contact row x1.35, y1.6..19.38 mm.

**Limits** · Dimensions, hole centres and 2.4 mm diameter are photo estimates based on assumed 2.54 mm pitch; thickness 1.6 mm assumed. Contact markers 1 mm illustrative, not copper/drill dimensions. Verify axes and all geometry on specimen.

Component face up; contact row left, GND at top. Contacts from upper left (+Y down); holes from board centre (+Y up), mm.

### Connector study · 2026-12-23 · GY-291 1pc blue

- Seller says ADXL345, 3-5 V board supply and I2C/SPI; selected image labels eight contacts and shows two holes.
- Image-scaled geometry assumes 2.54 mm header pitch; X/Y/Z direction is not established.

Measure board, bores and contact centres; identify chip and axis directions and verify logic voltage.

### Physical checks

- Determine X, Y and Z directions relative to board edges and header; verify device marking and logic-voltage limits.
- Measure PCB, mounting holes, contact positions, pitch and copper on a sample.

Independent locations; physical pad numbering unverified. Component face up; contact row left, GND at top. GND VCC CS INT1 INT2 SDO SDA SCL top to bottom. Dimensions and holes scaled from seller image using assumed pitch.

Component face up, contact row left with GND at top. Loose header candidate; eight individual location markers with no copper or drill assumptions. Sensor axis directions, chip identity, contact geometry and logic limits require sample verification.

### Seller gallery

- The component face has a row of signal pads along one long edge and two holes along the opposite edge.
- Seller identifies IIC and SPI communication; axis orientation is not sufficiently legible in the selected image.
- Selected image labels row GND VCC CS INT1 INT2 SDO SDA SCL, top to bottom, with a loose eight-pin header.
- Expanded description claims 3-5 V supply and I2C/SPI; image axis arrows are too small to establish their directions reliably.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
