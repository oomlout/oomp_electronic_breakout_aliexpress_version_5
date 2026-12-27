<!-- oomp:readme:start -->
# KY-024 linear Hall sensor module · AI notes

Part ID `electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/487284](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress) · BIP39 **embody neither around scout** · MD5-6 `487284`

[Exact item](https://www.aliexpress.com/item/1005007037199663.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 35.1 × 15 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/magnetic/linear_hall/ky_024/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress`.

## Evidence and checks

Seller identifies four-pin KY-024 linear Hall module; image shows red fork-ended board with Hall package, blue trimmer and four-pin header.

**Dimensions** · Red arrows span left edge to fork tips and between their outer edges. Ignore header pins, Hall body and top screw. Nominal 35.1 by 15. Assume square external corners and 1.6 stock. Unknown laminate and tolerances. Allow 4 px each for solder blur and sidewall at about 17 px/mm, 0.65 mm for span comparison including rounding. Rear header 7.95 vs candidate 7.62. VR1 to VR3 joints span about 5.11 vs 5.08. Front plus opening &#91;27.93,0.87&#93; vs rear &#91;27.89,0.87&#93;. Reading allowances about 1.34 rear and 0.77 front excluding scale.

**Fork** · A to B opening 9.57 rear and 9.45 front. Return at C and D near X 30.2. Estimate internal R0.7 on rounded transitions, leaving 4.9 mm recess. Straight tips. Verify radius, web around S and G, and sensor projection before fit.

**Opening** · Rear H1 at &#91;8.35,7.43&#93; vs front &#91;8.58,7.76&#93;. Near aperture spans about 3.8 by 4.1 rear, 3.56 by 3.81 front. Model nominal 3.8 at &#91;8.45,7.6&#93;. Check drill, fastener purpose and head clearance to L1, L2 and trimmer. No mounting hardware assumed.

**Contacts** · Rear intervals about 2.63, 2.71, 2.61. Use 2.65 markers. J2 and J3 fork S and G, J4 plus. J5 hole beside R3, J6 rear by trimmer. J7 and J8 lie in upper and lower elongated sensor lands, lower appears soldered. Q1 and Q2 dark rear features between them align with sensor footprint. Verify switch connections from sample. J9 bright disc at lower left may be a fiducial. No contact inferred for small masked vias. J2, J3, J4, J6 and J9 within rear edge uncertainty. Check clearances before drilling.

Pins left and trimmer above IC. X right Y down from upper left in mm. Bore offset right and up from centre.

### Connector study · 2026-12-27 · Sole pictured KY-024 board

Realpoy Electronic Components Wholesale Store 1005007037199663. No variant selector. Six photos. Gallery 1 and 6 show same oblique assembly. 2 and 4 show front rotated, 3 shows HW-484 rear and 5 exposes the comparator marked LM393. Upper VR1 W 104 trimmer, L2 above L1 with header left. Silk AO G + DO. S and G on fork and plus near top. No reliable sensor marking. Expanded Description sole panel labelled KY-024 shows 35.1 and 15 mm and claims single active low output despite both AO and DO labels. Generic KY Sensor Module supply entry and Voltage Regulator type do not resolve this. Linked two-page manual checked. Generic integrated circuit module with empty model field. Earlier outline limitation now resolved.

Twelve drawing-only positions. Check supply range, functions, sensor marking, field polarity, projection, header pitch, edge webs and fit. No internal connections assigned.

### Physical checks

- Measure forked outline, sensor overhang and sensing face, mounting hole and trimmer clearance; implement validated non-rectangular board support.
- Confirm sensor marking and supply range.

J1 top to bottom. Separate positions J2 through J9. Trimmer up. Pins left, sensor right. AO G + DO. Auxiliary positions independent. Estimated from both faces. Rear positions shown through board.

Blue adjuster up. Bent four-pin strip exits left. Hall sensor at right. OOMP four-way short and long right-angle headers have symbols and 1 x 4 grids, 2.54 mm pitch, 1.7 mm lands and 1 mm drill. Both use the same horizontal STEP projecting 10.04 mm from the axis. Rear photo suggests roughly 7 to 8 mm from joints to post ends. Pin length, bend, pitch and drill uncertain. Candidate left clearance 1.15 to 1.37 mm across observed centres. Straight header is upright. Retain surveyed row and independent display bodies. No verified land pattern. Auxiliary functions, LED states, pin levels, comparator identity, voltage and fit.

### Seller gallery

- Sensor projects between the forked end tabs opposite the header; a top-adjust trimmer and central mounting hole are visible.
- Header image includes analog and digital output labels.
- Seller photo shows the fitted four-pin row labelled AO, G, +, DO, in order.
- The Hall package protrudes between two forked PCB tabs; the current generator cannot model this outline.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
