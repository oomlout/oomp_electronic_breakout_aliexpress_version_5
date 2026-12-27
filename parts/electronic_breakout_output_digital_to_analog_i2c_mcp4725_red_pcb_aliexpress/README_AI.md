<!-- oomp:readme:start -->
# MCP4725 I2C DAC breakout · AI notes

Part ID `electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/14549a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress) · BIP39 **begin pill pig oxygen** · MD5-6 `14549A`

[Exact item](https://www.aliexpress.com/item/1005008406382064.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 14.9 × 15.0 mm

[Taxonomy record](../../navigation/electronic/breakout/output/digital_to_analog/i2c/mcp4725/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_digital_to_analog_i2c_mcp4725_red_pcb_aliexpress`.

## Evidence and checks

Seller title identifies MCP4725 I2C DAC; selected photo shows red board marked MCP4725, two mounting holes and six-pad header.

**Estimate** · Straight-on selected photo outline approximately x236..376 y177..317 pixels; contact centres x246..365 span 119 pixels over five intervals. Assuming 2.54 mm pitch gives 9.37 px/mm and an outline approximately 14.9 x 15.0 mm. Bore centres approximately x252/360 y191 yield x1.7/13.2 y1.5 mm, with 2.5 mm diameter estimated. Row centres x1.1..13.8 y13.9 mm.

**Limits** · Pitch, outline, hole centres and diameter are estimates from seller image and require physical measurement. PCB thickness 1.6 mm assumed. One-millimetre contact markers are illustrative, not verified copper or drills.

Component face up; row at lower edge, OUT left, GND right. Contacts from upper left (+Y down); holes from board centre (+Y up), mm.

### Connector study · 2026-12-23 · 1pcs red board

- Selected face and reverse images label OUT GND SCL SDA VCC GND; loose six-pin header and two holes are visible.
- Photo geometry scaled assuming 2.54 mm contact pitch; seller gives 2.7-5.5 V.

Measure outline, hole/contact positions and copper, confirm actual chip, voltage and continuity between both ground pads.

### Physical checks

- Measure PCB outline, hole and contact centres, pitch and copper on a sample; confirm chip marking and supply limits.
- Verify address jumper and pull-ups, and continuity of the two GND contacts.

Independent contact locations; physical pad numbers unverified. Component face up; row at lower edge, OUT left, GND right. OUT GND1 SCL SDA VCC GND2 left to right; both ground contacts printed GND. Outline and hole centres photo-estimated using assumed header pitch.

Component face up, contacts on lower edge, OUT left, second GND right. Loose header candidate; six independent location-only contacts with ground aliases until continuity is verified. Actual IC marking, address and pull-up configuration, pad geometry and ground continuity need verification.

### Seller gallery

- Image labels include OUT, GND, SCL, SDA and VCC; verify full pad order and address setting.
- Loose six-pin header is shown separately.
- Straight-on selected photograph labels row OUT GND SCL SDA VCC GND; loose six-pin header is pictured.
- Seller expanded description states 2.7-5.5 V supply and 12-bit resolution, and names two ground contacts.

### Discrepancies

- Seller description calls the DAC 12-channel in one sentence, while it describes a single signal OUT and 12-bit resolution elsewhere; do not infer 12 outputs.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
