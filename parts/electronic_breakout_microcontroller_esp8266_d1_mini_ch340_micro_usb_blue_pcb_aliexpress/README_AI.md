<!-- oomp:readme:start -->
# ESP8266 D1 Mini with Micro-USB · AI notes

Part ID `electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/c4d061](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress) · BIP39 **shadow loan funny weasel** · MD5-6 `C4D061`

[Exact item](https://www.aliexpress.com/item/32630518881.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25.4 × 34.1 mm

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/esp8266/d1_mini/ch340/micro_usb/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress`.

## Evidence and checks

Selected D1 MINI CH340, gallery 3 repeated in 6 and panel 3. Micro-USB, edge notch, two glass packages, 16-lead bridge and SLEEP pads distinguish this revision.

**Registration** · Gallery 4 selected Micro-USB layout. Seller marks 25.4 mm across antenna edge and 34.1 mm along side. Radio face up and USB down. Confirm bare edge and tolerances.

**Calibration** · D6 nominal 25.4 by 34.1. Reject four-edge calibration as reset recess ends straight side before final fifth. Instead test conditional D1-compatible grid with actual RST, TX, 5V, 3V3 centres and reflected rear. Independent second pair A0 to RX within 0.06 of reference. Allow 0.45 mm from two centre readings and grid uncertainty. Front bounds 25.21 by 33.71, rear 24.82 by 33.88 agree within reading allowances 0.67 and 0.91. Other edge samples in edge_readings ordered top right bottom left. Span hypothesis only. Retain seller outline. Check grid and both edge margins on actual board.

**Outline** · D6 antenna corners reach straight edges near (765,426) and (1090,682). Estimate R2. Reset step (365,596) to (368,619) and (263,667) at base. USB relief from (340,734) through (452,830). Simplified radii and depth. Thickness illustrative. Material and tolerances unknown.

**Contacts** · G1 loose 8-pin strips. OOMP straight 8-way 1.70 first square and 1 mm drill inconsistent with round first lands. Left web just 0.05, below 0.5, right edge uncertain across views. No fit claim. J3 SLEEP appears open. J4 local indices of five rear socket tails. J5 and J6 round and elongated shell sites from D6 projected onto front. No shell net assumed. Dark pair (311,658) (339,645) adjacent to side actuator appears to be retention, not labelled contacts. Verify drill status.

**Parts** · D6 8+8 side castellations and six bottom pads on daughter module. Soldered internal joints, not expansion header positions. G3 back two orange glass parts, five-lead regulator with partly readable code, SLEEP pads and RESET silk. Seller title CH340G but no separate crystal obvious. Suffix unverified. No flash size confirmation.

Shield up, antenna above, Micro USB below. Millimetres right and down from upper left bounding corner. No dedicated fixing holes seen.

### Connector study · 2026-12-29 · D1 MINI CH340

WCMCU 32630518881 D1 MINI CH340. Selected G3 = G6 = D3. Zoomed underside and read both faces. Archive 20261229T151121115470Z includes D6 and D1 IDE menu. G1 loose strip choices, G4 = D6 Micro dimensions. Exclude G2 G5 G7 and D4 D5 Type C. Expanded specs generic. Seller table and RST through 5V silk agree. No PDF link.

### Physical checks

- Check overhang, notch, antenna keepout, socket spacing, radio and bridge markings and verified supply and ADC limits.

Both edge rows down. Short rows left to right. Radio up. Antenna at top. Rear projected. J3 sleep, J4 USB tails and J5 to J6 shell sites. Rear Micro USB. Loose strips omitted.

Radio front, rear socket and switch. Loose headers excluded. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_8_pin rejected for land shape and web. electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329 lacks footprint. electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c and ch340g both 1.27 SOP16, marking unresolved. Header fit, link state, RF suffix, current and voltage limits, passives and routing.

### Seller gallery

- Gallery 1 compares the ports and header choices. Gallery 4 gives the Micro dimensions. Seller identifies ESP8266, ESP-12F and CH340 family. Exact radio suffix and bridge marks unreadable. No separate mounting bores evident.
- Seller table gives D0-D8 as GPIO16,5,4,0,2,14,12,13,15. D1 SCL, D2 SDA, D3 and D4 pulled up, LED on D4, D5-D8 SCK/MISO/MOSI/SS and D8 pulled down. Claims A0 and digital IO up to 3.3 V.

### Discrepancies

- Gallery 2, 5 and 7 show Type-C at 25.6 x 34.2 mm. Ignore its dimensions. Generic voltage regulator fields and claim of 24 V maximum input lack support from this assembly.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
