<!-- oomp:readme:start -->
# Two-cell lithium protection board · AI notes

Part ID `electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/defe18](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress) · BIP39 **ten valid all ill** · MD5-6 `DEFE18`

[Exact item](https://www.aliexpress.com/item/1005005825869227.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 40.5 × 15.7 mm

[Taxonomy record](../../navigation/electronic/breakout/power/battery_protection/lithium_ion/2s/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_battery_protection_lithium_ion_2s_blue_pcb_aliexpress`.

## Evidence and checks

3.7V Lithium and 1PCS selected. Gallery 1 and description 10 tie blue PCB to 2S 7.4 V lithium, green to LiFePO4. BM pad and five contacts distinguish this from the one-cell board.

**Basis** · Seller dimensioned gallery shows 40.5 x 15.7 mm blue PCB. Five contact centres estimated from photo; marker outlines do not represent the irregular copper or P-pad drill geometry. Thickness and component heights illustrative.

**Uncertainty** · Check contact positions, actual copper, drilled holes and fit on physical board.

Component face, Q1 left, B+ above B− on left, BM above P+ and P− on right; X right Y down from upper-left.

### Connector study · 2026-12-30 · 3.7V Lithium, 1PCS

Selected 3.7V Lithium, 1PCS. Blue board in dimensioned gallery has 40.5 x 15.7 mm outline and B+, B−, BM, P+, P− contacts, distinct from green LiFePO4 variant.

### Physical checks

- Verify actual net continuity, controller and MOSFET markings, cell limits, pad geometry, drill sizes and thermal clearances.

Two left contacts top to bottom, then three right contacts top to bottom. Component face, Q1 left, battery contacts left, BM/P contacts right. B+ B−; BM P+ P−. Contact centres estimated; markers do not represent copper or holes.

Protection thresholds, current ratings, device markings, continuity and thermal limits unverified.

### Seller gallery

- Description 6 blue board has two power packages Q1 Q2, six-lead U1 and components R1–R3 and C1–C3. Panel 10 shows both faces. Only P pads appear drilled.

### Discrepancies

- Seller diagrams contain contradictory polarity annotations and inconsistent descriptions of the P terminals. Preserve physical legends only. No validated wiring or current rating.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
