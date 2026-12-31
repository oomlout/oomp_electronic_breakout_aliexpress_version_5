<!-- oomp:readme:start -->
# MX1508 dual motor driver · AI notes

Part ID `electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/8fd0d0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress) · BIP39 **more make actor any** · MD5-6 `8FD0D0`

[Exact item](https://www.aliexpress.com/item/1005005881688848.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 24.7 × 21 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/dc/driver/mx1508/dual_channel/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_dc_driver_mx1508_dual_channel_red_pcb_aliexpress`.

## Evidence and checks

Single pictured module. G3 and D3 show a 16-lead package marked 1508S and two 100 16V cans. Distinct from the large L298N carrier, two-chip L9110S and TB6612FNG header layout.

ThinkRobotics planar estimate. G3 corrected SO16 seven lead intervals about 8.93 vs nominal 8.89 mm. G4 rear bore about 30 px over 284 px board width, closer to 2.65 than 2. G3 paired pitches measured independently. Square corners and 1.6 mm laminate assumed.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- BAIHUIWEIYE IC Store single pictured module. G3 S1b4bddf4023 and G4 Sa32c49c1300 reappear in description. Text compares L298N and describes two DC motors or a bipolar stepper. Carrier has 1508S package and two 100 16V cans. No verified ratings.
- G3 INT labels retained. G4 rear mirrored, single larger opening below supply. Both control and motor rows have a wider gap between pairs.

### Physical checks

- Establish board scale and purpose of the opening. Check supply polarity, input mapping, motor order and driver specifications.

Local positions in physical order. Capacitors above IC, power left, MOTOR-A above MOTOR-B. Supply then two input pairs then two motor pairs, downward. Capacitors above IC, power left, MOTOR-A above MOTOR-B.

Capacitors above IC, power left, MOTOR-A above MOTOR-B. Bare pads measured as pairs. Do not assume standard header pitch. Confirm polarity, input groups, motor direction and limits.

### Seller gallery

- G3 with capacitors at top shows supply pair above a larger opening, INT1 through INT4 and MOTOR-A above MOTOR-B. D1 and R1 by right capacitor.
- G4 reverse confirms ten connection holes and one larger opening. D3 rotated 90 degrees counterclockwise reads 1508S.

### Discrepancies

- Seller title includes L298N. Description compares to L298N and photos show a 1508S marking. Exact manufacturer, suffix equivalence and current limits remain unconfirmed.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
