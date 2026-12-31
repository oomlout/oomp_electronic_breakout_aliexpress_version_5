<!-- oomp:readme:start -->
# WAVGAT LIS3DH three-axis accelerometer · AI notes

Part ID `electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a0b586](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress) · BIP39 **pass promote marble margin** · MD5-6 `A0B586`

[Exact item](https://www.aliexpress.com/item/1005012341609214.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 28 × 8.8 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/accelerometer/lis3dh/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_accelerometer_lis3dh_black_pcb_aliexpress`.

## Evidence and checks

Single module. Gallery 1 WAVGAT back and gallery 3 LIS3DH face show eleven pads, two mounting holes and an address jumper. Distinct from the eight-pin GY-291.

**Source** · Seller description panel 7 gives 28 x 8.8 mm and 22.8 mm hole spacing, diameter 3 mm; another panel rounds height to 9 mm.

**Estimate** · Centres about 2.6 mm from long ends and 6.2 mm below header-side edge by proportion in gallery 3. Header first centre about 1.3 mm from left and 1.0 mm from top, assumed 2.54 mm pitch. Thickness and corner radius illustrative; verify sample.

Component face, header at top, long axis horizontal. Contacts X right and Y down from upper left; holes centre-origin X right Y up.

### Connector study · 2026-12-29 · LIS3DH three-axis accelerometer, single pictured board

WAVGAT single pictured module; enlarged component-face gallery shows LIS3DH label, two holes, eleven contacts and an address solder jumper. Front silk reads SDO where one description panel repeats SCL.

### Physical checks

- Check mounting offsets, actual short dimension, PCB thickness, header pitch and clearances. Verify fitted parts and address strap.

Header left to right. Component face, header top, long dimension horizontal. A3 through VCC. Location markers only; loose strip omitted.

Front marked LIS3DH with address solder jumper. Seller says 3.3 V; GPIO tolerances and jumper behaviour need confirmation. Exact sensor suffix, board supply limits, thickness and hole tolerances.

### Seller gallery

- With row above sensor, X points right, Y up and Z out of board. Seller table specifies 3.3 V input and 0x18 closed, 0x19 open, leave open for SPI.
- Gallery 2 loose strip. Description 4 labels weight 1.2 g.

### Discrepancies

- Description 4 gives 9 mm, detailed panel 7 gives 8.8 mm. Panel 7 repeats SCL where photos and signal table indicate SDO.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
