<!-- oomp:readme:start -->
# RX470C-V01 433 MHz ASK receiver, green PCB · AI notes

Part ID `electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/efc9b5](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress) · BIP39 **used ethics improve cable** · MD5-6 `EFC9B5`

[Exact item](https://www.aliexpress.com/item/1005007239689710.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 30 × 9.5 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/rf_receiver/ask/433mhz/rx470c_v01/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress`.

## Evidence and checks

Seller gallery shows the long green receiver board with RX470C-V01 marking, four header pins and antenna pads.

**Note** · Gallery 3 claims receiver outline 30 x 9.5 mm; treat as provisional PCB size. Thickness 1.6 mm and square corners assumed. No mounting holes evident.

**Estimate** · Gallery 4 front photo spans approximately x224..480 and y190..267 pixels. Separate axis scales 30/256 and 9.5/77 mm per pixel give antenna contact centres about &#91;1.1,8.3&#93; and &#91;2.9,8.3&#93;, host first centre about &#91;21.3,8.3&#93;. Use candidate header 2.54 mm pitch; front photo positions approach the right and lower board edges. Contact extents are illustrative only.

**Limits** · Measure bare outline, host pad centres, copper and drills, antenna contacts and crystal height on selected receiver; antenna spring and mating path are omitted.

**Recovery estimate** · From gallery 4 component image, approximately 67 pixels spans three host intervals on a roughly 258-pixel, seller-stated 30 mm board; pitch estimate 67/258*30/3 = 2.60 mm, subject to low-resolution image and board-edge uncertainty. Do not treat as measured pitch.

Receiver component side up, antenna contacts at left, four-pin host row at lower right. Coordinates from upper left, +Y down, mm.

### Connector study · 2026-12-23 · Color: 1 set

- Gallery 1, 2 and 6 show the long receiver, separate small transmitter and two loose springs. Gallery 3 labels receiver 30 x 9.5 mm.
- Gallery 4 shows both receiver faces. On component face with host row at lower right, seller numbers the two left contacts 1 ANT and 2 GND, and host pins 3 VIN, 4 DO, 5 DO, 6 GND left to right. The six-entry table refers to all six contacts, not six fitted host pins.
- The rear picture marks ANT at the left pair after mirroring; host markings read GND, DATA, DATA, VCC before mirroring. Description claims 433.92 MHz, ASK/OOK and 2.2 to 5 V; actual limits and continuity are untested.
- Listing-linked one-page PDF is a generic notice and supplies no board geometry.
- Geometry recovery: exact 1 set listing gallery 4 again distinguishes long RX470C-V01 receiver from transmitter. The receiver image numbers ANT, GND, VIN, DO, DO, GND; two DO contacts remain separate. Its fitted four-pin row is visible, but solder land size and drills remain unknown.

Verify both antenna contacts, host row pitch and edge distances, actual solder construction, internal continuity of duplicate labels and the claimed supply range.

### Physical checks

- Measure PCB, header pitch, component heights, antenna-pad location and antenna clearance.
- Confirm receiver signal pin order, duplicate data or ground pads and supply limits against the exact PCB.
- Confirm whether the loose antenna is supplied and which antenna belongs to the receiver.

Host local pad 1 at left VCC. Antenna contacts assigned individual references; seller numbering differs. Receiver component face up, antenna contacts left and header at lower right. Antenna ANT then GNDA; host VCC D1 D2 GND from left to right. All centres estimated from seller photo; host pitch approximately 2.60 mm from image scaling, unverified.

Component face, long edge horizontal, antenna contacts left, four-pin row lower right. Identically labelled signals are independent until continuity is tested. Four-pin OOMP header is an alternative candidate only; its footprint at photo-estimated centres failed 0.35 mm versus required 0.50 mm edge clearance. Actual copper and drills remain unknown. Both antenna contacts and four host positions are drawing-only. Physical pin centres, edge clearance, spring fit, contact construction, output equivalence, part markings and supply limits.

### Seller gallery

- Long green receiver board is shown with four header pins and separate antenna pads; kit also contains a distinct transmitter and two loose spring antennas.
- Seller diagram labels the receiver 30 by 9.5 mm; dimensions require physical verification.
- Seller claims 433.92 MHz and ASK/OOK operation; verify electrical limits for the actual board.

### Discrepancies

- Seller receiver pin-function table lists six numbered functions while the illustrated receiver has four fitted pins and separate antenna pads; confirm mapping physically.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
