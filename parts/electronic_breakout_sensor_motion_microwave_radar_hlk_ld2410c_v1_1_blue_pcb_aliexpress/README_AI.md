<!-- oomp:readme:start -->
# HLK-LD2410C V1.1 presence radar · AI notes

Part ID `electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/c7f1d3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress) · BIP39 **side model ticket mystery** · MD5-6 `C7F1D3`

[Exact item](https://www.aliexpress.com/item/1005013772673692.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 22 × 16 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/microwave_radar/hlk_ld2410c/v1_1/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress`.

## Evidence and checks

Blue option, galleries 1-2 show two patches. Galleries 3-5 identify HLK-LD2410C V1.1 with a fitted straight header and four round rear contacts. Distinct from RCWL-0516.

**Registration** · Seller says minimum 16 x 22 mm without edge arrows. Header edge appears longer. Verify bare outline before assigning axes. No tolerance established.

**Scale** · Seller nominal minimum with Hi-Link Fig 5 edge assignments. G2 and G5 fit distinct edge frames. Allow 3 pixels for solder glare, compression and rim blur and 0.55 mm for span or centre residual on a 16 mm high tilted board. Rounded corners about 1.5 mm from G2 tangent runs near 30 px. Thickness 1.2 illustrative. Material PCB and metal, stack and tolerances unknown.

**Front** · G2 solder bases, not tops. Span 10.341 vs 10.16. Mean 2.585 mm. Use 2.54 pitch about projected centre contact at 11.22, 1.46. Reading allowance 0.83 mm.

**Rear** · G3 insufficient left edge coverage under regulator, excluded from fit. G5 lower right and opposite upper left limits of header footprint at board surface approximately (539,458) and (326,534). Use diagonal midpoint (432.5,496) as estimated central joint registration against projected G2 OUT reflected once. Residual 0.251 mm, subject to silk and perspective bias. Checks orientation only. VIN through GND 7.654 mm. G5 mean 2.551, use 2.55 with X 0.95. Reading allowance 1.17 mm. All four 0.95 mm edge offsets are within reading uncertainty. Check before layout. Front and rear rows are distinct with no common contact IDs. No separate mounting holes apparent.

**Candidate review** · Local electronic_connector_header_2_54_mm_pitch_through_hole_5_pin is straight with symbol, STEP and pad 1 square, pitch 2.54, drill 1.00 and width 1.70. Manual 0.9 mm holes on earlier version disagree. Pin length and underside copper unknown. Reject long and right-angle alternatives. Model fitted body and posts as illustration only. Rear lands are flush. No strip or copper transfer.

Antenna face with TX left, joints at top. X right and Y down from virtual top left in mm. Reflect rear X once.

### Connector study · 2026-12-29 · Blue

GlowLiving Studio Store item 1005013772673692. Blue option active. Rechecked all galleries, expanded description and specs and seller manual against capture 20261229T140558918755Z. D3–8 repeat G1–6. External D1 title and D9 feedback banners viewed separately, D2 unavailable. G2 square TX joint on left, VCC right. G3 and G5 reverse show HLK-LD2410C V1.1 HK-JL, fitted header and four round lands, VIN and GND apparent. Cable detachable. Magnified original G3 and G5 show no legible IC codes or unambiguous central land names.

### Physical checks

- Verify actual edges, corner radius, rear contact names, header pitch, V1.1 supply limits, logic levels, UART and antenna clearance.

J1 left to right, rear J2 projected top to bottom. Antenna face up. TX at upper left of header. TX to VCC, then rear R1 to R4. Posts on rear. Cable omitted.

Five posts below the board. Four adjacent rear lands at left in front projection. Cable excluded. Inspected electronic_connector_header_2_54_mm_pitch_through_hole_5_pin footprint. Different drill in reference manual. No verified OOMP match for rear pads or ICs. V1.1 supply limits, firmware, input tolerance, pad names and continuity, exact ICs, heights and antenna clearances.

### Seller gallery

- Galleries 4 and 6 show a detachable cable. Seller supplies one board and one cable of variable colour, PCB and metal. Rear also marked HK-JL. Four lands include apparent VIN and GND. No independent mounting bores apparent.
- Seller claims stationary and moving presence, Bluetooth and serial setup, 24 GHz, up to 6 m and +/-60 degrees. Description states 5-12 V. Confirm against exact revision before use.

### Discrepancies

- Description gives a minimum size and a generic +/-1-3 cm allowance, unsuitable for PCB tolerances. Supply claim needs independent verification.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
