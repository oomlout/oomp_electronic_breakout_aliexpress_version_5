<!-- oomp:readme:start -->
# MAX30102 reflective optical sensor · AI notes

Part ID `electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/1272dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress) · BIP39 **bar notice enlist eternal** · MD5-6 `1272DD`

[Exact item](https://www.aliexpress.com/item/1005010646216333.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20 × 15 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/optical/reflective_ppg/i2c/max30102/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress`.

## Evidence and checks

Only item, MAX30102 in title and pin descriptions. Galleries 2 to 4 show black PCB with pulse legend, two long slots and castellated edges. Distinct from gesture and interrupter sensors.

**Outline** · Description image 5, 20 mm along header rows, 15 mm parallel to slots. Tolerance unspecified. D3 and D9 straight edge fits independently reproduce seller 8.5 mm slot length within 0.14 mm. Allow 0.45 mm from blurred ends and edge fit, 3 px per pick. Thickness 1 mm assumed. Corner arcs roughly 1.8 mm from photo tangencies.

**Cutouts** · Seller 0.5 x 8.5 mm slots, centred approximately 1.4 mm from sides in D3. Apparent width near 0.7 mm may include plating. Round bores span about 26 px in D3, estimated 1.4 mm, no fastener claim. Approximate 1 mm wide edge scallops at projected contact centres. Verify notch radii, plating and electrical continuity.

**Contacts** · D3 pitch means 2.54 and 2.56 mm, D9 about 2.63 on both. Prefer D3 for alignment, nominal 2.54. D3 selector intervals 0.87 and 0.76 mm. Mirroring places selector by left resistor bank, consistent with small via near D9 &#91;230,257&#93; and D3 &#91;433,296&#93;. Confirm face registration before wiring.

Sensor face, three-pin device left as D9. Millimetres from top left with Y down. Reflect upright rear across X coordinates only.

### Connector study · 2026-12-31 · Single MAX30102 black module

- Three Whales IC Store, single MAX30102. Visible review confirmed G2 markings and image identity for three distinct gallery and five useful description views. Generic specification and contradictory voltage prose cannot establish input limits.
- G2 and D3 pulse upright show GND RD IRD INT above VIN SDA SCL GND and a three-land selector beside 1V8 and 3V3. D5 gives dimensions and D9 shows the bare header option. D1 loose and G3 fitted headers are excluded from the envelope.

### Physical checks

- Verify power and level paths, chip identity, header fit and spacing, PCB thickness, radii, holes, slots and optical clearance.

Across each row from left. Selector top down in same projected view. D9 sensor up, three-pin device left. Upper, lower, rear selector. D3 rear with X reflected, checked to D9.

Bare board. Sensor window faces up. No verified optical package identity or land pattern. Standard four-way 2.54 mm headers appear plausible by pitch but drill, post and housing dimensions unknown. Side devices by lead count only. Verify actual supply, pull-up and LED circuits, selector default, component markings and optical standoff.

### Seller gallery

- Four small round holes in addition to slots. Gallery 3 shows fitted headers, gallery 4 bare pads. Seller describes red and infrared emitters, I2C SDA/SCL and interrupt.
- RD and IRD described as LED return nodes normally left disconnected, GND on each row. Back has 1V8 and 3V3 by bus pull-up selector.

### Discrepancies

- Seller voltage statements conflict including 18V and 50V in prose. Do not use as electrical ratings. Slot claim 0.5 x 8.5 mm needs physical confirmation.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
