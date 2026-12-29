<!-- oomp:readme:start -->
# ILI9341 2.8 inch SPI touch TFT V1.2

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

18 candidate pads. 13 rear markers without copper.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/tft_lcd/spi/ili9341/240x320/resistive_touch/v1_2/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008012525962.html)

## Details

[oom.lt/e38dd1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress) · BIP39 **toe hub exile actual** · MD5-6 `E38DD1`

PCB outline · 50 × 86 mm<br>
[Part folder](./) · `electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: tft_lcd
taxonomy_6: spi
taxonomy_7: ili9341
taxonomy_8: 240x320
taxonomy_9: resistive_touch
taxonomy_10: v1_2
taxonomy_11: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N008
webpage_aliexpress: https://www.aliexpress.com/item/1005008012525962.html
part_number_aliexpress: '1005008012525962'
sources: {listing: 'https://www.aliexpress.com/item/1005008012525962.html'}
title: ILI9341 2.8 inch SPI touch TFT V1.2
description: Red portrait TFT board with a resistive touch panel, 14-pin header, four card pads and a rear SD
  socket.
variant: Single pictured module
identity_evidence: Single listing. Gallery 1 shows the display with stylus. Gallery 2 and panel 2 show 2.8 TFT
  SPI 240X320 V1.2, a fitted U2 at the TOUCH traces and rear card holder.
listing_review:
  checked: '2026-12-29'
  item: '1005008012525962'
  store: IoT Hub Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Gallery 3 dimensions and legends viewed from front. Gallery 4 shows ESP32 wiring and J1 supply
      selection. Galleries 5-6 show touch coordinate and pressure demos. Description gives 65K colours, ILI9341,
      4-wire SPI, 3.3-5 V supply, 3.3 V logic and active area 43.2 x 57.6 mm. Treat as claims.', 'Panel 2 shows
      R1-R3 near SD lines. Main connector fitted toward rear, four SD pads empty. U2 suffix unclear.']
  conflicts: [Description calls touch optional. The only pictured module has U2 and the seller demonstrates
      touch. Panel 3 wiring list numbers functions in a different order from gallery 2. Use physical legends.]
breakout_pcb_width: 50
breakout_pcb_height: 86
geometry_evidence: {registration: 'Gallery 3 front, SD pads up, main header down. Description confirms 50 x
    86 mm. Four corner bores with apparent 3.0 mm callouts at upper left, check diameter and offsets. Vertical
    segments 6.40, 69.2 and 10.40 mm. Header offsets marked 8.49 mm at each end. 6.92 mm lower right dimension
    needs datum check. Seller nominal only.', scale: 'G3 bare edges 50 × 86, confirmed on matching MSP2807 V1.2
    drawing. Largest shared point difference 0.226 mm at H4 over 8 checks. G3 3 px edge allowance for heavy
    arrows and rim, G2 2 px for blur. Reading bounds 0.62 and 0.51 mm. G3 mean upper pitch 2.546 and lower 2.569
    mm, G2 upper 2.561. G3 span 33.40 versus nominal 33.02. Use nominal pitch and offsets, not a corrected grid.
    Material unknown. Square corners. Ignore removable film tab.', mounting: 'The green 3.0 mm callouts in G3
    locate the top left centre. The 6.92 is from bottom to lower bore centre. MSP2807 differentiates 3.2 bore
    from 4.7 outer ring. G3 lower left rim about 31 pixels or 3.16 mm, G2 about 25 or 3.15 mm. Four edge webs
    nominally at least 1.40 mm. Ring copper not modelled. Check side notches or bezel retention at the four
    edge dots.', rear: G2 socket with 11 visible joints. First eight down at about 2.51 then a 1.64 transition
    to three at 1.26. Visible rear link J1 pads 1.13 apart. Four shell attachment sites separate from tail count.
    No signal inferred on any shell joint. Panel flex under display not externally accessible., candidate_review: 'Local
    4 and 14 pin straight 2.54 pitch OOMP footprints have 1.70 mm lands and 1 mm drill. Square at SD_CS and
    VCC per G3. Min nominal edge clearances 2.15 and 1.15 mm. Candidate only, actual plating unknown. G2/D2
    straight posts on rear, SD row empty.'}
observed_interface: {reference: 'Front gallery 3 left to right, checked with panel 2 reverse and gallery 2 table.',
  upper: SD_CS SD_MOSI SD_MISO SD_SCK, lower: VCC GND CS RESET DC SDI(MOSI) SCK LED SDO(MISO) T_CLK T_CS T_DIN
    T_DO T_IRQ}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/Sa32f0cf9308645dbb4239773b05602d7R.pdf', status: Universal
    product safety sheet only. No module-specific evidence.}
open_questions: ['Confirm hole centres, header offsets, panel stack and card clearance. Verify controller marks,
    logic and J1 configuration.']
study_review: {checked: '2026-12-29', option: Single pictured module, evidence: 'IoT Hub Store 1005008012525962.
    No SKU controls, one module. Magnified front, all six gallery images and five description panels rechecked.
    Capture 20261229T141402096983Z includes G1–6 at 960 px, D1–5 at 970 and generic manual. G2/D2 V1.2 red rear
    with U2 and header. G3 front HSD028309 D1 panel and 14 joints. D3 and D4 list wire pairs in host order,
    not connector order. G4 J1 pictured open and described as supply selection. Do not treat the diagram as
    approval for any input or jumper setting. G5/6 and D5 show demonstrations only.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005008012525962.html
  option: Single pictured module
  question: Check the hole arrows, controller roles and contact order against the matching 2.8 inch carrier.
  sources:
  - {url: 'https://www.lcdwiki.com/res/MSP2807/MSP2807_Size.pdf', status: matched, match: 'MSP2807 V1.0 LCM
      outline. Rear board marked 2.8 TFT SPI 240X320 V1.2 with same left TOUCH bank, four SD holes, right card
      slot, jumper, passives and four asymmetric bores. Same front pull tape and flex.', finding: '50 × 86 mm
      board, 1.6 thick. Four 3.2 mm bores with 4.70 rings. Top left centre at 3,3. Pitches 44 and 76.08. Header
      row 2 from bottom, SD row 3 from top. Both 2.54 pitch. Touch stack 5.6 mm including PCB, 12.78 with posts.',
    use: 'Adopt nominal drawing and header positions supported by G2 and G3. Drawing unmarked allowance ±0.2
      mm, not confirmed production tolerance. Do not copy unrelated overall thickness as PCB.'}
  - {url: 'https://www.lcdwiki.com/res/MSP2807/MSP2807-2.8-SPI.pdf', status: candidate, match: 'Same MSP2807
      family, jump and connector designations. Exact electrical revision unknown.', finding: 'XC6206 U1, XPT2046
      U2, 1k R1–3 and J1 across supply path. Card symbol includes switch contacts.', use: 'Use component hypotheses
      only. No hidden connections, contact functions or actual ratings transferred.'}
  - {url: 'https://selectro.co.uk/2-8-tft-lcd-screen-with-touch-module-st7735-ili9341-spi-240x320-px.html',
    status: matched, match: 'V1.2 marking, 14 pins, touch, SD and same ordered functions.', finding: 86 × 50.2
      approximate with VCC through T_IRQ and SD_CS through SD_SCK., use: Pin order comparison. Retain 50.0 mm
      from G3 over approximate 50.2.}
  next_check: Confirm panel, measured stack, four holes, SD mouth, jumper state, actual U1 and U2, logic levels
    and continuity on a sample.
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: Screen up, SD pads at top. X right and Y down from upper left, mm. Rotate G2 270 clockwise
  then mirror X. Mounting offsets from centre Y up.
photo_metrology:
  views:
  - image: G3 gallery-03.avif 960 square
    option: Single pictured module
    source: G3 PCB edge arrows and seller specifications, LCDWiki MSP2807 outline comparison.
    face: front
    size_mm: [50, 86]
    bounds_px: [220, 24, 711, 872]
    error_px: 3
    straight_on: true
    points_px:
      J1.1: [426, 53]
      J1.2: [451, 53]
      J1.3: [476, 53]
      J1.4: [501, 53]
      J2.1: [301, 855]
      J2.2: [327, 855]
      J2.3: [352, 855]
      J2.4: [377, 855]
      J2.5: [402, 855]
      J2.6: [427, 855]
      J2.7: [452, 855]
      J2.8: [478, 855]
      J2.9: [503, 855]
      J2.10: [528, 855]
      J2.11: [553, 855]
      J2.12: [578, 855]
      J2.13: [604, 855]
      J2.14: [629, 855]
      H1: [248, 54]
      H2: [680, 54]
      H3: [248, 805]
      H4: [683, 806]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4]
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14]
  - image: G2 gallery-02.avif 960 square
    option: Single pictured module
    source: G3 PCB edge arrows and seller specifications, LCDWiki MSP2807 outline comparison.
    face: rear
    size_mm: [50, 86]
    bounds_px: [142, 3, 826, 400]
    error_px: 2
    straight_on: true
    points_px:
      J1.1: [803, 234]
      J1.2: [803, 213]
      J1.3: [803, 193]
      J1.4: [803, 173]
      J3.1: [588, 251]
      J3.2: [568, 251]
      J3.3: [548, 251]
      J3.4: [528, 251]
      J3.5: [508, 251]
      J3.6: [488, 251]
      J3.7: [468, 251]
      J3.8: [448, 251]
      J4.1: [435, 251]
      J4.2: [425, 251]
      J4.3: [415, 251]
      J5.1: [296, 203]
      J5.2: [287, 203]
      H1: [803, 378]
      H2: [803, 27]
      H3: [196, 377]
      H4: [197, 26]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4]
      J3:
        axis: y
        points: [J3.1, J3.2, J3.3, J3.4, J3.5, J3.6, J3.7, J3.8]
      J4:
        axis: y
        points: [J4.1, J4.2, J4.3]
      J5:
        axis: y
        points: [J5.1, J5.2]
    rotate_cw: 270
mounting_holes:
- [-22, 40]
- [22, 40]
- [-22, -36.08]
- [22, -36.08]
hole_diameter_mm: 3.2
electronics: {function: SPI TFT with separate touch controls and SD breakout., placement_assumption: Front screen.
    Header on rear. SD slot opens left as viewed through front., matching_notes: 'Straight 2.54 mm 4 and 14
    pin OOMP symbols, models and footprints inspected. Reject right-angle and long-pin alternatives. Local micro
    SD candidates lack footprints and have incompatible scale. U2 has 16 legs, XPT2046 plausible. U1 and Q1
    near J1.', unknowns: 'Check actual land sizes, panel thickness, card access, logic voltage, DC polarity,
    jump state, internal paths, driver and touch suffixes.'}
components:
- {item: SD pad row, marking: Unpopulated J4, status: candidate, quantity: 1, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
- {item: Main strip, marking: 14 posts J2, status: candidate, quantity: 1, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_14_pin}
- {item: SD socket, marking: '11 tails, four anchors', status: unmatched, quantity: 1}
- {item: Supply link, marking: J1 appears open, status: unmatched, quantity: 1}
- {item: Touch panel, marking: HSD028309 D1, status: unmatched, quantity: 1}
- {item: Display controller, marking: ILI9341 claimed, status: unmatched, quantity: 1}
- {item: Touch IC, marking: 'U2, possible XPT2046', status: unmatched, quantity: 1}
- {item: Regulator, marking: 'U1, unconfirmed', status: unmatched, quantity: 1}
- {item: Switch candidate, marking: Q1, status: unmatched, quantity: 1}
- {item: SMD passives, marking: 'R1–6, C1–2', status: unmatched}
interface:
  kind: mixed
  mask: Red
  orientation: Screen up. SD row at top. Rear features projected.
  numbering: Main rows left to right. Socket and link down.
  row_order: SD_CS to SD_SCK then VCC to T_IRQ, tail S1 to S11 and JA to JB.
  placement: J1 empty, J2 rear strip.
  mounting_note: Four nominal 3.2 mm bores. Verify bezel and left card clearance.
  model_note: 18 candidate pads. 13 rear markers without copper.
  pinout_note: J1 is silk J4. J5 is silk J1. Rear tails and link are 13 markers only. Verify voltages.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pad1_mm: [21.19, 3]
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4]
    signals: [SD_CS, SD_MOSI, SD_MISO, SD_SCK]
    label_edge: top
    pads_only: true
  - ref: J2
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_14_pin
    pad1_mm: [8.49, 84]
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
    signals: [VCC, GND, CS, RESET, DC, SDI, SCK, LED, SDO, T_CLK, T_CS, T_DIN, T_DO, T_IRQ]
    label_edge: bottom
    face: rear
  - ref: J3
    family: contact_row
    id: study_contact_row_8
    inventory_item: SD socket
    location_only: true
    location_basis: G2 rear projected onto front. No measured pad pattern, copper or circuit.
    face: rear
    pad1_mm: [18.77, 29.92]
    pitch_mm: 2.515
    marker_mm: 0.72
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [S1, S2, S3, S4, S5, S6, S7, S8]
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_3
    inventory_item: SD socket
    location_only: true
    location_basis: G2 rear projected onto front. No measured pad pattern, copper or circuit.
    face: rear
    pad1_mm: [18.77, 49.16]
    pitch_mm: 1.26
    marker_mm: 0.72
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [S9, S10, S11]
    label_edge: left
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Supply link
    location_only: true
    location_basis: G2 rear projected onto front. No measured pad pattern, copper or circuit.
    face: rear
    pad1_mm: [24.81, 66.64]
    pitch_mm: 1.13
    marker_mm: 0.72
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [JA, JB]
    label_edge: left
  pin_descriptions: {SD_CS: Card select, SD_MOSI: Data to card, SD_MISO: Data from card, SD_SCK: Card clock,
    VCC: 'Supply, check link', GND: Ground return, CS: 'LCD select, low', RESET: 'Reset, low', DC: Data or command,
    SDI: 'LCD data in, MOSI', SCK: LCD clock, LED: Backlight control, SDO: 'LCD data out, MISO', T_CLK: Touch
      clock, T_CS: 'Touch select, low', T_DIN: Touch data in, T_DO: Touch data out, T_IRQ: 'Touch IRQ, low',
    S1: 'SD tail 1, unknown', S2: 'SD tail 2, unknown', S3: 'SD tail 3, unknown', S4: 'SD tail 4, unknown',
    S5: 'SD tail 5, unknown', S6: 'SD tail 6, unknown', S7: 'SD tail 7, unknown', S8: 'SD tail 8, unknown',
    S9: 'SD tail 9, unknown', S10: 'SD tail 10, unknown', S11: 'SD tail 11, unknown', JA: 'Link upper, verify',
    JB: 'Link lower, verify'}
  survey:
  - [SD row, 'Empty, silk J4']
  - [Main strip, VCC to T_IRQ]
  - [Rear, 13 position markers]
  - [Jumper, Verify before power]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 10
  detail_title: SD tails and link
  detail_refs: [J3, J4]
  second_detail_refs: [J5]
  vertical_details: true
study_geometry:
  contact_relief_mm: 0.04
  basis: MSP2807 section supports 0.5 adhesive, 2.3 LCD and 1.2 touch. G3 front frame and G2 rear envelope estimates.
    Active window 43.2 by 57.6. Unpowered window shown dark. Card body inset, opens at left. First opening envelope
    reached 0.35 mm into the board, moved into the shell height. Candidate header extends about 8.6 mm below
    board. Rendered overall stack 14.22 mm vs 12.78 dimension in drawing, which stops at LCD, short of touch
    glass. Check actual post length and clearance. Heights, 0.72 diameter markers and 0.04 mm relief illustrative.
    Shell retention tabs, card and removable film omitted.
  boxes:
  - [Tape, graphite, 25, 41, 0, 48, 68, 0.5]
  - [Bezel, silver, 25, 41, 0.5, 50, 69.2, 2.3]
  - [Glass, graphite, 25, 41, 2.8, 49, 68, 1.17]
  - [Window, charcoal, 25, 38.1, 3.97, 43.2, 57.6, 0.03]
  - [Flex, amber, 27, 75.85, 0, 25, 1.55, 0.18]
  - [Card, silver, 9.5, 39.5, -3.8, 16.8, 26, 2.2]
  - [Mouth, charcoal, 1.06, 39.5, -3.43, 0.08, 24, 1.45]
  - [U2, charcoal, 36, 63, -2.8, 5, 4, 1.2]
  - [U1, charcoal, 28, 67, -2.9, 2, 3, 1.3]
  - [Q1, graphite, 21, 67, -2.8, 2, 3, 1.2]
  - [R1, graphite, 27.8, 37.7, -2.35, 2, 0.95, 0.75]
  - [R2, graphite, 27.8, 40.1, -2.35, 2, 0.95, 0.75]
  - [R3, graphite, 27.8, 42.5, -2.35, 2, 0.95, 0.75]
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

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
