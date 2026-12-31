<!-- oomp:readme:start -->
# NAU7802 I²C bridge ADC · AI notes

Part ID `electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/e2703d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress) · BIP39 **tiny limit farm second** · MD5-6 `E2703D`

[Exact item](https://www.aliexpress.com/item/1005011531954896.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25.5 × 22.8 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/load_cell/amplifier/nau7802/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_load_cell_amplifier_nau7802_black_pcb_aliexpress`.

## Evidence and checks

Sole option. Gallery 4 shows Nuvoton NAU7802 marking, two loose two-pole terminals and six-pin strip. Gallery 3 confirms NAU7802 and 0x2A. Different from HX711.

**Basis** · Gallery 5 gives 25.5 x 22.8 mm. Hole centres approximately x 2.45,23.05 y 2.5,20.3 and bores about 3 mm; bridge row x 7 y 3.8 with approximately 3.5 mm spacing; header x 6.4 y 20.4 with 2.54 mm assumed pitch. Side socket solder contacts estimated x 4 and 21.5, first y 9.3, 1 mm pitch.

**Uncertainty** · All positions, hole diameter, pitch and socket dimensions are photo estimates; measure hardware. Thickness and corner radii illustrative.

Component face bridge terminals at top, header bottom. Contacts use top-left origin X right Y down; mounting holes use centre origin X right Y up.

### Connector study · 2026-12-29 · NAU7802 ADC with loose terminals

Single NAU7802 option with loose two-pole terminal blocks and six-pin strip. Dimensioned gallery 5 shows 25.5 x 22.8 mm PCB, four corner holes, bridge and header rows, and two side I2C sockets.

### Physical checks

- Check terminal and header pitch, AV function, polarity, second channel access, corner hole offsets, connector heights and cable clearance.

Both rows left to right; side contacts top to bottom. Component face, bridge row top, host row bottom. Bridge A+ A− E− E+; host VIN AV GND SCL SDA DRDY; side socket assignments unverified. Approximate contact markers only; loose terminal blocks and header omitted.

AV function, signal polarity, side-socket contact order and supply limits need confirmation; seller claims 2.7–5.5 V but rear says 3–5 V logic.

### Seller gallery

- Four corner holes and two side receptacles. Rear labels Red Black White Green across bridge row in reverse view. Seller drawing states approximately 4.3 g.

### Discrepancies

- Two ADC channels claimed, only one bridge terminal group visible. Rear says 3–5 V logic while text gives 2.7–5.5 V. Five mm listed height excludes or may exclude loose hardware.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
