<!-- oomp:readme:start -->
# VL53L0X V2 time-of-flight distance sensor breakout · AI notes

Part ID `electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a351c4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress) · BIP39 **person mixed crumble curious** · MD5-6 `A351C4`

[Exact item](https://www.aliexpress.com/item/1005008119148487.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 12.5 × 25 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/distance/time_of_flight/vl53l0x/v2/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress`.

## Evidence and checks

Selected VL53L0X V2 option and seller listing title identify the module; gallery shows purple PCB with six pads and separate header.

**Initial** · Seller dimension image claims 25 by 12.5 mm; verify orientation and whether mounting ears are included before modelling.

**Estimate** · Raw FRONT and BACK in one description panel. Allow 2 px for front edges, 3 px for blur and slight rear slope. X scales about 0.069 and 0.070 mm per pixel, Y 0.0674. Reading errors about 0.28 and 0.43 mm before lens and scale uncertainty. Host intervals 2.49 to 2.56 mm in both views. Bore spacing about 20.1 mm.

**Limits** · Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal levels and header fit on a specimen. Material, stack and tolerances unknown.

**Profile** · Front shoulders at image X525 and 760. Ear width about 74 px, bore about 50 px. Approximate semicircles R2.5 with square roots, small transition fillets unresolved. Use common X6.4 within front and rear uncertainty. Nominal radial web 0.8 mm.

**Optics** · Front package projects around image X607..681, Y439..489. Approximate centre X8.3 Y12.5 mm. Optical aperture, field of view, height and keepout unknown.

Sensor face, VCC at upper left, XSHUT below. Origin upper left, mm, X right, Y down. Bore offsets from centre, Y up.

### Connector study · 2026-12-23 · Color: VL53L0X V2

- Exact HONGWEIWEI VL53L0X V2 selection. Gallery 1-7, option magnifier and expanded description and specifications. HW-843, VL53L0XV2 and six legends match FRONT panel. BACK has three small parts near HW and the same single row. Straight header shown loose.
- Selected option and gallery 7 have extension lines outside both rounded ears. Face-on FRONT spans 371 px including ears and about 235 px between main shoulders, at 181 px width. Only full span is close to the stated 2:1 aspect. BACK spans 371 by 179. Rotated front clockwise and back counterclockwise before mirroring rear once, matching corner dot.
- Use printed VCC GND SCL SDA GPIO1 XSHUT. Adjacent generic table adds VDD and VIN and switches data and clock order, so do not copy its electrical claims. Seller says 2 m and 3.3 to 5 V. Ratings, logic and actual sensor unconfirmed.

Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal levels and header fit on a specimen.

### Physical checks

- Verify board dimensions, mounting-hole geometry, connector labels, pitch, sensor marking and electrical characteristics against a physical sample.
- Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal levels and header fit on a specimen.

Horizontal rows left to right, vertical rows top to bottom. Sensor face, VCC at upper left, XSHUT below. Front silk order. Check supply, logic and XSHUT before connecting. Raw FRONT and BACK in one description panel. Allow 2 px for front edges, 3 px for blur and slight rear slope. X scales about 0.069 and 0.070 mm per pixel, Y 0.0674. Reading errors about 0.28 and 0.43 mm before lens and scale uncertainty. Host intervals 2.49 to 2.56 mm in both views. Bore spacing about 20.1 mm.

Sensor face, VCC at upper left, XSHUT below. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin has symbol, model and footprint. Similar spacing cannot establish hole or plating dimensions. Header is loose. Survey centres only. Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal levels and header fit on a specimen.

### Seller gallery

- Seller states IIC communication, 3.3 to 5 V supply and 2 m measuring distance.
- Purple board has mounting ears and six pads with a loose header shown.

### Discrepancies

- Platform AI overview claims 4 m but seller description states 2 m; do not rely on AI overview.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
