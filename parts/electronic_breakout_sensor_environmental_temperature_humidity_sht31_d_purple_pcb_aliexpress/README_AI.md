<!-- oomp:readme:start -->
# SHT31-D temperature and humidity breakout · AI notes

Part ID `electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d84728](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress) · BIP39 **success deer damp defy** · MD5-6 `D84728`

[Exact item](https://www.aliexpress.com/item/1005006939280040.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 9.95 × 12 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/sht31_d/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress`.

## Evidence and checks

Seller offers distinct SHT30-D, SHT31-D, SHT35-D and SHT4x options; selected option says SHT31-D and image shows SHT3X-labelled purple board. Fitted chip marking is not legible.

**Outline** · Use purple surface only. 355 x 429 px gives 9.95 x 12.02 mm with reading errors 0.53 and 0.60 excluding pitch uncertainty. Allow about 7 px rounding at corners. Assumed 1.6 mm stock. Material and tolerances unknown. Do not derive height from grey edge.

**Spacing** · Selected front VIN to SDA 272 px. Gaps 91, 90, 91 with 1 px vertical drift. Upper pair 90 px projects to 2.521 vs 2.54 mm. Corroborates relative spacing only. IC body about 90 px square at X 308 to 398, Y 406 to 496 projects to 2.52 vs expected 2.5. A 2 mm header hypothesis gives 1.99. Elevated moulding excluded from calibration. No independent dimensions for this carrier.

**Opening** · White core X 127 to 237 at Y 395 and Y 341 to 450 at X 182, about 3.1 mm. Exclude surrounding ring. Top and left webs about 0.8 and 1.05. Check plating, fastener function and head clearance to gold disc at &#91;4.57,4.29&#93;. Front disc about 43 px. No rear view to resolve it.

**Contacts** · Lower annuli about 64 px across at about 32 to 33 px from bottom edge. Copper clearance unresolved. Two upper annuli about 54 px across. Gold dot near bore has no visible opening. Ignore tiny masked vias as connector evidence. No continuity inferred.

Sensor side up, VIN lower left. Positions right and down from top left. Bore offset right and up from centre, mm.

### Connector study · 2026-12-27 · SHT31-D

YX Electronic Components Store item 1005006939280040. Changed Color from SHT30-D to SHT31-D and verified gallery 8 caption SHT31. Eleven gallery positions. 1 and 2 compare two distinct layouts, 3 is the four-hole SHT4x, 4 is the SHT3X face, 5 and 6 show SHT40 and 41. Options 7 to 11 show SHT30, 31, 41, 35 and 40 respectively. Expanded seller panels 1 to 5 show SHT30, 41, 31, 40 and 35. Same SHT3X image reused, no reverse or dimensions. The separate strip has six pins. Specifications give SZYTF and N/A supply. Seller describes 2.5 to 5 V and ADR, RST and ALR without positions. Four lower holes read VIN GND SCL SDA. Above the sensor are two holes. Separate solid gold disc below the large rim could be a fiducial. No signal assigned.

Provisional 2.54 mm pitch, seven drawing-only positions. Measure the assembly, board, contacts and opening. Verify actual sensor variant, auxiliary functions, rear components, supply, pull-ups and address.

### Physical checks

- Identify the two extra contact functions and board-specific connections, and measure board outline, hole and pad positions.
- Verify actual fitted sensor chip identity and safe board supply range.

Lower row left to right, upper pair left to right, then gold disc. Sensor up, large hole upper left. VIN lower left. VIN GND SCL SDA then A1 A2 then P. Assumed pitch. Header loose and omitted.

Sensor above SCL and SDA, loose strip omitted. Leave vent open. OOMP four and two position straight header symbols, machine-solder grids and STEP available. Both 2.54 mm. A single straight six-way strip cannot fit the split layout intact. Upright versus bent mounting undecided. Four-way 1.7 mm land would leave only about 0.05 mm to bottom edge. Actual copper, drill, pitch and edge gaps unknown. Mark positions only, with separate aliases for unverified auxiliary points. Device suffix, voltage, address, pull-ups, rear population and function of extra gold disc.

### Seller gallery

- Purple board has one large mounting hole and a four-pad row labelled VIN, GND, SCL and SDA.
- Seller option identifies SHT31-D, but common SHT3X board artwork alone cannot distinguish the sensor variant.
- Selected image also shows two additional exposed contacts beside the sensor, with no readable labels or mapping.
- Seller description lists ADR, RST and ALR functions and claims a 2.5-5 V power range, but does not map them to the two visible extra contacts.

### Discrepancies

- Seller describes three auxiliary pins (ADR/RST/ALR), while selected image shows two unlabeled extra pads; their physical mapping is unresolved.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
