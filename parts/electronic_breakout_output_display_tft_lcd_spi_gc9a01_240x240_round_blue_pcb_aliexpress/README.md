<!-- oomp:readme:start -->
# GC9A01 round 1.28 inch SPI display

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS

Seven candidate lands only. No internal routing.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/tft_lcd/spi/gc9a01/240x240/round/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012726166144.html)

## Details

[oom.lt/d9184e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress) · BIP39 **suit second nuclear news** · MD5-6 `D9184E`

PCB outline · 38 × 45.5 mm<br>
[Part folder](./) · `electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: tft_lcd
taxonomy_6: spi
taxonomy_7: gc9a01
taxonomy_8: 240x240
taxonomy_9: round
taxonomy_10: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N012
webpage_aliexpress: https://www.aliexpress.com/item/1005012726166144.html
part_number_aliexpress: '1005012726166144'
sources: {listing: 'https://www.aliexpress.com/item/1005012726166144.html'}
title: GC9A01 round 1.28 inch SPI display
description: Blue circular TFT with a rectangular connector tab, two mounting holes and a loose seven-way header.
variant: 1PCS
identity_evidence: Selected 1PCS in gallery 1 and 7. Gallery 4 rear reads 240x240 and IC GC9A01. Seller specifications
  and panel 7 independently name that model within the listing.
listing_review:
  checked: '2026-12-29'
  item: '1005012726166144'
  store: Shop1103942526 Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations: ['Gallery 2-3 and 8 show multipacks. Gallery 5 and 6 show the front, folded flex and empty pads.
      Rear carries a small regulator and passives. Panel 7 gives 0.135 mm dot pitch, 32.4 mm active diameter,
      two parallel white LEDs, typical 400 cd/m2 and operating -20 to +70 degrees C.', 'Panel 9 shows XC6206P332MR
      regulator U3, H1 PZ254-1-07-Z-8.5, 3.3 V internal rail and reset network. Confirm markings and population.']
  conflicts: ['Panel 7 module dimensions 45.5 x 48 x 11.5 mm differ from panel 8 explicit PCB dimensions. Panel
      8 shows a fitted header and both 11.3 and 11.50 depth references, but selected pins are loose.']
breakout_pcb_width: 38
breakout_pcb_height: 45.5
thickness_mm: 1.6
hole_diameter_mm: 2
mounting_holes:
- [-9.63, -16.92]
- [9.63, -16.92]
coordinate_system: Front LCD up, connector below. Positions in mm from virtual upper left with X right and Y
  down. Bores from bounding centre with Y up. Rear reflected once.
geometry_evidence:
  registration: Panel 8 PCB arrows give 38 x 45.5 mm and 1.60 PCB thickness. Tongue 22.92 mm wide. Two 2 mm
    bores spaced 19.26 mm symmetrically about X zero, 5.83 mm up from bottom. X = +/-19.26/2, Y = 5.83 - 45.5/2.
    Connector Y = 1.76 - 22.75 = -20.99 mm. Seven 1 mm holes at 2.54 mm pitch spanning 15.24 mm. Header pins
    0.64 mm square. Backlight 35.6 +/-0.1 by 38.1 +/-0.1 mm, rear SMD max 1.2 mm. Board tolerance unknown.
  outline: D8 38 diameter body, 45.5 overall bare PCB, thickness 1.60. Tab 22.92 across, 11.32 high. R19 circle
    from (19,19) at X7.54 and 30.46 meets tab at Y34.155 vs dimension 34.18, a 0.025 mm rounding difference.
    Prefer analytic intersection. D2 corners turn within about 22 px or 1.02 mm. Use provisional R1. D7 overall
    45.5 × 48 × 11.5 inconsistent, includes no clear PCB endpoints. Material and production tolerance unknown.
  calibration: D8 allow 1 px for centreline width. D2 allow 3 px, film covers east point. Least squares circle
    on blue rim Y210 to 909 every five pixels, B minus R >32, G minus R >16, R<145. Skip right edge Y485–690.
    Centre (640.18,594.75), R409.09. Largest radial error 2.91 px. Right estimate 1049. D2 top and bottom are
    PCB edge, excluding substrate shadow. Nominal D8 centres adopted over D2 pin Y about 0.18 mm lower.
  mounting: D8 bores Ø2, spacing 19.26, 5.83 above base, 0.83 nominal web to straight side. G1 and D2 holes
    about 45 px in D2 or 2.09 mm inside about 66 px ring. Ring copper omitted. Check fastener head clearance
    at flex. No independent tolerance.
  header: PZ254-1-07-Z-8.5 per D9. D8 pitch 2.54, through Ø1, square posts 0.64. D2 VCC square right with six
    round lands. Local straight OOMP 7 pin machine footprint 1 mm drill and 1.7 lands. D2 roughly 37 px = 1.72.
    Minimum nominal bottom gap 1.76−0.85=0.91 mm. No fitted posts in 1PCS. D8 rear posts represent one assembly
    possibility. Verify plating and shoulder. Reject right angle and elongated variants.
  internal: D9 U2 bonded flex 12 positions. Under screen in D2. No external terminals on this flex established.
    D9 U3 candidate XC6206P332MR internal 3.3 rail. Five 1k series positions per diagram and apparent 102 on
    D4. R6 marked ambiguously, R11 reset pull-up, R8 option. No continuous wiring inferred.
  rear_estimate:
    image: D4 1360 square, subtract 200 from X and 269 from Y for crop coordinates below.
    method: Affine estimate for envelopes only. Map projected disc centre (415,342) and bores (843,458),(545,640)
      to (19,19), (9.37,39.67), (28.63,39.67). Check unused row ends (870,519) and (634,665) give (11.33,43.91)
      and (26.67,44.02). Shoulder pixels (444,597),(793,386) project to (30.16,33.94),(7.70,34.05). Allow about
      0.5 mm for perspective and raised bodies.
    upper_px:
    - [355, 417]
    - [381, 398]
    - [432, 374]
    - [462, 349]
    - [492, 331]
    - [517, 314]
    - [543, 302]
    - [568, 287]
    lower_px:
    - [560, 521]
    - [582, 508]
    - [606, 494]
    - [628, 477]
    - [651, 465]
    - [676, 450]
observed_interface: {reference: 'Panel 8 LCD front left to right. Panel 9 numbers in reverse, square pad 1 on
    right.', row: RST CS DC SDA SCL GND VCC, functions: 'Panel 9 gives active low reset and select, data or
    command, SPI data and clock, return and power.'}
open_questions: ['Confirm curved outline to tongue transitions, tab corner radii, rear part heights, voltage
    limits and fitted header orientation.']
study_review: {checked: '2026-12-29', option: 1PCS, evidence: 'Shop1103942526 Store 1005012726166144, selected
    1PCS. G1 magnified, G1 to G8, expanded seller description and D1 to D9 rechecked. Archive 20261229T144852727396Z
    includes improved G4 and G6. D1 repeats D3. G1 and G7 single with loose strip. D2 bare row. D4 1.28” TFT
    VER1.0, 240×240, IC:GC9A01. D4 lower resistors marked like 102, R6 less clear. No linked manual.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005012726166144.html
  option: 1PCS
  question: Does the blue circular display use the eight-pin MSP1281 outline, and can its header be identified?
  sources:
  - {url: 'https://www.lcdwiki.com/index.php?title=1.28inch_IPS_Module', status: conflict, match: 'Similar 1.28
      inch GC9A01, but eight contacts starting at GND and ending BLK.', finding: '38.03 × 45.80, separate BLK
      and different order. D4 is seven contacts with VCC at square pad.', use: 'Reject dimensions, pin mapping,
      logic and voltage transfer. Use D8 PCB-specific arrows and D9 on the seven-pin version.'}
  next_check: Verify the controller suffix, supply, exact tab radius, post fitting side, LCD stack and plated
    hole tolerances on a sample.
corner_radius_mm: 0
photo_metrology:
  views:
  - image: D8 description-08.avif 816 × 607
    option: 1PCS
    face: front
    straight_on: true
    bounds_px: [200.5, 160.5, 455.5, 465.5]
    size_mm: [38, 45.5]
    source: Seller D8 bare PCB dimensions. D2 rightmost point under film tab estimated by circular fit of visible
      rim.
    error_px: 1
    points_px:
      J1.7: [277, 454]
      J1.6: [294, 454]
      J1.5: [311, 454]
      J1.4: [328, 454]
      J1.3: [345, 454]
      J1.2: [362, 454]
      J1.1: [379, 454]
      H1: [263.5, 426.5]
      H2: [392.5, 426.5]
    rows:
      J1:
        axis: x
        points: [J1.7, J1.6, J1.5, J1.4, J1.3, J1.2, J1.1]
  - image: D2 description-02.avif 1360 square
    option: 1PCS
    face: front
    straight_on: true
    bounds_px: [230, 188, 1049, 1166]
    size_mm: [38, 45.5]
    source: Seller D8 bare PCB dimensions. D2 rightmost point under film tab estimated by circular fit of visible
      rim.
    error_px: 3
    points_px:
      J1.7: [477, 1132]
      J1.6: [532, 1132]
      J1.5: [587, 1132]
      J1.4: [642, 1132]
      J1.3: [698, 1132]
      J1.2: [753, 1132]
      J1.1: [808, 1132]
      H1: [433, 1043]
      H2: [851, 1042]
    rows:
      J1:
        axis: x
        points: [J1.7, J1.6, J1.5, J1.4, J1.3, J1.2, J1.1]
  corroboration:
  - source: D8 separate bore centre arrow
    option: 1PCS
    independent: false
    span: [H1, H2]
    mm: 19.26
    error_mm: 0.01
  - source: D8 six pitch dimension
    option: 1PCS
    independent: false
    span: [J1.7, J1.1]
    mm: 15.24
    error_mm: 0.01
breakout_outline:
  outer:
  - [7.54, 34.154814]
  - via: [0, 19]
    to: [19, 0]
  - via: [38, 19]
    to: [30.46, 34.154814]
  - [30.46, 44.5]
  - via: [30.167107, 45.207107]
    to: [29.46, 45.5]
  - [8.54, 45.5]
  - via: [7.832893, 45.207107]
    to: [7.54, 44.5]
  - [7.54, 34.154814]
electronics: {function: Round normally black 240 × 240 GC9A01 SPI display., placement_assumption: LCD front
    and regulator rear. Seven bare lands., matching_notes: Inspected straight seven-way OOMP pads. Possible
    U3 electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr. Three leads
    match but no readable part code., unknowns: 'Population, voltage, stack, glass, pin fit, passives, flex
    and cable clearance.'}
components:
- {item: Header row, marking: H1 loose straight strip, status: candidate, quantity: 1, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin}
- {item: LCD and flex, marking: U2 GC9A01 claimed, status: unmatched, quantity: 1}
- {item: Regulator, marking: U3 per drawing, status: unmatched, quantity: 1}
- {item: Resistors, marking: 'R6, R8 to R14', status: unmatched, quantity: 8}
- {item: Capacitors, marking: C3 to C7 per D9, status: unmatched, quantity: 5}
- {item: Backlight, marking: Two white LEDs claimed, status: unmatched, quantity: 1}
reference_circuit: {source: 'D9 diagram only, no measured values. Verify net assignments and lettering.', U2_in_pin_order: GND
    LEDK LEDA VDD GND GND DC CS SCL SDA RST GND, U3_in_pin_order: GND VOUT VIN, R6: 2R, R8: 51k, R11: 10k, series: 'SCL
    SDA DC CS RST, five 1k positions', capacitors: 'C5 and C4 106, C3 C6 C7 104. Confirm overlapping text at
    input.'}
interface:
  kind: mixed
  mask: Blue
  orientation: Screen up. Loose strip omitted.
  numbering: Front left to right, physical pad 7 to 1.
  row_order: J1 maps H1 on D9. VCC is square pad 1.
  placement: Loose straight strip. No header fitted.
  mounting_note: Two 2 mm bores. Check web, bezel and flex clearance.
  model_note: Seven candidate lands only. No internal routing.
  pinout_note: Drawing 1 is RST (pad 7). Square VCC is pad 1 at right. Verify supply and logic levels.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin
    pad1_mm: [26.62, 43.74]
    pitch_mm: 2.54
    angle: 270
    direction: -1
    pads: [7, 6, 5, 4, 3, 2, 1]
    signals: [RST, CS, DC, SDA, SCL, GND, VCC]
    label_edge: bottom
    pads_only: true
  pin_descriptions: {RST: 'Reset, active low', CS: 'Select, active low', DC: Data or command, SDA: SPI serial
      data, SCL: SPI clock, GND: Ground return, VCC: 'Supply, verify level'}
  survey:
  - [Screen, 32.4 mm active area]
  - [Header, 7 pins supplied loose]
  - [Order, VCC at square pad 1]
  - [Scope, No internal wiring]
study_geometry:
  contact_relief_mm: 0.04
  basis: D8 35.6 circular envelope and 32.4 active area, front projection 1.4 approximate. Upper and lower margins
    in D8 imply centre at 19,19. Ignore shipping film. Flex and end fold approximated per D2. Rear estimates
    from D4 within Max 1.2 D8 label. Confirm actual glass shape and projection, rear pin orientation and heights.
  boxes:
  - [Flex, amber, 19, 38.08, 0, 10.6, 2.54, 0.23]
  - [Tail, charcoal, 19, 38.055, 0.23, 12.4, 2.49, 1.17]
  - [U3, charcoal, 19.93, 21, -2.75, 2.9, 1.4, 1.15]
  - [Body0, ivory, 24.71, 21, -2.28, 0.84, 1.16, 0.68]
  - [End0_-1, silver, 24.71, 20.3, -2.28, 0.84, 0.24, 0.68]
  - [End0_1, silver, 24.71, 21.7, -2.28, 0.84, 0.24, 0.68]
  - [Body1, ivory, 22.88, 21, -2.28, 0.84, 1.16, 0.68]
  - [End1_-1, silver, 22.88, 20.3, -2.28, 0.84, 0.24, 0.68]
  - [End1_1, silver, 22.88, 21.7, -2.28, 0.84, 0.24, 0.68]
  - [Body2, ivory, 17.67, 21, -2.28, 0.84, 1.16, 0.68]
  - [End2_-1, silver, 17.67, 20.3, -2.28, 0.84, 0.24, 0.68]
  - [End2_1, silver, 17.67, 21.7, -2.28, 0.84, 0.24, 0.68]
  - [Body3, ivory, 15.74, 21, -2.28, 0.84, 1.16, 0.68]
  - [End3_-1, silver, 15.74, 20.3, -2.28, 0.84, 0.24, 0.68]
  - [End3_1, silver, 15.74, 21.7, -2.28, 0.84, 0.24, 0.68]
  - [Body4, ivory, 14.05, 21, -2.28, 0.84, 1.16, 0.68]
  - [End4_-1, silver, 14.05, 20.3, -2.28, 0.84, 0.24, 0.68]
  - [End4_1, silver, 14.05, 21.7, -2.28, 0.84, 0.24, 0.68]
  - [Body5, charcoal, 12.55, 21, -2.28, 0.84, 1.16, 0.68]
  - [End5_-1, silver, 12.55, 20.3, -2.28, 0.84, 0.24, 0.68]
  - [End5_1, silver, 12.55, 21.7, -2.28, 0.84, 0.24, 0.68]
  - [Body6, charcoal, 10.95, 21, -2.28, 0.84, 1.16, 0.68]
  - [End6_-1, silver, 10.95, 20.3, -2.28, 0.84, 0.24, 0.68]
  - [End6_1, silver, 10.95, 21.7, -2.28, 0.84, 0.24, 0.68]
  - [Body7, charcoal, 22.41, 33.65, -2.28, 0.84, 1.16, 0.68]
  - [End7_-1, silver, 22.41, 32.949999999999996, -2.28, 0.84, 0.24, 0.68]
  - [End7_1, silver, 22.41, 34.35, -2.28, 0.84, 0.24, 0.68]
  - [Body8, charcoal, 21.01, 33.65, -2.28, 0.84, 1.16, 0.68]
  - [End8_-1, silver, 21.01, 32.949999999999996, -2.28, 0.84, 0.24, 0.68]
  - [End8_1, silver, 21.01, 34.35, -2.28, 0.84, 0.24, 0.68]
  - [Body9, charcoal, 19.49, 33.65, -2.28, 0.84, 1.16, 0.68]
  - [End9_-1, silver, 19.49, 32.949999999999996, -2.28, 0.84, 0.24, 0.68]
  - [End9_1, silver, 19.49, 34.35, -2.28, 0.84, 0.24, 0.68]
  - [Body10, charcoal, 17.9, 33.65, -2.28, 0.84, 1.16, 0.68]
  - [End10_-1, silver, 17.9, 32.949999999999996, -2.28, 0.84, 0.24, 0.68]
  - [End10_1, silver, 17.9, 34.35, -2.28, 0.84, 0.24, 0.68]
  - [Body11, charcoal, 16.51, 33.65, -2.28, 0.84, 1.16, 0.68]
  - [End11_-1, silver, 16.51, 32.949999999999996, -2.28, 0.84, 0.24, 0.68]
  - [End11_1, silver, 16.51, 34.35, -2.28, 0.84, 0.24, 0.68]
  - [Body12, charcoal, 14.91, 33.65, -2.28, 0.84, 1.16, 0.68]
  - [End12_-1, silver, 14.91, 32.949999999999996, -2.28, 0.84, 0.24, 0.68]
  - [End12_1, silver, 14.91, 34.35, -2.28, 0.84, 0.24, 0.68]
  - [U3Leg0, silver, 19, 21.99, -1.95, 0.42, 0.58, 0.35]
  - [U3Leg1, silver, 20.86, 21.99, -1.95, 0.42, 0.58, 0.35]
  - [U3Leg2, silver, 19.93, 20.01, -1.95, 0.42, 0.58, 0.35]
  cylinders:
  - [Rim, silver, 19, 19, 0, 17.8, 1.15]
  - [Face, charcoal, 19, 19, 1.15, 17.62, 0.22]
  - [Display, graphite, 19, 19, 1.37, 16.2, 0.03]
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
| [Header row · H1 loose straight strip](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (J1) | Candidate — unverified |
| LCD and flex · U2 GC9A01 claimed | unmatched |
| Regulator · U3 per drawing | unmatched |
| Resistors · R6, R8 to R14 | unmatched |
| Capacitors · C3 to C7 per D9 | unmatched |
| Backlight · Two white LEDs claimed | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
