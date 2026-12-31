<!-- oomp:readme:start -->
# MAX7219 single 8×8 LED matrix

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/led_matrix/max7219/single_module/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005005960448709.html)

## Details

[oom.lt/ae95d2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress) · BIP39 **purse purse panic face** · MD5-6 `AE95D2`

PCB outline · 32 × 50 mm<br>
[Part folder](./) · `electronic_breakout_output_display_led_matrix_max7219_single_module_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: led_matrix
taxonomy_6: max7219
taxonomy_7: single_module
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N181
webpage_aliexpress: https://www.aliexpress.com/item/1005005960448709.html
part_number_aliexpress: '1005005960448709'
sources:
  listing: https://www.aliexpress.com/item/1005005960448709.html
title: MAX7219 single 8×8 LED matrix
description: Single common-cathode dot matrix carrier with an exposed socketed display driver and two five-pin
  right-angle headers.
variant: Single pictured module
identity_evidence: Only product shown. G1 and G4 read MAX7219CNG and show one 8×8 matrix on green PCB with
  loose cable in G1. Separate design from the long blue four-tile MAX7219 and seven-segment carrier.
listing_review:
  checked: '2026-12-29'
  item: '1005005960448709'
  store: RIXITE Mentality Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G1 input J1 left to right with display up reads VCC GND DIN CS CLK. G2–5 show headers opposite one another.
    G6 rear shows four corner bores, square end pads and two banks of five joints.
  - Seller describes cascading, 5 V operation and a common-cathode matrix. No lit photo confirms LED colour.
  conflicts: []
open_questions:
- Verify bare board dimensions independently of the projecting tile and pins. Check output order, bore centres,
  header pitch and display part code.
geometry_evidence: Seller states 5 × 3.2 × 1.5 cm module and four 3 mm bores. G1 shows the display extending
  past the PCB, so the overall module dimensions are not yet a bare-board reference. G6 bare corner projection
  supports using these as provisional PCB dimensions. Bore spans 3.21 at H2 and 3.17 at H3 between (261,628)
  and (298,628). Allow 0.55 mm diameter discrepancy from 3 px per rim at about 11 px/mm. Retain stated 3. Driver
  joints (171,365) to (242,325) give 7.63 mm across socket, long span 28.32 over 11 intervals. Header spans
  10.27 and 10.34, use nominal 10.16 centred. H3 web 0.61 mm, check. G1 display about 32 mm square, offset
  left, G6 matrix joints span about 24.2 by 17.8 mm. Assume 1.6 mm board, square edges. Verify tile and pin
  overhangs.
hole_diameter_mm: 3
observed_interface:
  orientation: G1 display up, driver and J1 at bottom.
  J1:
  - VCC
  - GND
  - DIN
  - CS
  - CLK
  opposite: Five fitted pins, output legends obscured by display.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sb61de51af9844e7988f3330366673b49B.pdf
  status: One page reviewed, generic product notice without board details.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - RIXITE Mentality Store. One common-cathode 8x8 kit. Six gallery IDs and D1 to D6 match, same generic manual.
    G1 MAX7219CNG, J1 VCC GND DIN CS CLK. G3 tile overhang, G6 driver joints identify input end. Expanded text
    confirms cascade output, 5 V claim and 3 mm bores.
  - Ten drawing positions. Square pads at same end of both rows. Output sequence obscured, mark by position
    only. Socket joints retained as component observations, not external contacts.
components:
- item: Angle strips
  marking: Two fitted five-way banks
  quantity: 2
  status: unmatched
- item: Driver
  marking: MAX7219CNG 24 leads
  quantity: 1
  status: unmatched
- item: Socket
  marking: DIP24
  quantity: 1
  status: unmatched
- item: Display
  marking: 8 by 8 common cathode per listing, unlit
  quantity: 1
  status: unmatched
breakout_pcb_width: 32
breakout_pcb_height: 50
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -13.57
  - 22.6
- - 13.75
  - 22.57
- - -13.89
  - -22.28
- - 13.46
  - -22.25
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Single common-cathode dot matrix carrier with an exposed socketed display driver and two five-pin
    right-angle headers.
  placement_assumption: Matrix above driver. J1 exits down, cascade header up.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin candidate.
    Tail length and shielded end pinout unresolved.
  unknowns: Check cascade pinout and actual LED colour and height.
interface:
  kind: mixed
  mask: Green
  orientation: Matrix above driver. J1 exits down, cascade header up.
  numbering: Local positions in physical order.
  row_order: J1 bottom then J2 top, both left to right.
  placement: Matrix above driver. J1 exits down, cascade header up.
  mounting_note: Four fixing holes. Verify tile access and underside nut clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check cascade pinout and actual LED colour and height.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Angle strips
    location_only: true
    location_basis: G1 silk and G6 joints by socket
    face: front
    pad1_mm:
    - 10.86
    - 48.18
    pitch_mm: 2.54
    marker_mm: 1.45
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC
    - GND
    - DIN
    - CS
    - CLK
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_5
    inventory_item: Angle strips
    location_only: true
    location_basis: G6 opposite row. Square land at front left.
    face: front
    pad1_mm:
    - 10.86
    - 1.26
    pitch_mm: 2.54
    marker_mm: 1.45
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - O1
    - O2
    - O3
    - O4
    - O5
    label_edge: top
  pin_descriptions:
    VCC: Supply input, seller 5 V
    GND: Supply return
    DIN: Serial data input
    CS: Chip select or load
    CLK: Serial clock
    O1: Cascade left square, verify
    O2: Cascade second, verify
    O3: Cascade centre, likely data
    O4: Cascade fourth, verify
    O5: Cascade right, verify
  survey:
  - - Display
    - 8 by 8 dots
  - - Driver
    - MAX7219CNG
  - - Input
    - J1 by driver
  - - Output
    - Pin roles unverified
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Tile
    - charcoal
    - 14.8
    - 15.7
    - 4.5
    - 31.9
    - 31.9
    - 8
  - - Socket
    - charcoal
    - 15.75
    - 38
    - 0
    - 30.5
    - 9.7
    - 3.2
  - - Driver
    - charcoal
    - 15.75
    - 38
    - 3.2
    - 30.8
    - 7.4
    - 4
  matrix_windows:
  - bodies:
    - Tile
    rows: 8
    columns: 8
    colour: ivory
    pitch_mm: 3.98
    diameter_mm: 3
    relief_mm: 0.08
photo_metrology:
  views:
  - image: G6 S7fa1f3ecd22 800 square
    source: Seller module dimensions checked against 3 mm H2 near rim, driver socket and two banks. Rear X
      reflected once.
    face: rear
    option: Single pictured module
    error_px: 3
    bounds_px: &id001
    - - 528
      - 140
    - - 730
      - 373
    - - 266
      - 664
    - - 82
      - 393
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 32
        - 0
      - - 32
        - 50
      - - 0
        - 50
      check_span_px:
      - - 505
        - 167
      - - 538
        - 167
      check_span_mm: 3
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 219
      - 557
      J1.2:
      - 203
      - 535
      J1.3:
      - 189
      - 514
      J1.4:
      - 174
      - 491
      J1.5:
      - 159
      - 471
      J2.1:
      - 649
      - 297
      J2.2:
      - 631
      - 278
      J2.3:
      - 615
      - 259
      J2.4:
      - 598
      - 241
      J2.5:
      - 583
      - 222
      H1:
      - 693
      - 367
      H2:
      - 521
      - 167
      H3:
      - 280
      - 628
      H4:
      - 122
      - 398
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
| Angle strips · Two fitted five-way banks | unmatched |
| Driver · MAX7219CNG 24 leads | unmatched |
| Socket · DIP24 | unmatched |
| Display · 8 by 8 common cathode per listing, unlit | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
