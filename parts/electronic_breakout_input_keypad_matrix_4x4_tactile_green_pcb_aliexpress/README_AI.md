<!-- oomp:readme:start -->
# 4 by 4 tactile matrix keypad · AI notes

Part ID `electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/816f8b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress) · BIP39 **lift labor security chair** · MD5-6 `816F8B`

[Exact item](https://www.aliexpress.com/item/1005011765155077.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 39.2 × 41.3 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/input/keypad/matrix/4x4/tactile/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress`.

## Evidence and checks

Galleries 1 and 2 show physical plungers and S1 through S16 in four rows. Gallery 3 confirms through-hole joints and a square pad behind pin 1. No membrane tail.

**Registration** · None

**Scale** · D2 straight within edge reading uncertainty, small residual tilt near S13. D1 widths 308 and 317 px. Rear corners projected into D2 aspect then scaled using J1.1 to J1.8. Conditional 39.16 × 41.30. Compare full header to local 17.78 mm row. Worst of ten independent checks 0.614 mm at S13.1. No seller dimensions, material or tolerances. D2 corner extent about 20 px, radius 2 illustrative. Assume 1.6 thickness.

**Holes** · D2 inner spans 3.57 × 3.47 mm conditional. Use 3.5 diameter, D1 projected centres 3.32,3.16 and 36.06,3.06. Plating, clearance and usable fastener size unknown.

**Switches** · Rear top joint spans 6.58–6.95 mm. Left joint spans 4.21–4.51 mm. OOMP electronic_switch_tactile_through_hole_omron_b3f_1000 machine footprint 6.5 × 4.5, two pairs of same-number pins across. Broadly compatible, whereas 2 mm header would imply spans of about 5.3 and 3.5 mm. Neither proves scale or manufacturer. D1 average centres used for regularized grid, X 9.66 and Y 8.77. D2 cases about 60 px and buttons 36 px. Height and lead protrusion illustrative.

D2 keys facing up, numbers upright. mm from top left, Y down. Holes from centre Y up. Rear D1 reflected in X.

### Connector study · 2026-12-29 · Single pictured module

Manufacturer of Module Store, single module. G1 zoom shows fitted straight posts. G2 front and G3 rear agree with D2 and D1 at 750 square, archive 20261229T013747136135Z. Header numbers 1–8, S1–S16 in reading order. No signal silk. Expanded specs and description give no measured outline. Unverified archive link only, no seller PDF.

### Physical checks

- Trace or check continuity for each row and column before assigning signals. Establish board edges, mounting geometry, key pitch, cap clearance, header pitch and height.

J1 from 1 at left to 8 at right. Buttons up. S1 upper left. Keys S1 to S16 in reading order. Upright strip between two holes.

Headers and pushbutton plungers extend up. Eight pin OOMP straight candidate has square 1 and round 2–8 as D1. Through-hole switch candidate compared in geometry evidence. No positive identification. Check key force, height and travel, pitch, lead sizes, isolation, continuity, bounce and simultaneous key behaviour.

### Seller gallery

- Panels 1 and 2 repeat the back and front views. Two large holes flank the straight eight-way header. No separate controller visible. Seller ships the matrix without leads.
- Description refers to an external archive. Its contents have not been verified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
