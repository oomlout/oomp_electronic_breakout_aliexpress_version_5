<!-- oomp:readme:start -->
# MQ-2 gas sensor module · AI notes

Part ID `electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/1c6d95](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress) · BIP39 **broccoli hole false scare** · MD5-6 `1C6D95`

[Exact item](https://www.aliexpress.com/item/1005008229848760.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20 × 32 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/gas/mq_2/flying_fish/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress`.

## Evidence and checks

Single MQ-2 blue Flying Fish with four contact strip, corner bores and rear trim. Delivery colour remains unverified.

**Scale** · Interpret product L and W as approximate PCB dimensions in mm. Front header span 7.55 mm vs 7.62 candidate confirms scale. Do not use raised can or free pin ends. Assume square corners, 1.6 mm thickness. Unknown material and tolerances.

**Check** · Gallery 1 far corner estimated by extending &#91;108,393&#93; to &#91;250,233&#93; and &#91;670,395&#93; to &#91;502,319&#93;. Gallery 3 hidden corner estimated along edges through &#91;286,131&#93; &#91;480,332&#93; and &#91;492,655&#93; &#91;519,596&#93;. Reflect rear X once. Allow 0.8 mm for two readings at roughly 0.08 mm per pixel plus hidden corner error. H1 and H4 seen on both faces agree within 0.13 mm. Use H2 from rear only. Do not mix the different via pattern in gallery 2.

**Bores** · Front inner rim widths x135 to 183 at y385, 605 to 651 at 404 and 497 to 545 at 559 give 3.08 to 3.16 mm. Assume fourth bore same size. Verify thin webs especially near header.

**Contacts** · Reverse AO DO GND VCC left to right, so VCC at left on can side. Marker positions show solder centres. Allow for bent pins below PCB projecting beyond lower edge and trim access on rear.

**Clearance** · Approximate base near &#91;334,360&#93; on gallery 1. Rear trim near &#91;502,418&#93; and IC near &#91;442,493&#93; on gallery 3. Height split uncertain. Do not use product height as bare can height.

Can up. Header along lower short edge. Millimetres right and down from upper left. Bores right and up from centre.

### Connector study · 2026-12-27 · MQ-2

- Realpoy Module Wholesale Store 1005008229848760. Single model. Gallery 1 shows MQ-2 and Flying Fish, blue carrier and solder joints. Gallery 2 shows a cleaner but different via pattern. Gallery 3 shows reverse pin order, bent strip and trim control.
- Description panel 1 gives 32 L by 20 W by 22 H, four holes, 5 V and 150 mA, AO and active-low DO. Model field MQ-2. Generic regulator fields. Manual Sef0d57355284403fa8af49ba7e90f7d4m.pdf is generic compliance information.

Confirm actual delivered colour, comparator marking, clearance both sides, heater current and output levels. No calibration or safety rating established.

### Physical checks

- Confirm delivered colour, measured PCB, bores and sensor-can clearance. Check pin order on sample.
- Confirm sensor marking and electrical characteristics.

Left to right viewed from can side. Can facing up. Bent pins exit below lower edge. VCC GND DO AO. Read reverse legend then reflect once.

Metal mesh on front. Trim control and header body on rear. OOMP right-angle long and short four-position strips both have symbol, model and footprint on 2.54 mm pitch. Fitted length unknown. Check comparator type, heater and supply, output levels and calibration.

### Seller gallery

- MQ-2 marking on can. Gallery 1 and 3 with four joints, labelled reverse and four corner bores across both views. Description panel gives dimensions.

### Discrepancies

- Gallery 2 has a different via pattern. No mixing with first and third images.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

### Previous registration · 2026-12-27

[Item 1005006966187922](https://www.aliexpress.com/item/1005006966187922.html) · MQ-2 option, Flying Fish blue PCB

Original unavailable in UK. Previous listing also warned of random board colour. Single MQ-2 blue Flying Fish with four contact strip, corner bores and rear trim. Delivery colour remains unverified.
<!-- oomp:readme:end -->
