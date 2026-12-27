<!-- oomp:readme:start -->
# ST7789V 240 by 320 TFT display module

AI-generated CAD images and instructions. Errors possible.

## Summary

2.0 TFT Black, GMT020-02 version 1.1 marking

Screen and rear header are envelopes. Verify bore diameter, post length and panel seating. Flex and small parts omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/tft_lcd/spi/st7789v/240x320/ght020_02/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006423066286.html)

## Details

[oom.lt/d25dbc](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress) · BIP39 **spoil unknown conduct genuine** · MD5-6 `D25DBC`

PCB outline · 37.25 × 62.0 mm<br>
[Part folder](./) · `electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: tft_lcd
taxonomy_6: spi
taxonomy_7: st7789v
taxonomy_8: 240x320
taxonomy_9: ght020_02
taxonomy_10: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 43
webpage_aliexpress: https://www.aliexpress.com/item/1005006423066286.html
part_number_aliexpress: '1005006423066286'
sources:
  listing: https://www.aliexpress.com/item/1005006423066286.html
title: ST7789V 240 by 320 TFT display module
description: Black PCB SPI TFT display module with four corner mounting holes and
  portrait screen.
variant: 2.0 TFT Black, GMT020-02 version 1.1 marking
identity_evidence: Seller title identifies 2.0 inch TFT, ST7789V and 240RGBx320; selected
  black carrier in enlarged gallery images 2 and 3 reads GMT020-02 VER 1.1.
listing_review:
  checked: '2026-12-22'
  item: '1005006423066286'
  store: Estardyn Choice Store
  selected_variant: 2.0 TFT Black
  source: Exact AliExpress listing in visible in-app browser and selected option images.
  observations:
  - Photograph shows portrait display, mounting holes at four corners and a connection
    row near one short edge.
  - Seller title gives SPI and 240RGBx320 resolution; active display dimensions were
    not established.
  conflicts:
  - Seller title combines OLED and LCD labels, while specifications identify TFT;
    screen technology needs confirmation.
open_questions:
- Measure active area, board outline and display offset and confirm orientation, controller,
  connection labels and pin pitch before matching another TFT.
study_review:
  checked: '2026-12-27'
  option: 2.0 TFT Black
  cache: web_aliexpress/20261227T145601497903Z
  evidence:
  - Estardyn Choice Store item 1005006423066286. Selected black option, seven gallery views, specifications and all ten image panels. Gallery 1 to 3 confirm GMT020-02 VER 1.1. Retain old ID.
  - Rear SPI legends CS DC RST SDA SCL VCC GND. Seller panel 4 CON7 matches after reflection. Panels 2 and 3 show the twelve internal panel connections, separate from the external row.
  - Title says 240RGBx320 and ST7789V. Panel 1 says GMT020-01, 240RGBx320 TFT, ST7789VW. Specifications say 128*64. Keep the title resolution supported by the maker and technical panel, with revision unverified.
  - Nominal carrier and mounting centres from GoldenMorning drawing checked on gallery 3. Panel 1 dimensions refer to LCD stack.
  uncertainty: Verify VER 1.1 hole sizes, bare width, glass and flex offsets, screen type, connector drill, tail height and electrical limits.
previous_study_review:
  checked: '2026-12-23'
  option: 2.0 TFT Black
  evidence:
  - Selected image shows black GHT020-02 VER1.1 carrier, four corner holes, exposed
    connection row and portrait display. Enlarged rear image labels the row CS DC
    RST SDA SCL VCC GND left to right when viewed from rear.
  - Seller title claims 2.0 inch, ST7789V, SPI and 240 x 320. Expanded technical drawing
    is titled GMT020-01 and lists display module size 35.7 x 51.2 x 2.2 mm and active
    area 30.6 x 40.8 mm; these are not explicitly carrier PCB dimensions.
  - Assuming 2.54 mm pin pitch on the listing image would suggest a PCB width around
    32 mm, inconsistent with the stated 35.7 mm display-module width when display
    nearly spans the PCB; therefore neither scale nor fit is established. Listing
    title also calls it OLED while listing specifications call it TFT.
  blocker: Measure exact carrier outline, four bore centers and diameter, seven contact
    pitch/positions/copper/drills, and display enclosure/active area, and confirm
    GHT020-02 versus GMT020-01 correspondence.
recovery_attempts:
  - checked: '2026-12-23'
    option: 2.0 TFT Black
    images: 'Exact configured listing selected image and seller technical feature table.'
    observations: 'The selected carrier has four corner bores and seven row positions. The description expressly calls its measured item GMT020-01 TFT LCD module composed of panel, ICs, FPC and backlight; it lists 35.7 x 51.2 x 2.2 mm for that module. The selected rear carrier is marked GHT020-02 VER1.1.'
    limits: 'The display module dimensions do not identify the bare carrier PCB, and the different codes are not explicitly equated; the prior assumed 2.54 mm row pitch conflicts with using that module width as board scale.'
    needed: 'Exact GHT020-02 carrier dimensions, seven contact and four bore centres, and display offset or documented correlation to the GMT020-01 module.'

board_revision: 'GMT020-02 VER:1.1'
breakout_pcb_width: 37.25
breakout_pcb_height: 62.0
thickness_mm: 1.2
coordinate_system: Display facing viewer, header at top. Mounting offsets from PCB centre in mm, +X right and +Y up.
mounting_holes: [[-14.125,29],[13.875,29],[13.875,-29],[-14.125,-29]]
geometry_evidence:
  layout_check: >-
    Nominal square corners. Manufacturer projection used for study. With 2.50 mm nominal
    circles, top and bottom edge webs 0.75 mm. Recheck on actual laminate.
    Compare connected bright regions at grey >174, equivalent diameters 2*sqrt(area/pi).
    Gallery 3 front 20.3 to 21.3 px, rear 19.3 to 19.8 px, about 2.7 to 3.0 mm.
    Gallery 7 front 25.6 to 26.9 px across openings at about 9.2 px/mm.
    These are apparent white apertures, subject to resampling and compositing.
    Keep the explicit drawing diameter for modelling, not a physical clearance claim.
    Active window offset and LED stack depend on the actual revision. Material unknown.
    Connector and panel positions use bounding box X right, Y down in mm.
  correction: >-
    On 2026-12-27 the enlarged rear inscriptions in gallery 2 and 3 both read GMT020-02 VER:1.1.
    Supersedes the old GHT transcription in the 2026-12-23 notes. Retain the legacy taxonomy token for ID stability.
    The earlier roughly 32 mm width estimate is superseded by the full-resolution header span.
  reference: >-
    GoldenMorning seven-pin carrier drawing. Published PCB width and height each +/-0.20 mm.
    Thickness 1.20 mm and maximum assembly depth 12.10 mm. Check the exact revision on a specimen.
    The bare LCD and its flex cable use a different outline and pin count.
  bores: >-
    Drawing gives 4.5 mm from left to first column, 2 mm from top, 28 x 58 mm spacing.
    The 0.25 mm left/right margin difference is intentional in this transcription.
    Drawing diameter 2.50 mm conflicts with apparent openings about 20 to 21 px (2.8 to 2.9 mm)
    in gallery 3. Leave finished diameter unresolved until the edges can be checked.
  header: >-
    Front left to right GND VCC SCL SDA RST DC CS. Drawing gives first centre [10.72,2.80] mm
    from top left and six 2.54 mm intervals. Right margin 11.29 mm. The 0.80 mm callout
    concerns the header location, not a verified finished drill on this revision.
  observations: >-
    Gallery 3 original 800 x 800. Front row spans 110 px or 15.29 mm using 37.25 mm over 268 px.
    Check against 15.24 mm in drawing. Both face samples are from one panel. Rear projects
    through the PCB with one X reflection. Diameter, component clearance and electrical limits still open.
photo_metrology:
  views:
  - image: Gallery 3 display face, Sfdc39ed443374e60b9724d817806edbaX, 800 px
    option: 2.0 TFT Black
    source: GoldenMorning GMT020-02 PCB drawing, 37.25 x 62.00 mm, and Estardyn gallery 3
    face: front
    straight_on: true
    size_mm: [37.25, 62.0]
    bounds_px: [430,135,698,587]
    error_px: 2
    points_px:
      H1: [460,149]
      H2: [664,149]
      H3: [664,573]
      H4: [459,573]
      J1.1: [506,154]
      J1.2: [524,154]
      J1.3: [543,154]
      J1.4: [562,154]
      J1.5: [579,154]
      J1.6: [598,154]
      J1.7: [616,154]
    rows:
      J1: {axis: x, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7]}
  - image: Gallery 3 rear face, Sfdc39ed443374e60b9724d817806edbaX, 800 px
    option: 2.0 TFT Black
    source: Same GoldenMorning drawing and Estardyn panel, header at top
    face: rear
    straight_on: true
    size_mm: [37.25, 62.0]
    bounds_px: [98,223,366,674]
    error_px: 2
    points_px: {H1: [335,237], H2: [133,236], H3: [133,660], H4: [338,659]}
supplementary_reviews:
- checked: '2026-12-27'
  primary: '1005006423066286'
  option: 2.0 TFT Black
  question: Which drawing describes the seven-pin carrier and where are its mounting centres?
  sources:
  - url: https://goldenmorninglcd.com/tft-display-module/2-inch-240x320-st7789v-gmt020-02/
    drawing: https://goldenmorninglcd.com/wp-content/uploads/2023/08/Drawing2.0-inch-TFT.webp
    pin_table: https://goldenmorninglcd.com/wp-content/uploads/2023/08/Pin-Assignment2.0-inchTFTPins-7P.webp
    status: matched
    match: GMT020-02 marking, four bores, seven pins in matching order, same display orientation, compatible aspect and spans. Drawing lacks an explicit VER 1.1 label.
    finding: PCB and connector dimensions recorded above. The backlight is 35.70 x 51.20 mm. Active area 30.60 x 40.80 mm.
    use: Nominal outline, thickness, hole pattern and header positions for a study. Check bore diameter separately.
  - url: https://goldenmorninglcd.com/wp-content/uploads/2023/08/GMT020-02.pdf
    status: conflict
    match: Same product code, but page 4 shows a 22-contact flex and no carrier mounting pattern.
    finding: V1 panel measures 34.60 x 47.80 mm, maximum 2.03 mm thick. Active area agrees.
    use: Panel context only. Exclude from PCB size and external pin numbering.
  - url: https://toppoplcd.com/productdetails_5632923.html
    status: conflict
    match: GMT020-02, seven pins at 2.54 mm and matching active area. No VER 1.1 identification.
    finding: Gives 37.5 x 62 x 3.4 mm. Width exceeds the drawing nominal by 0.25 mm, outside its stated +/-0.20 mm.
    use: Keep the maker's dimensioned carrier drawing as nominal. Do not average widths or infer a 3.4 mm laminate.
  next_check: Verify bare width, bore size, tolerances, connector height and panel seating on VER 1.1 before fit.
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006423066286.html
  option: 2.0 TFT Black
  question: Can the carrier drawing resolve the display offset, bore callouts and pin order?
  sources:
  - url: https://goldenmorninglcd.com/wp-content/uploads/2023/08/Drawing2.0-inch-TFT.webp
    status: matched
    match: Same four corners, seven-pin top row, pitch span, panel and SPI orientation. No revision guarantee.
    finding: Left panel offset 0.85 mm, top 5.60 mm, active window 2.44 mm below panel edge. Four bores nominally 2.5 mm.
    use: Layout study with nominal bores only. Do not transfer screw clearance or claim measured fit.
  - url: https://goldenmorninglcd.com/wp-content/uploads/2023/08/Pin-Assignment2.0-inchTFTPins-7P.webp
    status: matched
    match: All seven numbers match seller panel 4 and reflected rear SPI header.
    finding: GND VCC SCL SDA RST DC CS from front.
    use: External legend mapping. Check supply, levels, reset polarity and actual controller separately.
  next_check: Confirm bore diameter and actual panel seating on the black VER 1.1 carrier.
corner_radius_mm: 0
hole_diameter_mm: 2.5
electronics:
  function: Portrait colour display with seven-wire power and SPI interface.
  placement_assumption: Display facing viewer with header above screen and posts projecting behind.
  matching_notes: >-
    Local seven-way OOMP symbol and through-hole pattern have seven consecutive positions
    at 2.54 mm. Rotate 90 degrees. A square pad 1, 1.7 mm pads and 1 mm drill are
    footprint assumptions. Manufacturer 0.8 mm callout does not prove the drill.
    Suppress the local upright STEP body in favour of a rear clearance envelope.
    Rear photo shows Q1 with a tab and three leads. Do not equate it with a specific regulator.
  unknowns: Confirm ST7789V versus ST7789VW, resolution, supply, logic levels, rotation, backlight and component values.
components:
- {item: SPI row, quantity: 1, marking: GND VCC SCL SDA RST DC CS, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin}
- {item: TFT and backlight, quantity: 1, marking: 2.0TFTSPI, status: unmatched}
- {item: Flex and controller, marking: ST7789V family per seller, status: unmatched}
- {item: Rear device, quantity: 1, marking: Q1, status: unmatched}
- {item: Diodes, quantity: 5, marking: D1 to D5, status: unmatched}
- {item: Passives, marking: R1 to R6 and C1 C2, status: unmatched}
interface:
  kind: mixed
  mask: Black
  orientation: Screen facing you, SPI header at top.
  numbering: GND at left, CS at right. View through to rear header.
  row_order: GND VCC SCL SDA RST DC CS.
  placement: Rear posts. Pin 1 is 10.72 mm from left and 2.8 mm from top.
  mounting_note: Nominal 2.5 mm bores. Verify diameter and edge clearance.
  model_note: Screen and rear header are envelopes. Verify bore diameter, post length and panel seating. Flex and small parts omitted.
  pinout_note: Rear header through front. Check supply and logic levels.
  connectors:
  - {ref: J1, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [10.72,2.8], pads: [1,2,3,4,5,6,7], signals: [GND,VCC,SCL,SDA,RST,DC,CS], pads_only: true}
  pin_descriptions:
    GND: Supply return and signal reference.
    VCC: Supply input. Verify voltage.
    SCL: SPI clock from host.
    SDA: Serial data from host.
    RST: Display reset. Verify polarity.
    DC: Selects data or command.
    CS: Chip select for this display.
  survey:
  - [Carrier, GMT020-02 revision 1.1]
  - [Screen, Nominal 30.6 x 40.8 mm window]
  - [Rear, Check pin length and flex clearance]
  - [Holes, Verify nominal 2.5 mm diameter]
study_geometry:
  basis: >-
    Manufacturer backlight outline and offset. Centre active area horizontally
    within panel. Split 2.20 mm into glass and a 0.10 mm surface tint.
    Rear spacer and posts are estimates, 11.94 mm including display versus
    12.10 mm maximum on drawing. Omit protective tab, flex, Q1 and passives.
  boxes:
  - [Panel, charcoal, 18.7,31.2,0,35.7,51.2,2.1]
  - [Window, graphite, 18.7,28.44,2.1,30.6,40.8,0.1]
  - [Header, charcoal, 18.34,2.8,-3.74,17.78,2.54,2.54]
  - [GND, silver, 10.72,2.8,-9.74,0.64,0.64,6]
  - [VCC, silver, 13.26,2.8,-9.74,0.64,0.64,6]
  - [SCL, silver, 15.80,2.8,-9.74,0.64,0.64,6]
  - [SDA, silver, 18.34,2.8,-9.74,0.64,0.64,6]
  - [RST, silver, 20.88,2.8,-9.74,0.64,0.64,6]
  - [DC, silver, 23.42,2.8,-9.74,0.64,0.64,6]
  - [CS, silver, 25.96,2.8,-9.74,0.64,0.64,6]
```
</details>

