<!-- oomp:readme:start -->
# MAX485 TTL to RS485 module · AI notes

Part ID `electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/ec7ea4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress) · BIP39 **unaware vivid account lunar** · MD5-6 `EC7EA4`

[Exact item](https://www.aliexpress.com/item/1005008258254062.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 44 × 14 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/rs485/transceiver/max485/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress`.

## Evidence and checks

Seller gallery shows a blue narrow PCB with an eight-pin device, two-position green screw terminal and header pads; title identifies MAX485.

**Note** · Seller gallery labels outline 44 x 14 mm; assume it is the bare PCB. Thickness 1.6 mm and square corners assumed. No mounting bores visible.

**Estimate** · Seller description diagram shows board x 147..733 and y 172..360 pixels, with RO/RE/DE/DI centres x168 y214,248,282,315 and VCC/B/A/GND centres x711 at the same y. Two terminal contacts x612 y233 and 300. Separate axis scales 44/586 and 14/188 mm/px give row x about 1.6 and 42.4, first y about 3.1 and terminal x about 34.9, first y about 4.5. Header pitch assumed 2.54 mm. Seller claims 5.08 mm terminal pitch; 5 mm footprint is a provisional close candidate, not a measurement.

**Limits** · Diagram proportions, all centre coordinates, assumed board outline and thickness, terminal pitch and footprint, wire entry and height require checking on a physical sample.

Component side up, RO row at left and terminal at right. Connector and body coordinates from upper left, +Y down, mm.

### Connector study · 2026-12-23 · Single item; no option selector shown

- Gallery 1 marks 44 x 14 mm; galleries 2 to 4 show the blue board and green two-screw block; gallery 5 shows both faces with two four-pin rows and two terminal solder joints.
- Expanded seller description contains an illustrated component-face diagram: with RO row on left the left row reads RO RE DE DI top to bottom and right row reads VCC B A GND. Terminal positions are shown but terminal to header continuity is not established.
- Seller claims 5 V supply and 5.08 mm terminal pitch and describes RE and DE control. The gallery does not establish exact fitted component part numbers or ratings.

Check outline and contact centres, actual 5 versus 5.08 mm terminal pitch, terminal-to-header wiring, all fitted components and safe operating conditions.

### Physical checks

- Verify board outline, pad centres, connector pitch and terminal and header labels on the actual module.
- Confirm fitted IC, termination and direction-control wiring before detailed modelling.

Rows top to bottom; local pad 1 assigned top position for all rows. Actual pad-1 markings not verified. Component face up, RO row left, terminal towards right. Left RO RE DE DI; terminal T1 T2; right VCC B A GND, all top to bottom. Estimated from seller diagram. Header pitch assumed 2.54 mm. Terminal candidate 5 mm, seller claims 5.08 mm.

Component side up; RO row at left and terminal towards right. Terminal positions named independently because continuity to A and B is not tested. The local 2.54 mm four-pin header is a pitch candidate. Local 5 mm two-pole screw terminal footprint approximates the seller-claimed 5.08 mm pitch; a 5.08 mm local entry is a pluggable socket without KiCad files and is not a physical match. Both candidate bodies omitted. Verify footprint pitch, geometry, fitting, terminal signal mapping, exact MAX485 device and board electrical limits.

### Seller gallery

- Gallery shows a narrow blue board, green two-position screw terminal and header pads; the listing title identifies MAX485 and RS485.
- The seller description claims 5 V supply and a two-pole terminal with 5.08 mm pitch; the gallery marks a 44 x 14 mm outline.
- Seller describes separate RE and DE direction controls; exact labels and electrical behaviour need confirmation on the supplied unit.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
