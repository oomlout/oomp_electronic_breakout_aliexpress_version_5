<!-- oomp:readme:start -->
# GY-BMI160 six-axis motion sensor · AI notes

Part ID `electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d10369](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress) · BIP39 **speed brave leave cart** · MD5-6 `D10369`

[Exact item](https://www.aliexpress.com/item/1005006982538047.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18 × 13 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/accelerometer_gyroscope/bmi160/gy_bmi160/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_accelerometer_gyroscope_bmi160_gy_bmi160_purple_pcb_aliexpress`.

## Evidence and checks

TENSTAR ROBOT Store single pictured module. G2 underside, G5 BMI160 face and D1 dimensioned drawing agree on asymmetric 7+5 rows. Distinct from GY-521 and single accelerometer layouts.

D1 component side BMI160 upright. 18 x 13 mm outline, 2.54 mm pitch, rows 10.16 mm apart. Two 3 mm bores 13.5 mm apart. No tolerance stated. G5 has matching features. D1 side view 1.6 mm. Bore line 161 of 238 px below top or 8.8 mm, estimate 8.85. Rounded corner estimate 1.5 mm. Symmetric row insets 1.42 mm.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- TENSTAR ROBOT single item. G2 Ha0aa95469be printed order. G5 H444064843e1 component face upside down. D1 Hd94168d0891 upright BMI160 drawing includes 1.6 mm side view. D2 H38eb395886d0 pin table and circuit. Expanded text 2.54 pitch and LDO. Supply claims disagree.
- Rotate G2 counterclockwise so seven pads are above. Reflect X once for front, placing VIN at upper right next to regulator. G5 has three chip capacitors beside regulator where D1 shows generic R artwork. Prefer populated photo and circuit for families.

### Physical checks

- Confirm chip identity, regulator and pull-up rails, supply limits, board thickness, hole centres and actual pad connections.

Local positions in physical order. BMI160 upright, regulator right and two mounting bores near lower edge. Both left to right, VIN and OCS at right ends. BMI160 upright, regulator right and two mounting bores near lower edge.

BMI160 upright, regulator right and two mounting bores near lower edge. D2 P2 is upper J1, P1 lower J2. Four 392 resistors. D2 shows VIN pull-ups, verify actual bus levels. Check input and IO limits, regulator and pull-up rails.

### Seller gallery

- G1 to G6 include loose header strips, axis graphic, BMI160 silk, four 392 resistors and a five-lead package. G7 is a shop badge.
- D2 pin table and circuit include auxiliary bus, interrupts and a regulator. G2 read with seven pads on right.

### Discrepancies

- Title 3–5 V, prose 3.2–6 V, D2 table 3.3–6 V and generic regulator specifications conflict. No verified limits.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
