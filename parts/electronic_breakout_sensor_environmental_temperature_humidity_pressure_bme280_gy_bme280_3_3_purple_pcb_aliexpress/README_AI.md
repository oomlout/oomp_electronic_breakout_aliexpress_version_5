<!-- oomp:readme:start -->
# GY-BME280-3.3 environmental sensor breakout · AI notes

Part ID `electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/35c94b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress) · BIP39 **cupboard engage suggest opinion** · MD5-6 `35C94B`

[Exact item](https://www.aliexpress.com/item/1005008728942141.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.0 × 11.5 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity_pressure/bme280/gy_bme280_3_3/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress`.

## Evidence and checks

Selected BME280-3.3v option is distinct from BMP280 options; seller describes BME280 as measuring pressure, humidity and temperature. Chip marking on photographed module is not independently legible.

**Scale** · Provisional 2.54 mm row spacing between successive pins. Header is loose. Use 12.70 mm over five intervals on each photographed PCB, never the loose strip. Fit four edges on the visible surface and estimate height relative to width from the presumed circular outer rim at H1. H2 and an asymmetric via are held out. Front 14.76 by 11.31 mm, rear 15.01 by 11.52 mm. Use the clearer labelled rear rounded to 15.0 by 11.5 mm. A 2 mm strip would scale estimates by 2/2.54. Rear reading allowances approximately 1.05 by 4.04 mm exclude pitch error. Thickness 1.6 mm and square corners for display. Actual thickness, slight corner rounding, substrate and tolerances unmeasured. Purple solder mask.

**Registration** · Header at top. Gallery 5 component side and gallery 6 reverse. V1 is a small via between the first two positions toward the board interior. Reflect rear X once. V1 agrees within 0.15 mm, all six pads and two bore centres within 0.24 mm. Check rim H2 is round to within the nominated reading error on both faces. Alignment supports carrier correspondence, not an independent metric scale.

**Openings** · Two large plated openings opposite the header appear to be mounting holes. Read the near inner rim in the board plane, excluding the bright far opening and copper annulus. Project each endpoint below with the same four-edge transform. Orthogonal image chords give H1 3.07 and 3.04 mm, H2 3.04 and 3.10 mm on front. Rear H1 3.16 and 3.05 mm, H2 3.16 and 3.01 mm. Use estimated 3.1 mm openings. Rear centres (2.31,9.01) and (12.54,8.92) mm from front top left. Approximate minimum remaining web 0.75 mm is below reading uncertainty. Verify webs, plating connections, mounting use and fastener clearance on sample.

**Inner rims px** · {&#x27;convention&#x27;: &#x27;Left, top, right and bottom on each original image before rectification.&#x27;, &#x27;gallery_05&#x27;: {&#x27;H1&#x27;: &#91;&#91;434, 608&#93;, &#91;471, 579&#93;, &#91;508, 608&#93;, &#91;471, 639&#93;&#93;, &#x27;H2&#x27;: &#91;&#91;620, 485&#93;, &#91;656, 457&#93;, &#91;691, 485&#93;, &#91;656, 515&#93;&#93;}, &#x27;gallery_06&#x27;: {&#x27;H1&#x27;: &#91;&#91;634, 392&#93;, &#91;667, 366&#93;, &#91;699, 392&#93;, &#91;667, 420&#93;&#93;, &#x27;H2&#x27;: &#91;&#91;521, 551&#93;, &#91;555, 523&#93;, &#91;589, 551&#93;, &#91;555, 580&#93;&#93;}}

**Connectors** · Rear legends run from VCC to SDO, with GY-BM, E/P and 280 markings. Front starts at SDO, with a capacitor at the VCC end. The common artwork cannot distinguish the sensor die. No verified electrical ratings or address.

Sensor face with row up. Millimetres from top left for contacts, centred with Y up for bores.

### Connector study · 2026-12-27 · BME280-3.3v

- AEAK Store item 1005008728942141. Changed GY-BMP280-3.3v to BME280-3.3v and confirmed before and after inspection.
- Video cover 1 repeats still 2. Gallery 3 and 4 show fitted posts, 5 loose strip beside purple face, 6 and 7 matching reverse views.
- Expanded description has 11 pictures. Panels 1 and 2 cover and bare front, 3 and 4 fitted, 5 loose, 6 reverse, 7 and 8 fitted, 9 reverse, 10 and 11 loose. No board size.
- Seller differentiates BME and BMP. The 2.5 by 2.5 by 0.93 mm text concerns the chip package. Generic Hall and vacuum specification fields are inconsistent.
- Enlarged reverse resolves the pin order. This supersedes the previous unreadable-label finding. Both faces support a provisional study only.

Confirm fitted sensor, voltage, pitch, plated openings, edge webs and assembly height.

### Physical checks

- Confirm fitted chip identity and humidity response on a physical sample; verify dimensions, mounting holes, pin labels, pitch and supply limits.

Left to right from SDO to VCC. Sensor face. Six contacts at top and two openings below. Single upper row. Check physical order against the rear silk. Supplied strip shown loose. No fitted header assumed.

Sensor face, six holes at top, large openings below. Local straight 1x06 has six pads and the assumed pitch. Photographed kit has a loose straight strip. Bent candidates lack support and pin length, hole size and copper are unmeasured. Leave all six as locations only. Verify chip, humidity response, address straps, supply, pull-ups and mounting clearances.

### Seller gallery

- Purple board with mounting holes and loose header shown.
- Seller distinguishes BME280 humidity-capable option from BMP280 options.

### Discrepancies

- Reviews include reports of incorrect models; seller selection alone does not verify the delivered chip.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
