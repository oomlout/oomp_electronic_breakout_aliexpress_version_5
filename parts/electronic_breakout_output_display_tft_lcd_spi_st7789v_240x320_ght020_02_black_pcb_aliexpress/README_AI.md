<!-- oomp:readme:start -->
# ST7789V 240 by 320 TFT display module · AI notes

Part ID `electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d25dbc](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress) · BIP39 **spoil unknown conduct genuine** · MD5-6 `D25DBC`

[Exact item](https://www.aliexpress.com/item/1005006423066286.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 37.25 × 62.0 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/tft_lcd/spi/st7789v/240x320/ght020_02/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies 2.0 inch TFT, ST7789V and 240RGBx320; selected black carrier in enlarged gallery images 2 and 3 reads GMT020-02 VER 1.1.

**Layout check** · Nominal square corners. Manufacturer projection used for study. With 2.50 mm nominal circles, top and bottom edge webs 0.75 mm. Recheck on actual laminate. Compare connected bright regions at grey &gt;174, equivalent diameters 2*sqrt(area/pi). Gallery 3 front 20.3 to 21.3 px, rear 19.3 to 19.8 px, about 2.7 to 3.0 mm. Gallery 7 front 25.6 to 26.9 px across openings at about 9.2 px/mm. These are apparent white apertures, subject to resampling and compositing. Keep the explicit drawing diameter for modelling, not a physical clearance claim. Active window offset and LED stack depend on the actual revision. Material unknown. Connector and panel positions use bounding box X right, Y down in mm.

**Correction** · On 2026-12-27 the enlarged rear inscriptions in gallery 2 and 3 both read GMT020-02 VER:1.1. Supersedes the old GHT transcription in the 2026-12-23 notes. Retain the legacy taxonomy token for ID stability. The earlier roughly 32 mm width estimate is superseded by the full-resolution header span.

**Reference** · GoldenMorning seven-pin carrier drawing. Published PCB width and height each +/-0.20 mm. Thickness 1.20 mm and maximum assembly depth 12.10 mm. Check the exact revision on a specimen. The bare LCD and its flex cable use a different outline and pin count.

**Bores** · Drawing gives 4.5 mm from left to first column, 2 mm from top, 28 x 58 mm spacing. The 0.25 mm left/right margin difference is intentional in this transcription. Drawing diameter 2.50 mm conflicts with apparent openings about 20 to 21 px (2.8 to 2.9 mm) in gallery 3. Leave finished diameter unresolved until the edges can be checked.

**Header** · Front left to right GND VCC SCL SDA RST DC CS. Drawing gives first centre &#91;10.72,2.80&#93; mm from top left and six 2.54 mm intervals. Right margin 11.29 mm. The 0.80 mm callout concerns the header location, not a verified finished drill on this revision.

**Observations** · Gallery 3 original 800 x 800. Front row spans 110 px or 15.29 mm using 37.25 mm over 268 px. Check against 15.24 mm in drawing. Both face samples are from one panel. Rear projects through the PCB with one X reflection. Diameter, component clearance and electrical limits still open.

Display facing viewer, header at top. Mounting offsets from PCB centre in mm, +X right and +Y up.

### Connector study · 2026-12-27 · 2.0 TFT Black

- Estardyn Choice Store item 1005006423066286. Selected black option, seven gallery views, specifications and all ten image panels. Gallery 1 to 3 confirm GMT020-02 VER 1.1. Retain old ID.
- Rear SPI legends CS DC RST SDA SCL VCC GND. Seller panel 4 CON7 matches after reflection. Panels 2 and 3 show the twelve internal panel connections, separate from the external row.
- Title says 240RGBx320 and ST7789V. Panel 1 says GMT020-01, 240RGBx320 TFT, ST7789VW. Specifications say 128*64. Keep the title resolution supported by the maker and technical panel, with revision unverified.
- Nominal carrier and mounting centres from GoldenMorning drawing checked on gallery 3. Panel 1 dimensions refer to LCD stack.

Verify VER 1.1 hole sizes, bare width, glass and flex offsets, screen type, connector drill, tail height and electrical limits.

### Physical checks

- Measure active area, board outline and display offset and confirm orientation, controller, connection labels and pin pitch before matching another TFT.

GND at left, CS at right. View through to rear header. Screen facing you, SPI header at top. GND VCC SCL SDA RST DC CS. Rear posts. Pin 1 is 10.72 mm from left and 2.8 mm from top.

Display facing viewer with header above screen and posts projecting behind. Local seven-way OOMP symbol and through-hole pattern have seven consecutive positions at 2.54 mm. Rotate 90 degrees. A square pad 1, 1.7 mm pads and 1 mm drill are footprint assumptions. Manufacturer 0.8 mm callout does not prove the drill. Suppress the local upright STEP body in favour of a rear clearance envelope. Rear photo shows Q1 with a tab and three leads. Do not equate it with a specific regulator. Confirm ST7789V versus ST7789VW, resolution, supply, logic levels, rotation, backlight and component values.

### Seller gallery

- Photograph shows portrait display, mounting holes at four corners and a connection row near one short edge.
- Seller title gives SPI and 240RGBx320 resolution; active display dimensions were not established.

### Discrepancies

- Seller title combines OLED and LCD labels, while specifications identify TFT; screen technology needs confirmation.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
