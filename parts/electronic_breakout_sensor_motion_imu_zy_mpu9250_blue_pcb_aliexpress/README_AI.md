<!-- oomp:readme:start -->
# ZY-MPU9250 motion sensor carrier · AI notes

Part ID `electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/373102](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress) · BIP39 **damp marine same shallow** · MD5-6 `373102`

[Exact item](https://www.aliexpress.com/item/1005012817833198.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 21 × 14.5 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/imu/zy_mpu9250/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress`.

## Evidence and checks

WAVGAT ZY-MPU9250 selected. Rear ZY-MPU9250 code and two groups of four edge contacts agree with the pictured option. Distinct from GY-521 with one straight row.

G6 dimension arrows. 141 px over three intervals gives 2.53 mm. G5 aspect and contact positions agree with G6. Ignore distorted G4 proportions. Thickness assumed 1.6. No tolerance.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · ZY-MPU9250

- WAVGAT authorization Store ZY-MPU9250. G4 rear mirrored across X to G5 and G6. V G C D down left. 3V3 DA CL INT1 down right. Seller specifications and D panels insufficient for electrical limits or magnetometer confirmation.

### Physical checks

- Check IC, magnetometer and 3V3 rail direction on a sample. Measure the castellations.

Local positions in physical order. Sensor up and VCC upper left. Down left then down right. Sensor up and VCC upper left.

Sensor up and VCC upper left. Centre on plated holes. Use lands as markers only. Castellations on the edge of each pad. Check sensor ID, auxiliary bus, rail and interrupt polarity.

### Seller gallery

- G4 S7a58db2338a9 rear carrier code, VCC GND SCL SDA opposite 3V3 AUX_DA AUX_CL INT1. G5 S50cc411d16f front topology agrees with G6 S84ab6b65150. G6 arrows 21 by 14.5 mm.

### Discrepancies

- G4 and option differ in apparent aspect. Use G6 for scale and G4 for pin names. Seller D3 external magnetometer language and D8 MPU9230 conflict with the title. NP92-like marking insufficient to guarantee the fitted die.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
