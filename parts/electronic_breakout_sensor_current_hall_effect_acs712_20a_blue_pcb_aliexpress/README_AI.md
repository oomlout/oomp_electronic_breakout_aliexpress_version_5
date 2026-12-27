<!-- oomp:readme:start -->
# ACS712 20 A current sensor module · AI notes

Part ID `electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/1350b4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress) · BIP39 **battle mad casual lobster** · MD5-6 `1350B4`

[Exact item](https://www.aliexpress.com/item/1005009250838607.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 31 × 13 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/current/hall_effect/acs712/20a/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress`.

## Evidence and checks

Selected ACS712-20A option is distinct from 5A and 30A options; photo shows blue board with green terminal and three-pin header. Chip range marking is not legible.

**Scale** · Seller states the same 31 x 13 mm PCB in all three range sections. No instrument measurement or tolerance. Square corners and 1.6 mm thickness are illustrative. Material unknown.

**Registration** · Gallery 2 front and gallery 4 rear are distinct oblique views at 800 x 800 px. Use the near PCB surface in each. Project the front independently from its four blue corners to the stated rectangle using a planar homography. The isolated plated via between the IC and passives is excluded from both fits. It is not a mounting hole or a connector. In the raw front image it projects to (12.96,6.95) mm. Both photos show the terminal on the right, so reflect Y for the rear check (12.96,6.05). The observed rear position gives (13.06,5.95), about 0.14 mm apart. Allow 0.6 mm for two views with roughly 3 to 4 px corner ambiguity at up to 0.1 mm/px. This tests registration independently of the rear corner fit, not the absolute seller dimensions.

**Front reference** · {&#x27;image&#x27;: &#x27;Gallery 2, as supplied, header left&#x27;, &#x27;corners_px&#x27;: &#91;&#91;177, 194&#93;, &#91;762, 402&#93;, &#91;657, 605&#93;, &#91;48, 371&#93;&#93;, &#x27;corners_mm&#x27;: &#91;&#91;0, 0&#93;, &#91;31, 0&#93;, &#91;31, 13&#93;, &#91;0, 13&#93;&#93;, &#x27;via_px&#x27;: &#91;349, 375&#93;, &#x27;via_mm&#x27;: &#91;12.96, 6.95&#93;}

**Orientation** · Turn gallery 2 through 180 degrees for the study. Keep gallery 4 upright and mirror X once. The header then lies on the right. The D1 end is above the C2 end.

**Contacts** · Use solder fillet bases, not projecting tips. J1 gaps 2.72 and 2.56 mm with 0.11 mm X spread. Average to 2.64 mm for the three-pin drawing. J2 gap 5.45 mm with 0.12 mm X spread. Estimate centres only. Solder obscures drills and copper boundaries. The nominal 1.1 mm J1 centre-to-edge distance is not a copper clearance. Repeated photos do not add independent measurements.

**Limits** · Photo estimates only. The calculator gives a 1.21 mm reading allowance before lens distortion or reference tolerances. This exceeds the narrowest header edge margin. Verify joint centres, PCB dimensions, clearances and heights on a sample.

Component face, green terminal left and black header right. Upper left origin in mm, X right and Y down. Bore offsets would be centre relative with Y up.

### Connector study · 2026-12-26 · ACS712-20A

- Selected ACS712-20A in place of the default 5A at Weinuo Module Store. Four full-size gallery images and two relevant description photos. The selector is text only.
- Gallery 1 and 2 show GND OUT VCC with the black header at left. In study orientation the order from top is VCC OUT GND. Green terminal has two unlabelled positions.
- Gallery 3 and 4 show five rear solder joints and one small plated via. Description pictures repeat the two views. No mounting pattern visible.
- Front U1 appears ACS712T ELC-30A. R1 appears marked 102. D1 and C1/C2 are visible. Expanded specification describes an analog Hall sensor. The 20A description supplies the PCB size but the JAV-01 manual is generic.

Sample needed for actual range, current direction, supply, isolation, fit and terminal ratings. Five positions are estimates only.

### Physical checks

- Check fitted device marking and sensitivity for the 20 A range, terminal current rating, isolation, board dimensions and pin order.
- Measure the PCB, five joint centres and hole sizes, header overhang and terminal envelope. Confirm current direction and continuity before connection.

Header first, then terminal. Each row reads top to bottom. Component face up, green terminal left and header right. J1 VCC OUT GND at right. J2 T1 T2 at left, direction unknown. Seller PCB dimensions and projected rear solder joints. Check against a sample.

Component face up, terminal left, header right. Local electronic_connector_header_2_54_mm_pitch_through_hole_3_pin and electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm have symbols, 1x3 and 2x1 machine-solder footprints and STEP models. Estimated gaps do not establish 2.54 or 5.00 mm pitch, terminal family, pin numbering, drills or body fit. Neither candidate is fitted in CAD. Verify range, component values, current direction, isolation, screw rating and wiring on the actual board.

### Seller gallery

- High-current terminal is at one end and VCC, OUT and GND signal header is at the other.
- Range selection is based on seller option, not independently verified chip marking.
- Seller description for the selected ACS712-20A claims a 31 x 13 mm PCB, 5 V supply, 100 mV/A sensitivity and VCC/2 output at zero current; these are seller claims.
- Selected image shows fitted three-pin header labelled GND OUT VCC and a two-position high-current screw terminal. Chip marking, terminal direction and ratings require confirmation.

### Discrepancies

- The selected text is ACS712-20A but the shared front image appears marked ACS712T ELC-30A. Do not infer the fitted range or sensitivity from selection alone.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
