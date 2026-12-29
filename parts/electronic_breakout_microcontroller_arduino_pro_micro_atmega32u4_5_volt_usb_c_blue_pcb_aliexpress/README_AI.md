<!-- oomp:readme:start -->
# Pro Micro ATmega32U4 5 V USB-C · AI notes

Part ID `electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/053b88](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress) · BIP39 **ahead sword anchor olive** · MD5-6 `053B88`

[Exact item](https://www.aliexpress.com/item/1005008130823088.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 17.84 × 32.67 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/arduino/pro_micro/atmega32u4/5_volt/usb_c/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress`.

## Evidence and checks

Selected TYPE-C USB in gallery 9. Enlarged IC reads MEGA32U4 -MU, crystal 16.000 MHz, J1 beside USB and pro Micro at opposite end. Specifications and panels 2-3 say 5 V.

**Registration** · Gallery 3 gives 32.9 x 18.4 mm and 3.61 g for a Micro-USB board only. No transfer to selected Type-C variant.

**Scale** · G9 selected. Error 2 px on centres and edges. At assumed 2.54 mm, G9 gives 17.839 × 32.666 with reading bounds 0.306 × 0.405. G2 left 17.909 × 32.863 with bounds 0.408 × 0.541. G9 transverse span 326 px about 15.11 vs 15.24 for six pitches. IC diagonal about 212 px or 9.82 mm, side 6.95 vs 7 for QFN44. Retain G9 estimates over a nominal grid. Thickness illustrative. Material, radius below image resolution and tolerance unknown.

**Headers** · G9 starts TXO left and RAW right, round lands on both. About 46 px = 2.13 mm outer, bright centre 33 px = 1.53 mm with glare. OOMP 12-way 2.54 has 1.70 and first square with 1.00 bore. Candidate at estimated centres would leave minimum bottom and right webs about 0.37 and 0.42 mm respectively. Reject footprint, retain locations only.

**Contacts** · J3 represents the printed J1 open link at upper left, net and state untested. J4 to J6 single Type C tail run with 2 wide, 8 narrow and 2 wide. Outer marker pitches 0.65 and 0.60, middle 0.40. Reading uncertainty means they are not true pitches. No shell contacts accessible separately in G9. Dots near TXO and crystal appear vias, no labels or matching ring. Inspect rear. Exclude the extra hole on the long variant.

**Parts** · G9 MEGA32U4 -MU with diagonal QFN and upper dot. Crystal 16.000 MHz. SL marking ambiguous. Two 106C blocks, two 220 and pairs of 102 close to indicator positions, plus 103 and 102 beside USB. Do not infer CC population, fuse rating, header solder side or LED roles. Regulator marking unreadable.

Front USB up. X right, Y down from PCB upper left in mm. No confirmed mounting bores.

### Connector study · 2026-12-29 · TYPE-C USB

Great IT Electronic Components co., LTD Store. 1005008130823088 TYPE-C USB selected in place of default micro usb. G9 zoom on IC and USB. G2–16, expanded specifications and D1–13 checked. Archive 20261229T145815513231Z. Video sampled every second 0–8 s repeats other layouts and comparison. G9 loose 12-way strips and G2 left same compact layout. G10 fitted neighbour. G6 rear differs in hole offset and width. D5–6 also long option. D7–13 different port. D4 lower and G3 show Micro-USB dimensions. D1 promotional. Manual model blank.

### Physical checks

- Confirm row geometry, PCB edges, crystal and port clearance, RAW limits, J1 state and pin functions for this exact compact option.

Top to bottom on the left and right, then link and USB from left. Component side. Type-C at top. J1 and J2 headers, J3 silk J1, J4 to J6 shared socket. Fitted Type-C only. Loose strips omitted.

USB at top. Empty rows, loose headers omitted. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_12_pin conflicts with round first holes. Shou Han Type C 16 pin has no local footprint and metal anchors unverified. OOMP electronic_ic_microcontroller_8_bit_avr_qfn_44_7_mm_x_7_mm_microchip_atmega32u4_mu plausible, 45 pads including centre. No local STEP. Supply limits, actual row spacing, rear features, jumper links, USB tail order, IC finish and actual firmware.

### Seller gallery

- Gallery 2 compares three layouts. Galleries 4-7 include fitted headers and a longer Type-C revision with an extra hole near USB. Galleries 8 and 10-16 are other options. The selected photo has no apparent separate bore.
- Panel 3 claims a regulator, fuse and diode and up to 12 V at RAW. Verify fitted parts and limits. Gallery 9 shows J1 pads, two 106C packages and resistors marked 103, 102 and 220.

### Discrepancies

- Panel 2 describes Micro-USB. Panel 4 calls P2 positions 9-11 D17/SCK, D16/MISO and D15/MOSI but selected legends are 15, 14 and 16. Check TX and RX mapping as well.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
