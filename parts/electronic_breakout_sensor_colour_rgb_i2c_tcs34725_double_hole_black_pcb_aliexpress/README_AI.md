<!-- oomp:readme:start -->
# TCS34725 colour sensor double-hole module · AI notes

Part ID `electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/5fb681](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress) · BIP39 **garden reduce lawn trigger** · MD5-6 `5FB681`

[Exact item](https://www.aliexpress.com/item/1005007729008989.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 30.65 × 10.56 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/colour/rgb/i2c/tcs34725/double_hole/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_colour_rgb_i2c_tcs34725_double_hole_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies TCS34725; selected Black Double Hole image shows rectangular LED-equipped board marked TCS3472.

**Scale** · Description 1 right-hand two-ear drawing in 1253 by 706 viewport. 25.0 mm arrow on hole centres from x382 to 621 at y334. Overall label appears 3.13MM and is inconsistent. Bore callout unclear. Exclude left square dimensions. Scale selected front by 25 mm across 550.5 px. Three pixel reading allowance gives about 0.62 and 0.40 mm size uncertainty excluding optical and seller errors. Stack assumed 1.6 mm. Material and tolerances unknown.

**Check** · Shoulder width 19.89 versus 20.4 mm on drawing. Below bore line 5.25 versus apparent 5.6 mm. Retain photo estimates for the complete contour, including roughly 10 px shoulder blends and 125.5 px ear diameters. Rear rotated and reflected, scaled to estimated bounds, confirms all nine centres within 0.06 mm but cannot prove scale.

**Contacts** · Gallery 9 row span 15.01 mm versus nominal header 15.24 mm. Rear span about 14.96. Model seven positions at 2.50 mm pitch. No fitted connector, land geometry or contact drill claimed.

**Holes** · Both inner widths about 67 px. Outer side webs about 1.27 and 1.34 mm. Check ear radius, plating and screw head clearance.

**Clearance** · Lights about 50 by 65 px and central sensor about 50 px square including leads. Reverse has four dark packages and about ten passives. Keep both faces and the sensor light path clear.

Sensor up and lettering readable. Millimetres right and down from top left of bounds, mounting centres right and up from centre.

### Connector study · 2026-12-27 · Black Double Hole

Shenzhen BaoXin Electronic Store Store 1005007729008989. Changed Purple Square to Black Double Hole and confirmed selection. Gallery 1 and 2 compare three fronts and backs. Gallery 3 compares both black versions. Gallery 4 and 8 black square, 6 and 7 purple square excluded. Gallery 5 shows rear components. Selected gallery 9 has VIN through LED at bottom, two lights, TCS3472 Colour Sensor lettering and two loose yellow seven-way strips. Seller title and model say TCS34725. Description 1 compares black versions and describes TCS3472XFN, 3.3 V or 5 V VIN, I2C 0x29, UNO A5 clock and A4 data, STM32 example and FAQ. Seller shows a square schematic and describes an extra parallel LED for the two-hole board. Purple description separate. Both description panels inspected live but unavailable in asset export. No manual seen. Ignore conflicting analog, temperature sensor, voltage regulator and placeholder 1 specifications.

Verify IC, bus levels, address, supply, LED control, 3V3 direction, pin pitch and drill sizes, height on both faces and screw clearance.

### Physical checks

- Verify exact IC marking, sensor and LED height, hole spacing, PCB dimensions and pin signals.
- Verify the estimated ear profiles and hole centres against the delivered PCB.

Left to right on the unpopulated row. Sensor facing up with lettering readable and holes below. VIN GND 3V3 SCL SDA INT LED. Front rings checked against rear solder openings.

Sensor up, row below. Rear components below laminate. OOMP straight seven-way standard and long candidates have 2.54 mm symbols, footprints and models. Check pitch and tail length. Loose strips do not establish fit or bend. No local TCS3472 match. Exact sensor suffix, ratings, direction of 3V3, LED control and reverse circuit.

### Seller gallery

- Black rectangular board has two mounting ears, two LEDs flanking sensor and a seven-position connection row.
- Board silkscreen says TCS3472 Colour Sensor; seller title specifies TCS34725.
- Selected Black Double Hole photo labels seven loose-header positions VIN GND 3V3 SCL SDA INT LED; the outline has two protruding round mounting ears.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
