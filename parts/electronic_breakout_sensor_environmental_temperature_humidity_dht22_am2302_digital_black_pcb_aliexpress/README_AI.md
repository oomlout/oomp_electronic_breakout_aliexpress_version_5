<!-- oomp:readme:start -->
# DHT22 AM2302 temperature and humidity module · AI notes

Part ID `electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/169c9f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress) · BIP39 **bird top useful project** · MD5-6 `169C9F`

[Exact item](https://www.aliexpress.com/item/1005012659003301.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 13.9 × 28.09 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/dht22_am2302/digital/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress`.

## Evidence and checks

Seller title and image identify DHT22 AM2302 sensor on a three-pin black carrier.

**Scale** · Gallery 3 rear, face-on within two pixels. Edges near 99 and 100 px across and 201 px long. Header joints project to 2.47 and 2.61 mm gaps using assumed 2.54 mm pitch. Three empty rings span 5.15 mm, outer sensor leads 7.91 mm. Reading allowance 2.35 by 4.10 mm before pitch error. Stock 1.6 and square corners assumed. Material, router radius and tolerances unknown. Verify 1.16 mm header to edge.

**Check** · Gallery 4 rear 800 square corners &#91;538,384&#93; &#91;472,493&#93; &#91;243,365&#93; &#91;309,258&#93; mapped to this rectangle then mirrored once. Solder bases &#91;275,334&#93; &#91;287,316&#93; &#91;300,296&#93;, H1 &#91;326,337&#93;, open triplet &#91;374,397&#93; &#91;386,377&#93; &#91;398,357&#93;, flanking pair &#91;436,439&#93; &#91;472,378&#93; differ by under 0.2 mm from gallery 3. Allow 3 px for oblique reading. Checks position and revision only, not absolute scale.

**Openings** · H1 inner width 19 px gives 2.65 mm excluding annular metal. No second PCB bore in the detail series. A to D trace square window inside white silk. Straighten opposite sides. Gallery 4 bright opening &#91;485,401&#93; &#91;462,439&#93; &#91;422,417&#93; &#91;446,379&#93; gives about 4.9 by 4.8 mm displaced up to 0.9 mm, possibly parallax to the white body. Verify router corners and roughly 1 mm from left ring centre to cut. Circular silk around the window is not a circular board cut.

**Clearance** · Gallery 3 tab opening near &#91;398,515&#93;, end near &#91;398,537&#93;. Apparent extension about 9.6 mm. Gallery 2 body about 244 px across vs 222 px PCB at double zoom. Approximate width 15 mm. Assume centred case and allow lateral offset. Reserve room for tab above, grille, rear passives and projecting pins. Tab bore is in plastic. Omit it from PCB and do not locate a fastener from the housing estimate.

Sensor tab at top, plus left. Millimetres right and down from bare upper left. Bore right and up from centre.

### Connector study · 2026-12-27 · 1PCS

Nextronics Store 1005012659003301. Selected and read back Color 1PCS, a quantity selector. This study covers the single PCB bore version in gallery 2 to 6 and all six expanded Description panels. Gallery 2 and panel 1 show the vented white sensor and separate jumper sockets. With sensor up the front marks are + I/O - and the rear reads + OUT - after reflection. Gallery 3, 4 and 6 show three header joints, C1, R1, four sensor joints, a row of three unused rings, a pair flanking a square window inside a circular outline with plus at left, empty R2 and a vacant three-pad component site. Gallery 5 shows bent pins. Gallery 1 cover has OUT on front, a red wire and an EXTRA opening beside minus. Do not combine it with the detailed photos. No revision choice offered. Description panel 3 confirms no extra corner opening. Gallery 3 to 6 repeat in panels 2 and 4 to 6. No manual seen. Seller gives 38 by 15 by 10 mm, 3.3 to 5 V, 0 to 100 percent RH within 2 percent RH and -40 to 80 C within 0.5 C. Response claims under 5 and 20 seconds respectively. Hall Sensor and Metal entries do not identify this sensor or the laminate.

Check received revision before use. Cover differs. Verify pitch, opening, window, tab, supply order and unused contacts on sample. Seller figures are claims only. Cable colours do not establish mapping.

### Physical checks

- Verify PCB and sensor dimensions, mounting hole, cable connector and three signal labels.
- Separate bare PCB dimensions from overall 38 x 15 x 10 mm and establish physical header order.

Header then empty triplet then window pair, each left to right. Sensor up, plus left. One-bore detail version. POS DATA NEG then A1 to A3 and B1 B2. Rear solder joints and open rings reflected to front.

Vents up, bent pins below. Cable shown separately. Keep housing and tab unobstructed. Short and long OOMP three-way right-angle headers have matching candidate grid, symbols and STEP. Bend and drills unknown. No local DHT22 match. The two spare groups look like alternate component sites. Record as locations only. R2 and unpopulated three-land pattern are component pads, no evidence of user jumpers. Sensor revision, R1 value, C1 value, spare nets, polarity and cable wiring.

### Seller gallery

- White vented sensor on a black PCB with three exposed header pins and a supplied three-wire cable.
- A mounting hole is visible near the header end.
- Seller description states overall size 38 x 15 x 10 mm and 3.3–5 V; whether length includes projecting sensor tab is unclear.
- Seller names VCC, GND and Data but does not map them to the physical three-pin header.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
