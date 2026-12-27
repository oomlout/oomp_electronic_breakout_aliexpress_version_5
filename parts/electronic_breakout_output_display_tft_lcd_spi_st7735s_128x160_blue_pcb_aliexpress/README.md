<!-- oomp:readme:start -->
# ST7735S 128 by 160 TFT display module

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

1pcs blue PCB, seller described 1.8 inch display

Eight markers, frame, window, flex and U4. No copper, contact drills or loose header.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/tft_lcd/spi/st7735s/128x160/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008974306385.html)

## Details

[oom.lt/49dfcf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress) · BIP39 **endorse wrist stadium great** · MD5-6 `49DFCF`

PCB outline · 35 × 55.6 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_output_display_tft_lcd_spi_st7735s_128x160_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: tft_lcd
taxonomy_6: spi
taxonomy_7: st7735s
taxonomy_8: 128x160
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 79
webpage_aliexpress: https://www.aliexpress.com/item/1005008974306385.html
part_number_aliexpress: '1005008974306385'
sources:
  listing: https://www.aliexpress.com/item/1005008974306385.html
title: ST7735S 128 by 160 TFT display module
description: Blue SPI colour TFT display module with four corner mounting holes and
  a header along one short edge.
variant: 1pcs blue PCB, seller described 1.8 inch display
identity_evidence: Seller title identifies ST7735S 128x160 SPI TFT; selected image
  shows blue PCB, rectangular display window, four corner holes and a pad row on one
  short edge.
listing_review:
  checked: '2026-12-22'
  item: '1005008974306385'
  store: Wealth Prosperity Store
  selected_variant: 1pcs
  source: Exact AliExpress listing in visible in-app browser and selected option photographs.
  observations:
  - Display window occupies most of the board; header pads run along the short edge
    opposite the display flex region.
  - Seller title describes TFT LCD but specification field labels the display OLED.
  - Seller description photograph shows four mounting holes, clipped PCB corners and
    eight loose-header positions labelled GND VCC SCL SDA RES DC CS BL.
  - The seller does not give PCB and display-window dimensions or their relative positions
    in the inspected description.
  conflicts:
  - Display technology is inconsistently labelled TFT LCD and OLED; verify actual
    panel.
open_questions:
- Measure active window, board dimensions and display offset; confirm controller,
  supply, pin labels and orientation.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1pcs
    images: 'Exact configured listing selected front and rear gallery images.'
    observations: 'Blue carrier has four corner holes, clipped corners and eight edge positions with loose header. Seller title describes 1.8-inch ST7735S TFT while another field calls the technology OLED.'
    limits: 'The 1.8-inch display descriptor does not identify a measurable PCB diagonal or screen-window boundary, and no bare board dimension or verified pitch scales its clipped outline and contacts.'
    needed: 'Measured bare carrier, four bores and eight pads, display window and offset, and confirmed panel technology.'
study_review:
  checked: '2026-12-27'
  option: 1pcs
  evidence: >-
    Wealth Prosperity Store 1005008974306385. Selected Color 1pcs
    and confirmed position 7. Gallery 1 paired front and rear, 2 and 3
    loose header, 4 loose rear, 5 and 6 installed rear header, 7 to 9
    reuse image 2. Expanded seller panels 1 and 8 show installed header,
    2 both faces, 3 and 4 loose rear, 5 to 7 and 9 loose front.
    Front RGB TFT LCD, eight positions GND VCC SCL SDA RES DC CS BL.
    Reverse DRIVER IC:ST7735 and NOMEN_TEC V2.0 with U4 R1 R5 R6 C2.
    Title ST7735S 3.3V and TFT. Conflicting OLED, 18 inches and a-TFT
    entries in Specifications. Use visible board only. No manual linked.
  uncertainty: >-
    Assume 2.54 mm for eight drawing positions only. Check revision,
    technology, power, logic levels, backlight control, physical pitch,
    mounting holes and display window on a sample.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008974306385.html
  option: 1pcs
  question: Can the blue eight-way carrier be checked against a dimensioned drawing?
  sources:
  - url: https://funduinoshop.com/media/pdf/7c/25/56/F23109098.pdf
    status: candidate
    match: Similar blue eight-position ST7735 carrier with four holes and flex opposite J1. RST and BLK vs RES and BL. No confirmation of NOMEN_TEC V2.0.
    finding: >-
      Page 1 gives 35 by 56 mm. Page 2 shows 34.70 by 55.00 mm bare
      and 31.00 by 50.93 hole pattern. J1 diagram gives DC and CS in
      positions 6 and 7. Prose pin list inconsistent. U4 R1 R5 R6 C2
      designators agree with the photographed board.
    use: >-
      Compare outline and vertical spacing only. Reject horizontal
      transfer. Do not assign backlight circuit, pin voltage or chip
      suffix from this sheet.
  - url: https://github.com/WeActStudio/WeAct-ST7735
    status: candidate
    match: 1.8 inch TFT module, manufacturer and revision differ.
    finding: Nominal 56 by 35 mm.
    use: Size comparison only.
  next_check: Measure outer contact span, both bore spacings and aperture offsets. Check panel ID before selecting a driver.
