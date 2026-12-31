<!-- oomp:readme:start -->
# TSL2591 I2C lux sensor · AI notes

Part ID `electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/5921a7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress) · BIP39 **float artwork vague alien** · MD5-6 `5921A7`

[Exact item](https://www.aliexpress.com/item/1005012939693194.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18.6 × 16.01 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/ambient_light/i2c/tsl2591/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_ambient_light_i2c_tsl2591_blue_pcb_aliexpress`.

## Evidence and checks

Single listed board. Gallery 5 reads TSL2591 and shows an interrupt pin and 3vo pad. Six-pad row and device legend distinguish this layout from BH1750 and TEMT6000.

G5 front aspect 410 by 353 and G2 rear 417 by 361 suggest height near 16.4 at 19 mm width. Use provisional pitch instead of either rounded height. G5 280 px over five intervals. Near openings roughly 69 px or 3.1 mm. G3-5 show two distinct silver centres, about 22 px (1 mm) at G5, with larger 42 px halos. The left halo runs off the edge and cannot be represented by a complete circular land. Preserve these as unresolved surface features. Marker extents represent only the silver centres, not copper or mask openings. Thickness 1 mm and corner radius 1.85 mm are study assumptions. Verify on sample.

Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.

### Connector study · 2026-12-31 · Single listed TSL2591 with separate header

- A23U Store, one blue board with loose header. All six live gallery IDs match the local capture. Expanded text omits 3vo and gives 19 x 16 x 1 mm. G6 arrows read 19 x 17. No reliable exact stack.
- G5 TSL2591 Lux Sensor, Vin GND 3vo Int SDA SCL. G2 plain reverse with six matching holes, two mounting holes, and smaller vias. Two additional round exposed front features have no labels. No continuity inferred.

### Physical checks

- Resolve board height and thickness, mounting and header dimensions. Check 3vo function, regulator, level shifting and interrupt behaviour.

Local positions in physical order. Optical window up, holes at top. Keep sensor clear. Bottom row Vin to SCL, then the two unlabelled circles. Optical window up, holes at top. Keep sensor clear.

Optical window up, holes at top. Keep sensor clear. Loose strip and six round pads support conditional pitch. OOMP square pad 1 and drill sizes unconfirmed. No exact TSL2591 package identified locally. Verify 3vo, signal levels and both unlabelled spots.

### Seller gallery

- Gallery 2 shows bare reverse and rounded corners. Gallery 5 has four 103 resistors and two three-lead devices. Seller specifies fixed 0x29 I2C address, regulator and 3.3 to 5 V input.

### Discrepancies

- Gallery 6 shows 19 by 17 mm. Seller text reads 1 9mmx16mmx1mm. No reliable substrate thickness or tolerance. Seller pin list omits 3vo.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
