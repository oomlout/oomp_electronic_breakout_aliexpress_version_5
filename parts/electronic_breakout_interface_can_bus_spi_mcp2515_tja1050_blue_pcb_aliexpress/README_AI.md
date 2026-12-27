<!-- oomp:readme:start -->
# MCP2515 and TJA1050 CAN bus interface · AI notes

Part ID `electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/dd9ca1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress) · BIP39 **talk topic illness dad** · MD5-6 `DD9CA1`

[Exact item](https://www.aliexpress.com/item/1005010305862869.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 28 × 40 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/can_bus/spi/mcp2515/tja1050/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress`.

## Evidence and checks

Blue MCP2515 and TJA1050 with crystal, screw terminal and two auxiliary pairs. HW-184 has seven host pins. No interchangeability claim.

**Scale** · Assume 28 by 40 mm. Also reported on AliExpress item 1005003301996289 for a seven-position module with green terminal. HW-184 family comparison https://www.destecmex.com/shop/modulo-can-bus-spi-mcp2515-hw-184-aa204-2107 reports 40 by 28 by 11 mm. https://chip-center.ru/product/mcp2515-hw-184-adapter-can-shiny-tja1050-spi-interfeys/ gives 28.5 instead. Different products, no coordinates transferred. Check on selected board using span 15.32 vs 15.24 mm, side pair 2.49 and centre pair 2.57 vs 2.54 mm. Assume square corners and 1.6 mm thickness. Material and tolerances unknown.

**Front reference** · {&#x27;image&#x27;: &#x27;Gallery 6 front 800 square&#x27;, &#x27;corners_px&#x27;: &#91;&#91;249, 247&#93;, &#91;589, 259&#93;, &#91;596, 592&#93;, &#91;174, 571&#93;&#93;, &#x27;corners_mm&#x27;: &#91;&#91;0, 0&#93;, &#91;28, 0&#93;, &#91;28, 40&#93;, &#91;0, 40&#93;&#93;, &#x27;via_px&#x27;: &#91;485, 429&#93;, &#x27;via_mm&#x27;: &#91;20.225, 23.143&#93;, &#x27;error_px&#x27;: 3}

**Check** · Asymmetric via next to C5. Reflect X once. Allow 0.75 mm for two 3 pixel readings at about 0.12 mm per pixel. Residual 0.077 mm. Front bores &#91;273,262&#93; &#91;560,273&#93; &#91;213,550&#93; &#91;561,567&#93; agree within 0.29 mm. Rear bore rim widths x229 to 261 at y202, 453 to 483 at 184, 303 to 338 at 501 and 542 to 575 at 475 give 3.14 to 3.28 mm. Recheck edge clearances.

**Contacts** · Use rear joint centres. Raised pins unreliable in oblique front views. Terminal spacing estimated 5.26 mm, check actual pitch. Two other joints &#91;423,310&#93; and &#91;472,305&#93; align with crystal near &#91;330,371&#93;. No external contacts there. Component bodies approximate. Allow room for terminal wires, screw access and vertical jumpers.

Terminal up on front. Millimetres right and down from upper left. Bores right and up from centre.

### Connector study · 2026-12-27 · 1PCS MCP2515

- Shop1105166501 Store 1005010305862869. Selected one board. Gallery 1 and 2 pair front and rear. Gallery 3 through 7 and six description panels confirm HW-184, seven host contacts, H and L on central pair, four holes and blue terminal.
- Gallery 4 and 7 show INT SCK SI SO CS GND VCC. Gallery 6 shows MCP2515 and TJA1050. Description claims 5 V SPI, CAN 2.0B to 1 Mb/s and 120 ohm termination. Generic regulator fields. No manual or size found here.

Confirm terminal order, link wiring, oscillator, voltage levels and tolerances on a sample.

### Physical checks

- Confirm screw terminal polarity and physical header pitch. Measure PCB and hole centres.
- Verify oscillator frequency from its marking and termination-jumper circuit and default state.

Host left to right then terminal and two pairs. Component side up. Screw terminal at top. INT through VCC, terminal, bus pair, link. Project rear joints onto front. H at left on centre pair.

Screw access on front and host row at bottom. Straight seven-pin OOMP candidate has symbol, footprint and model. Check fit. Verify logic levels, oscillator and termination link.

### Seller gallery

- Selected 1PCS MCP2515. Rear solder row has seven joints. Front shows HW-184, TJA1050, blue terminal, two pairs of posts and four corner bores.

### Discrepancies

- Previous report of eight host pins does not apply to this replacement.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

### Previous registration · 2026-12-27

[Item 1005012221661652](https://www.aliexpress.com/item/1005012221661652.html) · MCP2515, 1 pcs option

Original exact item still reports page not found. Use a new primary for the same function. Blue MCP2515 and TJA1050 with crystal, screw terminal and two auxiliary pairs. HW-184 has seven host pins. No interchangeability claim.
<!-- oomp:readme:end -->
