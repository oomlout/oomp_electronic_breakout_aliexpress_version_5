<!-- oomp:readme:start -->
# QS-B401ANL 1S Li-ion protection board · AI notes

Part ID `electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/fdcdd4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress) · BIP39 **worry huge admit card** · MD5-6 `FDCDD4`

[Exact item](https://www.aliexpress.com/item/1005012683640316.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23.6 × 11.3 mm

[Taxonomy record](../../navigation/electronic/breakout/power/battery_protection/lithium_ion/1s/qs_b401anl/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress`.

## Evidence and checks

1S 1PCS selected. Gallery 6 and panel 3 match gallery 4. One B+ pad, B− and C−, no midpoint. Seller names QS-B401ANL-20A for 1S. Gallery 7 is separate two-cell layout.

**Source** · https://www.bargainbasement.club/electronics-and-smart-devices/electronic-components/battery-charging-boards/1s-qs-b401anl-20a-high-current-ternary-polymer-lithium-battery-protection-board-10a-20a-generic-product-battery-charging-boards

**Basis** · Supplementary same-marking listing gives 23.6 x 11.3 x 3.4 mm overall; PCB outline taken as 23.6 x 11.3 mm provisionally. Pad centres estimated from gallery relative to outline; simple markers do not represent copper geometry. PCB thickness and component envelope illustrative.

**Uncertainty** · Verify PCB edges, pad extents and position and overall height against a physical sample.

Component face, control IC at top, B+ and B− left and C− right; X right, Y down from upper left.

### Connector study · 2026-12-29 · 1S 1PCS

Selected 1S 1PCS gallery shows red QS-B401ANL-20A board with three marked pads and two KND2803A MOSFETs. Supplementary product photographs show the same layout and board marking; its dimensions are 23.6 x 11.3 x 3.4 mm overall.

### Physical checks

- Obtain scaled same-option front and rear views, establish pad sizes and net continuity, identify control IC and verify chemistry, limits and thermal constraints independently.

Three individual lands; study numbering only. Component face, control IC top; B+ and B− left, C− right. B+ B− C−. Approximate locations from selected gallery; markers are not copper extents.

Markings B+, B− and C− indicate battery positive, battery negative and charger negative respectively according to supplementary listing. Actual controller marking, protection thresholds, continuous current, heat dissipation, load connection and chemistry limits require independent verification.

### Seller gallery

- Panel 1 specifies 3.6/3.7 V polymer cell family, title Li-ion 18650. Gallery 6 shows KIA MOS KND2803A marking, two opposing tabs, six-lead control IC and 101 and 102 resistors.

### Discrepancies

- Title mixes channel options and current claims. Model suffix does not establish safe operating limits. Reverse in gallery 2 has two positive-side pads and may belong to 2S.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
