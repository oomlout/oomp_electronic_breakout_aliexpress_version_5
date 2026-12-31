<!-- oomp:readme:start -->
# HC-12 UART radio module · AI notes

Part ID `electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/e0478c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress) · BIP39 **theory detect absent pipe** · MD5-6 `E0478C`

[Exact item](https://www.aliexpress.com/item/1005012000106568.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 13.2 × 27.4 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/rf_transceiver/uart/hc_12/433_mhz/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_rf_transceiver_uart_hc_12_433_mhz_blue_pcb_aliexpress`.

## Evidence and checks

HC-12 5PCS. Panel 1 reverse reads HC-12 and www.hc01.com. Five castellated contacts, HC logo and ANT1 socket match the gallery, distinct from the SPI CC1101 board. One module modelled per pack.

Gallery 2 and description 10 drawing, corroborated by panel 5. Antenna up, host row down. Tolerances unknown. Thickness 1.6 mm, square corners and 2.54 mm host pitch are provisional; pad positions are estimated.

Component side, antenna up and host contacts down; X right and Y down.

### Connector study · 2026-12-29 · HC-12 5PCS

Live RJD Tech Store listing shows HC-12 5PCS selected and the blue five-contact module with miniature antenna socket. One module represents the pack.

### Physical checks

- Confirm pad centres, castellations, NC fixing, antenna keepout and socket, IC markings, voltage range and radio revision.

Host row left to right. Antenna at top, host contacts bottom. Host row. Location markers only.

Seller reports HC-12. Five contacts and antenna socket match listing. Radio IC marking, antenna socket model and supply range require confirmation.

### Seller gallery

- Seller table 5 lists 433.4–473.0 MHz and 4 mm assembly height. Panel 10 marks the separate spring length 25.5 mm.
- Panel 11 labels ANT1 IPEX20279-001E-03, ANT2 for spring, adjacent ground pads and a separate NC fixing pad.

### Discrepancies

- Panel 5 gives 3.2–5.5 V operating voltage but panel 11 gives 3.3–5 V input. Range and power claims are unverified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
