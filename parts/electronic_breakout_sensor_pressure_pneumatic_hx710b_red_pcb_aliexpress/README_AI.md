<!-- oomp:readme:start -->
# HX710B pneumatic pressure sensor · AI notes

Part ID `electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/c9977a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress) · BIP39 **sister rookie poverty purse** · MD5-6 `C9977A`

[Exact item](https://www.aliexpress.com/item/1005012408575051.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 19 × 18.37 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/pressure/pneumatic/hx710b/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress`.

## Evidence and checks

Single item. Gallery 1 shows AVIA HX710B, gallery 4 confirms pressure port and six sensor legs. Different from HX711 load cell module.

**Source** · Description 1 Product Size with port left. Provisional nominal envelope, 18 mm span ambiguous. Manual measurements without tolerance.

**Fixing hole diameter mm** · 2

**Fixing holes** · 2

**Scale** · D1 width arrow 19 mm. D1 overall height 295 x 19 / 305 = 18.38 mm. G6 mirrored rear gives 467 x 19 / 483 = 18.37 mm. Use the higher-resolution rear estimate. The 18 mm annotation appears rounded across the ears despite its arrows ending at the straight shoulders, which measure only about 13.8 mm. Allow 2 px at each edge plus unknown seller tolerances.

**Tabs** · G6 body y 308 to 659 in a 250 to 717 extent. Tab crowns x 456, roots near x 380 and 532. Approximate each tab by one arc through its crown and omit small root fillets. Square outer corners and 1.6 mm thickness assumed. Bore diameter 2 mm per D1, G6 appears closer to 2.2 mm. Check webs on a sample.

**Extra openings** · G6 two inner rims about 30 to 31 px across, approximately 1.2 mm. G1 also shows these openings. Keep as internal cuts C1 and C2, unrelated to the capacitor references. Function unknown. Estimated 0.15 mm left web is within image uncertainty. Verify before fit.

**Pitch** · G6 202 px over three gaps gives 2.65 mm pitch, D1 about 2.64 mm. Model the observed row. A nominal 2.54 mm strip would differ by about 0.33 mm across the row. Check physical pitch and housing before selecting a footprint.

**Drawing orientation** · Rotate the seller front and rear views by half a turn to clear the fixing label lanes. Raw G6 and D1 readings above refer to the original orientation. The photo coordinates below use rotated full frames, x = width - 1 - original x and y = height - 1 - original y. Mirror the rear as usual. The narrow web is now on the right.

Port right. Top-left mm, +Y down. Mounting offsets in mm from centre, +Y up.

### Connector study · 2026-12-31 · Single HX710B pressure sensor module

- EstarDyn Factory Store, single HX710B listing. Specifications identify Estardyn and Sensor. Seven gallery and four expanded description image IDs matched the saved media. G1 and G4 show HX710B, R2 and C1. G2 and G5 show separate straight and bent four-pin strips.
- D1 dimensioned component face and G6 reverse agree on GND SCK OUT VCC top to bottom, with the two fixing ears above and below. G1 and G6 show two further small openings beneath the sensor, purpose unconfirmed.
- D1 states a 5 kohm bridge, 0 to 40 kPa, 2.5 mm hose and 3.3 to 5 V. Verify before use. Raw counts require calibration.

### Physical checks

- Resolve tab radii, straight body height and overall height, fixing centres, header pitch, thickness, sensor code, hose clearance and two small openings.

Local top to bottom. Hose port right, VCC at upper left. Left edge from VCC to GND. Bare holes on left. Strips separate.

Port on the right, bare four-way row on the left. Both alternate header strips omitted. electronic_connector_header_2_54_mm_pitch_through_hole_4_pin has 2.54 mm pitch, a rectangular first pad and 1 mm drills. Actual all-round row on G6 has uncertain pitch and drilling. No exact sensor match. Check input range, calibration, hose fit, supply and digital levels. No internal routing model.

### Seller gallery

- Seller panel 1 describes a 5 kΩ bridge, 0 to 40 kPa, 2.5 mm hose and 3.3 to 5 V. Raw readings require calibration.
- Gallery 2 shows loose straight and angled strips. Gallery 6 shows two additional small openings behind the sensor.

### Discrepancies

- Panel 1 states 19 x 18 mm but 18 mm arrows stop at straight body while image proportions suggest overall span across ears. Do not infer centres or body height from arrows.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
