<!-- oomp:readme:start -->
# PCF8574 I2C GPIO expander, blue PCB · AI notes

Part ID `electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/ffa543](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress) · BIP39 **zero claw version allow** · MD5-6 `FFA543`

[Exact item](https://www.aliexpress.com/item/1005011587328224.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.2 × 47.5 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/interface/gpio_expander/i2c/pcf8574/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress`.

## Evidence and checks

Selected 5PCS option and gallery show a blue board marked PCF8574, yellow port header, address jumpers and four-pin bus connections.

**Scale** · Front gallery 5. Four J3 solder joints span 101 px for three assumed 2.54 mm intervals. 7.62/101 mm per px gives 15.24 by 47.53 mm for a 202 by 630 px laminate. Use 15.2 by 47.5 mm with four estimated 1 mm corner clips from the visible 13 to 15 px bevels. Board thickness 1.6 mm for display. Material and tolerances unknown. If pitch is 2 mm, rescale lengths by 2/2.54. Independently measure before use.

**Registration** · Rear gallery 4 socket at top. Fit four bare edge lines excluding the thickness shadow. Reflect X once. Eight bus joints in all four quadrants withheld from the edge fit agree to within 0.18 mm. This checks relative registration only. P0 to INT spans 20.5 mm against 20.32 expected. Selector span about 4.9 to 5.0 mm against 5.08 expected. No independent metric standard. Tiny vias at corners do not establish mounting bores.

**Connectors** · J1 P0 to P7 then INT. J3 male at bottom and J5 female at top both read VCC GND SDA SCL left to right. Three upright address columns share a 3 by 3 array. J2, J4 and J6 are local study references for left, middle and right. The minus, A2 and plus markings by the left bank do not establish bit order across the bank. Shunts appear over the top two rows. Keep nine separate positions. No continuity inferred. J1 centres are only about 1.3 mm from the left edge and J3 about 3 mm from the bottom. The 2.24 mm rear X reading allowance exceeds the J1 edge margin. J3 Y allowances of 3.48 mm front and 4.28 mm rear exceed its margin. Check all edge positions before fitting. The male pins project about 6 mm below the board and the socket mouth is near the top edge. Verify plug insertion, component heights and mating clearance physically.

Socket up on component face. Positions in mm from top left, positive right and down.

### Connector study · 2026-12-27 · 5PCS

- Shop1104077326 Store, item 1005011587328224. Selected pack confirmed before and after review. One board per study.
- Gallery 1 group, 2 and 3 connector views, 4 underside, 5 straight front, 6 socket end. Gallery 7 five-pack, 8 to 10 other quantities.
- Expanded description repeats gallery 5, claims eight-bit I2C cascading. No board size or voltage rating. Generic supply field n/a.
- Rear shows P0 through P7 then INT, two four-way bus rows and all nine selector joints. Shunts obscure the upper selector positions on front.

Pitch inferred only. Confirm all positions and margins, pin functions, voltage, shunt links and clearances on a sample.

### Physical checks

- Measure PCB dimensions, header pitch, connector heights and edge clearances.
- Confirm PCF8574 marking, exact connector pin order and jumper address settings on the physical board.
- Confirm operating voltage and whether all headers are preinstalled.

J1 runs P0 to INT. Read down each selector and across each bus. Chip side. Socket up, male pins down, port strip at left. Port, socket, male bus, then selectors from left to right. J2, J4 and J6 are local column references for one address block.

Component side with female socket up, male header down and J1 at left. Local four-pin right-angle short and long headers have the observed count and plausible pitch. The short candidate has a horizontal 1x04 model, 1 mm drills and 1.7 mm pads. Pin length and hole geometry unverified. It cannot represent the female socket. Straight 1x09 and 1x03 headers have the right nominal pitch but a single 1x03 cannot represent the selector assembly. No confirmed footprint. All locations are provisional. Confirm chip suffix, supply, pull-ups, polarity, INT behaviour and all address settings.

### Seller gallery

- Gallery shows long blue PCB with an eight-port side header, three yellow jumper shunts and end bus connectors.
- Reverse image labels P0 through P7 and additional interface connections; photo order must be verified.
- Seller describes I2C eight-bit expansion and bus cascading via header and socket.
- The 1PCS option showed sold out; the 5PCS option was available at review.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
