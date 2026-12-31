<!-- oomp:readme:start -->
# Square MAX31855 K-type thermocouple carrier

AI-generated CAD images and instructions. Errors possible.

## Summary

Square MAX31855

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/temperature/thermocouple/spi/max31855/square/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006209059594.html)

## Details

[oom.lt/2d2fb3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_thermocouple_spi_max31855_square_blue_pcb_aliexpress) · BIP39 **coffee laugh series script** · MD5-6 `2D2FB3`

PCB outline · 20.1 × 20.1 mm<br>
[Part folder](./) · `electronic_breakout_sensor_temperature_thermocouple_spi_max31855_square_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: temperature
taxonomy_5: thermocouple
taxonomy_6: spi
taxonomy_7: max31855
taxonomy_8: square
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N203
webpage_aliexpress: https://www.aliexpress.com/item/1005006209059594.html
part_number_aliexpress: '1005006209059594'
sources:
  listing: https://www.aliexpress.com/item/1005006209059594.html
title: Square MAX31855 K-type thermocouple carrier
description: Square blue thermocouple board with a five-pad digital interface and a separate two-pole terminal
  block.
variant: Square MAX31855
identity_evidence: Selected and read back Square MAX31855. G8 matches G5 and upper G7. Four holes, unlike the
  single central bore and fitted connectors of the catalogue MAX6675. Excluded the rectangle and both probe
  bundles.
listing_review:
  checked: '2026-12-29'
  item: '1005006209059594'
  store: DIY-Victor Store
  selected_variant: Square MAX31855
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G8 shows MAX6675 and MAX31855 legends, eight leads and one chip passive. Green block and five-pin header
    supplied loose in photo.
  - G7 resolves Red minus and Yellow plus at right, GND through CLK at left. D1 describes SPI and unsoldered
    accessories.
  conflicts:
  - Dual silk and faint IC top code cannot confirm the populated part. D1 claims regulation and level conversion
    without clear evidence in G5 or G8. Title and seller temperature ranges differ.
open_questions:
- Verify fitted chip suffix, logic levels, polarity and range, corner profile, bores, terminal pitch and connector
  fit.
breakout_pcb_width: 20.1
breakout_pcb_height: 20.1
geometry_evidence: G7 upper square and D1, arrows between opposite outer edges with header on left. Millimetres,
  tolerance unstated. Lower drawing belongs to rectangle. G7 upper 407 px spans. Four openings about 52 px.
  Asymmetric mounting pattern. Corner reliefs about 1.05 mm along each side, concave arc estimates supported
  by G8 lower edge. Pitches from 210 px across four spaces and 72 px across one. Assume 1.6 mm laminate.
observed_interface:
  reference: G7 upper component view, each side top to bottom
  left:
  - GND
  - VCC
  - DO
  - CS
  - CLK
  right:
  - Red -
  - Yellow +
study_review:
  checked: '2026-12-31'
  option: Square MAX31855
  evidence:
  - DIY-Victor Store, Square MAX31855 selected G8 S597b2f97507. G7 Sc58f1a6ce38 upper only. Expanded text claims
    regulation and level shifting. Original D1 image S524982d8937 now appears at end of description.
  - Four bores and corner scallops. Dual MAX6675 and MAX31855 silk, IC code inconclusive. One visible passive.
    No evidence to rely on 5 V logic compatibility. Header and green terminal loose.
components:
- item: Header
  marking: Black loose 5P
  quantity: 1
  status: unmatched
- item: Terminal
  marking: Green loose 2P
  quantity: 1
  status: unmatched
- item: Converter
  marking: SO8 MAX31855 per selection, code unclear
  quantity: 1
  status: unmatched
- item: Passive
  marking: Likely ceramic bypass
  quantity: 1
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -4.2
  - 7.99
- - 7.58
  - 7.99
- - -4.2
  - -7.6
- - 7.58
  - -7.6
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.55
electronics:
  function: Square blue thermocouple board with a five-pad digital interface and a separate two-pole terminal
    block.
  placement_assumption: Ground upper left. Red minus upper right. Block assumed to open right.
  matching_notes: Loose parts and drills unverified. Nominal 2.54 and 3.5. Seller accessories shown separately.
  unknowns: Verify chip ID, logic voltage, probe and conversion range.
interface:
  kind: mixed
  mask: Blue
  orientation: Ground upper left. Red minus upper right. Block assumed to open right.
  numbering: Local positions in physical order.
  row_order: Both sides down from top.
  placement: Ground upper left. Red minus upper right. Block assumed to open right.
  mounting_note: Four bores about 11.8 by 15.6 mm apart. Check head clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify chip ID, logic voltage, probe and conversion range.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G7 silk and five slots
    face: front
    pad1_mm:
    - 2
    - 4.77
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - GND
    - VCC
    - DO
    - CS
    - CLK
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Terminal
    location_only: true
    location_basis: G7 Red above Yellow
    face: front
    pad1_mm:
    - 16.3
    - 8.05
    pitch_mm: 3.5
    marker_mm: 1.4
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - T-
    - T+
    label_edge: right
  pin_descriptions:
    GND: Ground return
    VCC: Supply, verify level
    DO: Serial data out
    CS: Chip select
    CLK: Serial clock
    T-: Red negative per silk
    T+: Yellow positive per silk
  survey:
  - - Option
    - Square MAX31855
  - - Bus
    - SPI
  - - Input
    - K type per seller
  - - Parts
    - Loose connectors
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Converter
    - charcoal
    - 9.55
    - 10
    - 0
    - 5
    - 3.9
    - 1.6
  - - Cap
    - amber
    - 10
    - 4.2
    - 0
    - 2.05
    - 1.25
    - 0.8
breakout_outline:
  outer:
  - - 1.05
    - 0
  - - 19.05
    - 0
  - via:
    - 19.44
    - 0.66
    to:
    - 20.1
    - 1.05
  - - 20.1
    - 19.05
  - via:
    - 19.44
    - 19.44
    to:
    - 19.05
    - 20.1
  - - 1.05
    - 20.1
  - via:
    - 0.66
    - 19.44
    to:
    - 0
    - 19.05
  - - 0
    - 1.05
  - via:
    - 0.66
    - 0.66
    to:
    - 1.05
    - 0
photo_metrology:
  views:
  - image: G7 upper 960 square
    source: Square PCB arrows. Read openings excluding solder rings.
    option: Square MAX31855
    face: front
    straight_on: true
    bounds_px:
    - 278
    - 83
    - 685
    - 490
    error_px: 3
    points_px:
      H1:
      - 397
      - 125
      H2:
      - 635
      - 125
      H3:
      - 399
      - 442
      H4:
      - 637
      - 440
      J1.1:
      - 319
      - 177
      J1.2:
      - 319
      - 229
      J1.3:
      - 319
      - 282
      J1.4:
      - 319
      - 335
      J1.5:
      - 319
      - 387
      J2.1:
      - 608
      - 245
      J2.2:
      - 608
      - 317
    size_mm:
    - 20.1
    - 20.1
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
| Header · Black loose 5P | unmatched |
| Terminal · Green loose 2P | unmatched |
| Converter · SO8 MAX31855 per selection, code unclear | unmatched |
| Passive · Likely ceramic bypass | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
