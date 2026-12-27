<!-- oomp:readme:start -->
# CJMCU-226 INA226 power monitor breakout · AI notes

Part ID `electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/976406](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress) · BIP39 **number cage pair dismiss** · MD5-6 `976406`

[Exact item](https://www.aliexpress.com/item/1005010311920166.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 27 × 20 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina226/cjmcu_226/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress`.

## Evidence and checks

Seller identifies CJMCU-226 INA226; selected no-welding photo shows a red PCB, shunt marked R010 and separate green and blue two-position terminals.

**Initial** · Gallery image states 20.1 x 27 mm; description and artwork say 20 x 27 mm. The longer edge is horizontal in the expanded artwork; artwork R10 versus selected photo R010 requires sample verification.

**Estimate** · Expanded seller artwork, viewport 1253 x 705, bare bounds &#91;125,186,626,558&#93;; photo_measure gives 0.05389 by 0.05376 mm/px and approximately 0.22 mm reading error. Host intervals 2.527, 2.581, 2.527, 2.527 mm; power intervals 5.0, 5.054, 5.0 mm. The 20.1 mm alternative moves the furthest hole about 0.088 mm.

**Mounting** · The 16.00 mm dimension runs from the left PCB edge to the upper bore centre. The lower bore aligns at the same X in the drawing. Both estimated X values round to 16.01 mm from pixels. Use 16.00 mm for the common axis and estimate Y from the artwork. Square corners assumed.

**Limits** · The artwork is illustrative. Verify actual board, shunt marking, geometry, bores, pitch, pads and continuity. Loose terminals and header are not represented as fitted.

Component-side artwork, power holes right; origin upper left, x right, y down. Hole offsets centre-origin, y up.

### Connector study · 2026-12-23 · no welding

- Expanded seller description contains a straight-on dimensioned PCB artwork: 27.00 by 20.00 mm, five host holes and four power holes, two mounting bores; matches the selected red board layout, but artwork marks the shunt R10 whereas the selected photo shows R010.
- Host artwork reads VCC GND SDA SCL ALERT; four terminal hole locations are exposed. Seller description says 3 mm fixing holes and 20 by 27 mm; gallery labels 20.1 by 27 mm.
- Artwork image does not confirm electrical continuity, shunt rating, PCB material or actual supplied hardware.
- Rechecked the no welding option at Shop1105206713 Store. Gallery 4 shows loose hardware and R010. Gallery 6 places the square host pad at ALERT. Gallery 5 shows the bare rear with VIN, GND, GND, VOUT from left to right below the header. Turn that view clockwise until the square host pad is at lower right, then mirror X once. The power legends run top to bottom on the right and agree with the expanded artwork. Gallery 2 shows the fitted variant separately.
- The seller text also spells one terminal CND. Retain the visible GND legends independently. The two loose terminal pairs occupy J2 positions 1-2 and 3-4. This grouping follows the printed divider and does not establish current paths or ratings.

Verify the artwork matches the supplied option, dimensions, shunt, hole centres, power polarity and continuity on a sample.

### Physical checks

- Use continuity checks to establish both terminal pin maps, VBUS wiring and physical header order; verify actual shunt resistance/rating.
- Measure hole centres and verify package contents and clearance.

Both rows top to bottom. Component-side seller artwork, power holes right, host holes left. Host VCC GND SDA SCL ALERT and power VIN GND GND VOUT. Both read top to bottom. Seller dimensioned artwork: 27 x 20 mm, estimated positions with about 0.22 mm reading error.

Component-side seller artwork with host holes left and power holes right; header and two terminals supplied loose. Five-way 2.54 mm header and 5 mm two-way terminal candidates exist, but loose hardware and land dimensions are not verified; nine positions shown as drawings only. Artwork marks shunt R10 while selected image shows R010. Confirm board, dimensions, copper, terminal polarity, continuity and rating on specimen.

### Seller gallery

- R010 marking appears on the centrally mounted shunt; confirm actual resistance before electrical use.
- Two separate two-position screw terminals and a header are shown loose in the selected option.
- Expanded description says PCB 20 x 27 mm, fixing hole 3 mm, 2.7-5.5 V supply and lists VCC GND SDA SCL ALERT and A0/A1, but does not unambiguously assign every physical contact.
- A buyer reports VBUS permanently wired and only high-side measurement; seller claims high- and low-side measurement.

### Discrepancies

- Seller claims high- and low-side sensing; buyer reports fixed VBUS connection limits the board to high-side measurements. Seller describes one terminal in the package while option image shows two loose terminal blocks.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
