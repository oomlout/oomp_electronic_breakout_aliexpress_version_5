<!-- oomp:readme:start -->
# Arduino Nano compatible · V3.0 Mini-USB · AI notes

Part ID `electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/3c083d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress) · BIP39 **despair draft hammer shop** · MD5-6 `3C083D`

[Exact item](https://www.aliexpress.com/item/1005006783113375.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 45 × 18 mm

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/arduino/nano_v3/ch340g/mini_usb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated header interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress`.

## Evidence and checks

Secondary manual indexed by listing number. Live seller and exact PCB revision unconfirmed. Exclude USB-C versions.

Manual figure 4 gives nominal 45 by 18 mm. Centred header and optional hole patterns derived from KiCad module. Thickness and square corners are modelling assumptions. Confirm even the presence of holes.

Top view, USB left. Holes in mm from PCB centre, +X right, +Y up. Drawing and interface use upper left, +Y down.

Counterclockwise in top view. J1 spans 1–15 from right to left. J2 spans 16–30 from left to right. USB at left in the top view. Pin 1 is D1 at upper right. J1 and J2 arrays list signals in physical left-to-right order. Each OOMP connector uses local pads 1–15.

Both OOMP header models are drawn on the front for the fit study. Verify actual side, soldering and projection. The ICSP catalogue footprint has two columns of three through-hole pads at 2.54 mm pitch. Confirm header fit and pin 1 orientation on the sample. The red 0603 D13 LED is a user-specified assumption. Check the package, colour and polarity. No exact CH340G catalogue ID found. Do not substitute CH340C or CH340E. MCU is a candidate until markings are read. Verify regulator and power selection, bridge clock, auto-reset circuit, LED polarity, bootloader, ICSP position and underside components.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
