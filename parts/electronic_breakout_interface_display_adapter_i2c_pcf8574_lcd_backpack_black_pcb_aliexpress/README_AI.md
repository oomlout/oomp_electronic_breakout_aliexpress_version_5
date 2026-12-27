<!-- oomp:readme:start -->
# PCF8574 I2C character LCD backpack · AI notes

Part ID `electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/f24d65](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress) · BIP39 **venture hen hire fossil** · MD5-6 `F24D65`

[Exact item](https://www.aliexpress.com/item/1005006087330824.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 42 × 19 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/display_adapter/i2c/pcf8574/lcd_backpack/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies PCF8574 LCD adapter and pictures the black backpack layout.

**Scale** · Correction to previous attempt. Panel 4 arrows 42 mm (1.65 in) parallel to LCD row and 19 mm (0.75 in) across the ends. Offset arrows follow the board edges, excluding the host and shunt. Estimate a rectangular laminate with square corners. Front readings allow 5 px at obscured solder bases and edges, roughly 0.4 mm per end plus 0.2 mm for rounding over a long span. Limit 1.0 mm. Panels 1 and 4 each give 38.88 against 38.10 mm for fifteen nominal intervals. Both exceed nominal by 2 percent. Keep the seller outline and pictured spacings as estimates. A nominal display connector cannot establish the exact scale. Assume 1.6 mm laminate. Material and tolerances unknown.

**Contacts** · Panel 4 LCD gaps about 2.47 to 2.64, cross spread 0.23 mm. Show 2.592 mm average on a straight line at Y 17.52. Panel 1 end positions differ by up to 0.44 mm. J1 follows the printed host reference. J2 and J3 are local names. Power and display nets unknown. L1 at host end is local numbering only.

**Rear** · Panel 3 uses three visible corners and via near T1 in panel 4. Allow 4 px on rear and 5 on front, 0.8 mm combined for shared holes. Check two vias next to display, one near POWER and one near MH. Held-out differences 0.05 to 0.29 mm. Host and link spans 7.92 and 2.66 versus nominal 7.62 and 2.54 mm. Link just beyond control polygon but between the two end-edge segments. Reading estimates 2.60 front and 3.60 rear include accumulated residuals, larger than the margins and some gaps. Do not drill or assume a standard grid. Verify with calipers and continuity.

**Address links** · {&#x27;basis&#x27;: &#x27;Panel 1 open-looking configuration pairs, estimated pad centres in mm. Confirm fitted state and address logic.&#x27;, &#x27;A2&#x27;: &#91;&#91;6.64, 2.02&#93;, &#91;6.63, 3.56&#93;&#93;, &#x27;A1&#x27;: &#91;&#91;9.11, 1.94&#93;, &#91;8.97, 3.54&#93;&#93;, &#x27;A0&#x27;: &#91;&#91;11.55, 2.07&#93;, &#91;11.57, 3.49&#93;&#93;}

**Clearance** · Rear trim triangle under blue adjuster. Keep screwdriver access clear. Reserve space below for display pins, left for host socket and right for fitted shunt. Check standoff and shunt removal travel.

Component face, LCD row at bottom and host left. Millimetres right and down from upper left. Reflect rear X once.

### Connector study · 2026-12-27 · 1PCS

Shenzhen BaoXin Electronic Store Store, item 1005006087330824. Selected Color 1PCS and read back. Gallery 1 is the selected front, repeated by expanded Description 2. Gallery 2 matches panel 3 rear. Gallery 3 repeats panel 4 with bare dimensions. Gallery 4 and panel 5 show an LCD and a separate red board, no readable backpack. Panel 1 is another angle on the black MH board. PCF8574T, 3362 and P103 visible. Three 102 resistors, 472 markings, R10, 8050, C1, POWER + and LED visible across the front views. Panel 4 shows T1 near the transistor. Do not assume identical passive populations. Sixteen solder joints along lower edge with header fitted on rear. No complete display legend. Host at left, silk J1, SCL, SDA, partial VC and GND across panels 1, 2 and 4. Right angled pair near LED with a fitted shunt. No mounting holes seen. A2, A1 and A0 appear open. No manual seen. Specifications say Voltage Regulator, supply 2.5-6V and dissipation 5v. These fields and title SPI are suspect.

Verify supply, address, display order, jumper function, actual pitches, trim range, fitted parts and all electrical connections on a sample.

### Physical checks

- Verify PCB dimensions, LCD row pitch and signal mapping, header orientation and trimmer position.

Host down, LCD left to right, then link down. Chip up, host left, LCD along bottom. Four host pins then L1 to L16 and two link posts. Display tails below board. Host and shunt on top.

Display posts underneath, side host and removable link on top. OOMP standard straight sixteen and long-pin right-angle four and two have matching counts, 2.54 mm grids, symbols and models. Straight host and bent LCD would conflict. Lengths, spacing and attachment unverified. No local 8574 search hit. Retain position markers. Address links, display data order, pull-ups, supply range, shunt circuit and trim wiring.

### Seller gallery

- Black narrow PCB has long LCD solder row, blue contrast trimmer, jumper and four-pin header.
- Existing blue PCF8574 GPIO expander is a different board layout.

### Discrepancies

- Seller title also says SPI; confirm actual supported interface and chip marking.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
