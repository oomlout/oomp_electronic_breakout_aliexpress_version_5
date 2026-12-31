<!-- oomp:readme:start -->
# MAX7219 single 8×8 LED matrix · AI notes

Part ID `electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/ae95d2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress) · BIP39 **purse purse panic face** · MD5-6 `AE95D2`

[Exact item](https://www.aliexpress.com/item/1005005960448709.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 32 × 50 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/led_matrix/max7219/single_module/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress`.

## Evidence and checks

Only product shown. G1 and G4 read MAX7219CNG and show one 8×8 matrix on green PCB with loose cable in G1. Separate design from the long blue four-tile MAX7219 and seven-segment carrier.

Seller states 5 × 3.2 × 1.5 cm module and four 3 mm bores. G1 shows the display extending past the PCB, so the overall module dimensions are not yet a bare-board reference. G6 bare corner projection supports using these as provisional PCB dimensions. Bore spans 3.21 at H2 and 3.17 at H3 between (261,628) and (298,628). Allow 0.55 mm diameter discrepancy from 3 px per rim at about 11 px/mm. Retain stated 3. Driver joints (171,365) to (242,325) give 7.63 mm across socket, long span 28.32 over 11 intervals. Header spans 10.27 and 10.34, use nominal 10.16 centred. H3 web 0.61 mm, check. G1 display about 32 mm square, offset left, G6 matrix joints span about 24.2 by 17.8 mm. Assume 1.6 mm board, square edges. Verify tile and pin overhangs.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- RIXITE Mentality Store. One common-cathode 8x8 kit. Six gallery IDs and D1 to D6 match, same generic manual. G1 MAX7219CNG, J1 VCC GND DIN CS CLK. G3 tile overhang, G6 driver joints identify input end. Expanded text confirms cascade output, 5 V claim and 3 mm bores.
- Ten drawing positions. Square pads at same end of both rows. Output sequence obscured, mark by position only. Socket joints retained as component observations, not external contacts.

### Physical checks

- Verify bare board dimensions independently of the projecting tile and pins. Check output order, bore centres, header pitch and display part code.

Local positions in physical order. Matrix above driver. J1 exits down, cascade header up. J1 bottom then J2 top, both left to right. Matrix above driver. J1 exits down, cascade header up.

Matrix above driver. J1 exits down, cascade header up. electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin candidate. Tail length and shielded end pinout unresolved. Check cascade pinout and actual LED colour and height.

### Seller gallery

- G1 input J1 left to right with display up reads VCC GND DIN CS CLK. G2–5 show headers opposite one another. G6 rear shows four corner bores, square end pads and two banks of five joints.
- Seller describes cascading, 5 V operation and a common-cathode matrix. No lit photo confirms LED colour.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
