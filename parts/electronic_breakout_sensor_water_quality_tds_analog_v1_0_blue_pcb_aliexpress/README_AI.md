<!-- oomp:readme:start -->
# TDS Board V1.0 analogue interface · AI notes

Part ID `electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/3e69b5](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress) · BIP39 **dinosaur ethics hurry network** · MD5-6 `3E69B5`

[Exact item](https://www.aliexpress.com/item/1005007511446508.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 42 × 31.2 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/water_quality/tds/analog/v1_0/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_water_quality_tds_analog_v1_0_blue_pcb_aliexpress`.

## Evidence and checks

1pcs selected. Gallery 7 shows blue interface and two-electrode probe. Gallery 5 marked TDS BOARD V1.0, two probe sockets and four host pads. Distinct from DS18B20-only adapter.

**Basis** · Nominal seller dimensions 42 x 31.2 mm. Gallery 5 front gives estimated holes 2.5 mm inset, roughly 3 mm bore; socket contact row centres x 2.7 y 8.8 and 18.0 mm, host row x 39.2 y 12.1 mm. 2.54 mm pitch taken from seller socket type and assumed for host. Socket and IC envelopes, thickness and bore are approximate.

**Uncertainty** · Measure connector placement, holes, PCB thickness and cable clearance on actual board.

Component face, probe sockets left. Contact coordinates X right Y down from upper-left; holes X right Y up from centre.

### Connector study · 2026-12-30 · 1pcs

1pcs selected. Gallery 5 component face shows blue TDS BOARD V1.0, four corner holes, 2- and 3-way probe sockets on left and four host lands on right. Seller states nominal 42 x 31.2 mm.

### Physical checks

- Verify connector pitch, pin offsets, probe clearance and bore diameters. Identify fitted ICs, check compensation signal and sensor calibration.

Each group top to bottom. Component face, sockets left and host lands right. Probe 2 1; temperature − T +; host AO T1 − +. Contact locations estimated; socket contact footprints omitted.

Seller claims AC probe excitation and external temperature sensor; DS18B20 sensor not shown as supplied. IC markings, calibration, compensation method and operating limits unverified.

### Seller gallery

- Four corner holes, U1 and U2 fourteen-lead packages, U4 and U5 near lower edge. Seller claims AC excitation, 3.3–5 V supply and 0–2.3 V output. Additional DS18B20 not pictured as supplied.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
