<!-- oomp:readme:start -->
# AA124 Tiny RTC I2C carrier sold as DS1307 · AI notes

Part ID `electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d515f2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress) · BIP39 **steak question march bridge** · MD5-6 `D515F2`

[Exact item](https://www.aliexpress.com/item/1005013816690556.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 27 × 28 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/timekeeping/rtc/tiny_rtc/aa124/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress`.

## Evidence and checks

Qianrui AA124, Tiny RTC I2C modules silk, P1 and P2 and X1 by U2. Both header legends agree with TinyRTC V1.1 schematic. Distinct from DS3231, DS1302 and PCF8563 carriers.

Seller 27 by 28. G1 bores about 72 px at 21.4 px/mm. About 55 px pitch. Use nominal 2.54 centred over each span allowing minor image stretch. G3 checks row order. Assume thickness 1.6.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · AA124

- Qianrui AA124. G1 Tiny RTC I2C modules and X1. P1 seven, P2 five, U1 three empty holes with D outline on G3. Central two joints match holder. U2 and U3 both read 24C32N. Verify U2 independently before assuming any clock function.

### Physical checks

- Identify U2 on actual board and verify D1, holder circuit and cell chemistry before any power or battery use.

Local positions in physical order. Tiny RTC readable and mounting holes below. P1 then P2, U1 and holder downwards. Tiny RTC readable and mounting holes below.

Tiny RTC readable and mounting holes below. Allow rear holder around 13.5,14 occupying about 17 by 27. Check depth. Verify U2, holder circuit and cell type before use.

### Seller gallery

- G1 Sde613a2688d9 Tiny RTC front, two mounting holes and unpopulated U1. G3 Sc3d415aad4d rear holder and loose cell. Seller nominal 27 x 28 x 8.4 mm.

### Discrepancies

- Both chips appear marked 24C32N with identical codes. DS1307 fit uncertain. Generic KS5019 and motor driver attributes unrelated. CR2032 in title conflicts with possibility of a charging path.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
