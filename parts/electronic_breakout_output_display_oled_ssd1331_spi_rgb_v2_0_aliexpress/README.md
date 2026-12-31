<!-- oomp:readme:start -->
# SSD1331 V2.0 seven-pin colour OLED carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

1 PCS

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/oled/ssd1331/spi/rgb/v2_0/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005004166227174.html)

## Details

[oom.lt/2bd3a1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_oled_ssd1331_spi_rgb_v2_0_aliexpress) · BIP39 **cloth other dress tent** · MD5-6 `2BD3A1`

PCB outline · 27.3 × 30.7 mm<br>
[Part folder](./) · `electronic_breakout_output_display_oled_ssd1331_spi_rgb_v2_0_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: oled
taxonomy_6: ssd1331
taxonomy_7: spi
taxonomy_8: rgb
taxonomy_9: v2_0
taxonomy_14: aliexpress
intake_queue_id: N134
webpage_aliexpress: https://www.aliexpress.com/item/1005004166227174.html
part_number_aliexpress: '1005004166227174'
sources:
  listing: https://www.aliexpress.com/item/1005004166227174.html
title: SSD1331 V2.0 seven-pin colour OLED carrier
description: SPI display with a 96 by 64 panel per V2.0 drawing, seven contacts across the top and a lower
  recess for the panel tail. PCB colour unknown.
variant: 1 PCS
identity_evidence: HESAI 3C Electronic components Store. G2 V2.0 96*64OLED rear drawing and G3 front both show
  seven positions and identical notch. Two arrow stems overlap the first two circles in G3. Distinct from SSD1351
  square panel and I2C OLEDs.
listing_review:
  store: HESAI 3C Electronic components Store
  observations:
  - G2 HTB1citqiMfH8 rear square pin at right and six round pads. G3 HTB10HjRcjgy 960 square crop x407 to 685
    y341 to 391 has seven small circles at x474 498 522 545 568 592 615. Six intervals.
  - Option 1 PCS. Description enumerates seven SPI positions GND through CS. Seller specifies SSD1331.
  conflicts:
  - Attribute 128 by 64 disagrees with V2.0 drawing and product text 96 by 64. G2 setback 6.03, G3 6.09. No
    delivered board photo. Seller warns production may change.
  checked: '2026-12-31'
  item: '1005004166227174'
  selected_variant: 1 PCS
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Confirm supplied V2.0, contact order, colour, resolution, header and board thickness before use.
study_review:
  checked: '2026-12-31'
  option: 1 PCS
  evidence:
  - HESAI 3C Electronic components Store 1 PCS. G2 V2.0 96*64OLED square J1 pad on right of rear maps to left
    of front. G3 at native size resolves seven centers including the two crossed by dimension extensions. Description
    enumerates seven. No physical photo to verify shipped build.
  - G2 rear U1 tail area below, L1 near 16.2,7.3 rear view from left, U2 near 22,6.6 and U3 near 16,12.6. D1,
    resistor and capacitor arrays opposite. Panel bonding not an external header. Panel dimensions from G3.
components:
- item: Header
  marking: Seven rear pins per side drawing
  quantity: 1
  status: unmatched
- item: Panel
  marking: V2.0 carrier OLED 96x64 claimed
  quantity: 1
  status: unmatched
- item: Flex
  marking: U1 panel termination
  quantity: 1
  status: unmatched
- item: Inductor
  marking: L1 rear
  quantity: 1
  status: unmatched
- item: Rear ICs
  marking: U2 and U3
  quantity: 2
  status: unmatched
- item: Diode
  marking: D1 rear
  quantity: 1
  status: unmatched
- item: Passives
  marking: R and C rows on back
  quantity: 1
  status: unmatched
breakout_pcb_width: 27.3
breakout_pcb_height: 30.7
corner_radius_mm: 0
thickness_mm: 1.2
mounting_holes:
- - -11.65
  - 13.35
- - 11.65
  - 13.35
- - 11.65
  - -13.35
- - -11.65
  - -13.35
geometry_evidence: G2/G3 bare board 27.3 by 30.7. G3 mounting centres 2 from edges, 2 mm inner and 3.5 mm outer.
  Lower notch 14 by 2. G2 offset 6.03 centres 6 x 2.54 exactly. G3 6.09 differs 0.06. G2 setback 1.5. G3 side
  1.20 taken as laminate and panel thickness estimates. Verify physical fit.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2
electronics:
  function: SPI display with a 96 by 64 panel per V2.0 drawing, seven contacts across the top and a lower recess
    for the panel tail. PCB colour unknown.
  placement_assumption: Screen toward viewer, header above. Recess below.
  matching_notes: Drawing only. SPI labels per text. Header appears to project rearward, 11.3 dimension at
    side. Check mating form.
  unknowns: Check pin 1, resolution and supply on actual unit.
interface:
  kind: mixed
  mask: Unknown
  orientation: Screen toward viewer, header above. Recess below.
  numbering: Local positions in physical order.
  row_order: Left to right from square seen through board.
  placement: Screen toward viewer, header above. Recess below.
  mounting_note: Four rings. Verify edge clearance and panel stack.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check pin 1, resolution and supply on actual unit.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_7
    inventory_item: Header
    location_only: true
    location_basis: G2 and G3 views. Square first, G3 pitch.
    face: rear
    pad1_mm:
    - 6.03
    - 1.5
    pitch_mm: 2.54
    marker_mm: 1.25
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    signals:
    - GND
    - VCC
    - SCL
    - SDA
    - RES
    - DC
    - CS
    label_edge: top
  pin_descriptions:
    GND: Supply return
    VCC: Supply rail
    SCL: SPI clock
    SDA: Serial data in
    RES: Reset
    DC: Data or command
    CS: Chip select
  survey:
  - - Carrier
    - V2.0
  - - Pixels
    - 96 by 64 likely
  - - Interface
    - SPI
  - - Driver
    - SSD1331 claimed
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Glass
    - charcoal
    - 13.65
    - 15.35
    - 0
    - 25.7
    - 22.2
    - 1.2
  - - Active
    - green
    - 13.65
    - 13.06
    - 1.2
    - 20.14
    - 13.42
    - 0.06
breakout_outline:
  outer:
  - - 0
    - 0
  - - 27.3
    - 0
  - - 27.3
    - 30.7
  - - 20.65
    - 30.7
  - - 20.65
    - 28.7
  - - 6.65
    - 28.7
  - - 6.65
    - 30.7
  - - 0
    - 30.7
photo_metrology:
  views:
  - image: G3 native 960 front drawing
    source: G3 outline and bore centres. G2 square pin identified after reflection.
    option: 1 PCS
    face: front
    straight_on: true
    bounds_px:
    - 418
    - 349
    - 672
    - 632
    error_px: 3
    points_px:
      H1:
      - 437
      - 367
      H2:
      - 653
      - 367
      H3:
      - 653
      - 614
      H4:
      - 437
      - 614
      J1.1:
      - 474
      - 362
      J1.2:
      - 498
      - 362
      J1.3:
      - 522
      - 362
      J1.4:
      - 545
      - 362
      J1.5:
      - 568
      - 362
      J1.6:
      - 592
      - 362
      J1.7:
      - 615
      - 362
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
        - J1.7
    size_mm:
    - 27.3
    - 30.7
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
| Header · Seven rear pins per side drawing | unmatched |
| Panel · V2.0 carrier OLED 96x64 claimed | unmatched |
| Flex · U1 panel termination | unmatched |
| Inductor · L1 rear | unmatched |
| Rear ICs · U2 and U3 | unmatched |
| Diode · D1 rear | unmatched |
| Passives · R and C rows on back | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
