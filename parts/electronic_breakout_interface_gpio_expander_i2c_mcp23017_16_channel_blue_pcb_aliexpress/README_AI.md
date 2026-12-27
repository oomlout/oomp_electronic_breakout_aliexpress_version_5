<!-- oomp:readme:start -->
# MCP23017 16-line I2C I/O expansion board · AI notes

Part ID `electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/165b51](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress) · BIP39 **bind surround innocent ensure** · MD5-6 `165B51`

[Exact item](https://www.aliexpress.com/item/1005008105806886.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 38 × 23 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/gpio_expander/i2c/mcp23017/16_channel/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies MCP23017 and 16 I/O lines; reverse photo is marked MCP23017 IO Expansion Board.

**Initial** · Expanded seller specification and drawing state 38 x 23 mm, 2.0 mm mounting-hole size and 2.54 mm row pitch. Verify whether extent includes cable socket or mounting outline; photo shows connector protrusion.

**Estimate** · Dimensions panel x175..672 and y262..563. Bore centres (201,288) and (201,537), headers centred about Y11.5. J3 at X1.35 and J4 at X30.6 estimated from drawing, both centred vertically. Allow about 0.2 mm for picking centres. PH2.0 pitch agrees with visible spacing.

**Limits** · Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates on a specimen. Material, stack and tolerances unknown.

**Corner radius mm** · 1

**Address links** · {&#x27;basis&#x27;: &#x27;Drawing estimates of bridge pair centres, mm. No claim of electrical state.&#x27;, &#x27;A2&#x27;: &#91;5.1, 7.8&#93;, &#x27;A1&#x27;: &#91;5.1, 11.4&#93;, &#x27;A0&#x27;: &#91;5.1, 15&#93;}

Component face, PB above PA, socket right. Origin upper left, mm, X right, Y down. Bore offsets from centre, Y up.

### Connector study · 2026-12-23 · Color: MCP23017

- Exact SpotPear MCP23017 option, gallery 1-6, expanded specs and Dimensions. Bare edges exclude socket. Dimensions show R1 corners, 38 x 23 mm, first header X 5.96, pitch 2.54 and 20.32 mm between rows. Seller states 2 mm bores, 19 mm spacing shown.
- Rear silk with PB above PA mirrored once in X. Six legends at both ends read INTB to VCC. J4 indexes PCB tails only. Gallery 5 shows A2/A1/A0 link pairs, not external pins.
- Seller manual linked at https://ae-pic-a1.aliexpress-media.com/kf/S626053ce9b6341f2b726e80171e2292ch.pdf (not used as a dimension source).

Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates on a specimen.

### Physical checks

- Confirm both port header signal orders, address configuration and whether jumpers are fitted; measure connector positions, mounting holes and board dimensions.
- Map six socket contacts and solder pads in a consistent board orientation, determine continuity and exact socket geometry, and confirm outline and hole coordinates before modelling.
- Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates on a specimen.

Horizontal rows left to right, vertical rows top to bottom. Component face, PB above PA, socket right. J1 PB, J2 PA, J3 pads, J4 tails. Verify wiring and plug order. Dimensions panel x175..672 and y262..563. Bore centres (201,288) and (201,537), headers centred about Y11.5. J3 at X1.35 and J4 at X30.6 estimated from drawing, both centred vertically. Allow about 0.2 mm for picking centres. PH2.0 pitch agrees with visible spacing.

Component face, PB above PA, socket right. OOMP 10-way 2.54 mm header with 1.7 mm pads leaves 0.49 mm at edge vs 0.50 mm rule. No verified copper, drill or socket footprint. Preserve all centres as drawing markers. Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates on a specimen.

### Seller gallery

- Blue board has two long parallel header rows, corner mounting holes and a white side cable connector.
- Gallery shows a separate multicolour cable and a board marked MCP23017 IO Expansion Board.
- Expanded description says 38 x 23 mm, 2.0 mm mounting holes, 3.3/5 V operation and PH2.0 six-pin cable socket plus solder-pad interface; address configurable with A0/A1/A2 jumpers.
- Dimensioned seller drawing shows two ten-position port rows: VCC GND PB7 PB6 PB5 PB4 PB3 PB2 PB1 PB0, and VCC GND PA0 PA1 PA2 PA3 PA4 PA5 PA6 PA7, in opposite rows in drawing left-to-right orientation. It also shows a six-pad row and 2.54 mm pitch.
- Description identifies VCC GND SDA SCL INTA INTB functions but does not explicitly bind the cable socket contacts to their physical positions.

### Discrepancies

- The platform AI 10 x 10 x 10 cm is inconsistent with seller 38 x 23 mm and is not a board measurement.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
