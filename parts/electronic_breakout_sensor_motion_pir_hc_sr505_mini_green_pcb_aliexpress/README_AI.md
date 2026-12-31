<!-- oomp:readme:start -->
# HC-SR505 mini PIR motion sensor · AI notes

Part ID `electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/9645da](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress) · BIP39 **north conduct motion fresh** · MD5-6 `9645DA`

[Exact item](https://www.aliexpress.com/item/1005012353861330.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 10 × 23 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/pir/hc_sr505/mini/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress`.

## Evidence and checks

Single 1pcs choice and SR505 silk in gallery 2. Long green PCB with an eight-lead package and two tan parts between lens and pins distinguishes it from the short AM312 carrier and the adjustable blue HC-SR501.

Description 1 explicitly gives PCB dimensions 10 × 23 mm. Lens up, pins down. Seller nominal, tolerance unknown. Lens diameter separate. Rapid 78-4110 page 1 embedded 1180 x 952 graphic. Rear crop origin (360,715). Measured across short edge y44 to 195. Joints (343,82), (343,120), (343,158), header end x361. Approx 3 px reading error. Span 76/151 x 10 gives 5.03 mm and setback 18/151 x 10 gives 1.19 mm. Use 2.54 nominal. Cropped lens end excluded from scale. Primary image shows centred strip. Assume square corners, 1.6 mm laminate. Header projects roughly 7 mm from board and axial dome about 10 mm beyond opposite end, illustrative only.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · 1pcs

- Suzpng Limited Store, 1pcs. G1 and G2 repeat S42b519a1a7f. SR505, S and D+ silk, eight leads, two tan parts and a bent male row. Expanded description panel Scbeb2ffdf76 states 10 x 23 mm PCB and 10 mm lens. Three drawing-only contacts.
- Seller reports retriggerable high output. Standby limit differs between text and table. Do not treat D+ by detector as connector pin legend.

### Physical checks

- Confirm header solder centres and pin order from rear, IC code, exact board and lens clearances and delivered delay.

Local positions in physical order. Two tan parts up, dome at top facing out along board, bent posts project down. Left to right with dome above IC. Reverse polarity marks projected through board. Two tan parts up, dome at top facing out along board, bent posts project down.

Two tan parts up, dome at top facing out along board, bent posts project down. electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin candidate. Tail and insulator dimensions uncertain. Rear modification excluded. Verify outer polarity, lens clearance and delivered delay.

### Seller gallery

- Gallery 1 and 2 share a picture. Dome at one end, bent pins at the other. D+ and S near the lens are not connector legends. No trimmer visible.
- Description panel 1 states 4.5–20 V, high 3.3 V and low 0 V, retriggerable with nominal 8 s delay ±30%, 10 mm lens diameter and range within 3 m.

### Discrepancies

- Idle current below 50 µA in text versus below 60 µA in table.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
