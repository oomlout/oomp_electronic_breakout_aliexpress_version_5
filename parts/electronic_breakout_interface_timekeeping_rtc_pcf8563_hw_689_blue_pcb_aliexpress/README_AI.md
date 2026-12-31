<!-- oomp:readme:start -->
# HW-689 PCF8563 real-time clock · AI notes

Part ID `electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/ba2588](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress) · BIP39 **riot clump auto uniform** · MD5-6 `BA2588`

[Exact item](https://www.aliexpress.com/item/1005013725741002.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 43 × 17.4 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/timekeeping/rtc/pcf8563/hw_689/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress`.

## Evidence and checks

Selected RTC module and 1pcs, both confirmed. G7 shows HW-689 silk and PCF8563 with an unsoldered yellow strip. Layout differs from the DS3231 and AT24C32 carrier.

G2 arrows. In 700 px square 559 by 228 board, two 33 px bores. Row 167 px across five gaps near nominal 2.54. Estimate B1 apertures in G6 700 wide by reflecting X at y342, edges 39 to 660. Three widths about 25, 42, 19 px. No tolerance, 1.6 thickness assumed.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · RTC module / 1pcs

- Omico Liludin Store, RTC module / 1pcs selected. G7 S3193ebb57a0 HW-689, loose yellow strip. G2 Se9bea1c3e57 dimensions and PCF8563. G6 S4b72772e6f7 mirrored rear and B1 openings. D1 S396b90e085c COT and INT. Specification 1 to 5.5 V conflicts with narrower use range. No supply guarantee.

### Physical checks

- Verify battery type and polarity, oscillator and supply limits, header spacing and bore centres.

Local positions in physical order. B1 to right on front. J1 loose. Down J1 from INT to square VCC. B1 to right on front. J1 loose.

B1 to right on front. J1 loose. VCC square at bottom. J1 drawn as holes. Check B1 fit and polarity on sample. Check cell, supply limits and crystal frequency.

### Seller gallery

- G2 gives dimensions and six labels. G6 confirms rear six-hole row with square end and two larger bores opposite. G7 shows D7, D8, C23, Y1 and empty B1 holder.
- D1 identifies COT as clock output and INT as interrupt output. Header supplied loose.

### Discrepancies

- D1 cites 1.0–5.5 V in feature list and 3.3–5 V external supply in use notes. Verify actual module requirements.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