## Parts

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/contact_sheet.png"><img src="oomp_normalized/presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](oomp_normalized/presentation/contact_sheet.png) · [Print A4](oomp_normalized/presentation/board_reference.pdf) | <a href="oomp_normalized/presentation/contact_sheet.pdf"><img src="oomp_normalized/presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](oomp_normalized/presentation/contact_sheet.pdf) · [Full image](oomp_normalized/presentation/survey.png) | <a href="oomp_normalized/presentation/images/pinout.png"><img src="oomp_normalized/presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](oomp_normalized/presentation/images/pinout.png) · [PDF](oomp_normalized/presentation/images/pinout.pdf) · [SVG](oomp_normalized/presentation/images/pinout.svg) · [CSV](oomp_normalized/presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/pcb_isometric.png"><img src="oomp_normalized/presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](oomp_normalized/presentation/images/pcb_isometric.png) · [STEP](oomp_normalized/oomp/interface.step) | <a href="oomp_normalized/presentation/images/pcb_front.png"><img src="oomp_normalized/presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](oomp_normalized/presentation/images/pcb_front.png) · [PCB](oomp_normalized/oomp/working.kicad_pcb) | <a href="oomp_normalized/presentation/images/pcb_back.png"><img src="oomp_normalized/presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](oomp_normalized/presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/dimensions.png"><img src="oomp_normalized/presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](oomp_normalized/presentation/images/dimensions.png) · [SVG](oomp_normalized/presentation/images/dimensions.svg) · [Bare STEP](oomp_normalized/oomp/bare.step) | <a href="oomp_normalized/presentation/images/dimensions_a4.png"><img src="oomp_normalized/presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](oomp_normalized/presentation/images/dimensions_a4.png) · [SVG](oomp_normalized/presentation/images/dimensions_a4.svg) · [PDF](oomp_normalized/presentation/images/dimensions_a4.pdf) | <a href="oomp_normalized/presentation/images/schematic.png"><img src="oomp_normalized/presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](oomp_normalized/presentation/images/schematic.png) · [SVG](oomp_normalized/presentation/images/schematic.svg) · [KiCad](oomp_normalized/oomp/working.kicad_sch) |

[Component CSV](oomp_normalized/presentation/bom.csv) · [KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [DRC](oomp_normalized/oomp/working.kicad.drc) · [ERC](oomp_normalized/oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| [SPI row · GND VCC SCL SDA RST DC CS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (J1) | Candidate — unverified |
| TFT and backlight · 2.0TFTSPI | unmatched |
| Flex and controller · ST7789V family per seller | unmatched |
| Rear device · Q1 | unmatched |
| Diodes · D1 to D5 | unmatched |
| Passives · R1 to R6 and C1 C2 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
