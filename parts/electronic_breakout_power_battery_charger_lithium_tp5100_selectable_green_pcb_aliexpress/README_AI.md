<!-- oomp:readme:start -->
# TP5100 selectable lithium charger · AI notes

Part ID `electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d4fb0a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress) · BIP39 **stay success limb typical** · MD5-6 `D4FB0A`

[Exact item](https://www.aliexpress.com/item/1005013762437255.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25 × 17.2 mm

[Taxonomy record](../../navigation/electronic/breakout/power/battery_charger/lithium/tp5100/selectable/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_battery_charger_lithium_tp5100_selectable_green_pcb_aliexpress`.

## Evidence and checks

Single TP5100 module. Panel 2 confirms TP5100 1951 and separate unbridged SET pads at upper right. Distinct from the CN3065 and TP4056 modules. No factory two-cell configuration confirmed.

Description panel 2 lower figure, component side with SET top right, tolerance unknown. PCB thickness and square outline illustrative; contact centre positions and SET pitch estimated from photo.

Component side, inductor left and SET top right; X right, Y down.

### Connector study · 2026-12-29 · Single TP5100 selectable 4.2V / 8.4V module

Live Electronic Components Specialty listing shows green TP5100 module, 220 inductor, four plated corner contacts and open SET pads. Reverse shows 5–15V.

### Physical checks

- Verify SET circuit and voltage options with matching controller documentation and board traces. Check actual ratings, shunt network, pad spacing and extra contacts.

Corner and extra rows top to bottom; SET left to right. Inductor left, SET upper right. Input, battery, SET, extra pads. Location markers only.

TP5100 marking visible in description and 220 inductor on selected board. SET mapping, charging current and voltage ranges are disputed or untested.

### Seller gallery

- 220 inductor, SS34, two R100 components, 1101 marking and three additional contacts. The four plated corners are electrical connections.
- Panel 1 names a 4 × 4 mm QFN16 package and 4.2/8.4 V modes. Actual charging behaviour untested.

### Discrepancies

- Panel 2 prints 4.8 V beside SET, conflicting with 8.4 V in panel 1. Panel 2 indicates 5–18 V input while rear reads 5–15 V. Indicator colour descriptions also differ. Do not infer a charging configuration from the illustration.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
