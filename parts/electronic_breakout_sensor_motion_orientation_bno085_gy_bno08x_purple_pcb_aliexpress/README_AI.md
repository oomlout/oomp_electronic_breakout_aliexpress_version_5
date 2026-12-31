<!-- oomp:readme:start -->
# GY-BNO08X BNO085 orientation module · AI notes

Part ID `electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/930dea](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress) · BIP39 **narrow hungry predict oval** · MD5-6 `930DEA`

[Exact item](https://www.aliexpress.com/item/1005009898088463.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25.04 × 15.05 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/orientation/bno085/gy_bno08x/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_orientation_bno085_gy_bno08x_purple_pcb_aliexpress`.

## Evidence and checks

BNO085 Sensor read back. G7 selected image and G5 show GY-BNO08X above the IC, one ten-hole row and a separate small contact. N086 BNO055 has four holes and unequal rows.

G6 505.38 px over nine likely 2.54 mm intervals. Bare span 553.5 by 333.5 px. G5 compatible aspect and similar bore diameters, clear diameter about 70 px in G6. Square corners and assumed 1.6 thickness.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · BNO085 Sensor

- TENSTAR 02 Store. BNO085 Sensor selected G7 S5e4c99ddb20. G5 S99edf52ee88 and G6 Sf610bd6841d ten-pin loose strip and two mounting holes. Text 32 kHz, SPI UART I2C and 3.3 V. No dimensional drawing.
- G5 enlarged legend beside round hole looks like BOOT with clipped last letter. ADO front corresponds to ADDR/MOSI on G6. G6 shows VCC_3V3 and two open PS pairs. Reflect G6 vertically for front. R markings 472.

### Physical checks

- Check chip ID and separate arrow pad function, confirm physical scale, header pitch, mounting holes and mode selection.

Local positions in physical order. GY-BNO08X upright, two holes above and strip below. Reverse bridges projected. Strip across. Arrow site then PS1 and PS0 downward. GY-BNO08X upright, two holes above and strip below. Reverse bridges projected.

GY-BNO08X upright, two holes above and strip below. Reverse bridges projected. Straight 10P candidate only. Bridge connection and pull direction unknown. Check chip, arrow, bridge functions and pitch.

### Seller gallery

- G1 to G4 show the loose ten-pin strip. G5 has 472 resistors and an additional round pad beside an arrow. G6 shows axes and two unbridged PS1 and PS0 pairs.
- G6 rear labels VCC_3V3, SCL/SCK/RX, SDA/MISO/TX and ADO/MOSI. Description claims 3.3 V, a 32 kHz crystal and I2C, SPI and UART support.

### Discrepancies

- BNO085 is the option and listing designation. GY-BNO08X silk identifies a family. The package code alone does not establish the exact device.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
