<!-- oomp:readme:start -->
# HC-SR501 adjustable PIR motion sensor · AI notes

Part ID `electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/15216a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress) · BIP39 **benefit area mountain family** · MD5-6 `15216A`

[Exact item](https://www.aliexpress.com/item/1005009308670108.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 32 × 24 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/pir/hc_sr501/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress`.

## Evidence and checks

Selected blue option shows a white Fresnel dome on a blue PCB with two orange trimmers; gallery shows the blue reverse marked HW-416.

**Note** · Seller description claims board dimensions 32 x 24 mm; width is tentatively assigned along the edge with two trimmers based on the photographed board proportions. Verify orientation and dimensions on the selected unit.

**Frame** · HW-416 electronics face up, trimmers along the 32 mm top edge, yellow cap upper right and host at bottom. On the lens photo start at the corner beside the cap and follow the trimmer edge to the left in the raw image. This rotates that view half a turn before the single X reflection. Two trimmers, selector and both bores agree.

**Calibration** · Provisional rectangular bare outline from the seller description. Four lens-side corners set the scale. H2 replaces the front corner hidden by the cap. Reserve H1 on both faces as a check. Front H1 at (1.63,12.05) mm is 0.11 mm from (1.53,12.09) on the lens side. Allow 0.6 mm for two centre readings of roughly 5 px each at about 0.05 mm per pixel. This checks local alignment only. Upper edge observations can differ by 0.8 mm. Reading allowances are 0.99 mm rear and 1.35 mm front (9 px for partly hidden seats). Front control propagation, distortion and seller tolerance are unknown. Material and true thickness unknown. Square corners and 1.6 mm illustrative.

**Bores** · Two open holes show the background on both faces. Near inner rims across the lens image at y 598 from x 202 to 249 and y 336 from x 739 to 786 give 2.15 and 2.21 mm. Front vertical spans at x 265 from y 757 to 806 and x 738 from y 275 to 323 give 2.25 and 2.20 mm. Illustrate both at 2.2 mm using the lens-side centres rounded to 0.1 mm. About 0.4 mm of edge material remains in the drawing, within the reading error. Verify both diameters and webs before drilling.

**Contacts** · Host estimates use the centres of the three insulator seats at PCB level, excluding raised tips. The cap hides two selector posts. Three distinct solder bases along the lens-side edge project to the two capped positions followed by the exposed post. The electronics face also has two separate pairs of silver contacts with white outlines, one pair near the left edge and one just inside the host. Their holes, copper sizes, purpose and continuity are unknown. Use mean measured intervals within each row. No assumed standard pitch.

Electronics face, top left in mm, X right and Y down. Bore offsets from centre, Y up.

### Connector study · 2026-12-26 · Color: HC-SR501-BLUE; Model Number: 1PCS

- SAILBOT Choice Store. Selected HC-SR501-BLUE and 1PCS and rechecked after reload. Zoomed option and gallery 2 and 7 show a blue board with a white faceted dome. Gallery 1 shows several pack quantities.
- Gallery 3 shows HW-416, BISS0001, two orange trimmers, yellow link beside L, three host posts and two other pairs of exposed contacts. No clear mapping for the three host signals.
- Gallery 4 to 6 and 8 show green hardware. The signal and adjustment diagram belongs to that version. The six expanded panels repeat gallery 4, 5, 3, 6, 2 and 1 in order.
- Specifications say Biosensor. Seller claims 4.5 to 20 V DC, below 50 uA quiescent, adjustable delay, L and H trigger modes, 32 x 24 mm PCB and 23 mm lens. No manual seen.

Verify supply, ground, output, polarity, adjustments, link function, timing and clearances on a sample before use. No electrical checks.

### Physical checks

- Measure the blue PCB, lens protrusion and trimmer and mounting-hole positions, and verify the three-pin order.
- Confirm supply range, trigger jumper and adjustment behaviour on the selected board.

Read across from left. Read selector from top. Electronics up. Trimmers at top and host at bottom. Host, selector, left pair and inner pair. Estimated from blue PCB faces. Seller size unverified.

Electronics up with orange trimmers at top and white dome on reverse. Local electronic_connector_header_2_54_mm_pitch_through_hole_3_pin has a symbol, 1 by 3 through-hole footprint and model. Neither the long nor the socket version is supported. Host intervals 2.65 to 2.69 mm and selector intervals 2.60 to 2.70 mm from photos cannot establish nominal pitch, post length, drill, copper or orientation of pin one. No fitted library parts. Check functions, link positions, voltage and all mating clearances on hardware.

### Seller gallery

- Selected blue board has a domed white lens and two orange trimmer controls; the gallery includes both blue and green variants.
- Seller description claims 32 x 24 mm board dimensions and 23 mm lens diameter; these are not measurements of the received unit.
- The green variant diagram labels power, ground and output and the two adjustments; do not assume its orientation matches the selected blue PCB.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
