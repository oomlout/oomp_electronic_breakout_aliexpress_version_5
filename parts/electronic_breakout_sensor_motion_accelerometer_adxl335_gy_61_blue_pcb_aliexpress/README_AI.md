<!-- oomp:readme:start -->
# GY-61 ADXL335 analogue accelerometer · AI notes

Part ID `electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/194a61](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress) · BIP39 **bone fantasy eternal air** · MD5-6 `194A61`

[Exact item](https://www.aliexpress.com/item/1005008638017597.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20.48 × 15.06 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/accelerometer/adxl335/gy_61/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_accelerometer_adxl335_gy_61_blue_pcb_aliexpress`.

## Evidence and checks

Single GY-61 module. Gallery 3 chip marked XL 335B, gallery 4 rear GY-61. Five analogue header pads and ST distinguish from digital ADXL345 GY-291.

G3 primary scale 10.16/253 mm per pixel across five header positions. G4 mirrored reverse independently gives 20.52 by 15.08 mm with 10.16/250 scale, largest centre difference 0.173 mm. G3 inner bore spans about 88 px at y=290 and y=542, G4 about 86 px, hence about 3.5 mm opening with a few tenths uncertainty. Smallest nominal web around 0.66 mm. Slight header skew treated as photo error, use centreline X 17.95. Assume 1.6 mm thickness and square corners. G3 geometric centre of the package near &#91;389,418&#93; px is not necessarily the sensing origin.

Component face, VCC top right. Connector positions from upper left in mm with Y down. Bores from board centre with Y up.

### Connector study · 2026-12-31 · GY-61 ADXL335 with loose five-pin header

- Jessinie Store. Single GY-61 selection. All four gallery and five description image IDs match the capture. G1 pairs the two faces, G2 shows a separate header strip. D3 and D4 repeat G3 and G4.
- G3 component face, header at right, package reads XL 335B #1643 625BK. Three-lead part appears 662K. ST left of chip. Axis arrows X down, Y right, crossed Z into PCB. G4 GY-61 rear reflected horizontally with VCC remaining uppermost.
- D2 diagram J3 VCC through GND, J4 ST. Six chip capacitors visible, values unverified. Seller states 3 to 5 V, diagram labels VCC_5V and 3.3 V rail. Do not assume regulation at low input.

### Physical checks

- Confirm regulator code and values, PCB, drill, mounting, ST and header geometry and sensor axis origin.

J1 positions correspond to D2 J3. J2 is D2 J4. Two holes left, VCC top right. Right edge top down, then ST. Component view. Header supplied loose.

G3 component face with loose header omitted. Sensor centred between ST and five-pin row. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_5_pin has 2.54 mm intervals and a square first pad unlike the round plated G3 row. Use as a conditional reference only. The regulator candidate agrees with the apparent 662K marking, three leads and schematic 3.3 V rail, but does not establish the manufacturer or pinout. Regulation, self-test level, sensitivity, capacitor values, exact packages and mounting clearances.

### Seller gallery

- Gallery 3 front with header right has X arrow down, Y right, Z cross into board, two large holes left. Description 2 schematic shows 3.3 V regulator and filtered outputs.

### Discrepancies

- Listing says 3 to 5 V, schematic labels VCC_5V and a 3.3 V regulator. Verify low input operation.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
