<!-- oomp:readme:start -->
# INA219 current and voltage monitor breakout · AI notes

Part ID `electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/8b83af](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress) · BIP39 **merit buddy upper office** · MD5-6 `8B83AF`

[Exact item](https://www.aliexpress.com/item/1005007039602344.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20 × 16.4 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina219/dual_side_connector/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress`.

## Evidence and checks

Seller title identifies INA219; image shows red PCB, central R100 shunt, dual side sockets and two terminal holes. Description spells chip INA19, likely a typo, but chip marking is not independently legible.

**Initial** · Seller dimension image gives 20 by 16 mm; description gives 20 by 16.4 mm. Verify physical board before modelling.

**Estimate** · Gallery 6 X 0.087 and Y 0.086 mm per pixel. About 0.3 to 0.4 mm reading uncertainty excluding distortion. Front top corners about 2 mm radius. Lower ear radii about 2.35 mm from 54 px. White bore openings about 33 px. Notches about 14 px wide with tops at Y348. Centre tongue spans X261 to 353 and ends at Y380. Front host pitch about 2.55 mm, terminal span 2.6 mm, tail gaps 0.95 to 1.04 mm.

**Limits** · Check outline, bore diameter and web, socket retention pads, plug keying, power polarity, A0/A1 state, pullups and shunt rating on specimen. Material, stack and tolerances unknown.

**Profile** · Illustrative symmetric circular fits through photographed tangencies. Ear radii 2.35 mm, notch return radius 0.65 mm and tongue fillets about 1 mm. Estimated 0.9 mm radial bore web. Verify before drilling.

Component face, four host positions above R100, ears below. Origin upper left, mm, X right, Y down. Bore offsets from centre, Y up.

### Connector study · 2026-12-23 · Sole pictured red board

- HZWDONE Store single board, gallery 1-6, expanded specifications and description. Front zoom reads A219 and R100. Rear reads INA219 Current Sensor v1.1. Seller text INA19 conflicts with title. Terminal block explicitly excluded. White sockets fitted, four-way strip loose.
- Gallery 5 with ears up reads VCC GND SCL SDA across lower edge. Rotate 180 degrees then mirror X once. Rear A0/A1 link pairs and I2C pullup area are configuration features. No evidence of power polarity or mating pin order.
- Front 6 and rear 5 give 230 px width and 190 or 191 px height. At 20 mm width this gives 16.52 or 16.61 mm. Prefer 16.4 mm description over 16 mm graphic. Shorter alternative shifts bores about 0.34 mm.

Check outline, bore diameter and web, socket retention pads, plug keying, power polarity, A0/A1 state, pullups and shunt rating on specimen.

### Physical checks

- Verify chip marking, terminal orientation, connector families and pitches, shunt, dimensions and ratings on a sample.
- Check outline, bore diameter and web, socket retention pads, plug keying, power polarity, A0/A1 state, pullups and shunt rating on specimen.

Horizontal rows left to right, vertical rows top to bottom. Component face, four host positions above R100, ears below. J2 polarity unknown. J3 and J4 show tails only. Verify plug order. Gallery 6 X 0.087 and Y 0.086 mm per pixel. About 0.3 to 0.4 mm reading uncertainty excluding distortion. Front top corners about 2 mm radius. Lower ear radii about 2.35 mm from 54 px. White bore openings about 33 px. Notches about 14 px wide with tops at Y348. Centre tongue spans X261 to 353 and ends at Y380. Front host pitch about 2.55 mm, terminal span 2.6 mm, tail gaps 0.95 to 1.04 mm.

Component face, four host positions above R100, ears below. OOMP four-way 2.54 mm through header has unsupported copper and is loose. JST SH SM04B-SRSS-TB candidate has 1 mm pads, symbol and model, but neither shell nor anchoring pattern verified. Keep solder tails only. Check outline, bore diameter and web, socket retention pads, plug keying, power polarity, A0/A1 state, pullups and shunt rating on specimen.

### Seller gallery

- Image places the R100 shunt centrally between the side connectors and above the two terminal holes.
- Seller says terminal block is not included and specifies a 0.1 ohm shunt.

### Discrepancies

- Height is 16 mm in image versus 16.4 mm in description; description says INA19 while title says INA219.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
