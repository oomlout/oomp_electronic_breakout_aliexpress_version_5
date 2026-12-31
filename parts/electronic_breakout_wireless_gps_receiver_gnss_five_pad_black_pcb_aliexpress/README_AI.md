<!-- oomp:readme:start -->
# Five-pad GPS and BDS carrier with antenna socket · AI notes

Part ID `electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/8e0ae8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress) · BIP39 **mix firm amazing snow** · MD5-6 `8E0AE8`

[Exact item](https://www.aliexpress.com/item/1005012373253106.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.7 × 13.1 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/gps/receiver/gnss_five_pad/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress`.

## Evidence and checks

Suzpng Limited Store standalone G3 and seller D1 show a five-position strip opposite an RF socket and eight-lead package. Distinct from BN-220 and four-position GY-NEO6MV2. Seller refers to ATGM336H both as a replacement target and in module prose.

Seller D1 arrows and artwork. Pitch 2.54. Five contact span about 244 px on 318 px edge. Corner radius roughly 1 mm at right, use common 0.6 approximation. Thickness assumed 1.6. No tolerance.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · standalone module

- Suzpng Limited Store standalone module. G3 S4487ec958cf24fb square upper pad beside LED with metal backup and coax above, eight-lead part below coax. D1 layout agrees in outline and row, tiny passives differ. D2 lower diagram provides proposed sequence only. Square could be either end of sequence.
- G3 960 square corners near 267,457 501,307 661,470 426,622 give rough five-pad span 10.7 mm. Prefer explicit D1 dimensions and pitch. Receiver side unseen. Do not assume particular chipset, battery or memory.

### Physical checks

- Confirm receiver, supply, actual pad order and GPS antenna connector on sample.

Local positions in physical order. Backup above, five pads left, antenna socket upper right. Down from square using D2 list as hypothesis. Backup above, five pads left, antenna socket upper right.

Backup above, five pads left, antenna socket upper right. RF socket centre about 13.4,3 from D1 and G3. Antenna feed centre and shield return likely. Verify type, bias, mating clearance and hidden joints. D2 order assumed. Verify orientation and levels before wiring.

### Seller gallery

- G3 S4487ec958cf24fb is tied to standalone module. D1 Sd6954aaa46a0 shows five pads at 2.54 mm and 15.7 x 13.1 outline. D2 S53032829ab05 gives UART and PPS.

### Discrepancies

- Title says replacement. Description names ATGM336H-5N and AT6558. No shield marking or model guaranteed. D1 has similar layout with small component differences. Generic WIFI field ignored.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
