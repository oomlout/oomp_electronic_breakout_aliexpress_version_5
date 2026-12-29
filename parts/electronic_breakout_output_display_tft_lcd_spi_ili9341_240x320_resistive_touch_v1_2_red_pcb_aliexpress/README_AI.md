<!-- oomp:readme:start -->
# ILI9341 2.8 inch SPI touch TFT V1.2 · AI notes

Part ID `electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/e38dd1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress) · BIP39 **toe hub exile actual** · MD5-6 `E38DD1`

[Exact item](https://www.aliexpress.com/item/1005008012525962.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 50 × 86 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/tft_lcd/spi/ili9341/240x320/resistive_touch/v1_2/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress`.

## Evidence and checks

Single listing. Gallery 1 shows the display with stylus. Gallery 2 and panel 2 show 2.8 TFT SPI 240X320 V1.2, a fitted U2 at the TOUCH traces and rear card holder.

**Registration** · Gallery 3 front, SD pads up, main header down. Description confirms 50 x 86 mm. Four corner bores with apparent 3.0 mm callouts at upper left, check diameter and offsets. Vertical segments 6.40, 69.2 and 10.40 mm. Header offsets marked 8.49 mm at each end. 6.92 mm lower right dimension needs datum check. Seller nominal only.

**Scale** · G3 bare edges 50 × 86, confirmed on matching MSP2807 V1.2 drawing. Largest shared point difference 0.226 mm at H4 over 8 checks. G3 3 px edge allowance for heavy arrows and rim, G2 2 px for blur. Reading bounds 0.62 and 0.51 mm. G3 mean upper pitch 2.546 and lower 2.569 mm, G2 upper 2.561. G3 span 33.40 versus nominal 33.02. Use nominal pitch and offsets, not a corrected grid. Material unknown. Square corners. Ignore removable film tab.

**Mounting** · The green 3.0 mm callouts in G3 locate the top left centre. The 6.92 is from bottom to lower bore centre. MSP2807 differentiates 3.2 bore from 4.7 outer ring. G3 lower left rim about 31 pixels or 3.16 mm, G2 about 25 or 3.15 mm. Four edge webs nominally at least 1.40 mm. Ring copper not modelled. Check side notches or bezel retention at the four edge dots.

**Rear** · G2 socket with 11 visible joints. First eight down at about 2.51 then a 1.64 transition to three at 1.26. Visible rear link J1 pads 1.13 apart. Four shell attachment sites separate from tail count. No signal inferred on any shell joint. Panel flex under display not externally accessible.

**Candidate review** · Local 4 and 14 pin straight 2.54 pitch OOMP footprints have 1.70 mm lands and 1 mm drill. Square at SD_CS and VCC per G3. Min nominal edge clearances 2.15 and 1.15 mm. Candidate only, actual plating unknown. G2/D2 straight posts on rear, SD row empty.

Screen up, SD pads at top. X right and Y down from upper left, mm. Rotate G2 270 clockwise then mirror X. Mounting offsets from centre Y up.

### Connector study · 2026-12-29 · Single pictured module

IoT Hub Store 1005008012525962. No SKU controls, one module. Magnified front, all six gallery images and five description panels rechecked. Capture 20261229T141402096983Z includes G1–6 at 960 px, D1–5 at 970 and generic manual. G2/D2 V1.2 red rear with U2 and header. G3 front HSD028309 D1 panel and 14 joints. D3 and D4 list wire pairs in host order, not connector order. G4 J1 pictured open and described as supply selection. Do not treat the diagram as approval for any input or jumper setting. G5/6 and D5 show demonstrations only.

### Physical checks

- Confirm hole centres, header offsets, panel stack and card clearance. Verify controller marks, logic and J1 configuration.

Main rows left to right. Socket and link down. Screen up. SD row at top. Rear features projected. SD_CS to SD_SCK then VCC to T_IRQ, tail S1 to S11 and JA to JB. J1 empty, J2 rear strip.

Front screen. Header on rear. SD slot opens left as viewed through front. Straight 2.54 mm 4 and 14 pin OOMP symbols, models and footprints inspected. Reject right-angle and long-pin alternatives. Local micro SD candidates lack footprints and have incompatible scale. U2 has 16 legs, XPT2046 plausible. U1 and Q1 near J1. Check actual land sizes, panel thickness, card access, logic voltage, DC polarity, jump state, internal paths, driver and touch suffixes.

### Seller gallery

- Gallery 3 dimensions and legends viewed from front. Gallery 4 shows ESP32 wiring and J1 supply selection. Galleries 5-6 show touch coordinate and pressure demos. Description gives 65K colours, ILI9341, 4-wire SPI, 3.3-5 V supply, 3.3 V logic and active area 43.2 x 57.6 mm. Treat as claims.
- Panel 2 shows R1-R3 near SD lines. Main connector fitted toward rear, four SD pads empty. U2 suffix unclear.

### Discrepancies

- Description calls touch optional. The only pictured module has U2 and the seller demonstrates touch. Panel 3 wiring list numbers functions in a different order from gallery 2. Use physical legends.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
