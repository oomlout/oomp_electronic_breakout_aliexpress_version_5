<!-- oomp:readme:start -->
# RP2040 Pico W-2023 with USB-C · AI notes

Part ID `electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/f48e98](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress) · BIP39 **virus inquiry cheese stool** · MD5-6 `F48E98`

[Exact item](https://www.aliexpress.com/item/1005007393927221.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20.75 × 50.8 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/rp2040/pico_w_2023/usb_c/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress`.

## Evidence and checks

TYPE-C PICO W in gallery 5 and 9 reads RP2040 Pico W-2023. The antenna, USB-C, middle debug row and second button distinguish it from the registered Micro-USB Pico and the wired version in gallery 2.

**Registration** · None

**Scale** · G5 front 20.76 × 50.81 mm and rear 20.73 × 50.73 conditional. DEBUG pitch 2.51 and 2.54. G5 RP2 body 94 px about 7.04 and ESP8285 body 69 px about 5.17. Use RP2040 nominal 264 KB SRAM. Flash probably 2 MB. Verify actual chip. No board tolerances or material given.

**Profile** · 40 edge recesses roughly 14 to 16 px wide. Use 0.54 mm semicircles, omit slight corner rounding. Bare top edge Y151, shell lip Y132, ignore green step at rear Y147 below socket. Visual overhang 1.4 mm. No separate mount holes. Rear dark pair at (612,218) and (688,218) likely alignment features, no clear openings. Thickness illustrative.

**Candidate review** · Local electronic_connector_header_2_54_mm_pitch_through_hole_20_pin and 3 pin equivalents fit nominal pitch only. 1.7 mm lands leave 1.50−0.85−0.54 = 0.11 mm at edge recesses. Bare rows. DEBUG physically square at clock end. No verified copper. Rear four shell joints, front twelve tails. Front circular land near BOOTSEL unassigned. No generic test pad row copied.

USB-C up, BOOTSEL left. Front coordinates in mm from upper left, X right Y down. Reflect G5 reverse horizontally.

### Connector study · 2026-12-29 · TYPE-C PICO W

HZWDONE Store. TYPE-C PICO W selected from MICRO PICO. All nine gallery tiles checked, G7–9 repeat G4 G2 G5. Zoom G5 fronts and rear, expanded details D1–6. 20261229T172729817659Z. G3 wired seen live only. D2 numbers the W-2023 and matches G5 reverse silk after reflection. G5 and D6 show RP2-B2, ESP8285, BOOTSEL, BOOT, 12.000 and 26.000 cans, LED, DEBUG and exposed circular land near BOOTSEL. ESP RX and TX at GP0 and GP1. Wired D1 D4 D5 have different holes.

### Physical checks

- Confirm ESP marking and UART wiring, button functions, antenna clearance, outline, pitch and USB-C overhang with W-2023 evidence.

Down both sides, debug across, then land, tabs and tails. USB-C up, antenna down. Tabs projected through front. J1 Pico 1 to 20, J2 Pico 40 to 21. Bare edge rows.

Antenna below BOOT. Debug row near middle. RP2040 local candidate. ESP8285H16 package plausible but suffix unknown. Use 5 mm envelope. No alternate Pico W radio or fitted strips. Firmware, pin sharing, LED routing, USB pin functions and antenna clearance.

### Seller gallery

- Selected image shows RP2-B2, apparent ESP8285, BOOTSEL and a second button by the radio. Gallery 6 shows unpopulated castellated edges, no separate corner holes.
- Generic seller description mentions 0.1 inch headers, 2 MB flash and 133 MHz. Verify against the W-2023 before use.

### Discrepancies

- Text describes the generic Pico with both 256 and 264 KB RAM. No proof of an official Raspberry Pi Pico W design or compatible radio firmware.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
