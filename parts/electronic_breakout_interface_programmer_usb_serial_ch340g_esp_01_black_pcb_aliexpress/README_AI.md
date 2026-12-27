<!-- oomp:readme:start -->
# CH340G USB programmer adapter for ESP-01 · AI notes

Part ID `electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/96511b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress) · BIP39 **north match sense afraid** · MD5-6 `96511B`

[Exact item](https://www.aliexpress.com/item/1005006939440457.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 32.66 × 16.18 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/programmer/usb_serial/ch340g/esp_01/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_programmer_usb_serial_ch340g_esp_01_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies CH340G ESP-01 programmer; selected option shows black USB-A adapter with yellow 2 by 4 socket, without the ESP module.

**Method** · Panel 1 identifies the socket and its pitch in the selected adapter. Use gallery 3 through joints at the laminate, not tips or yellow rim. Map plane.px in order to unit corners &#91;0,0&#93; &#91;1,0&#93; &#91;1,1&#93; &#91;0,1&#93; via photo_measure.plane_projector. With rear X still unreflected, differences J1 minus J2 at levels 2 and 3 are 0.077950 and 0.077592 of board length. Divide 2.54 by their mean for 32.66 mm. J2.4 minus J2.1 is 0.470928 of board height. Divide 7.62 by that fraction for 16.18. These are inferred controls, no measured outline. Hold out both J1 endpoints. Their distance is 7.79 vs 7.62 mm, within a 0.55 mm allowance for two 3 px solder readings at about 12 px/mm. Row separation at these ends projects to about 2.71 and 2.57 mm.

**Uncertainty** · Display precision preserves the projection. Reading bound about 1.04 mm excludes scale error. Sensitivity check with numpy default_rng(69), 2000 draws of independent uniform +/-3 px per axis on corners then eight joints in order. Refit as above each draw. 5th to 95th percentiles 30.05 to 35.79 by 15.44 to 16.97 mm. Illustrative, not tolerance or confidence interval. Assume square corners and 1.6 mm stock. Material and tolerances unknown. J1.1 margin 1.01 within reading error.

**Usb** · Rear four joint gaps 2.35, 2.13 and 2.41, span about 6.89 mm. Dark pair J7 J8 about 4.44 apart may be locators. End features J9 J10 are shield solder, projected separation 11.56. Foil obscured by solder, solder mask and watermark. None identified as a free mounting bore. Keep J3 to J10 separate. No mating-number inference. Lip &#91;64,517&#93; to &#91;147,637&#93; projects about 11.2 wide and 14.7 out from PCB. Different Z from rear, envelope only. Compare nominal total 47.36 with 48.7 mm lead. Verify insertion space.

**Socket** · Rear nearest edge row J1 at X 1.01 to 1.19, inner J2 at 3.72 to 3.76 after reflection. J2.4 has the square land. Use common grid X 1.18 and 3.72, Y 4.22 through 11.84. No marked pin one verified. Dark features under USB cannot be identified as accessible contacts.

Component side rotated with socket left, HW-305 at upper left and USB right. Millimetres right and down from top left. Mirror rear X once.

### Connector study · 2026-12-27 · USB TO ESP8266

Realpoy Module Wholesale Store 1005006939440457. Selected USB TO ESP8266. Eleven gallery positions. 1 family, 2 and 7 adapter only, 3 rear, 4 to 6 and 9 and 11 radio modules, 8 and 10 kits. Black HW-305, yellow upright socket, USB-A plug, CH340G marking appears consistent, can marked 1000 6.3V VT. Three expanded seller panels. Panel 1 explicitly specifies 2x4P 2.54 mm female header and refers to manual GPIO0 control, jumper not supplied. No switch or dedicated jumper visibly confirmed. Panels 2 and 3 describe removable ESP-01 and ESP-01S. Their size and gallery 6 pin table cannot establish the adapter dimensions or nets. Generic Specifications combine modules. Two-page PDF gives no specific model.

Seller socket pitch, short baseline and oblique image. Length may vary by several mm. All sixteen positions are drawing-only. Verify socket and USB wiring by continuity, boot control, UART voltage, actual connector type, board size, clearances and revision on sample.

### Physical checks

- Establish the 2-by-4 socket pin map by continuity measurements and support fitted dual-row sockets in the study generator.
- Verify boot-mode method, serial chip marking, board dimensions and component clearance.

Outer then inner socket columns top down. USB features top down by type. Socket left, plug right. Rear joints through front. A and B socket columns. U tails, L possible locators and T tabs. Rear centres projected through front. No mating pin numbers.

Socket left receives module from above. USB plug points right. No OOMP eight-pin 2 x 4 socket with two 2.54 mm rows from local machine-solder grid search. Single male rows cannot represent one female housing. Local USB-A examples lack usable footprints or matching plug evidence. Preserve both four-tail socket banks and each USB feature. Contact-to-signal mapping, boot circuitry, UART levels, USB plug variant and solder tabs.

### Seller gallery

- Socket is at the end opposite the USB-A plug; a large electrolytic capacitor is mounted near the socket.
- No boot-mode switch is visible in the selected image; confirm underside and GPIO0 wiring.
- Adapter-only selected image shows fitted yellow 2-by-4 socket and USB-A plug; physical socket signal map and dimensions are not established by the listing.

### Discrepancies

- Listing advertises GPIO0 programming but does not visibly establish a boot-mode switch or its wiring.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
