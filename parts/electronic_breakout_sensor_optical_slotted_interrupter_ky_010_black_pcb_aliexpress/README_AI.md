<!-- oomp:readme:start -->
# KY-010 slotted optical interrupter · AI notes

Part ID `electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/64aac0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress) · BIP39 **gorilla figure collect mercy** · MD5-6 `64AAC0`

[Exact item](https://www.aliexpress.com/item/1005012350597018.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18.9 × 15.5 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/optical/slotted_interrupter/ky_010/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_optical_slotted_interrupter_ky_010_black_pcb_aliexpress`.

## Evidence and checks

1PCS. KY-010 in heading and specifications, galleries 5 and 6 show the same three-pin fork layout and two end holes. Distinct from reflective sensors and KY-040.

**Basis** · Gallery 6 nearly square-on rear image has roughly 30 pixels per assumed 2.54 mm pin pitch and PCB spans about 223 x 183 pixels, giving approximately 18.9 x 15.5 mm. Holes about x 2.2, y 2.6 and 12.9 mm; bore about 2.5 mm. Front and rear have pins right, so rear top/bottom labels are reversed when projected to front.

**Uncertainty** · Pitch, photo scaling, hole size and offset, slot geometry, component height and board thickness provisional; measure sample.

Component face, pins right and fork left. Contacts X right Y down from upper-left; holes X right Y up from centre.

### Connector study · 2026-12-30 · 1PCS

1PCS selected. Gallery 5 front and 6 rear show three-pin right-angle header, optical fork and two mounting holes on opposite edge. Rear marks − and S on opposite contacts, centre unmarked.

### Physical checks

- Verify centre pin, logic polarity and optical package. Determine slot axis, gap and height, board dimensions, hole geometry and pin offsets.

Header top to bottom, rear labels projected to front. Component face with header right, two holes left. S, unmarked, −. Approximate contact centres; right-angle pins omitted.

Centre contact is unmarked; supply, output polarity and sensor package require independent verification.

### Seller gallery

- Seller specifies 3.3 to 5 V DC. Its example treats high as interrupted.
- Gallery 6 underside R2 reads 331, R1 reads 103, with S and minus at opposite ends of header.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
