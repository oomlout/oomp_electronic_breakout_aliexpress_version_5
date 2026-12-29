<!-- oomp:readme:start -->
# XH-M203 V3 water level controller · AI notes

Part ID `electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d80186](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress) · BIP39 **submit around nominee forward** · MD5-6 `D80186`

[Exact item](https://www.aliexpress.com/item/1005013108772817.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 38 × 60 mm

[Taxonomy record](../../navigation/electronic/breakout/output/relay/1_channel/water_level/xh_m203/v3/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress`.

## Evidence and checks

Single pictured XH-M203 V3. G2 and G3 show one blue Songle case beside two shrouded probe sockets. Distinct from the general purpose relay boards and N170 display timer.

Seller 6 × 3.8 cm with M3 mounting, 1–3 mm measurement caveat. Portrait 38 × 60 mm supported by both face ratios. No production tolerances. G2 front CCW 90 and D7 rear CW 90 then reflect X. Raw photo bounds exclude cables. G2 38/362 and 60/568 mm per px. D7 38/512 and 60/796. Shared three bores and four pads differ by at most 0.25 mm. Reading estimates about 0.64 mm exclude seller and lens errors. Approximate 3.3 mm bores from 43–44 px on rear and 31–32 px on front, consistent with M3 description. Square corners and 1.6 mm thickness assumed. Unknown material and clearances.

Output screws at top right on component face. Connector centres and solids from top left in mm, Y down. Mounting offsets from centre, Y up.

### Connector study · 2026-12-29 · Single pictured module

- G2 and G3 show XH-M203 V3, four bores, two two-position level sockets, two screw blocks and a four-pad row. G5 and G6 resolve the legends and case.
- G4 underside confirms all four bores. Description 7 shows the XH-M203 reverse, square pad and terminal joints. Top right rear obscured by logo. G2 front defines H1.
- No contact symbol distinguishes the two switched positions. Keep output, supply, probes and spare pads separate. No visible jumper, shunt or optocoupler confirmed.

### Physical checks

- Confirm terminal functions, probe and spare-pad pinout, controller code, supply, bores and isolation on a sample.

Top edge left to right, left pads down, bottom pair left to right. Component face, white probe sockets at top left, output top right and supply below. J1 upper probe, J2 lower probe, J3 output, J4 bare pads, J5 supply. Estimated from reverse joints. Nominal 2.54 and 5 mm candidate pitches.

G2 clearance envelopes estimated in plan. G5–6 establish relative heights only. No fabricated housing details, traces or underside parts. Local 5 mm two-pad screw model versus about 4.82 mm from rear photo. Reversed J3 pad numbers put its mouth at the top. J5 faces down. Header grids 2.54 mm versus probe spans 2.52 and 2.45 mm, bare row average 2.56 mm. Candidate pads only for J1, J2, J4. No exact local SRD relay. Hongfa HF32F 12 V SPDT has the wrong contact form. JQC-3FF 12 V SPST-NO package not established. No exact local STM8 confirmed. Axial 1N4007 incompatible with M7 package. Verify delivered coil and controller, supply type, output contact state, voltage and current limits, probe pin functions, spare row, material and all mechanical fits.

### Seller gallery

- G2 and G6 show upper and lower water-level legends, output and AC/DC12V silk. Four screw positions total across two blocks.
- G3 and G5 show SRD-12VDC-SL-A, D1, BD1 and U2. G4 and D7 show rear lands. Two loose red and black probe leads pictured.

### Discrepancies

- G1 says 12V/DC and also AC/DC. Board silk and prose say AC/DC 12 V. Relay case markings do not establish safe board ratings.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
