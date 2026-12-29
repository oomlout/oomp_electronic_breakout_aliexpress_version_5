<!-- oomp:readme:start -->
# PC817 four-channel optocoupler isolation module · AI notes

Part ID `electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/cb60d4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress) · BIP39 **slice allow direct choose** · MD5-6 `CB60D4`

[Exact item](https://www.aliexpress.com/item/1005007822538373.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 35.1 × 43.4 mm · Provisional scale · 7.62 mm DIP span assumed

[Taxonomy record](../../navigation/electronic/breakout/interface/isolation/optocoupler/pc817/4_channel/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress`.

## Evidence and checks

Selected PC817 4 Channel instead of default dual. Gallery 3 and 9 match panels 8-10 with 817 Module, 4 Channel Isolation and four corner holes.

**Registration** · None

**Scale** · D9 conditional on U1 lands 1 and 4 measured 112 px apart. Local EL817 machine footprint 7.62 across, 2.54 down. Predicted offsets of remaining lands across four packages differ by up to 0.173 mm. 35.106 × 43.407. D10 same test 128 px, max 0.159, outline 34.766 × 43.041. Retain clearer D9. Difference up to 1.024 mm on raised screw axes. Perspective, refraction, illustration resizing and pitch uncertainty not tolerances. No width from two or eight channel pictures. Assume 1.6 thickness, square corners, material unknown.

**Holes** · D9 four inner rims about 44–47 px, D10 about 50–52 px, estimate 3.1 mm. D9 coordinates rounded 0.01 to preserve placement. Plating and clearances unresolved.

**Terminals** · D9 and D10 screw head centres only, display projection. D9 two-way gaps 3.26–3.41, D10 3.16–3.28. Estimate with D9. No tail locations. Shunts shown fitted at all four black bases, contact positions inferred from two footprint halves. D9 first cap appears at x705 versus base x678 on D9. D10 shows much less lateral shift. Reject raised cap as joint reference. D9 pair span about 2.45 and D10 2.32–2.44. No isolation slot inferred. Main groups indexed separately.

D10 front with 817 Module uppermost. X right, Y down in mm. D9 rotated 270 clockwise. Hole offsets from centre Y up.

### Connector study · 2026-12-29 · PC817 4 Channel

Aokin Wholesale Store, PC817 4 Channel explicitly selected from default dual. All ten gallery tiles, zoom G3 and G9, expanded specs and 17 description panels. Saved capture 20261229T163945532952Z. G3 and G9 repeat D8, yellow jumpers, green mask, eight two-way blocks. D9 dot, EL over 817 most visible on channel 4. D10 calls outputs OUT1–4. D9 angular glyphs read V or U. D1–7 other channel counts. D11 schematic on HY-M154 red cap board, D12–15 eight channels. D16–17 logistics. No manual or confirmed underside for yellow four. Family description mentions high or low through jumper, 3.3–24 drive, 3.3–30 output, 10 mA and below 3 kHz. No exact circuit or verified limits.

### Physical checks

- Establish outline, four holes, terminal pitches and offsets, V versus U output legend, jumper connections and isolation boundaries. Check each return separately.

Read banks down. Links left to right. 817 Module at top. Input pairs left. Four inputs, four outputs, four links. Yellow caps fitted on right.

Inputs left, outputs right, channel 1 top. Yellow shunts aligned across board. OOMP green two-way 3.5 mm candidate near screw spacing. 2.54 two-post strip near black shunt base span. Pitch, shape and drills unresolved. Local EL817 and Sharp PC817 DIP candidates share land pitches. No accepted chip grade. Check V versus U legend, channel returns, jumper links, current transfer grade, switching polarity and isolation. No mains or protective rating inferred.

### Seller gallery

- Panel 9 has 817 packages with a pin-one dot and 302 resistor markings. In panel 10 the four channels run down the board. Each has a two-way input and a two-way output. Jumper function unverified.
- Hidden storefront name resolved from the visible seller information line. Gallery 1 is a family overview. Galleries 2, 4-8 and 10 cover different counts or alternatives.

### Discrepancies

- Generic type Voltage Regulator conflicts with optocoupler circuit. Do not transfer dimensions, schematic or ratings from other counts or treat 3.6-30 V family claim as verified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
