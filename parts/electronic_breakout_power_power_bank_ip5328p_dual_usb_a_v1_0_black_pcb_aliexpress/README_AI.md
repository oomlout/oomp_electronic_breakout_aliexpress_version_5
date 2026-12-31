<!-- oomp:readme:start -->
# IP5328P V1.0 dual USB power bank board · AI notes

Part ID `electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/06b1d4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress) · BIP39 **allow modify brush rocket** · MD5-6 `06B1D4`

[Exact item](https://www.aliexpress.com/item/1005012847614138.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 65 × 32.5 mm

[Taxonomy record](../../navigation/electronic/breakout/power/power_bank/ip5328p/dual_usb_a/v1_0/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_power_bank_ip5328p_dual_usb_a_v1_0_black_pcb_aliexpress`.

## Evidence and checks

Only listing photo. IP5328P_V1.0 silkscreen matches model and title. Four sockets, four mounting holes and 2R2 inductor distinguish from N111 IP5306 without USB sockets.

Matching BAT-C-IP5328P dimensions interpreted as bare envelope. G1 virtual corners from straight edge segments. H1 inner span projects to 3.26 mm vs 3 nominal, within 0.50 mm endpoint budget. Edge and land readings about 2 px, plus perspective and revision uncertainty. Round corners estimated from bores. Side switch and micro port may hide shallow relief. Retain full bounding edge for clearance. Thickness 1.6 mm and corner radius 2.5 mm are study assumptions. Verify on sample.

Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.

### Connector study · 2026-12-31 · Single pictured IP5328P dual USB module

- Connector Assemble Store, single board. G1 shows IP5328P_V1.0, 2R2, NTC, B+ and B-, indicator bank, four ports, switch and four bores. Live G1 and D1 match saved IDs. D1 is shipping only, specification confirms IP5328P DC.
- The two-page linked manual is general component guidance. No drawing or port assignments. No reverse shown. NTC region partly hidden by choke.

### Physical checks

- Check controller top code, connector functions, negotiation and battery protection evidence. Obtain rear view, PCB dimensions, hole centres, pad sizes and socket extents.

Local positions in physical order. USB-A pair down, LEDs left, component face. B+ then B- across upper edge. USB-A pair down, LEDs left, component face.

USB-A pair down, LEDs left, component face. OOMP USB-A and Micro receptacles have multiple tab layouts. Hidden joints and exact controller package prevent footprint assignment. Verify polarity, protection and hidden pads. Land locations only.

### Seller gallery

- Gallery 1 with USB-A sockets toward viewer shows B+ rear left and B- rear right, NTC near inductor, four percentage indicators along left, small switch and micro USB style socket along right.
- Seller claims 3.7 V input and 5/9/12 V fast charging. No supporting port allocation supplied.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
