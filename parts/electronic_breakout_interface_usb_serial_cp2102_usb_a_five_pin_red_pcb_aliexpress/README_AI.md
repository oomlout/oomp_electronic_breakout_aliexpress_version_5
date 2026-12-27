<!-- oomp:readme:start -->
# CP2102 five-pin USB serial adapter · AI notes

Part ID `electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a87f4f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress) · BIP39 **position whip try vacant** · MD5-6 `A87F4F`

[Exact item](https://www.aliexpress.com/item/1005008880984585.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.6 × 26.5 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/usb_serial/cp2102/usb_a/five_pin/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_usb_serial_cp2102_usb_a_five_pin_red_pcb_aliexpress`.

## Evidence and checks

Seller selected CP2102 Red option distinguishes CP9102 and black variants; image shows red PCB with USB-A plug and five-pin header.

**Seller** · Seller description specifically lists red CP2102 5PIN PCB 26.5 x 15.6 mm; other generic sections mention 31 x 18 mm and overall 45 x 14 x 8 mm. Treat 26.5 x 15.6 as provisional PCB dimensions.

**Estimate** · Photograph shows five fitted pins at board end. Header row center at &#91;7.8,25.0&#93; and 2.54 mm pitch assumed; USB-A plug extends beyond opposite edge and is a rough clearance envelope.

**Limits** · Measure PCB outline, pin pitch, row center and copper, USB plug location, projection and actual pin order. Thickness 1.6 mm and square corners assumed.

Component face up, USB-A plug at top, UART header bottom; positions from upper left, +X right and +Y down, mm.

### Connector study · 2026-12-23 · CP2102 Red

- Selected red option shows USB-A male plug and five fitted header pins. Enlarged image labels 3V3 TXD RXD GND +5V along the end, which rotate to +5V GND RXD TXD 3V3 left-to-right when USB is at top.
- Seller lists red PCB 26.5 x 15.6 mm and 3.3 V and 5 V outputs; description mixes unrelated serial interfaces and other dimensions.
- USB-A mating internals and serial logic levels are not established by these views.

Check actual chip, connector pitch, copper clearances, USB shell envelope, physical order and logic/output voltage behavior.

### Physical checks

- Verify chip identity, pin order, logic voltage, header pitch and overall dimensions against a physical sample.

5V GND RXD TXD 3V3 left to right based on rotated selected image. Component face up, USB-A plug top, header bottom. 5V GND RXD TXD 3V3 Seller 15.6 x 26.5 mm red PCB claim; row position photo-estimated, 2.54 mm pitch assumed.

Component face up, USB-A plug top, five-pin header bottom. Local five-pin 2.54 mm header is a candidate; pads-only due to pictured bent projecting tails. USB-A body is an unmatched rough envelope; internal USB pin assignments omitted. Actual device identity, logic voltage, USB mating geometry and current limits need specimen verification.

### Seller gallery

- USB-A male plug and five-pin row distinguish it from rank 035 USB-C FT232RL adapter.
- Reverse photo is marked CP2102 module; chip marking and pin labels need closer inspection.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
