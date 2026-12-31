<!-- oomp:readme:start -->
# 74HC595 three-stage 24-output shift register · AI notes

Part ID `electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/e96174](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress) · BIP39 **truly arm country aunt** · MD5-6 `E96174`

[Exact item](https://www.aliexpress.com/item/1005012970157722.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 61.4 × 19.4 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/shift_register/serial_to_parallel/74hc595/24_output/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress`.

## Evidence and checks

1PC. Gallery 1 and description 10 show the purple 24-way board, U1 to U3, separate header strip and Q7 prime cascade output. Distinct from I2C GPIO expanders.

Description 3 and 4 dimensioned artwork rotated counterclockwise to photo 10 orientation. Nominal millimetres, no tolerances. D10 front 1000 x 801, X scale 61.4/974 and Y 19.4/307 mm per px. Approximate skew and edge reading 3 px. D3 pitch matches end rows and long row within photo error. Inner lands about 465 px across 23 gaps. Thickness 1.6 mm and corner radius 0 mm are study assumptions. Verify on sample.

Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.

### Connector study · 2026-12-31 · 1PC

- NEW GREAT BOBOT Store, 1PC reselected. Six gallery and twelve expanded description image IDs match registration capture. G1 and G5 show loose header and purple carrier, G6 rounded dimensions.
- D3 MQ01AS, D4 outline and D5-6 signal table. D10 front and D11-12 reverse show six control holes per side plus 24 bottom holes. The apparent seventh at each end belongs to the 24-way row. This corrects the initial registration count. D10 also shows a short central row of 24 exposed output lands. Verify routing.
- Specifications say 5v and Voltage Regulator. D1 advertises 2-6 V and D1-2 claim 30 mA. Treat ratings as unverified and prefer the observed shift register layout.

### Physical checks

- Check enable polarity, device markings, voltage limits, PCB thickness, holes and pin offsets.

Local positions in physical order. U1 left, outputs along bottom. Header loose. Left and right down, outputs and inner lands left to right. U1 left, outputs along bottom. Header loose.

U1 left, outputs along bottom. Header loose. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin and _24_pin have suitable pitch but first-pad shape and drills unconfirmed. Inner lands are not headers. SOIC-16 fits the lead count and body proportions. Verify LDEN polarity, land continuity and voltage.

### Seller gallery

- Description 3 drawing reads MQ01AS. Three 16-lead packages visible without legible device codes. R1 appears 472.
- No separate mounting holes visible in description 10 to 12. Seller table describes LDSCK shift clock, LDSTR latch clock, LDSI data input, LDEN output enable and Q7 prime serial output.

### Discrepancies

- Photo dimensions 6.1 by 1.9 cm rounded compared with detailed drawing. Drawing pad alignment should be checked against actual board.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
