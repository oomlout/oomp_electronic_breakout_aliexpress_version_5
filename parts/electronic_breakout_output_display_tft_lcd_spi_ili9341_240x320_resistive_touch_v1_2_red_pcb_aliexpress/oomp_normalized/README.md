# ILI9341 2.8 inch SPI touch TFT V1.2

Single pictured module

AI-generated reference. Check the physical board before using the dimensions or pinout.

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="presentation/contact_sheet.png"><img src="presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](presentation/contact_sheet.png) · [Print A4](presentation/board_reference.pdf) | <a href="presentation/contact_sheet.pdf"><img src="presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](presentation/contact_sheet.pdf) · [Full image](presentation/survey.png) | <a href="presentation/images/pinout.png"><img src="presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](presentation/images/pinout.png) · [PDF](presentation/images/pinout.pdf) · [SVG](presentation/images/pinout.svg) · [CSV](presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="presentation/images/pcb_isometric.png"><img src="presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](presentation/images/pcb_isometric.png) · [STEP](oomp/interface.step) | <a href="presentation/images/pcb_front.png"><img src="presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](presentation/images/pcb_front.png) · [PCB](oomp/working.kicad_pcb) | <a href="presentation/images/pcb_back.png"><img src="presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="presentation/images/dimensions.png"><img src="presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](presentation/images/dimensions.png) · [SVG](presentation/images/dimensions.svg) · [Bare STEP](oomp/bare.step) | <a href="presentation/images/dimensions_a4.png"><img src="presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](presentation/images/dimensions_a4.png) · [SVG](presentation/images/dimensions_a4.svg) · [PDF](presentation/images/dimensions_a4.pdf) | <a href="presentation/images/schematic.png"><img src="presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](presentation/images/schematic.png) · [SVG](presentation/images/schematic.svg) · [KiCad](oomp/working.kicad_sch) |

[Component CSV](presentation/bom.csv) · [KiCad project](oomp/working.kicad_pro) · [Matches](oomp/matches.json) · [DRC](oomp/working.kicad.drc) · [ERC](oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| [SD pad row · Unpopulated J4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1) | Candidate — unverified |
| [Main strip · 14 posts J2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) (J2) | Candidate — unverified |
| SD socket · 11 tails, four anchors | unmatched |
| Supply link · J1 appears open | unmatched |
| Touch panel · HSD028309 D1 | unmatched |
| Display controller · ILI9341 claimed | unmatched |
| Touch IC · U2, possible XPT2046 | unmatched |
| Regulator · U1, unconfirmed | unmatched |
| Switch candidate · Q1 | unmatched |
| SMD passives · R1–6, C1–2 | unmatched |

## Scope

Single listing. Gallery 1 shows the display with stylus. Gallery 2 and panel 2 show 2.8 TFT SPI 240X320 V1.2, a fitted U2 at the TOUCH traces and rear card holder.

Local 4 and 14 pin straight 2.54 pitch OOMP footprints have 1.70 mm lands and 1 mm drill. Square at SD_CS and VCC per G3. Min nominal edge clearances 2.15 and 1.15 mm. Candidate only, actual plating unknown. G2/D2 straight posts on rear, SD row empty.

The green 3.0 mm callouts in G3 locate the top left centre. The 6.92 is from bottom to lower bore centre. MSP2807 differentiates 3.2 bore from 4.7 outer ring. G3 lower left rim about 31 pixels or 3.16 mm, G2 about 25 or 3.15 mm. Four edge webs nominally at least 1.40 mm. Ring copper not modelled. Check side notches or bezel retention at the four edge dots.

G2 socket with 11 visible joints. First eight down at about 2.51 then a 1.64 transition to three at 1.26. Visible rear link J1 pads 1.13 apart. Four shell attachment sites separate from tail count. No signal inferred on any shell joint. Panel flex under display not externally accessible.

Gallery 3 front, SD pads up, main header down. Description confirms 50 x 86 mm. Four corner bores with apparent 3.0 mm callouts at upper left, check diameter and offsets. Vertical segments 6.40, 69.2 and 10.40 mm. Header offsets marked 8.49 mm at each end. 6.92 mm lower right dimension needs datum check. Seller nominal only.

G3 bare edges 50 × 86, confirmed on matching MSP2807 V1.2 drawing. Largest shared point difference 0.226 mm at H4 over 8 checks. G3 3 px edge allowance for heavy arrows and rim, G2 2 px for blur. Reading bounds 0.62 and 0.51 mm. G3 mean upper pitch 2.546 and lower 2.569 mm, G2 upper 2.561. G3 span 33.40 versus nominal 33.02. Use nominal pitch and offsets, not a corrected grid. Material unknown. Square corners. Ignore removable film tab.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 18 candidate pads. 13 rear markers without copper. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

For catalogue connectors the symbol and footprint come from OOMP Electronics and referenced 3D models come from the KiCad library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress/working.yaml)
