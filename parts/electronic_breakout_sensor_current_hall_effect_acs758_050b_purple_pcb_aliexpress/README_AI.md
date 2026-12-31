<!-- oomp:readme:start -->
# ACS758 050B Hall current sensor carrier · AI notes

Part ID `electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/18def7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress) · BIP39 **boat waste solve usual** · MD5-6 `18DEF7`

[Exact item](https://www.aliexpress.com/item/1005010429092255.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18.03 × 38.22 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/current/hall_effect/acs758/050b/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_current_hall_effect_acs758_050b_purple_pcb_aliexpress`.

## Evidence and checks

Changed 100A to 50A and verified readback. Gallery 1 shows ACS758 with a faint 050B suffix, two large metal conductor legs and an eight-lead device on reverse in gallery 2. Distinct from the blue ACS712 screw-terminal module.

Description item 15 states 38.22 × 18.03 mm. Long axis vertical with IP pair at top. Nominal board dimensions, tolerances unknown. Project G1 and G2 independently. G2 IP- predicts G1 at 6.49,4.37. G1 right bore predicts G2 at 2.14,32.35 before rear reflection. Allow 0.6 mm joint discrepancy for about 4 px per face on angled 13 px/mm images. Largest discrepancy about 0.45 mm. Use G1. Four-way span 7.81 vs G2 7.68, choose nominal 7.62 with centred row. Projected upper rim span at left bore about 3.36, estimate 3.25. Left edge web about 0.31, comparable to reading error. Heavy connection rings approximately 4.3 mm OD and 2.2 mm opening. Assume 1.6 laminate, square corners.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · 50A

- Simple Robot Store. Changed 100A to 50A and confirmed readback. Both live gallery and all three description IDs match. G1 ACS758 faint 050B, IP- left and IP+ right, loose four-way strip. G2 2272C package. D1 is a chip circuit, item 15 states bare board size.
- Six drawing positions only. Shared photography for ranges. Verify actual device marking, limits and isolation separately.

### Physical checks

- Verify full device suffix and range, OU1 versus OU2 functions, eight-lead component, pad and bore centres, pitch, thickness, electrical limits and isolation.

Local positions in physical order. Current lands up, ACS758 front, four signal positions below. Current pair then signal row left to right. Current lands up, ACS758 front, four signal positions below.

Current lands up, ACS758 front, four signal positions below. electronic_connector_header_2_54_mm_pitch_through_hole_4_pin candidate. Loose hardware, no verified drill or current land footprint. Check OU1 and OU2 roles, ratings, isolation and edge web.

### Seller gallery

- Gallery 1 and description 2 with heavy pads at top show IP− and IP+, two large bores near signal end, VCC GND OU1 OU2. Reverse in G2 and description 3 confirms the reflected order and a device marked 2272C.
- Description item 15 gives board size. Item 16 and description 1 show a typical application for the IC only. The two carrier outputs are not explained.

### Discrepancies

- Specifications classify the part as a voltage regulator. Seller title, technical text and case photo support a Hall current sensor. No separate option image for 100A.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
