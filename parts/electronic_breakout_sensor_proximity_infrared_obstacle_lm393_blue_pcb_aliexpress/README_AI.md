<!-- oomp:readme:start -->
# Three-pin infrared obstacle sensor, blue PCB · AI notes

Part ID `electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/f722c7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress) · BIP39 **warm bike wage head** · MD5-6 `F722C7`

[Exact item](https://www.aliexpress.com/item/1005006749168692.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15 × 31 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/proximity/infrared_obstacle/lm393/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress`.

## Evidence and checks

Exact listing selected 5pcs; gallery shows blue boards with two optical devices, trimmer, one mounting hole and three-pin header.

**Note** · Seller description and gallery state board 31 x 15 mm and 3 mm screw hole. Use as provisional PCB dimensions. Thickness 1.6 mm and square corners assumed.

**Estimate** · Expanded description front-on photo with optical ends left: bare board x112..315 y291..382 pixels and hole centre roughly (270,338). Separate scales 31/203 and 15/91 mm per pixel; rotate clockwise to optical end up. Hole centre approximately &#91;7.25,24.1&#93; from upper left, rounded to &#91;7.4,24.1&#93;. Header row centre near x306, equivalent y about 29.6 mm after rotation; 2.54 mm spacing assumed.

**Limits** · Measure board, hole centre and diameter, row pitch and edge gap, bent header projection, optical devices and component heights on the selected board. Optical overhangs are envelopes only.

Component face up, optical devices at top, header bottom. Hole coordinates from board centre, +Y up; connectors and bodies from upper left, +Y down, mm.

### Connector study · 2026-12-23 · Color: 5pcs

- Gallery 1 and 2 show multiple blue MH-B modules; gallery 3 shows front and rear, gallery 4 and 5 show bent header and two forward-facing optical components. Gallery 6 labels 3.1 x 1.5 cm.
- Expanded seller description image shows with optical end left the three labels VCC GND OUT from top to bottom. Rotate clockwise to optical end up: OUT GND VCC left to right. One hole is near the host row.
- Seller description claims LM393, 3 mm screw hole, 3–5 V operation and adjustable detection. Generic specification says Hall Sensor despite the optical photographs and description. No physical test performed.

Check the precise mounting centre, board outline and row pitch, header and optical device clearances, fitted comparator, supply and detection behaviour.

### Physical checks

- Verify actual outline, mounting-hole centre and diameter, header pitch and physical pin order.
- Confirm comparator marking and emitter, receiver and trimmer clearances on the exact board.
- Check usable supply range and detection behaviour on a physical specimen.

Left to right, local pad 1 assigned OUT; physical pad 1 not established. Component face up, optical pair at top, header at bottom. OUT GND VCC left to right. Photo-estimated mounting and row positions; 2.54 mm header pitch assumed.

Component face up, optical devices above board, header at bottom. Local 2.54 mm three-pin header footprint is a pitch candidate; photo shows bent projecting tails, so footprint is pads-only. Trimmer and optical devices have no confirmed OOMP match. Measure dimensions, verify actual IC and all operating and sensing claims.

### Seller gallery

- Gallery shows blue PCB, one mounting hole, three-pin header, blue trimmer, black and clear optical devices.
- Dimensioned gallery image and seller description claim 31 by 15 mm; description claims 3 mm mounting hole and LM393 comparator.
- Seller description identifies VCC, GND and OUT; zoomed gallery marks OUT GND VCC, physical orientation requires confirmation.

### Discrepancies

- Generic specification describes Hall Sensor theory despite optical infrared product description.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
