<!-- oomp:readme:start -->
# MAX3485 RS485 V2.05 transceiver · AI notes

Part ID `electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/1b32eb](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress) · BIP39 **brass nuclear start proof** · MD5-6 `1B32EB`

[Exact item](https://www.aliexpress.com/item/1005013023575574.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 19.0 × 13.5 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/rs485/transceiver/max3485/v2_05/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_rs485_transceiver_max3485_v2_05_blue_pcb_aliexpress`.

## Evidence and checks

1pcs selected. Gallery 2 and 4 chip appears MAX3485 ESA, gallery 6 reverse RS485 V2.05. Five and three pin rows, unlike long MAX485 screw board and red automatic direction board.

**Basis** · Gallery 5 near-straight photo shows five-contact row over about 68 image pixels against approximately 90-pixel board span in same direction. Assuming 2.54 mm pitch, four intervals give 10.16 mm; estimated height 13.5 mm and other span about 19 mm by image proportion. Row centres and offsets estimated from photographs; rear labels mirrored to front.

**Uncertainty** · Pitch, perspective, outline, thickness and exact row positions are provisional; verify on physical sample.

Component face, five-contact host row right and three-contact bus row left; X right Y down from upper left. Rear image mirrored to front.

### Connector study · 2026-12-30 · 1pcs

1pcs selected. Gallery 5 near-straight front shows five-contact and three-contact rows; gallery 6 rear has RS485 V2.05 marking and individual labels. IC appears MAX3485 ESA.

### Physical checks

- Check MAX3485 supply data and VCC continuity, confirm device suffix, enable logic and termination. Measure outline and both row positions.

Both rows top to bottom after mirroring rear image. Component side, bus row left and host row right. Host EN VCC RXD TXD GND; bus GND A B. Approximate marker rows; actual header bodies omitted.

Enable polarity, termination, supply limits and fitted chip marking need confirmation.

### Seller gallery

- Two 472 resistors flank a 121, plus 103, T pads, LED and chip capacitor. No obvious regulator or mounting bores.

### Discrepancies

- Title and supply field state 5 V. No support for 5 V operation established by the visible circuitry. Verify chip limits and trace VCC independently.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
