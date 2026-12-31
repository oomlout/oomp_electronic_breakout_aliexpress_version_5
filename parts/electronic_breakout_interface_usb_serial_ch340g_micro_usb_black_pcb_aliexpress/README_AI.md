<!-- oomp:readme:start -->
# CH340G Micro USB serial adapter · AI notes

Part ID `electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/3af45d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress) · BIP39 **depend pepper idea logic** · MD5-6 `3AF45D`

[Exact item](https://www.aliexpress.com/item/1005012641462096.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23 × 17.5 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/usb_serial/ch340g/micro_usb/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_usb_serial_ch340g_micro_usb_black_pcb_aliexpress`.

## Evidence and checks

Single option. Gallery 1 CH340G IC and Micro USB, gallery 2 CH340 WEMOS.CC reverse with six-way socket. No ESP-01 socket, distinct from CH340G programmer and FT232RL/CP2102 adapters.

Gallery 4 seller nominal 23 x 17.5 mm with USB left; socket first contact approximately x 21.7 y 2.4 mm, assumed 2.54 mm pitch, based on six-way header and image proportions. Thickness and corners illustrative. Verify connector overhang, cutout, contact offsets and actual pitch.

Component face, Micro USB left and six-contact socket right; X right Y down from upper left.

### Connector study · 2026-12-29 · CH340G Micro USB adapter, sole pictured board

JIE XIN single pictured black CH340G Micro USB adapter. Front marks DTR RX TX VCC R/C GND beside six-position socket; rear WEMOS.CC and supply selection. Seller description also contains different HW-694 revision.

### Physical checks

- Confirm fitted socket pitch, USB cutout, connector overhangs, default links, VCC selection versus UART levels and regulator identity.

Socket top to bottom. Component face, Micro USB left, socket right. DTR RX TX VCC R/C GND. Socket contact markers; hidden USB pins not modelled.

WEMOS.CC rear and CH340G front identify selected carrier; HW-694 shown in description is a different revision. VCC selection, default R/C link, output logic voltage, socket and USB dimensions, regulator marking and current limits require confirmation.

### Seller gallery

- Gallery 4 shows two indicators, metal crystal, R/C link and compact regulator. Gallery 2 has 5V and 3V3 solder selection. No mounting holes evident.

### Discrepancies

- Description panel 1 photos show HW-694 instead of WEMOS.CC. Do not transfer link defaults, socket details or geometry between revisions.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
