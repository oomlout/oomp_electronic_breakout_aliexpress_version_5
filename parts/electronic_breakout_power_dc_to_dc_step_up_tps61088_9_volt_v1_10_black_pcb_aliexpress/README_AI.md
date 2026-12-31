<!-- oomp:readme:start -->
# TPS61088 step-up board, 9 V option · AI notes

Part ID `electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/fc5ac8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress) · BIP39 **wisdom stone dismiss village** · MD5-6 `FC5AC8`

[Exact item](https://www.aliexpress.com/item/1005012956781508.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 40 × 22 mm

[Taxonomy record](../../navigation/electronic/breakout/power/dc_to_dc/step_up/tps61088/9_volt/v1_10/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_dc_to_dc_step_up_tps61088_9_volt_v1_10_black_pcb_aliexpress`.

## Evidence and checks

Make you surprise Store 9V selection. G7 shows a solder bridge at 9V between the open 5V and 12V pairs. D5 reads V1.10 and DC-DC. Preset bank and pad arrangement distinguish the trimmer-based MT3608, SX1308 and XL6019 boards.

D1 nominal arrows. G2 lower 9V geometry checked against VIN to VOUT span projected from G7 at 600 square, corners 77 341 / 389 140 / 516 273 / 202 477. Centres 95 340 and 387 153. FR4 assumed 1.6 thick. No tolerance.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · 9V

- Make you surprise Store 9V selected G7 S148e3a3a4b3. Centre bridge also G2 Sd9138c3a8fd bottom board. D1 S887e71299ee same outline but 5V. D5 Sf628232f735 V1.10. FR-4 per seller. Generic PDF excluded.

### Physical checks

- Check controller code and preset continuity, feedback and PWM functions, pads, board thickness and inductor clearance.

Local positions in physical order. 1R0 left, preset pairs at top. Left and right down then ADJ PWM and presets. 1R0 left, preset pairs at top.

1R0 left, preset pairs at top. 9V solder obscures gap. Infer paired centres from adjacent rows. No threshold or rating asserted. Verify bridge state, PWM, limits and pad sizes.

### Seller gallery

- G7 with 1R0 at left and presets along top. VIN and GND left, VOUT and GND right. PWM pair near output, ADJ pair near presets. No separate mounting bores visible.
- Seller specifies FR-4. Rear VIN markings and performance claims remain unverified. Main IC identified by listing, package code indistinct.

### Discrepancies

- D1 and recovered D2 are shared images showing the 5V bridge. Preserve the selected G7 9V link state.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
