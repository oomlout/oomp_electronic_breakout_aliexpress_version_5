<!-- oomp:readme:start -->
# TTP223 capacitive touch button module · AI notes

Part ID `electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d5b884](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress) · BIP39 **stick service deny kidney** · MD5-6 `D5B884`

[Exact item](https://www.aliexpress.com/item/1005006246380749.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 11 × 14 mm

[Taxonomy record](../../navigation/electronic/breakout/input/touch/capacitive/ttp223/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress`.

## Evidence and checks

Seller gallery shows red HW-763 boards with a circular TOUCH electrode, three connection holes and A/B pads; listing identifies TTP223.

**Note** · Gallery 3 claims 11 mm across three-hole edge, 14 mm perpendicular and 1 mm thick. Verify whether outline includes panel breakaway.

**Estimate** · Gallery 5 near-normal image rotated clockwise: apparent board x=128..470 and y=180..379 pixels, header centres x=442 and y=325,280,235. Separate scaling by 14/342 and 11/199 gives header centres approximately &#91;2.99,12.85&#93;, &#91;5.47,12.85&#93;, &#91;7.96,12.85&#93;. Model 2.54 mm candidate pitch centred on 5.5 mm. Two unlabelled edge solder areas are estimated at &#91;1.3,2.1&#93; and &#91;1.3,4.1&#93;. A/B bridge positions estimated from the same image. These estimates are not measurements.

**Limits** · Square corners, contact extents and component heights are assumed. The photos do not establish copper dimensions, drill sizes, internal traces or edge clearances.

**Contact review** · The candidate header has 1.7 mm copper and 1 mm drills; its assumed footprint at estimated 1.15 mm inset failed three 0.30 mm edge clearances against a 0.50 mm rule. The photo shows connection holes but does not establish copper or drill sizes. Preserve their centres as illustrative locations, not copper or drill geometry.

Component face up, three-hole row at bottom, GND at left; positions from upper left, X right and Y down in mm.

### Connector study · 2026-12-23 · Color: 10pcs

- Gallery 1 shows red component and TOUCH faces in a panel, 2 an individual module, 3 dimensions 11 by 14 by 1 mm, 4 oblique component face, and 5 straight component face.
- Gallery 5 shows HW-763, a device marked 223, A and B mode bridges, and three holes labelled GND I/O VCC with square GND pad. Two unlabelled exposed solder areas appear near another edge.

Confirm the panel breakaway boundary, actual header pitch and drilling, A/B bridge wiring, identity and purpose of the two unlabelled solder areas, electrode geometry and safe electrical limits. Reverse traces and small parts are omitted from the model.

### Physical checks

- Confirm physical board and electrode dimensions, header pin order and A/B mode-pad configuration.
- Verify the default output mode and operating voltage on the supplied revision.

GND I/O VCC left to right; individual configuration and unlabelled locations follow independently. Component face towards viewer, header row below, GND at left. GND I/O VCC, then individual observed solder areas. Header pitch candidate 2.54 mm, centred on outline; other contact centres scaled from photograph.

Component face up, external three-hole row along bottom, GND at left. Local 1x03 header is a pitch candidate only; no fitted header appears, and its drill and copper are unverified. Three header locations and six other solder areas are schematic and drawing-only contacts. Verify device marking, board perimeter, pad construction, contact functions, supply and mode settings.

### Seller gallery

- The selected pack image shows a panel of red boards; the gallery shows an individual HW-763 board with circular TOUCH area, A/B pads and three connection holes.
- Gallery dimension illustration labels 11 x 14 x 1 mm for an individual board.
- The product title identifies TTP223 single-channel capacitive touch; generic specification fields include unrelated diode parameters.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
