<!-- oomp:readme:start -->
# L9110S dual motor driver module · AI notes

Part ID `electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/23d243](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress) · BIP39 **cat must south reveal** · MD5-6 `23D243`

[Exact item](https://www.aliexpress.com/item/1005011874313792.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 28 × 21 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/dc/driver/l9110s/dual_channel/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress`.

## Evidence and checks

Seller identifies L9110S dual driver and pictures blue board with two driver ICs.

**Initial** · Seller description gives 28 x 21 mm PCB with 3 mm mounting holes; verify actual specimen and centres.

**Estimate** · Four corners in each rear view, checked independently against near bore rims. Residuals 0.39 mm and 0.24 mm against 0.45 mm reading allowance. Projected estimates can vary by 1.4 mm, excluding part tolerances. Header intervals average 2.44 and 2.40 mm. Terminal pair spans 4.69 to 5.04 mm. Round representative centres across views, keeping pairs separate. Assume square corners.

**Limits** · Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual terminal assignments before fitting or wiring. Material, stack and tolerances unknown.

**Alternative** · Rescaling to 29.2 x 23 mm shifts the header X by about 1.15 mm and lower bores Y by about 1.8 mm. Horizontal bore checks worsen on the larger scale. Nominal minimum bore edge web 0.6 mm is below the uncertainty. No fit claim.

Component face, terminals left, control header right. Origin upper left, mm, X right, Y down. Bore offsets from centre, Y up.

### Connector study · 2026-12-23 · Single pictured module

- Exact Keshy Store single module. Gallery 1-6, specifications and expanded description. Two L9110S markings, two green screw blocks and black six-pin header. Front 2 and 4 read A-1B A-1A VCC GND B-1B B-1A from top. Use silk order, not seller list. Motor A appears above B, check before use.
- Gallery 4 arrows span the fitted assembly and indicate 29.2 x 23 mm. Prose explicitly specifies PCB 2.8 x 2.1 cm and bores 3 mm. Front 2 visible aspect about 324/238 is closer to 28/21. Use smaller PCB as provisional only.
- Rear 5 header left, with two through joints on each block. Rotate gallery 3 by 180 degrees via corner order, matching short bent trace near lower side. Mirror each once to front. Two tiny vias between the terminal pins are excluded.

Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual terminal assignments before fitting or wiring.

### Physical checks

- Verify board and hole dimensions, chip markings, signal labels and screw-terminal opening directions.
- Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual terminal assignments before fitting or wiring.

Horizontal rows left to right, vertical rows top to bottom. Component face, terminals left, control header right. J1 and J2 motor pairs, J3 silk order. Verify polarity and orientation. Four corners in each rear view, checked independently against near bore rims. Residuals 0.39 mm and 0.24 mm against 0.45 mm reading allowance. Projected estimates can vary by 1.4 mm, excluding part tolerances. Header intervals average 2.44 and 2.40 mm. Terminal pair spans 4.69 to 5.04 mm. Round representative centres across views, keeping pairs separate. Assume square corners.

Component face, terminals left, control header right. OOMP screw_terminal_1x02_p5_mm and 2.54 mm six-pin single header each have model, footprint and symbol. Pitch estimates, drilled holes and body shape cannot confirm either. Retain both fitted families as surveyed joints. Measure both PCB extents, bore web, joint centres, body overhang, entry direction and actual terminal assignments before fitting or wiring.

### Seller gallery

- Blue PCB has two dual-position screw terminal blocks along one edge and a header along the opposite edge.
- Seller images show four mounting holes.
- Seller describes 2.5–12 V, 0.8 A maximum and two motor outputs; electrical ratings are unverified.
- Seller lists six header signals VCC GND AIA AIB BIA BIB and two two-contact output groups; this list does not establish physical order.

### Discrepancies

- Seller signal list begins VCC GND, while photographed silkscreen appears to put A-IA A-IB before VCC GND; confirm physical order directly.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
