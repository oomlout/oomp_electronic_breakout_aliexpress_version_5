<!-- oomp:readme:start -->
# ST7735S 128 by 160 TFT display module · AI notes

Part ID `electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/49dfcf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress) · BIP39 **endorse wrist stadium great** · MD5-6 `49DFCF`

[Exact item](https://www.aliexpress.com/item/1005008974306385.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 35 × 55.6 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/output/display/tft_lcd/spi/st7735s/128x160/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies ST7735S 128x160 SPI TFT; selected image shows blue PCB, rectangular display window, four corner holes and a pad row on one short edge.

**Scale** · Panel 2 at 1000 square, seven intervals of 31 px in each face give 217 px. Front straight row, rear 3 px total drift. Inferred front 34.99 x 55.55, rear 34.99 x 55.63. Reading allowances 0.99 and 1.38 mm exclude pitch, lens and artwork error. Repeated images share scale. Ignore advertised diagonal. No independent measurement. Stock 1.6 assumed, unknown material and tolerances.

**Outline** · Upper photo corners clipped about 10 to 12 px. Left edge starts at y68 vs y57 extremum and top at x170 vs x160. Right edge similarly clipped to x828. Use 0.9 mm chamfers. Check screw seating on sample.

**Holes** · Bright opening about 27 px at x176 to 203 on upper photo y87. Exclude metal ring. Use front centres and nominal 2.2 mm. Front H1 to H2 29.99 and rear 29.90 vs drawing 31.00. H1 to H3 50.80 front and 50.72 rear vs 50.93. Top webs near 1.19, side webs near 1.35 mm. Top, bottom and pad edge distances near or within reading error. Verify all holes, edge clearances and fastener heads before fit.

**Display** · Frame x218 to 781 in raw front spans y4.67 to 50.8 on study. Dark glass bounds and inner dark area tracked separately. Window &#91;1.88,6.39&#93; to &#91;33.18,44.33&#93; about 31.3 x 37.94. Optical border estimate only. No active pixel rectangle established. Flex near raw y171 to 400 at x218 to 255. Rear component positions reflected.

Display up, pads at top with GND left. Positions right and down from upper left in mm. Bores right and up from centre.

### Connector study · 2026-12-27 · 1pcs

Wealth Prosperity Store 1005008974306385. Selected Color 1pcs and confirmed position 7. Gallery 1 paired front and rear, 2 and 3 loose header, 4 loose rear, 5 and 6 installed rear header, 7 to 9 reuse image 2. Expanded seller panels 1 and 8 show installed header, 2 both faces, 3 and 4 loose rear, 5 to 7 and 9 loose front. Front RGB TFT LCD, eight positions GND VCC SCL SDA RES DC CS BL. Reverse DRIVER IC:ST7735 and NOMEN_TEC V2.0 with U4 R1 R5 R6 C2. Title ST7735S 3.3V and TFT. Conflicting OLED, 18 inches and a-TFT entries in Specifications. Use visible board only. No manual linked.

Assume 2.54 mm for eight drawing positions only. Check revision, technology, power, logic levels, backlight control, physical pitch, mounting holes and display window on a sample.

### Physical checks

- Measure active window, board dimensions and display offset; confirm controller, supply, pin labels and orientation.

Left to right from square GND. Rear reads BL to GND. Display up. GND upper left, flex below. GND VCC SCL SDA RES DC CS BL. Eight unpopulated positions. Rear header optional.

Loose straight header in 1pcs picture. Gallery shows rear installation as alternative. OOMP straight eight-pin 2.54 candidate has symbol, footprint and STEP. No exact pitch or drill specification. Candidate 1.7 lands leave about 0.38 to 0.62 mm at top, less than reading allowance. Do not assume fitted header, post length or verified copper. Controller suffix, panel technology, logic limits, pull-ups, resistors, backlight circuit and stack height.

### Seller gallery

- Display window occupies most of the board; header pads run along the short edge opposite the display flex region.
- Seller title describes TFT LCD but specification field labels the display OLED.
- Seller description photograph shows four mounting holes, clipped PCB corners and eight loose-header positions labelled GND VCC SCL SDA RES DC CS BL.
- The seller does not give PCB and display-window dimensions or their relative positions in the inspected description.

### Discrepancies

- Display technology is inconsistently labelled TFT LCD and OLED; verify actual panel.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
