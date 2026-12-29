<!-- oomp:readme:start -->
# NodeMCU V3 ESP8266 with Micro-USB · AI notes

Part ID `electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b4849f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress) · BIP39 **region ceiling wealth damage** · MD5-6 `B4849F`

[Exact item](https://www.aliexpress.com/item/1005008485713481.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 30.2 × 56.9 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/esp8266/nodemcu_v3/ch340/micro_usb/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress`.

## Evidence and checks

V3-CH340-MICRO-1PCS in gallery 11 shows ESP8266MOD, four corner holes and two long rows. Distinct from the blue D1 mini. Gallery 7 is the default carrier, 8 is USB-C.

**Registration** · Gallery 5 nominal inch labels converted at 25.4 mm/in. Antenna up, USB down. Precision reflects conversion only. Board versus assembly extent and tolerance unconfirmed.

**Scale** · Keep G5 nominal 31.75 × 59.944 mm with 11.94 height as assembly estimate. On those bounds G11 14 gaps project to 37.47 rather than 35.56 and SOP pitch to 1.33 rather than 1.27. Conditional 2.54 gives G11 bare 30.15 × 56.90, D3 30.30 × 56.99. G11 width of 293.5 px across rows gives 27.83, D3 27.96. G11 USB tip 13 px beyond edge and SOP seven intervals 94 px gives 1.27. D3 shares artwork. Approximate radius 1 and thickness 1.6. No material or tolerance measurement.

**Bores** · Luma above 220 on G11 gives four inner areas 941 to 988 px² equivalent to 3.28 to 3.36 mm. D3 about 3.29 to 3.45. Use 3.3. Minimal nominal web at top about 0.65. Confirm rim and fastener clearance near radio.

**Contacts** · G11 solder dots. Local straight electronic_connector_header_2_54_mm_pitch_through_hole_15_pin has 1.7 mm lands and 1 mm drill. Gap 1.09−0.85 = 0.24 left and 1.28−0.85 = 0.43 right below 0.50. Marker study with illustrative pins only. J3 likely standard Micro-B, 0.64 measured pitch. Assume pin 1 on left with USB opening down as in KiCad USB_Micro-B_Amphenol_10103594-0001LF_Horizontal comparison only. No footprint transfer.

Antenna up, Micro USB down. Component view X right Y down from bounding upper left in mm. G11 rotate 90 degrees clockwise.

### Connector study · 2026-12-29 · V3-CH340-MICRO-1PCS

SAILSTART Choice Store. Selected V3-CH340-MICRO-1PCS instead of base. Read back G11, checked G1–13, magnified bridge, expanded specs and D1–11. Capture 20261229T171158767648Z. D7 shopping banner 800 × 65 reviewed separately. D8–11 logistics. G11 shows ESP8266MOD, Ver 0.1 style, two yellow capacitors, AMS1117, 12.000 can and CH340G marking. Prefer G to cover C. G2 matches including VU. G3 and G6 Type-C, G7 carrier excluded. G4 and G5 show rear pins. No reverse photo of selected unit or manual.

### Physical checks

- Confirm the outline, mounting circle sizes, offsets, header pitch and overhangs. Verify VU and flash bus routing and full chip markings.

Down the left and right banks, USB from left. Antenna up. RST left of Micro-USB. Two 15-way strips and five USB joints. Posts underneath.

Antenna up. Fitted strips below. FLASH right and RST left. CH340G and AMS1117 3.3 candidate OOMP entries. No ESP8266 match. Header clearance prevents copper assignment. Power paths and actual ratings, flash capacity and antenna clearance.

### Seller gallery

- Gallery 4 shows fitted pins. Gallery 5 labels the Micro assembly 1.25 by 2.36 inches and 0.47 inches high.
- Selected photo shows an AMS1117 marking, 12.000 can and apparent CH340G. Gallery 2 maps D0-D8 to GPIO16,5,4,0,2,14,12,13,15.

### Discrepancies

- Cover advertises CH340C. Confirm the apparent G suffix before part assignment. Galleries 3 and 6 show USB-C, so their reverse and pin drawings need revision matching.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
