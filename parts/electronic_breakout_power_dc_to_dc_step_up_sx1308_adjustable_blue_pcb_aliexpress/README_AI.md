<!-- oomp:readme:start -->
# SX1308 adjustable boost converter · AI notes

Part ID `electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/85d4f3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress) · BIP39 **magic pole sport comic** · MD5-6 `85D4F3`

[Exact item](https://www.aliexpress.com/item/1005011973968747.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23 × 16 mm

[Taxonomy record](../../navigation/electronic/breakout/power/dc_to_dc/step_up/sx1308/adjustable/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress`.

## Evidence and checks

Color boost module selected and read back. G6 and G7 match D2. Shorter than the MT3608 carrier with its 220 inductor and different trimmer position.

G3 and D6 arrows across board edges, trimmer at top. Nominal mm without stated tolerance. G3 rotated in plane. Square lands about 96 px on 526 px width or 4.2 mm. Bores about 44 px or 1.9 mm. Marker 4 mm, no drill claim. Assume 1.6 mm thickness.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · boost module

- Shop1105387042 Store boost module selected, G6 and G7 Sde1433d11ca. All ten description panels match. Model field XY-P15W Bluetooth 5.0 conflicts with visible converter and is disregarded. G3 S7359632ae37 top layout and size.
- G5 rear S2b77f01fb28. Trimmer joints along GND side, SS34 near OUT with C2, C1 near VIN. Rotate G2 rear 90 degrees clockwise then mirror X to G3. U1 code appears B628 family but indistinct. Do not rely on exact converter type or limits.

### Physical checks

- Confirm U1 identity, operating limits, pad centres, drill sizes and trimmer clearance.

Local positions in physical order. Trimmer above, 4R7 below. Output left and input right. Top then bottom on left, repeat at right. Trimmer above, 4R7 below. Output left and input right.

Trimmer above, 4R7 below. Output left and input right. Wire pads only. Verify clearances and actual copper. Check polarity, U1, trim setting and thermal limits.

### Seller gallery

- G3 and D6 show dimensions. G2 and G5 show rear GND pair, OUT and VIN beside four pierced square pads. No separate mounting holes visible.
- Selected image shows SS34 at D1, 4R7, R1 marked 102, R2 trimmer, C1 C2 and six-lead U1.

### Discrepancies

- Specification says XY-P15W Bluetooth 5.0, unrelated to pictured converter and SX1308 title. U1 top code indistinct and seller current claim unverified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
