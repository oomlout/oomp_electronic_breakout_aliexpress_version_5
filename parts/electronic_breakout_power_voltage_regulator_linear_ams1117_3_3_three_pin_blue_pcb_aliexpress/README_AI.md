<!-- oomp:readme:start -->
# AMS1117-3.3 three-pin regulator module · AI notes

Part ID `electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/427f26](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress) · BIP39 **draw weird pluck army** · MD5-6 `427F26`

[Exact item](https://www.aliexpress.com/item/1005008499370031.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 8.6 × 12.33 mm

[Taxonomy record](../../navigation/electronic/breakout/power/voltage_regulator/linear/ams1117_3_3/three_pin/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies AMS1117 and selected option image explicitly labels AMS1117-3.3V; blue PCB with three-pin header is shown.

**Seller** · Expanded description lists 3.3 V module size 8.6 x 12.33 mm; treat as provisional PCB dimensions. Its 5 V paragraph describes a different 25 x 11 mm board and two-pin connectors.

**Estimate** · Selected image shows a three-position fitted header on the short end; center at y=10.3 mm and x=4.3 mm assumed from photo, with 2.54 mm pitch candidate.

**Limits** · Measure board and header positions, pitch, orientation, copper and projection. Thickness 1.6 mm and square corners assumed. Seller current and input limits are unverified and thermal performance must be tested.

Component face up, header at bottom; connector and bodies from upper left, +X right +Y down, mm.

### Connector study · 2026-12-23 · 5Pcs 4.5-7V to 3.3V

- Selected option shows AMS1117-3.3V modules, three fitted bent pins and legends GND OUT VIN. Rotating the front photo with pins downward gives VIN OUT GND left to right.
- Expanded seller description gives 8.6 x 12.33 mm for 3.3 V module, versus unrelated 25 x 11 mm and two-pin interface described for 5 V version.
- Seller calls module buck but AMS1117 is a linear regulator; its 800 mA claim is unverified and thermal limitations matter.

Confirm exact board size, header position, pin order, device marking and safe thermal and voltage limits.

### Physical checks

- Confirm device marking, pin order and pitch, physical dimensions, thermal performance and safe input and output limits on a sample.

VIN OUT GND left to right based on rotated seller image; physical pad number unverified. Component face up, pins at bottom, VIN at left. VIN OUT GND Seller 8.6 x 12.33 mm module claim; connector center photo-estimated with 2.54 mm pitch assumed.

Component face up, pin header at bottom, VIN at left. Local 2.54 mm three-pin header is a candidate; bent projecting tails represented by clearance solids, not the straight 3D model. Confirm exact dimensions, input/output characteristics and thermal capacity on a physical specimen.

### Seller gallery

- Seller lists separate 3.3 V and 5 V options and the selected option is the 3.3 V version.
- Seller calls the product a buck module; AMS1117 is a linear regulator, and output capability depends on heat dissipation.

### Discrepancies

- Seller uses buck terminology for the AMS1117 regulator; verify fitted device and circuit.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
