<!-- oomp:readme:start -->
# Ebyte E32-433T20D V8 UART LoRa radio · AI notes

Part ID `electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/f316b0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress) · BIP39 **vessel remain bomb enlist** · MD5-6 `F316B0`

[Exact item](https://www.aliexpress.com/item/1005003527231688.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 21 × 36 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/rf_transceiver/lora/uart/e32_433t20d/v8/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress`.

## Evidence and checks

Single selection. Both gallery pictures read E32-433T20D, Version V8, EBYTE. Separate TX433-JKD-20P antenna in gallery 1. Distinct from RA-02, HC-12 and Heltec layouts.

**Drawing** · {&#x27;source&#x27;: &#x27;Description panel 7 product drawing. Outline excludes SMA. Coordinates in mm on reverse as drawn with SMA down, origin top left, x right y down.&#x27;, &#x27;outline_tolerance_mm&#x27;: 0.1, &#x27;pin_1_mm&#x27;: &#91;2.88, 1.5&#93;, &#x27;pin_10_mm&#x27;: &#91;3.5, 33&#93;, &#x27;pitch_mm&#x27;: 2.54, &#x27;sma_axis_x_mm&#x27;: 15.6, &#x27;sma_extension_mm&#x27;: 12.5, &#x27;sma_threaded_length_mm&#x27;: 11.1, &#x27;sma_diameter_mm&#x27;: 6.2, &#x27;side_view&#x27;: &#x27;4.2, 11.0 and 12.8 mm assembly dimensions each ±0.1 mm. Do not treat as board thickness.&#x27;}

**Study** · D7 explicit dimension arrows take precedence over schematic spacing. Shield up, SMA down. Mirror reverse X once. Pin 7 at 21 - 2.88 - 6 x 2.54 = 2.88. Fixing holes 8-10 at X 12.42, 14.96, 17.50 and Y 33. G1 800 px view shows roughly 9 px clear openings against 22 px pitch, hence about 1 mm diameter with several tenths uncertainty. Do not assume a screw fit. Thickness 1.2 mm and corner radius 0 mm are study assumptions. Verify on sample.

Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.

### Connector study · 2026-12-31 · Single E32-433T20D 433 MHz with pictured antenna

- CDSENET Official Store. Single listing without option selector. G1 radio plus TX433-JKD-20P, G2 EBYTE Version V8. Live gallery and eight unlinked panel IDs match capture. Specifications identify 21 x 36 mm, UART and SMA-K.
- D7 drawing gives physical numbering and pin offsets, D8 UART circuit gives signal order. Two tiny rings near the G1 corner are separate from the three fixing holes, purpose unknown.

### Physical checks

- Verify V8 fixing diameters, stack, mode configuration, logic levels and SMA clearance.

Local positions in physical order. Shield up, SMA pointing down, host pins underneath. Top left to right is module 7 through 1. Shield up, SMA pointing down, host pins underneath.

Shield up, SMA pointing down, host pins underneath. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_7_pin agrees in spacing, but fitted rear post length and drill pattern unknown. electronic_connector_sma_edge_mount tab pattern unverified. Check logic levels, fixing holes and RF connector fit.

### Seller gallery

- Seller specifies 410 to 441 MHz, 433 MHz default, 20 dBm, UART at 9600 by default. Supply 2.3 to 5.5 V and logic level 3.0 to 3.6 V per seller.
- Shield side has pins 7 to 1 from left to right with SMA down. Three vacant numbered positions shown alongside antenna.

### Discrepancies

- Title says 3 km, seller table gives a 5 km test under stated conditions. Neither is a guaranteed range.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
