<!-- oomp:readme:start -->
# XL6019 adjustable boost converter · Model B · AI notes

Part ID `electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b85674](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress) · BIP39 **reunion recipe artwork rescue** · MD5-6 `B85674`

[Exact item](https://www.aliexpress.com/item/1005009476437304.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 50 × 28 mm

[Taxonomy record](../../navigation/electronic/breakout/power/dc_to_dc/step_up/xl6019/adjustable/model_b/orange_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_dc_to_dc_step_up_xl6019_adjustable_model_b_orange_pcb_aliexpress`.

## Evidence and checks

Model B and 3-40V readback, selected G7. XL6019E1 case, orange board, four bores and one inductor match D3–5 and rear D7 DC-DC STEP-UP. Distinct from the smaller MT3608 and two-inductor buck-boost board.

D5 upper diagram alone applies. 50 × 28 mm with four 3 mm bores on 43 × 21 mm centres. Edges appear roughly symmetric, offsets require confirmation. No tolerances stated. D7 supports approximately symmetric 3.5 mm insets. Bores appear close to 3 mm. Housing corner estimate R2.5 on PCB. Terminal spans 41 px or about 5 mm, 5.08 possible. Assume 1.6 mm laminate.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Model B, 3-40V

- Motor Star Store. Model B and 3-40V confirmed. Sfe78e548191 selected and D3. Model B text calls non-isolated asynchronous boost, multi-turn control. D4 Sbd54d9963ec, D5 Sff84bfcacd3 and D7 Sde27629b54f match. Ignore reversed G3 captions and two-inductor option.
- D7 top DC-DC STEP-UP rear, IN on left. Reflect horizontally to D5 top, corroborated by rotating D4. Four square edge pads separate from four terminal joints. Three upper internal joints align to trimmer. Thermal via grids excluded.

### Physical checks

- Verify mounting offsets and thickness, exposed edge lands, actual terminal pitch and polarity, operating and thermal limits.

Local positions in physical order. Trimmer upper edge. OUT left, IN right. Wire access outward. J1 output, J2 input down. J3 to J6 projected rear lands. Trimmer upper edge. OUT left, IN right. Wire access outward.

Trimmer upper edge. OUT left, IN right. Wire access outward. No confirmed terminal footprint. No 5.08 mm 2P candidate returned. Edge pads show circular centres, drills unknown. Check pad continuity, terminal pitch, polarity and thermal limits.

### Seller gallery

- D4 shows M7 and SS34 markings, M 103 trimmer, 220 35V and 100 50V cans. D7 rear shows terminal joints and separate small square edge lands near IN+, IN−, OUT+ and OUT−.
- Description explicitly identifies Model B as asynchronous non-isolated boost. Model A enable function and dimensions excluded.

### Discrepancies

- G3 reverses A and B captions versus selected image, G2, G4, D3–4 and D7. G7 writes V for recommended current. No operating limits verified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
