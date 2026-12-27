<!-- oomp:readme:start -->
# DHT11 temperature and humidity module · AI notes

Part ID `electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/6b5fed](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress) · BIP39 **hero youth item plug** · MD5-6 `6B5FED`

[Exact item](https://www.aliexpress.com/item/1005008511434804.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 13.2 × 34 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/dht11/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress`.

## Evidence and checks

Selected DHT11 Module image shows a blue vented sensor, red LED, three-pin header and central mounting hole on a blue carrier.

**Note** · No bare-board dimensions or bore diameter stated in the selected listing. Dimensions below are photo estimates only.

**Estimate** · Gallery image of both faces: front PCB corners roughly (271,170), (338,199), (246,367), (181,334) pixels; apparent header first-to-last centre span roughly 28 pixels. Assume 2.54 mm pitch, so 5.08/28 is about 0.181 mm per pixel. Projecting onto the rotated board edges gives approximately 73 by 187 pixels, or 13.2 by 34 mm. Hole centre near (275,239) projects to approximately &#91;5.6,10.6&#93; mm from the upper left; hole opening about 19 pixels suggests 3.5 mm. Header estimated at x 5.16, 7.7, 10.24 and y 1.5 mm.

**Limits** · These are approximate screen-image proportions with perspective and low-resolution uncertainty, not measurements. Header pitch, PCB dimensions, bore centre and diameter, 1.6 mm thickness, square corners and sensor envelope require a sample.

Component face up, three-pin header at top and vented sensor below. Mounting bore coordinates relative to centre with +Y up; connector and solids from upper left with +Y down, mm.

### Connector study · 2026-12-23 · Color: DHT11 Module

- Selected option and gallery show the LED-equipped blue vented sensor, three fitted pins, one mounting hole, red LED and two chip passives. Reverse image shows the same bore and four sensor solder joints.
- With the sensor facing viewer and header above it, the component-side legends read VCC DATA GND from left to right. Seller description calls the module HW-036 and claims 3.3 to 5.5 V and single-bus output.

Confirm photo-estimated outline, pin pitch, hole centre and diameter, sensor and LED heights, pull-up and safe operating limits. Sensor vents, internal components, leads and traces omitted from model.

### Physical checks

- Measure carrier outline and mounting hole and confirm header pin order on the selected module.
- Verify pull-up value and safe supply and signal levels on the supplied unit.

Board positions left to right; local pad 1 assigned to VCC, physical pad shape unverified. Component face up, header at top and sensor below. VCC DATA GND left to right. Candidate 2.54 mm pitch and photo-estimated location; verify on sample.

Sensor face towards viewer and header at top; VCC DATA GND left to right. Local three-pin 2.54 mm header is a candidate for the fitted strip. Its square pad is assigned to VCC but actual copper shape is hidden; no matching DHT11 package established. Verify physical dimensions, header and bore, sensor identity, pull-up and electrical limits.

### Seller gallery

- Selected module and gallery show a blue carrier, blue vented sensor, red LED, three-pin header and a single mounting hole; the No-LED option is separate.
- Seller describes a single-bus digital output and labels the connections VCC, GND and DATA; actual order must be checked on the unit.
- Seller identifies the carrier as HW-036 and claims 3.3-5.5 V supply.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
