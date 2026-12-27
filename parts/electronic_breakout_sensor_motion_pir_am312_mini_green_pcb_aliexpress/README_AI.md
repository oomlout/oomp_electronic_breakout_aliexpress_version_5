<!-- oomp:readme:start -->
# AM312 mini PIR motion sensor module · AI notes

Part ID `electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/abc929](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress) · BIP39 **profit enable gasp gun** · MD5-6 `ABC929`

[Exact item](https://www.aliexpress.com/item/1005009455778257.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 8 × 10 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/pir/am312/mini/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress`.

## Evidence and checks

Seller title and selected single-piece option identify AM312; photo shows green narrow board, white domed lens and three pins.

**Seller** · Seller description claims PCB 10 x 8 mm and overall size approximately 12 x 25 mm. Use 8 mm across header by 10 mm along module as provisional PCB dimensions.

**Estimate** · Seller pin diagram shows VCC VOUT GND top to bottom with lens to the right; rotating counterclockwise puts them left to right with lens at top. Header row center near y=8.0 mm estimated from the diagram; 2.54 mm pitch assumed and centered at x=4.

**Limits** · Measure actual PCB and row position, header pitch and tails, lens axis, diameter, height and projection. Thickness 1.6 mm and square corners assumed; dome and header are rough clearance envelopes.

Component face up, lens end at top, header at bottom. Positions from upper left, +X right and +Y down, mm.

### Connector study · 2026-12-23 · 1PC

- Seller description states PCB 10 x 8 mm and overall approx 12 x 25 mm; photos show three fitted projecting header pins and dome.
- Gallery pin diagram labels VCC VOUT GND top-to-bottom with lens pointing right.
- Seller claims 2.7–12 V supply and a nominal 2 second delay; actual revision and performance need verification.

Confirm physical pin order and layout, bent pin projection, dome orientation and envelope, supply and detection characteristics.

### Physical checks

- Verify lens and PCB dimensions, header pitch and pin order, board markings, supply limits and sensing characteristics on a sample.

VCC VOUT GND left to right based on rotated seller diagram; physical pin numbering unverified. Component face up, lens at top, connector at bottom. VCC VOUT GND Seller 8 x 10 mm PCB; row position is diagram-estimated and 2.54 mm pitch assumed.

Green component face up with lens pointing to top, header toward bottom. Local 2.54 mm three-pin header is a candidate; the pictured projecting pins require a pads-only footprint and simplified clearance envelopes. Physical PCB and lens dimensions, pin layout, sensing and electrical limits require specimen testing.

### Seller gallery

- Photo shows no trimmers, unlike larger adjustable PIR boards.
- Listing offers single, five and ten piece packs.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
