<!-- oomp:readme:start -->
# SW-420 vibration switch module · AI notes

Part ID `electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/600e97](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress) · BIP39 **gas input shoe romance** · MD5-6 `600E97`

[Exact item](https://www.aliexpress.com/item/1005008554781036.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 32 × 14 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/vibration/switch/sw_420/comparator/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies normally closed SW-420 vibration module; photo shows blue PCB with cylindrical vibration switch, trimmer and three-pin header.

**Outline** · Description 1 horizontal dimension from x139 to 670 excludes pins. Vertical y26 to 254 reaches just above the laminate, potentially including the sensor lead. Blue extents x141 to 669 and y32 to 254 give 13.45 mm at 32 mm length. Keep seller nominal 14 with about 0.6 mm height uncertainty. Rear aspect ratios about 2.36 also suggest nearer 13.5. Corners treated as square. Stock 1.6 assumed, material and tolerances unknown.

**Check** · Allow 3 px for solder centres and edges, about 0.25 mm per pick. Check outer joints within 0.55 mm of the 5.08 candidate, or H1 within 0.65 mm including the front reading. Rear gallery 4 and 5 spans 5.37 and 5.42 mm. Both are long against the candidate. At 13.45 height they would become 5.16 and 5.21. Panel 1 projects post centres y103 to 188 at about 5.15 mm by horizontal scale. Keep 2.70 mm nominal image spacing for markers only. Never use as a drill grid. Rear switch joints S1 and S2 and trimmer triangle P1 to P3 agree between views within about 0.25 mm. Masked vias excluded.

**Opening** · Description 1 centre &#91;260,140&#93; and white inner x231 to 288 at y140, about 3.45 mm. Do not measure the grey wall. Front at 7.2 right and 6.8 down agrees with both rear estimates near &#91;7.3,6.75&#93;. Estimated opening, confirm function and screw head clearance to both LED packages, leads and traces.

**Auxiliary** · Two extra round lands between the switch ends. Gallery 5 at &#91;195,403&#93; and &#91;213,428&#93; appear unfilled, gallery 4 may have solder at one or both. Mark as possible alternate switch seats, distinct from the outer fitted switch leads. Unknown net and drill. No external connections inferred from schematic.

Component side up with posts left, trimmer below comparator. X right, Y down in mm from top left. Mount offset right and up from centre.

### Connector study · 2026-12-27 · Sole pictured SW-420 module

HONGWEIWEI Factory Store item 1005008554781036. No variant selector. Five gallery images. Composite 1, fronts 2 and 3, reverse 4 and paired views 5. Blue SBX with horizontal SW-420 and three bent pins. Expanded Description 1 gives 32 and 14 mm arrows. Panel 2 assigns digital output, negative and positive from top down with posts left. Gallery 3 reads DO, ground symbol and VCC in this orientation. Panel 3 shows the same sequence left to right with pins down. This corrects the earlier provisional reading of + in the middle. Seller prose is a function list only. Panel 4 shows an LM393, output pull-up to supply and switch input. Panels 5 to 8 repeat gallery 1, 2, 4 and 5. Specifications and prose give 3.3 to 5 V.

Five drawing positions. Verify supply compatibility, DO idle state, pull-up, fitted pitch and switch-end pair. Check board size and hole on sample before using the outline or placing hardware.

### Physical checks

- Obtain a clear physical header pin order and measure PCB outline, mounting hole, sensor height and trimmer access clearance.

Left header top to bottom. Rear lands seen through front. Component side up, pins left, trimmer below IC. DO GND VCC then A1 A2. Posts project left. Check actual pitch.

Header projects left. Leave access above trimmer. Keep sensor body clear. OOMP right-angle short and long pin candidates have symbols, machine solder footprints and STEP. Both give 2.54 spacing. Image estimates of 2.63 to 2.75, unverified edge offset, bends, overhang and hidden drills do not distinguish the variants. Retain drawing positions only. Actual switch and comparator variants, polarity, thresholds and output high voltage.

### Seller gallery

- Top-adjust trimmer sits between the vibration switch and header and requires screwdriver clearance.
- The board has one visible mounting hole near the header end.
- Expanded description lists VCC, GND and DO and states 3.3-5 V, but does not relate its numbered list to the physical orientation of the fitted header.
- No PCB dimensions are supplied; selected gallery photos are oblique and connector silkscreen is not reliably legible.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
