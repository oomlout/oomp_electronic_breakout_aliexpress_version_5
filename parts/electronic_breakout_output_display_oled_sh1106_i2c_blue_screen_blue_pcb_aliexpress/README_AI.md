<!-- oomp:readme:start -->
# SH1106 1.3 inch blue OLED display · AI notes

Part ID `electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d07a92](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress) · BIP39 **spare stand sausage syrup** · MD5-6 `D07A92`

[Exact item](https://www.aliexpress.com/item/1005006099414855.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 35.4 × 33.5 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/oled/sh1106/i2c/blue_screen/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_oled_sh1106_i2c_blue_screen_blue_pcb_aliexpress`.

## Evidence and checks

1.3 inch Blue OLED, gallery 8. SH1106 named in specifications and panel 2. VCC first on the front photo and larger carrier distinguish this from the existing 0.96 inch SSD1306.

Panel 8 dimension drawing, consistent with panel 2 size after orientation. Display face up, pins along top. Provisional pending revision match. No carrier tolerances. Four holes and 3 mm diameter from related drawing, provisionally applied; compare selected carrier before fabrication. Thickness and square corners illustrative; lower flex recess remains an open geometry check.

Display side, header at top; contact coordinates top-left origin, holes centre-origin X right Y up.

### Connector study · 2026-12-29 · 1.3 inch Blue OLED

Live Funkeydo listing has 1.3 inch Blue OLED selected. Front image shows VCC GND SCL SDA, four corner holes and bottom flex recess.

### Physical checks

- Confirm mechanical drawing matches selected board, actual address, power polarity, thickness, pin projection, OLED stack and flex clearances.

Header left to right per selected photo. Display face up, header top. Four-contact header. Location markers only.

Selected blue variant; seller identifies SH1106. Voltage range, 7-bit address and rear selector mapping unverified.

### Seller gallery

- Rear reads 1.3 OLED IIC V1.0, with 0x78 and 0x7A selection labels. Confirm address notation. Panel 2 lists MC130VW/MC130VB and 29.42 × 14.7 mm active area.

### Discrepancies

- Panel 8 drawing swaps VCC and GND compared with selected photo and interface table. Use the photo order. Mechanical drawing may represent a related revision.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