breakout_pcb_width: 35
breakout_pcb_height: 55.6
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: [[0.9,0],[34.1,0],[35,0.9],[35,54.7],[34.1,55.6],[0.9,55.6],[0,54.7],[0,0.9]]
mounting_holes: [[-15.04,25.51],[14.95,25.51],[-15.04,-25.29],[15.03,-25.38]]
hole_diameter_mm: 2.2
coordinate_system: Display up, pads at top with GND left. Positions right and down from upper left in mm. Bores right and up from centre.
geometry_evidence:
  scale: >-
    Panel 2 at 1000 square, seven intervals of 31 px in each face
    give 217 px. Front straight row, rear 3 px total drift. Inferred
    front 34.99 x 55.55, rear 34.99 x 55.63. Reading allowances
    0.99 and 1.38 mm exclude pitch, lens and artwork error. Repeated
    images share scale. Ignore advertised diagonal. No independent
    measurement. Stock 1.6 assumed, unknown material and tolerances.
  outline: >-
    Upper photo corners clipped about 10 to 12 px. Left edge starts
    at y68 vs y57 extremum and top at x170 vs x160. Right edge similarly
    clipped to x828. Use 0.9 mm chamfers. Check screw seating on sample.
  holes: >-
    Bright opening about 27 px at x176 to 203 on upper photo y87.
    Exclude metal ring. Use front centres and nominal 2.2 mm. Front
    H1 to H2 29.99 and rear 29.90 vs drawing 31.00. H1 to H3 50.80
    front and 50.72 rear vs 50.93. Top webs near 1.19, side webs near
    1.35 mm. Top, bottom and pad edge distances near or within reading
    error. Verify all holes, edge clearances and fastener heads before fit.
  display: >-
    Frame x218 to 781 in raw front spans y4.67 to 50.8 on study.
    Dark glass bounds and inner dark area tracked separately. Window
    [1.88,6.39] to [33.18,44.33] about 31.3 x 37.94. Optical border
    estimate only. No active pixel rectangle established. Flex near
    raw y171 to 400 at x218 to 255. Rear component positions reflected.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    pitch_mm: 2.54
    basis: Eight visible holes with a square GND. Straight loose strip in selected option and fitted rear strip in gallery 5. Use PCB holes only.
    limits: A 2 mm grid would imply about 27.5 x 44 mm and conflict with the similar eight-way carrier. Multiply by true pitch divided by 2.54. Check GND to BL physically.
  corroboration:
  - {source: Funduino page 2 outer width, option: 1pcs, independent: false, span: width, mm: 34.7, error_mm: 0.1}
  - {source: Funduino page 2 outer height, option: 1pcs, independent: false, span: height, mm: 55, error_mm: 0.1}
  - {source: Funduino page 2 vertical hole spacing, option: 1pcs, independent: false, span: [H1,H3], mm: 50.93, error_mm: 0.1}
  views:
  - image: Description panel 2 upper front, 1000 x 1000
    option: 1pcs
    source: Rotate counterclockwise to place GND at left. Virtual corners at straight edge intersections.
    face: front
    straight_on: true
    axis: x
    error_px: 2
    corners_px: [[838,57],[838,484],[160,484],[160,57]]
    pitch_points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]
    points_px:
      J1.1: [821,161]
      J1.2: [821,192]
      J1.3: [821,223]
      J1.4: [821,254]
      J1.5: [821,285]
      J1.6: [821,316]
      J1.7: [821,347]
      J1.8: [821,378]
      H1: [810,87]
      H2: [810,453]
      H3: [190,87]
      H4: [189,454]
      GLASS_A: [766,71]
      GLASS_B: [250,471]
      WINDOW_A: [760,80]
      WINDOW_B: [297,462]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]}
  - image: Description panel 2 lower reverse, 1000 x 1000
    option: 1pcs
    source: Same rotation, rear GND at right. Reflect X. Shared artwork scale.
    face: rear
    straight_on: true
    axis: x
    error_px: 2
    corners_px: [[839,517],[839,944],[160,944],[160,517]]
    pitch_points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]
    points_px:
      J1.1: [821,841]
      J1.2: [822,810]
      J1.3: [822,779]
      J1.4: [823,748]
      J1.5: [824,717]
      J1.6: [824,686]
      J1.7: [824,655]
      J1.8: [824,624]
      H1: [809,915]
      H2: [811,550]
      H3: [190,915]
      H4: [189,548]
      U4: [482,627]
      C2: [411,779]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]}
