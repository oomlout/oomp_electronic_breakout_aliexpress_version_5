<!-- oomp:readme:start -->
# KY-003 Hall magnetic switch module · AI notes

Part ID `electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a0f7c7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress) · BIP39 **path sail sibling system** · MD5-6 `A0F7C7`

[Exact item](https://www.aliexpress.com/item/1005006396288261.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 14.62 × 18.49 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/magnetic/hall_switch/ky_003/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_magnetic_hall_switch_ky_003_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies KY-003 Hall sensor; image shows a black PCB with three-pin header and a three-lead sensor package extending from the opposite edge.

**Scale** · Gallery 3 almost normal rear face, rotate then reflect X once. Approximately 264 by 334 px excluding edge thickness. Rear header intervals 45.7 and 46.1 px with under 1 px drift. 2.54 assumption yields 14.62 by 18.49 mm, reading allowances 1.38 and 1.65 mm excluding scale and distortion. Auxiliary spans project to 4.98 and 5.03 versus 5.08 nominal. Assume square corners, 1.6 stock, laminate and tolerances unconfirmed.

**Cross check** · Gallery 1 front corners &#91;448,230&#93; &#91;602,444&#93; &#91;334,610&#93; &#91;180,389&#93; projected onto the rear estimate. Bore centres &#91;442,279&#93; &#91;547,426&#93; give &#91;2.19,2.03&#93; &#91;12.19,2.05&#93;. Open lower row &#91;337,393&#93; &#91;363,431&#93; &#91;390,469&#93; gives X 4.63 to 9.71 near Y 11.1. Upper row &#91;433,338&#93; &#91;459,374&#93; &#91;486,413&#93; gives X 4.76 to 9.83 near Y 4.55. Within 0.4 mm of reflected positions. Allow 4 px on oblique face. Header seats concealed on front. Use rear only for model.

**Holes** · Gallery 3 bright inner widths near y292 x429 to 469 and y364 x264 to 306. About 2.3 mm ignoring wall and glint. Estimated outer webs near 1.2 mm. Both webs of each hole fall inside the 1.38 and 1.65 mm reading allowances. Measure before drilling. Check fastener, head and lead clearance physically.

**Clearance** · Rear package about 66 px wide and 51 long. Outermost edge about 90 px past laminate. Other views show different lead lengths. Reserve more room until measured. Three fitted joints between the unfilled rows are component leads. No extra header inferred.

Sensor at top and LED left. Millimetres right and down from top left. Bores right and up from centre.

### Connector study · 2026-12-27 · 1pcs

YouKeyi Store 1005006396288261. Selected and read back Color 1pcs. Gallery 1 and only Description panel show the same black carrier, projecting three-lead package, two holes, LED and R1 marked 102. Header reads minus at left, S at right with sensor at top. Gallery 2 shows a plus beside the middle pin but a different lead extension and silk. Gallery 3 reverse shows three header joints, six open auxiliary holes in two rows and three fitted switch joints. Each open row has a square land at right viewed from the front. Sensor-end row has a minus at right, inner row S at right. Expanded text claims 3144 series with open collector. Specifications say switching transducer. Porcelain entry does not establish PCB stock.

Nine drawing positions only. Assumed 2.54 mm grid. Verify the centre pin, both auxiliary rows, supply, indicator wiring and actual polarity. Measure both bores, all contacts, package extension and board on sample.

### Physical checks

- Identify the centre header contact and verify complete physical signal map by continuity; measure PCB, both holes and projecting sensor package.
- Confirm sensor marking, sensitive face and magnetic polarity.

Left to right on header then lower and upper open rows. Sensor at top, LED left, header below. MIN MID S then B1 to B3 and T1 to T3. Rear joints viewed through front. Pitch assumed.

Header projects below PCB. Sensor extends above top edge on three leads. Both OOMP right-angle three-pin lengths have symbols, 2.54 grids and STEP. Exact bend, length and drilling unknown. Neither matches the two loose rows as fitted hardware. Use observed positions only. Middle pin, output stage, supply limits, auxiliary connections, active face and sensor marking.

### Seller gallery

- The sensor package projects past the edge opposite the three-pin header; the active magnetic face is not established by the image.
- A board mounting hole is visible near the sensing end.
- Expanded seller text claims a 3144-series Hall switch and digital output, but gives no board measurements or complete physical header map.
- Selected photo shows two holes near the sensor end; only S and a minus marking are visible near the three-pin header.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
