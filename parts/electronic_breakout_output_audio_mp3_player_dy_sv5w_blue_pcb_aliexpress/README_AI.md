<!-- oomp:readme:start -->
# DY-SV5W voice playback module · AI notes

Part ID `electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/88f6dc](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress) · BIP39 **material report aspect special** · MD5-6 `88F6DC`

[Exact item](https://www.aliexpress.com/item/1005012936718530.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 40 × 40 mm

[Taxonomy record](../../navigation/electronic/breakout/output/audio/mp3_player/dy_sv5w/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress`.

## Evidence and checks

Hapyday Store single module. G1 shows DY1703A and SV5W, with red DIP bank beside the card slot. Distinct from the small black DFPlayer Mini.

Seller size 40 x 40 x 9 mm without delineated PCB edges or tolerance. G1 nearly square. Three visible bores, slot covers fourth corner. G1 rotated 180, crop x238 y222 width390 height390, inspected at 3x with first corner lower left then clockwise. Rotate crop clockwise for study. Raw 357 px square estimated as 40 mm after comparing nine header intervals about 23.2 vs nominal 22.86. Three bores around 86 px at 3x. R2 estimate, thickness assumed 1.6.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- Hapyday Store. G1 S2bbd3cbec30 SV5W and DY1703A, G5 S03c303979cc G6 S848ca0b4a57 for contacts under overprint. All gallery IDs match. Expanded DY-SV5W text 40 x 40 x 9, DC 5V, UART 9600, IO and one-line. Five external description photos not used as separate evidence.
- G1 rotated 90 counterclockwise so card at lower left and Micro USB right. Three holes, jack near speaker, no reverse. Estimate visible tail count and attachment points, check hidden joints. Speaker polarity not marked clearly.

### Physical checks

- Check bare dimensions, row pitch, speaker polarity, underside labels, switch mapping, socket clearances and amplifier marking.

Local positions in physical order. USB right, card bottom left, supply at top right. Top edge from left. Speaker left to right. Card across then USB down. USB right, card bottom left, supply at top right.

USB right, card bottom left, supply at top right. Socket contacts indexed by joint only. DIP part body shown, internal routing unknown. CON1-3 correspond to switch numbers. Confirm speaker polarity, pads under jack, card switch and USB roles.

### Seller gallery

- G5 and G6 show three corner bores and a 12-position edge row divided into supply pair and ten pads. Separate Speaker pair near the jack.
- G1 shows CON1 through CON3, H and L. Seller describes UART, IO triggers and single-wire operation. No reverse photo.

### Discrepancies

- Seller specification categorises this as hand tool parts, inconsistent with gallery and detailed playback description. Overall size 40 x 40 x 9 mm may include protruding parts.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
