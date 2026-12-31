<!-- oomp:readme:start -->
# ESP-01 breadboard adapter · AI notes

Part ID `electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/9d1cdf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress) · BIP39 **other tragic where inflict** · MD5-6 `9D1CDF`

[Exact item](https://www.aliexpress.com/item/1005012705859822.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.4 × 18.9 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/expansion/breadboard_adapter/esp_01/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_expansion_breadboard_adapter_esp_01_black_pcb_aliexpress`.

## Evidence and checks

esp-01 Adapter loads G7 showing black ESP01 Breakout, yellow two-by-four socket and two loose four-pin strips. No USB bridge as on the CH340G programmer, and no radio included per description 6. Separate from N176.

Gallery 4 and description 8 show 18.9 × 15.4 mm arrows at PCB edges. Rotated clockwise into G7 orientation with yellow socket below. Tolerance unspecified. G7 rear 426 x 514 px. Strip spans 218 and 215 px support nominal 2.54 mm, separation about 13 mm vs expected 12.7. Socket pitch about 2.6. Use nominal pitch and estimated centres. Sharp corners and 1.6 mm thickness assumed. Raised housing appears past edge due to parallax.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · esp-01 Adapter

- Great BOBOT Store selected esp-01 Adapter G7 S81b753dce3c. All 14 description images and generic manual match. G4 Saff1c72a395 dimensions, G7 shows ESP01 Breakout rear, front labels and loose straight strips. D9 Se5d2cc78372 disc 104. DIP spec gives no usable supply rating.
- Socket names inferred conditionally from N176 module mating pattern with antenna toward free board edge. Check insertion and continuity independently.

### Physical checks

- Confirm physical socket numbering, contact mapping and pitch, header spacing, drill sizes, board thickness and socket overhang.

Local positions in physical order. Yellow socket at bottom. Loose strips assumed installed toward rear. J1 left and J2 right down, J3 and J4 across socket. Yellow socket at bottom. Loose strips assumed installed toward rear.

Yellow socket at bottom. Loose strips assumed installed toward rear. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_4_pin candidate only. No socket footprint assigned. Check module direction, socket nets, supply and strip separation.

### Seller gallery

- G7 front and rear show the eight labelled plated holes and socket joints. G4 gives the adapter size. Description 9 shows a disc marked 104 by the yellow socket.
- G3 dimensions apply to the separate radio only. Description 6 lists an adapter and two male four-contact strips.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
