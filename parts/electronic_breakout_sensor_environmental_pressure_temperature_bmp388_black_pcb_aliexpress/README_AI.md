<!-- oomp:readme:start -->
# BMP388 barometric pressure sensor with five-wire cable · AI notes

Part ID `electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/5710bd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress) · BIP39 **finish magnet gate any** · MD5-6 `5710BD`

[Exact item](https://www.aliexpress.com/item/1005012067734269.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 24 × 32 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/pressure_temperature/bmp388/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress`.

## Evidence and checks

ComponentLab Store selected Sgl Bd w 5P Wire. Enlarged G5 and D1 identify BMP388 and show the bare Pressure board, unlike the blue housing in G6 and D2. Five-way socket and black layout distinguish the BMP180 and BMP280 carriers.

G5 unhoused 32 by 24 by 9 used as approximate board extents with socket up. Four virtual corners extrapolated. Sensor top projects near 2 mm. Bores about 43 px horizontally. Socket tail span 10.97 mm suggests apparent pitch 2.74, possibly 2.54 in reality. Use photo spacing only. Approximate radius 1.3 and thickness 1.6. No tolerances.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Sgl Bd w 5P Wire

- ComponentLab Store Sgl Bd w 5P Wire selected. G5 and D1 S63879babb48 bare Pressure silk, blue connector, BMP388 graphic. Exclude housed G6. XMSJ generic specifications. Electrical values seller claims.

### Physical checks

- Verify PCB edges separately from the module envelope, hole coordinates, socket family and pitch, sensor code and logic levels.

Local positions in physical order. Cable exits top with Pressure upside down. Left to right along top. Cable exits top with Pressure upside down.

Cable exits top with Pressure upside down. Tail markers at visible solder feet only. Photograph lacks underside. Confirm footprint, chip code and logic levels.

### Seller gallery

- With the socket at the top, the connector labels read INT, SCL, SDA, V, G from left to right. Gold ringed holes flank the label group.
- G5 and D1 mark the module 32 × 24 × 9 mm, DC 5 V, 50 mA and ≤0.25 W. These are seller claims. The housed dimensions belong to another option.

### Discrepancies

- Package code is unreadable. Sensor identity rests on the selected option graphic and title.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