electronics:
  function: SPI colour display. Verify controller variant, supply, backlight and active area.
  placement_assumption: Loose straight header in 1pcs picture. Gallery shows rear installation as alternative.
  matching_notes: >-
    OOMP straight eight-pin 2.54 candidate has symbol, footprint and
    STEP. No exact pitch or drill specification. Candidate 1.7 lands
    leave about 0.38 to 0.62 mm at top, less than reading allowance.
    Do not assume fitted header, post length or verified copper.
  unknowns: Controller suffix, panel technology, logic limits, pull-ups, resistors, backlight circuit and stack height.
components:
- {item: Display bank, quantity: 1, marking: GND through BL, status: unmatched}
- {item: Loose header, quantity: 1, marking: Straight eight positions, status: unmatched}
- {item: Header candidate, marking: Pitch only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin, status: candidate}
- {item: Display, quantity: 1, marking: RGB TFT LCD, status: unmatched}
- {item: Controller, quantity: 1, marking: ST7735 silk vs ST7735S title, status: unmatched}
- {item: Rear device, quantity: 1, marking: U4, status: unmatched}
- {item: Resistors, quantity: 3, marking: R1 R5 R6, status: unmatched}
- {item: Capacitor, quantity: 1, marking: C2, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Display up. GND upper left, flex below.
  numbering: Left to right from square GND. Rear reads BL to GND.
  row_order: GND VCC SCL SDA RES DC CS BL.
  placement: Eight unpopulated positions. Rear header optional.
  mounting_note: Four estimated openings. Verify spacing and webs near clips.
  model_note: Eight markers, frame, window, flex and U4. No copper, contact drills or loose header.
  pinout_note: Check controller suffix, voltage and backlight. Window estimate only.
  survey:
  - [Panel, TFT silk vs OLED field.]
  - [Driver, ST7735 vs ST7735S title.]
  - [Row, Verify pitch and power.]
  - [Fit, Check holes and window.]
  pin_descriptions:
    GND: Ground reference.
    VCC: Supply. Verify range.
    SCL: SPI serial clock.
    SDA: SPI data input.
    RES: Display reset.
    DC: Data or command select.
    CS: Display chip select.
    BL: Backlight. Verify circuit.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_8, inventory_item: Display bank, location_only: true, face: front, location_basis: Unfilled row. Both faces visible. No drill data., pad1_mm: [8.52,1.39], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3,4,5,6,7,8], signals: [GND,VCC,SCL,SDA,RES,DC,CS,BL], label_edge: top}
study_geometry:
  basis: >-
    Front panel 2 estimates. Approximate three-layer rectangular display
    envelope with an amber flex patch. Inner dark area is illustrative.
    U4 located on rear. All heights assumed. Omit pin strip and passives.
    Check installed thickness, usable aperture and connector clearance.
    Relief and marker dimensions for display only.
  contact_relief_mm: 0.05
  boxes:
  - [Frame, silver, 17.5, 27.75, 0, 34.5, 46.1, 1.8]
  - [Glass, graphite, 17.53, 27.04, 1.8, 32.77, 42.28, 0.6]
  - [Window, charcoal, 17.53, 25.36, 2.4, 31.3, 37.94, 0.08]
  - [Flex, amber, 18.32, 49.49, 1.8, 18.75, 2.6, 0.2]
  - [U4, charcoal, 25.97, 29.25, -2.7, 1.55, 2.9, 1.1]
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
| Display bank · GND through BL | unmatched |
| Loose header · Straight eight positions | unmatched |
| [Header candidate · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Display · RGB TFT LCD | unmatched |
| Controller · ST7735 silk vs ST7735S title | unmatched |
| Rear device · U4 | unmatched |
| Resistors · R1 R5 R6 | unmatched |
| Capacitor · C2 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
