<!-- oomp:readme:start -->
# GY-521 MPU6050 motion sensor, blue PCB · AI notes

Part ID `electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/959fba](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress) · BIP39 **night worry measure seat** · MD5-6 `959FBA`

[Exact item](https://www.aliexpress.com/item/1005012722676424.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 16 × 21 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/accelerometer_gyroscope/mpu6050/gy_521/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_accelerometer_gyroscope_mpu6050_gy_521_blue_pcb_aliexpress`.

## Evidence and checks

Listing identifies GY-521 MPU6050; selected option and gallery show a blue eight-pad board with two mounting holes and motion sensor.

**Seller** · First gallery image labels 16 x 21 mm; seller description claims 2.54 mm pin pitch.

**Estimate** · Dimensioned front photo shows eight contact centers on right and two mounting holes on left. Approximate column x14.3 and y1.61 through 19.39 at seller-claimed 2.54 mm pitch. Hole centers estimated x2.7 and y3.4/18.0; hole diameter estimated 2.6 mm.

**Limits** · Gallery depicts different board markings/revisions, so confirm that dimensions, holes and row all belong to delivered specimen. Contact circle 1.5 mm depicts estimated position only, not copper or drill. Thickness 1.6 mm and square corners assumed.

Component face up, contact column right, INT uppermost; hole positions from board centre (+Y up), contacts and bodies from upper left (+Y down), mm.

### Connector study · 2026-12-23 · 1PCS

- Dimensioned first gallery image claims 16 x 21 mm and shows a blue HW-123 board, eight contacts and two left holes; other gallery photos show MPU-6050-marked board.
- Top-to-bottom row on dimensioned image reads INT AD0 XCL XDA SDA SCL GND VCC; both straight and angled headers shown loose. Seller claims 2.54 mm pitch.
- Seller describes MPU6050 I2C, but family text also makes SPI claims; actual chip marking and interface must be checked.

Verify delivered revision, dimensions, holes, contact copper and drills, header inclusion, sensor axes and operating limits.

### Physical checks

- Measure PCB size, mounting-hole centres, header pitch and installed height on the actual variant.
- Confirm fitted sensor marking, pin order and orientation axes.
- Determine which headers are included and whether they are installed.

Eight independent contacts top to bottom; physical pad numbering not established. Component face up; contact column right, INT uppermost. INT AD0 XCL XDA SDA SCL GND VCC Seller 16 x 21 mm outline and claimed 2.54 mm pitch; contact and hole positions estimated from dimensioned photo.

Dimensioned front image face up, exposed contact row right, INT uppermost. Both straight and angled headers are shown loose. Eight location markers have unknown copper and drill geometry; do not assume a fitted header. Delivered revision, sensor marking, axes, operating limits and exact contact geometry.

### Seller gallery

- Gallery shows blue PCB with eight interface pads, two mounting holes and loose header strips.
- First gallery image claims 16 by 21 mm and shows HW-123 marking; other gallery views show differently marked PCB.
- Seller describes MPU6050 I2C motion sensor and 2.54 mm pin pitch; verify hardware.

### Discrepancies

- Gallery PCB markings differ between images; confirm the exact revision delivered.
- Seller description mixes MPU6000 family SPI claims with the MPU6050 listing; confirm interface for the actual device.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
