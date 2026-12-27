<!-- oomp:readme:start -->
# HX711 load-cell amplifier, green PCB · AI notes

Part ID `electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/643a1a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress) · BIP39 **goddess speak quick license** · MD5-6 `643A1A`

[Exact item](https://www.aliexpress.com/item/1005006827930173.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.5 × 23.5 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/load_cell_amplifier/hx711/xfw/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress`.

## Evidence and checks

Selected Only MINI HX711 option shows green PCB marked XFW-HX711 with separate 4-pad host and 6-pad bridge rows and loose header.

**Basis** · Selected Only MINI HX711 front photograph: PCB spans approximately x196–342 and y136–358 pixels; bottom row centers x209,233,257,281,305,329 at y347, top row x234,258,282,306 at y156. Assuming 2.54 mm pitch gives about 9.45 pixels/mm and provisional 15.5 x 23.5 mm outline.

**Contacts** · Host centers approximately &#91;4.0,2.1&#93; to &#91;11.62,2.1&#93;, bridge centers &#91;1.4,22.3&#93; to &#91;14.1,22.3&#93;; 2.54 mm pitch assumed. 1.8 mm circles approximate visible bright contact region only. Lower row marker bottom edge is about 0.3 mm from estimated outline; the actual copper, drilling and their clearance are unknown.

**Limits** · Image and assumed pitch are not measurements. Verify board outline and all contacts, especially edge copper and drilled holes, on a specimen. Thickness 1.6 mm and square corners assumed.

Component face up, host row at top, bridge row at bottom; positions from upper left, +X right and +Y down, mm.

### Connector study · 2026-12-23 · Only MINI HX711

- Selected photo shows loose straight header, green XFW-HX711 PCB, four top and six lower exposed contact locations; no separate mounting holes visible.
- Top labels left to right GND DT SCK VCC; lower labels left to right E+ E- A- A+ B- B+.
- Seller description claims 2.6–5.5 V and presents example load cell wiring. Sensor and header shown separately are not fitted to this model.

Measure board and contact centers, copper and drill geometry, edge clearances, actual chip marking and operating characteristics.

### Physical checks

- Measure PCB dimensions, row spacing, pad pitch and component heights.
- Confirm all bridge pad labels and host pin orientation and converter marking on the physical board.
- Verify compatibility and wiring with the specific load cell used later.

Host row left to right then bridge row left to right; independent contact locations. Component face up, host row top and bridge row bottom. GND DT SCK VCC / E+ E- A- A+ B- B+ Photo-estimated positions and outline scaled using assumed 2.54 mm row pitch.

Green component face up, host contacts at top and bridge contacts below. Photo shows loose straight header; local 2.54 mm headers are possible accessories. Contact copper and drilling are not established. Actual land pattern and distances to board edges, converter marking and load-cell compatibility.

### Seller gallery

- Selected image shows green XFW-HX711 PCB, four host pads and six bridge pads, and separate straight header strip.
- Host labels in zoomed option image read GND, DT, SCK and VCC; bridge row appears labelled E+, E-, A-, A+, B-, B+ and needs close confirmation.
- Seller description claims 2.6 to 5.5 V operation and gives sample load-cell wiring; it also covers separate load-cell options.

### Discrepancies

- Generic specification labels the device a Hall sensor and biosensor; these do not describe the HX711 amplifier board.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
