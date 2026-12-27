<!-- oomp:readme:start -->
# HC-05 Bluetooth serial carrier, blue PCB · AI notes

Part ID `electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/17936b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress) · BIP39 **bleak opera shrug strategy** · MD5-6 `17936B`

[Exact item](https://www.aliexpress.com/item/1005006153672271.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 37.1 × 15.2 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/wireless/bluetooth/serial/hc_05/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress`.

## Evidence and checks

Selected HC-05 option image shows a six-pin blue carrier, push button and green radio board with printed antenna.

**Scale** · March lower rear. Left and right edges near x120 and 368, top and bottom near y215 and 316.5 px. Three px allowance covers soft edges and small perspective. Assuming 2.54 mm on the bent header, 12.7 mm over 85 px gives 0.1494 mm/px. Estimated 37.05 by 15.17 mm. Use 37.1 by 15.2 mm. Reading allowances 3.78 by 2.12 mm exclude pitch uncertainty. A 2 mm grid scales all lengths by 2/2.54. The seller quotes 35.7 by 15.2 mm beside sleeve details without identifying endpoints. This is broadly plausible but cannot calibrate the bare board. Panel 1 describes a 27 by 13 by 2 mm module. Exclude from carrier geometry. Square corners estimated. 1.6 mm thickness for display. Material and tolerances unknown.

**Registration** · Antenna left on raw rear. Reflect horizontally once to show the radio face with antenna right and pins left. Printed EN is next to the button end. J1 spans 16.5, 17, 17.5, 17 and 17 px intervals. Set a regular study row around the observed joints. Error exceeds the left, top and bottom edge margins. No separate mounting holes identified. Do not infer drill or copper dimensions.

**Connectors** · Six bent pins extend about 6 mm beyond the carrier from the March front view (roughly 42 px versus a 248 px board). Check actual projection, button access, plug insertion, heat shrink, module height and antenna keepout on the selected sample.

Radio face. Millimetres from top left, positive right and down.

### Connector study · 2026-12-27 · HC-05

- KaiHang Electron Store item 1005006153672271. Changed HC-06 to HC-05 and verified the selection throughout.
- Gallery 1 compares both. Gallery 2 to 6 show four populated pins including ZS-040 underside in 5. Gallery 7 shows six posts, switch, blue carrier and green radio with yellow marking.
- Expanded specs list a module. Description lists KEY, 3.3 V interface, 3.6 to 6 V input and 35.7 by 15.2 mm without bare endpoints. Title mentions RS232.
- Nine description images. Panel 1 module specs, 2 operating data, 3 BT04-E05 and E06 radio circuits, 4 to 6 commands, 7 to 9 four-pin photos. No six-pin dimension drawing.
- Two dated HC-05 review pairs show six rear joints and EN silk. Supersedes the earlier missing-view block for provisional study only.

Check actual pitch, sleeve and button clearance, pin functions, module revision and all ratings.

### Physical checks

- Measure carrier PCB, radio-module height, button clearance, header pitch and antenna keepout.
- Verify six-pin physical order, button function and actual logic and supply voltage limits.
- Confirm module identity and firmware behavior on the selected board.

From STATE at the top down to EN by the button. Radio side. Antenna right, button at lower left. Single six-way row on the left. Rear joints reflected into radio view. Pins project left.

Radio face with antenna to the right, pins at left and button by EN. OOMP right-angle short and long six-pin headers have six pads on a 2.54 mm grid. Upright alternatives conflict with the projecting leads. Pin length, spacing, bend offsets, plastic body, drill and copper are unverified. No accepted connector. Verify device, firmware, supply and UART levels before wiring. Seller KEY naming conflicts with physical EN silk. Check connection to switch, mode input and STATE.

### Seller gallery

- Selected option image shows six-pin header, small push button, blue carrier and green radio module with printed antenna.
- Another gallery image shows a four-pin variant; it must not be substituted for the selected six-pin option.
- Seller description identifies VCC, GND, TXD, RXD, KEY and STATE and claims 3.6 to 6 V board input with 3.3 V interface.
- Seller claims overall size 35.7 by 15.2 mm, but packaging and board boundaries are unclear; verify dimensions physically.

### Discrepancies

- Listing title mentions RS232 while seller description describes 3.3 V logic and excludes an RS232 interface; confirm actual electrical interface.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
