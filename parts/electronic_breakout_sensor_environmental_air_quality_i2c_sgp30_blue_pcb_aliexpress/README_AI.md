<!-- oomp:readme:start -->
# SGP30 eCO2 and TVOC module · AI notes

Part ID `electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/528b35](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress) · BIP39 **family fluid dream idle** · MD5-6 `528B35`

[Exact item](https://www.aliexpress.com/item/1005008709547410.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 12 × 12 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/air_quality/i2c/sgp30/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_air_quality_i2c_sgp30_blue_pcb_aliexpress`.

## Evidence and checks

1PC selected. Gallery 5 to 7 and panel 7 show SGP30 on front, SENSIRION and eCO2 &amp; TVOC on rear. Single sensor with four pins and two holes differs from dual ENS160/AHT21.

**Outline** · D4 nominal 12 x 12 x 1.6 mm. Treat thickness as a seller estimate and corners as square per D7. D4 17 mm arrow includes projecting pins. The 11 mm width would shift the rightmost joint about 0.82 mm left and implies 2.37 mm mean pitch. Prefer the nominal square and check on a sample.

**Calibration** · D7 front scale 12/401 by 12/394 mm per pixel. Rear 12/399 by 12/392. Allow 3 px for edge blur, watermark and joint centres. Rear mirrored once after rotation, bore centres agree within 0.06 mm.

**Pitch** · D7 front solder joints give a 259 px span across three intervals, 7.75 mm with nominal width. Conditional OOMP 2.54 mm pitch gives 11.80 x 11.59 mm with about 0.46 mm reading uncertainty. A 2 mm row predicts only 9.29 mm width. Use the 2.54 mm candidate for placement only. Fit first centre to all four observed joints. Verify on a sample.

**Bores** · D7 front clear openings roughly 70 px horizontally, about 2.1 mm. Rear view suggests slightly larger openings. Left web only about 0.24 mm and subject to image and drill uncertainty. Confirm mounting suitability before use.

SGP30 upright and header at top. Components and contacts from upper left in mm, +Y down. Bore offsets from centre, +Y up.

### Connector study · 2026-12-31 · 1PC

- CLT IT Store, Model Number 1PC reselected. G5 zoom shows the 103 array and a four-position header. Seven description panels. G5-7 and D3-7 agree with the saved board views.
- D7 after half turn reads scl sda gnd vcc on the SGP30 face and vcc gnd sda scl on the SENSIRION eCO2 &amp; TVOC face. D5-6 show the rear right-angle header projecting beyond the pin edge.
- Specifications give 3.3V-5V and D3 suggests 3.3 or 5 V. D4 gives 1.8-5 V. Do not infer the acceptable rail, logic levels or direct gas measurements from these claims.

### Physical checks

- Confirm bare PCB measurements, header orientation and projection, hole locations and size, actual regulator, logic and supply compatibility.

Local 1 to 4 from left. SGP30 upright, pins above. scl to vcc, front view. Rear right-angle header projects upward.

Component side up with an unobstructed sensor inlet. Right-angle header fitted behind the top edge. electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin has four 2.54 mm positions. Its rectangular first pad, 1 mm drills and pin lengths cannot be confirmed from the joints. The sensor package and regulator remain unmatched. Check supply, logic translation, pull-ups, regulator and sensor calibration. No electrical ratings verified.

### Seller gallery

- Component side has a 103 network and a device marked 65ML. Seller claims a 1.8 V regulator and level conversion.

### Discrepancies

- Panel 4 text 12 x 12 x 1.6 mm conflicts with arrows of 11 x 17 mm including pins. Board appears approximately square.
- Supply given as 3.3 or 5 V in panel 3 versus 1.8 to 5 V in panel 4. Direct CO2 and formaldehyde claims unsupported.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
