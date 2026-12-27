# ST7789V 240 by 320 TFT display module

2.0 TFT Black, GMT020-02 version 1.1 marking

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
| [SPI row · GND VCC SCL SDA RST DC CS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (J1) | Candidate — unverified |
| TFT and backlight · 2.0TFTSPI | unmatched |
| Flex and controller · ST7789V family per seller | unmatched |
| Rear device · Q1 | unmatched |
| Diodes · D1 to D5 | unmatched |
| Passives · R1 to R6 and C1 C2 | unmatched |

## Scope

Seller title identifies 2.0 inch TFT, ST7789V and 240RGBx320; selected black carrier in enlarged gallery images 2 and 3 reads GMT020-02 VER 1.1.

Drawing gives 4.5 mm from left to first column, 2 mm from top, 28 x 58 mm spacing. The 0.25 mm left/right margin difference is intentional in this transcription. Drawing diameter 2.50 mm conflicts with apparent openings about 20 to 21 px (2.8 to 2.9 mm) in gallery 3. Leave finished diameter unresolved until the edges can be checked.

On 2026-12-27 the enlarged rear inscriptions in gallery 2 and 3 both read GMT020-02 VER:1.1. Supersedes the old GHT transcription in the 2026-12-23 notes. Retain the legacy taxonomy token for ID stability. The earlier roughly 32 mm width estimate is superseded by the full-resolution header span.

Front left to right GND VCC SCL SDA RST DC CS. Drawing gives first centre [10.72,2.80] mm from top left and six 2.54 mm intervals. Right margin 11.29 mm. The 0.80 mm callout concerns the header location, not a verified finished drill on this revision.

Nominal square corners. Manufacturer projection used for study. With 2.50 mm nominal circles, top and bottom edge webs 0.75 mm. Recheck on actual laminate. Compare connected bright regions at grey >174, equivalent diameters 2*sqrt(area/pi). Gallery 3 front 20.3 to 21.3 px, rear 19.3 to 19.8 px, about 2.7 to 3.0 mm. Gallery 7 front 25.6 to 26.9 px across openings at about 9.2 px/mm. These are apparent white apertures, subject to resampling and compositing. Keep the explicit drawing diameter for modelling, not a physical clearance claim. Active window offset and LED stack depend on the actual revision. Material unknown. Connector and panel positions use bounding box X right, Y down in mm.

Gallery 3 original 800 x 800. Front row spans 110 px or 15.29 mm using 37.25 mm over 268 px. Check against 15.24 mm in drawing. Both face samples are from one panel. Rear projects through the PCB with one X reflection. Diameter, component clearance and electrical limits still open.

GoldenMorning seven-pin carrier drawing. Published PCB width and height each +/-0.20 mm. Thickness 1.20 mm and maximum assembly depth 12.10 mm. Check the exact revision on a specimen. The bare LCD and its flex cable use a different outline and pin count.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Screen and rear header are envelopes. Verify bore diameter, post length and panel seating. Flex and small parts omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

For catalogue connectors the symbol and footprint come from OOMP Electronics and referenced 3D models come from the KiCad library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress/working.yaml)
