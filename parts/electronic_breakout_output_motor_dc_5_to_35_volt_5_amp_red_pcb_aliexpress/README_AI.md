<!-- oomp:readme:start -->
# DC motor speed controller · PWM · AI notes

Part ID `electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d689e4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress) · BIP39 **story execute absurd hill** · MD5-6 `D689E4` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_30_5_mm_width_26_5_mm_height_red_pcb_aliexpress)

[Exact item](https://www.aliexpress.com/item/1005006501277429.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 30.5 × 26.5 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/dc/5_to_35_volt_5_amp/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated terminal interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress`.

## Evidence and checks

The configured AliExpress page loaded in the in-app browser on 2026-12-20. UMLIFE Store displayed the 3pcs option under AOKIN. The first image shows three modules. The second pairs top and reverse views. No revision or actual manufacturer was legible.

The model uses an outline of 30.5 × 26.5 mm. The seller image shows approximately 30 × 26 mm. The reverse image spans roughly 320 × 280 pixels. Hole centres sit about 25 pixels in from each side and 31 pixels above the terminal edge. The two visible holes give an estimated 26 mm span with 2.7 mm bores, unlike the legacy four-hole pattern. Check before drilling. Thickness and square corners are study assumptions. The panel bushing and knob overhang are excluded from PCB dimensions.

Component face, shaft up and terminal edge down. Hole centres in mm from PCB centre with +X right and +Y up. Drawing and envelope coordinates start at upper left with +Y down.

J1 counts from left to right on the component side. Top view with knob up and terminals down. The reverse image reads V-, V+, M+, M- from left to right with knob up. Mirror it once for the top view. Verify on a sample. Four solder centres span about 163 of 320 pixels. The estimated pitch is about 5.2 mm. A centred 5 mm library terminal approximates that spacing. Check 5.08 mm and a pair of two-way blocks.

Only J1 has electrical pads. The remaining solids illustrate approximate occupied space. No copper routing, control wiring or device pinout is inferred. J1 uses an OOMP footprint as a dimensional candidate. Resistor codes suggest values, packages are estimates. No exact component is confirmed. The indicator colour is unknown. Check the switching device suffix, U1 marking, capacitor value, switch contacts, passive sizes, terminal spacing, leads and bottom artwork before tracing the circuit.

### Seller gallery

- 01 · Three red modules. The green radial can lies on its side and the blue terminal faces away from the knob.
- 02 · Reverse view shows two mounting bores flanking four terminal joints. Five control joints, two capacitor joints and small vias are visible. No large holes at the control end.
- 03 · Component view with knob up. Indicator at upper left, motor on left two terminals and power on right two. Q1 appears marked D4184. D4 is adjacent.
- 04 · Dimensions shown as 30, 26 and 15 mm. The 7 mm hole arrow points at the control bushing. It is not a PCB drill diameter.
- 05 · Battery and motor example has the control facing down. Use the silk in image 02 for signs, not lead colours.
- 06 · Bare splined shaft shown without knob. The 5 mm arrow follows the thread. Meaning unconfirmed. U1 sits underneath the capacitor. D1 and D3 are close to the control.

### Discrepancies

- The title and expanded description say 5–35 V. Image 03 and underside say 4.5–35 V. Minimum input remains unverified.
- The seller labels a specification as dissipation power in amperes and classifies the item as a buck regulator. Neither establishes circuit topology or power.
- The seller claims continuous 5 A, 20 kHz PWM and 0–100% adjustment without test conditions. No operating or thermal limits were established.
- The description mentions a default open shorting point. Its location and purpose are unclear.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
