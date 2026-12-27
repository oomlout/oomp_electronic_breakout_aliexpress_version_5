<!-- oomp:readme:start -->
# ENS160 air quality sensor sold as AHT21 pair · AI notes

Part ID `electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/e16d2e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress) · BIP39 **thumb harvest near cry** · MD5-6 `E16D2E`

[Exact item](https://www.aliexpress.com/item/1005007487109675.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23.64 × 18.65 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/air_quality_temperature_humidity/ens160_aht21/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies ENS160 and AHT21; product photo shows blue board with two sensor packages and a sensor on a U-shaped isolated PCB tongue.

**Outline** · Gallery 5 front and rear surfaces each 488 x 385 px. Ratio 1.268 versus 1.263 from comparison. Assume square corners and nominal 1.6 mm stock. Material and tolerances unknown. Relative scale only. Seven gaps span 367 px on each face. Front steps 52 52 53 53 52 53 52, rear in VIN order 52 52 53 52 53 53 52. Drift under two pixels. Reflected rear centres agree within 0.11 mm. At the assumed pitch both views predict 23.64 x 18.65 mm, about 0.36 and 0.35 below comparison. Reading errors 0.46 and 0.40 exclude pitch uncertainty.

**Slot** · White aperture measured on gallery 5 upper at Y 206, edges X 528, 556, 656 and 684. Rear at Y 612 X 276, 305, 405 and 432. Upper run Y 113 to 139 vs 520 to 545 on rear. Front outer turn starts about &#91;528,161&#93; and ends near &#91;577,113&#93;. Outer right turn near &#91;636,113&#93; to &#91;684,161&#93;. Inner turn Y 139 to 161. At Y 252 front spans X 531 to 567 and 645 to 679, at 261 X 537 to 570 and 644 to 673, rounded ends near &#91;558,274&#93; and &#91;656,272&#93;. Smooth symmetric arc estimates. About 1.3 mm top web and slot, 1.94 mm right web, 4.85 mm tongue, 3.6 mm neck between rounded ends. Inspect actual cutter radii and neck before mounting.

**Opening** · Front horizontal inner rim X 255 to 320 at Y 140. Rear X 638 to 703 at Y 546. Allow roughly 66 px or 3.2 mm. Metal ring excluded. Top and left webs 1.06 and 0.92 mm estimated. Check head clearance, fastener and edge web on sample. No mechanical rating.

Sensor face, square VIN bottom left. Millimetres right and down from top left. Hole offset right and up from centre.

### Connector study · 2026-12-27 · Sole pictured ENS160+AHT21 board

HZWDONE Store item 1005007487109675. Sole blue board, no selector. Gallery 1 paired faces and loose eight-way strip. 2 and 3 angled front show 160 and AHT30. 4 includes a loose strip and less distinct markings. 5 front and reverse show one row from opposite sides. 6 rotated rear. Same hole, U-slot, square VIN and eight positions. Important conflict. Title advertises AHT21 but photographed can in 2, 3 and 5 reads AHT30. This study documents the pictured interface only. Neither installed IC confirmed. Expanded Specifications say analog output while Description and silk indicate digital I2C and SPI. Seller VDD 1.71 to 1.98 V is not a verified VIN rating. Three broken seller-local image references after the text, zero usable description panels. All six gallery images captured. No manual shown.

Provisional 2.54 mm pitch. Check actual sensor revision, slot and neck, temperature bias, bore and plating, VIN and 3V3 directions and limits, mode straps, interrupt and pull-ups. No verified CCS811 compatibility.

### Physical checks

- Measure board and U-shaped slot, mounting hole and sensor positions; implement slot-capable board geometry.
- Verify sensor markings, interface mode and board input voltage; assess temperature bias.

Left to right starting at square VIN. Reverse reads INT to VIN. Sensors up. Bore upper left. Eight contacts along bottom. VIN 3V3 GND SCL SDA ADD CS INT. One unsoldered bank. Loose header omitted.

Component face with gas package left of slotted tongue. Bare interface bank at bottom. OOMP straight eight-pin symbol, machine-solder grid and STEP available. Compare the unsoldered bank with 1 x 8 grid and loose straight strip. Bent variant differs. At Y 17.61 a 1.7 mm land would leave about 0.19 mm to edge. Actual pitch, annuli, drills and installation unknown. Eight position markers only. Sensor revision, power routing, VIN range, 3V3 direction, interface selection, address and heater bias.

### Seller gallery

- Reverse image labels INT, CS, ADD/MISO, SDA/MOSI, SCL/SCK, GND, 3V3 and VIN.
- The reported eCO2 is estimated CO2 equivalent, not a direct CO2 concentration measurement.
- Selected listing photo shows a substantial U-shaped through-board slot around one sensor; the existing rectangular study generator cannot represent this cutout.
- Seller text describes I2C/SPI and eCO2 output; a buyer reports sensor self-heating can bias temperature.

### Discrepancies

- Platform AI overview claims direct CCS811 replacement; electrical and software compatibility are unverified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
