<!-- oomp:readme:start -->
# TB6612FNG dual motor driver carrier · AI notes

Part ID `electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/f26974](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress) · BIP39 **venue entry chief surface** · MD5-6 `F26974`

[Exact item](https://www.aliexpress.com/item/1005009106533265.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20.32 × 20.32 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/dc/driver/tb6612fng/dual_channel/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_dc_driver_tb6612fng_dual_channel_red_pcb_aliexpress`.

## Evidence and checks

Selected TB6612FNG option is distinct from DRV8833; image shows red PCB labelled TB6612FNG and two loose header strips.

**Seller** · Expanded TB6612 section states 0.8 x 0.8 inch board and two 0.1 inch pitch header rows; nominal 20.32 x 20.32 mm.

**Estimate** · Two rows of eight contacts at opposite edges in selected front and reverse images. On assumed 2.54 mm pitch the row span is 17.78 mm; centred along a 20.32 mm board gives end centres y 1.27 and 19.05 mm. Row x 1.27 and 19.05 mm are approximate from angled photographs.

**Limits** · Actual PCB outline, contact centres, copper extents and drills are not measured. Markers 1.2 mm diameter only indicate locations. Square corners and 1.6 mm thickness assumed; sample needed.

Component face up, TB6612FNG text along bottom; motor-output row left, control row right. Contact coordinates from upper left, +Y down, mm.

### Connector study · 2026-12-23 · TB6612FNG, red

- Selected option image shows red TB6612FNG board and separate header strips. Reverse photograph reads VM VCC GND A1 A2 B2 B1 GND and PWMA AIN2 AIN1 STBY BIN1 BIN2 PWMB GND on the two rows, in their shown top-to-bottom directions.
- Rear mirrored once to the component view places VM row on left and PWMA row on right, with text at bottom.
- Seller TB6612 description states 0.8 inch square and 0.1 inch row pitch. Other dimensions in DRV8833 section apply to a different option.

Confirm mirrored orientation, actual PCB and contact geometry, connectivity of the three GND-labelled contacts, fitted chip and operating limits.

### Physical checks

- Compare both header orders with the SparkFun carrier, verify driver chip marking, PCB dimensions, electrical limits and header pitch.
- Confirm mirrored row order, PCB and individual contact geometry and all GND continuity on the selected carrier.

Each displayed contact is independently numbered; physical pad numbering not established. Component side up, TB6612FNG text along bottom; motor output row at left. Left VM VCC GND A1 A2 B2 B1 GND; right PWMA AIN2 AIN1 STBY BIN1 BIN2 PWMB GND, top to bottom. Seller 20.32 mm square and 2.54 mm pitch; positions estimated and centred.

Component side up, board text at bottom, motor-output row left. Loose 2.54 mm eight-position headers are candidate accessories, not installed. No copper footprint or drill size can be established from the angled photographs. Verify device marking, exact solder lands, continuity of grounds and electrical ratings on the physical board.

### Seller gallery

- Carrier has a row of pads along each long edge, with headers shown separately.
- Product photographs also show a different DRV8833 variant; retain the selected TB6612FNG identity.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
