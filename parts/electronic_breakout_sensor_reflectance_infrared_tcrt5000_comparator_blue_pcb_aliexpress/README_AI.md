<!-- oomp:readme:start -->
# TCRT5000 infrared reflectance sensor module · AI notes

Part ID `electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/bcc56a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress) · BIP39 **rubber clip prefer broccoli** · MD5-6 `BCC56A`

[Exact item](https://www.aliexpress.com/item/1005006794737606.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 31 × 14 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/reflectance/infrared/tcrt5000/comparator/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies TCRT5000; selected option photograph shows elongated blue board, end-mounted optical sensor, adjustment potentiometer and four-pin header.

**Outline** · Description 1 plan terminates at PCB, 527 x 240 px. Layout H1 at 24.03,6.94 mm. Same trimmer, comparator below it, paired LEDs, bore, right header and two pairs of optical joints identify the quantity illustration in gallery 4. One board only, 306 x 138 px, ratio 2.217 vs 2.214 nominal, H1 at 24.01,7.00. White core 29.36 px equivalent diameter above 180 on all channels, about 3.0 mm. Across central row about 30 px. Plan circle about 51 px or 3 mm. Use 3 mm estimate, not a guaranteed clearance hole. Check plating, screw, head clearance to both indicators and nut. No part tolerances. Assume square corners and 1.6 mm stock. Material unknown.

**Orientation** · Gallery 6 shows rear solder side. Rotate so header left, VCC at top. Map four corners to seller dimensions and mirror X once. Hold out H1 from the dimensioned plan. Limit 0.8 mm for 4 px of blur in a foreshortened image and drawing reading error. Residual about 0.42 mm. Electrica rear uses 0.6 mm at higher resolution, residual about 0.43 mm. These tests support correspondence, not fabrication accuracy.

**Contacts** · Gallery 6 projects X 29.71 to 29.83, Y 2.72 to 10.63, gaps 2.66, 2.57, 2.68 mm. Electrica X 29.68 to 29.82, Y 3.24 to 11.16. Front gallery 4 pin shafts at Y 593, 619, 645, 672 px support centred row but are above laminate. Use X 29.75 and centred illustrative 2.6 mm intervals. Header side margins about 1.25 mm within 2.05 and 1.43 mm reading allowances. Confirm drill, copper, pitch, edge margin and wire clearance. Do not derive X from elevated pin ends.

**Optics** · Gallery 4 four solder joints IR1 to IR4 about 2.64 by 5.28 mm across centred near &#91;3.5,6.9&#93;. Consistent with transverse sensor. Black dome toward VCC and blue toward AO as seen in gallery 5. Visible gap between reverse and sensor housing. Check optical axis, installed height and reach.

Trimmer face with header right. Millimetres from top left, right and down. Bore offsets from centre right and up.

### Connector study · 2026-12-27 · 1 piece

- Kevixun Store item 1005006794737606. Changed 5 pieces to 1 piece and confirmed the sold-out label. Photos still visible.
- Ten positions. Gallery 1 to 4 are pack illustrations with repeated boards, 5 shows both faces of one piece, 6 the rear. Positions 7 to 10 repeat 3, 5, 2, 4.
- Selected gallery 5 and 8 show blue MH-Sensor-Series, VCC GND D0 A0 beside four rear joints. Two indicators, trimmer and four bent pins on component side. Paired optics on reverse.
- Seven Description panels. Panel 1 includes layout above schematic, 2 to 7 repeat gallery 1 to 6. Layout, gallery 4 silk and rear text support physical order, resolving prior unknown. Zero and letter O glyphs similar. Use DO and AO for named outputs.
- Expanded specifications say analog sensor. Description and diagram name both outputs, LM393, TCRT5000, 3.3 to 5 V, DO low on adequate reflection, 1 to 25 mm and M3 fixing. Claims untested.
- Generic one-page JYJD Series manual gives no carrier dimensions or pinout. IC suffix not securely legible.

Check physical pin order, voltages, hole fit, board thickness, bent header position and clearance. Verify lens standoff and actual operating distance.

### Physical checks

- Measure sensor height, optical face orientation, board outline, mounting-hole position and header pitch; verify pin labels and comparator marking.
- Measure bare PCB and hole location, and obtain readable selected-board physical header labels before assigning signal positions.

Top to bottom on the right. Trimmer face. Header right, optical head underneath. VCC through AO. Bent posts exit right. Markers on reverse shown through front.

Trimmer up, four bent posts exit right. Sensing direction out of reverse face. OOMP right_angle_short_pin and right_angle_long_pin 4-pin options both have four pads on a 2.54 mm pitch 1 x 4 grid (three intervals total), symbols and the same horizontal model extending 10.04 mm from pad axis. Gallery 4 shows only about 7.5 mm from joint axis. Straight variant is upright. Candidate 1.7 mm pad with 1 mm drill would leave 0.40 mm nominal at the edge, 0.32 to 0.47 mm over observed centres, within measurement uncertainty. No supporting copper or drill dimensions. Represent four actual joint locations and a separate clearance envelope, not a matched connector. Comparator suffix, optical part manufacturer, trigger threshold, digital and analog levels, actual lead length.

### Seller gallery

- Photograph shows a screw hole near the header end, with the optical sensor projecting from the opposite end.
- Seller offers different pack counts; the single-piece option is currently unavailable.
- Expanded seller description claims an M3 mounting hole, LM393 comparator, VCC 3.3 to 5 V, digital output low with sufficient reflection, and analog output proportional to the receiver circuit.
- Seller schematic names VCC, GND, DO and AO, but its connector drawing does not specify an orientation relative to the selected board photo.

### Discrepancies

- Platform AI gives 2 x 2 x 2 cm, inconsistent with the elongated visible board and not a reliable PCB measurement; selected option photo does not clearly resolve header order.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
