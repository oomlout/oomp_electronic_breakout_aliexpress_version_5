<!-- oomp:readme:start -->
# MAX7219 four-module red LED matrix, blue PCB · AI notes

Part ID `electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/34429a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress) · BIP39 **crowd below marble zoo** · MD5-6 `34429A`

[Exact item](https://www.aliexpress.com/item/1005009517965382.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 128 × 32 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/led_matrix/max7219/four_module/red_led/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress`.

## Evidence and checks

Selected MAX7219 4 in 1-Red option shows four matrix tiles on a long blue PCB and separate five-wire cable.

**Rear** · https://createlabz.store/cdn/shop/products/71Bd8AXgXLS._SL1500_1600x.jpg?v=1631005475

**Comparison front** · https://createlabz.store/cdn/shop/products/71FoqISFFhS._SL1500_1600x.jpg?v=1631005475

**Scale** · Assume assembly L and W approximate bare PCB. Use 128 by 32 rather than square seller claim. Rear spans about 10.2 mm across four intervals, socket extremes &#91;605,495&#93; &#91;706,495&#93; about 17.8 across seven. Compare 10.16 and 17.78 at candidate pitch. Round bores about 17 to 18 pixels across for roughly 3 to 3.2 mm. Use 3 mm from earlier comparison. Treat small white dots as artwork pending verification. Assume square corners and 1.6 mm. Unknown material, drill finish, revision tolerances and individual socket overhang.

**Primary check** · Use primary panel 5 at 1024 square. Crop at &#91;428,450&#93; and enlarge twice. LED side with input right. Input tile bore centres &#91;380,188&#93; &#91;674,325&#93; &#91;506,504&#93; &#91;206,352&#93;. Register to full rear &#91;582,484&#93; &#91;730,484&#93; &#91;729,371&#93; &#91;582,371&#93; using the 128 by 32 projection with Y reversed for this comparison. Adjacent bores &#91;315,161&#93; &#91;141,319&#93; map to &#91;93.21,6.25&#93; &#91;93.29,26.24&#93;. Rear observations &#91;548,484&#93; and &#91;548,371&#93; give &#91;93.09,5.96&#93; &#91;93.26,26.24&#93;. Both within 0.32 mm. Allow 0.65 mm for about three enlarged pixels on primary and two on rear. Input edge corners &#91;746,288&#93; &#91;486,575&#93; resolve to &#91;127.45,-0.02&#93; &#91;127.85,32.03&#93;. Independent paired row endpoints near &#91;320,211&#93; &#91;233,303&#93; &#91;290,200&#93; &#91;206,287&#93; within about 1 mm. Do not use raised header tips. For the actual model rotate primary 180 degrees and reflect rear X once. The check_mm is the second adjacent bore in rear image coordinates.

**Contacts** · Read all eight columns independently. Centre each group from solder sites with nominal 2.54 mm spacing within each column only. Inter-tile marks at J2, J3 and J4 appear filled. J5 to J7 look open. They may be bridged. Preserve them separately. Do not infer continuity. Tile sockets are internal assembly interfaces.

**Clearance** · Illustrative tiles centred over four socket banks. Leave end access for the lead. Check tile lift, input edge margin, socket height and access to the mounting holes beneath removable displays.

LED face up with input left. Millimetres right and down from upper left. Bores right and up from centre.

### Connector study · 2026-12-27 · MAX7219 4 in 1-Red

- KaiHang Electron Store, item 1005009517965382. Changed from 1 bit-Red and read back the four-tile option.
- Gallery 1 mixed comparison, 2 and 8 selected kit, 3 fitted angled pins and loose strip, 4 tiled face, 5 and 6 removed tile, 7 single variant excluded.
- Panels 1 to 5 repeat the kit, five pins, assembled and removed tile views. Panel 4 resolves the DIN sequence. Earlier gallery numbering differs.
- Seller specifies 1 in supply field and 5 V in description. Describes left input without orientation. Square dimensions and 64 screw holes are inconsistent with four inline tiles.

Verify supply, board perimeter, output and intermediate lands, hole count, diameters, post pitch and tile height on the selected board.

### Physical checks

- Measure PCB outline, mounting centres, tile height and end connector overhangs.
- Confirm physical input and output connector orientations, pitch, pin order and component markings.
- Verify supply range and which headers are supplied fitted or loose.

Left to right by column and top to bottom in each column. LED side. Input at left. Read each column downward. Input then three pairs of link rows then output. Rear reflected once. Adjacent labels do not prove continuity.

LED side with input on left. Output on right. Five-position strips on 2.54 mm pitch are candidates only. No specific terminal fit assigned. Check continuity across joins, driver suffix, supply, loading and fitted headers.

### Seller gallery

- Gallery shows four 8-by-8 tiles, blue PCB, end connector and a tile removed to expose a driver and sockets.
- Seller description claims 5 V operation and input and output interfaces for cascading.
- Seller images show a five-wire cable and loose header; installed state needs confirmation.

### Discrepancies

- Seller description gives 12.8 by 12.8 cm, inconsistent with the long four-tile photograph; dimensions left unset.
- Generic specification gives supply voltage 1, while the seller description says 5 V; verify on hardware.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
