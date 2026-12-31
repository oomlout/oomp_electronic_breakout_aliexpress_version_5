<!-- oomp:readme:start -->
# VL53L1X V2 time-of-flight ranger · AI notes

Part ID `electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/2773f0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress) · BIP39 **cherry panel cover intact** · MD5-6 `2773F0`

[Exact item](https://www.aliexpress.com/item/1005007564138333.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25 × 10.7 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/distance/time_of_flight/vl53l1x/v2/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_distance_time_of_flight_vl53l1x_v2_black_pcb_aliexpress`.

## Evidence and checks

VL53L1 selected without lid. Title and description 1 specify VL53L1X and programmable ROI. Gallery 6 and 8 show black two-ear VL53L0/1XV2 carrier. Historical VL53L0X is purple with different nominal short dimension.

**Source** · Description 1 dimension drawing, nominal mm, tolerance unknown.

**Body width mm** · 16

**Hole spacing mm** · 20

**Assumption** · Hole centres at ±10 on midline by visible symmetry. Explicit 20 mm spacing and 3 mm bore. Check centring before use.

**Estimate** · Front gallery 6 proportions indicate a 16 mm central body, rounded ears, header first centre x about 6.2 mm, y 8.7 mm; 2.54 mm pitch assumed. Ear outline is illustrative from photo, thickness 1.6 mm assumed; measure sample before fit.

PCB bounding box centre in mm, +X right, +Y up, optical side with pads below.

### Connector study · 2026-12-29 · VL53L1

ZC Technology selected VL53L1 option without lid. Front gallery shows black VL53L0/1XV2 carrier with two rounded ears, six-contact row, two optical windows and matching reverse component photo.

### Physical checks

- Verify device ID before relying on L1X functionality. Confirm bore offsets, pad pitch, ear shape, stack thickness and optical keepout.

Header left to right. Optical component face, contacts bottom. VIN GND SCL SDA GPIO1 XSHUT. Contact locations only; loose strip omitted.

Seller selected VL53L1 and title VL53L1X; shared L0/1 silkscreen does not establish device identity. Verify device ID, regulator, power limits, optical keepout and actual ear geometry.

### Seller gallery

- Description 1 labels 16 mm central body, 25 mm with ears, two holes on 20 mm centres. Gallery 3 shows reverse components.

### Discrepancies

- Silkscreen shared by L0X and L1X. Sensor identity supported by SKU and listing only. Seller chip supply differs from module input claim, regulator unverified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
