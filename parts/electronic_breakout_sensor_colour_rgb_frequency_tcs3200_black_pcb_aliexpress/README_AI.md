<!-- oomp:readme:start -->
# TCS3200 colour-to-frequency module · AI notes

Part ID `electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/35378b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress) · BIP39 **cry rough tower manual** · MD5-6 `35378B`

[Exact item](https://www.aliexpress.com/item/1005013038259219.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23.56 × 31.1 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/colour/rgb/frequency/tcs3200/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress`.

## Evidence and checks

TCS3200 selected. Gallery 7 is the unshrouded black eight-contact board also in description 11. The other selector explicitly reads GY-31 TCS230 with a blue shrouded board and different header layout. Different from existing TCS34725 I²C board.

D11 185 px upper and 187 lower span. Left edge drifts by about 10 px, bounds midpoint used. G5 shows four holes with similar proportions. Inner bores approximately 28 px. Straight sides assumed, slight upper left image step not clear as machining. Assume square corners and 1.6 mm laminate. LED lenses tilted in photo, centre estimates use bases.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · TCS3200

- Shop1105406148 Store. Selected TCS3200, G7 S7cbb327533c. G5 black rear shows fitted posts. D11 S00beace057b gives two four-way legends. Expanded text names TCS230. Separate GY-31 TCS230 blue carrier excluded. Linked generic manual unchanged.
- Eight surveyed locations. G7, D11 and D12 agree on bare optical package and four clear LEDs. Verify actual IC code before using filter table.

### Physical checks

- Confirm optical part number and frequency response, pin pitch and order, bores, illumination height and board dimensions.

Local positions in physical order. Optics facing viewer, GND at top left. Rear posts. Rows left to right. Read lower text after rotating. Optics facing viewer, GND at top left. Rear posts.

Optics facing viewer, GND at top left. Rear posts. Two 4-way header candidates. Fitted rear strips visible but drill and copper unknown. Verify sensor type, OE logic and LED height.

### Seller gallery

- Gallery 5 black reverse reads Color Sensor. Four small corner bores and fitted headers. Description 11 with GND upper left shows GND OE S1 S0 across top and VCC OUT S2 S3 below.
- U1 is transparent with eight leads. C1 and C2 visible along with R1–R5 and R7–R9. Description panels 8–10 show the other board.

### Discrepancies

- Gallery 1 groups both as GY-31 TCS3200 but prose says TCS230. TCS3200 is the exact selector only. No readable IC code or GY-31 marking on the black PCB.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
