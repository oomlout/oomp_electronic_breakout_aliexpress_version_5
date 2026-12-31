<!-- oomp:readme:start -->
# BMP388 barometric pressure sensor with five-wire cable

AI-generated CAD images and instructions. Errors possible.

## Summary

Sgl Bd w 5P Wire

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/pressure_temperature/bmp388/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012067734269.html)

## Details

[oom.lt/5710bd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress) · BIP39 **finish magnet gate any** · MD5-6 `5710BD`

PCB outline · 24 × 32 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_pressure_temperature_bmp388_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: pressure_temperature
taxonomy_6: bmp388
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N231
webpage_aliexpress: https://www.aliexpress.com/item/1005012067734269.html
part_number_aliexpress: '1005012067734269'
sources:
  listing: https://www.aliexpress.com/item/1005012067734269.html
title: BMP388 barometric pressure sensor with five-wire cable
description: Black pressure sensor board with a blue five-position connector and two mounting holes.
variant: Sgl Bd w 5P Wire
identity_evidence: ComponentLab Store selected Sgl Bd w 5P Wire. Enlarged G5 and D1 identify BMP388 and show
  the bare Pressure board, unlike the blue housing in G6 and D2. Five-way socket and black layout distinguish
  the BMP180 and BMP280 carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005012067734269'
  store: ComponentLab Store
  selected_variant: Sgl Bd w 5P Wire
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - With the socket at the top, the connector labels read INT, SCL, SDA, V, G from left to right. Gold ringed
    holes flank the label group.
  - G5 and D1 mark the module 32 × 24 × 9 mm, DC 5 V, 50 mA and ≤0.25 W. These are seller claims. The housed
    dimensions belong to another option.
  conflicts:
  - Package code is unreadable. Sensor identity rests on the selected option graphic and title.
open_questions:
- Verify PCB edges separately from the module envelope, hole coordinates, socket family and pitch, sensor code
  and logic levels.
observed_interface:
  reference: Components facing viewer, socket at top, left to right
  row:
  - INT
  - SCL
  - SDA
  - V
  - G
study_review:
  checked: '2026-12-31'
  option: Sgl Bd w 5P Wire
  evidence:
  - ComponentLab Store Sgl Bd w 5P Wire selected. G5 and D1 S63879babb48 bare Pressure silk, blue connector,
    BMP388 graphic. Exclude housed G6. XMSJ generic specifications. Electrical values seller claims.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012067734269.html
  option: Sgl Bd w 5P Wire
  question: Package scale check
  sources:
  - url: https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp388-ds001.pdf
    status: matched
    match: Metal lid consistent with named part but code unreadable.
    finding: Bosch section on package outline 2 mm square by 0.75 typical.
    use: Compare projected top width only.
  next_check: Verify fitted sensor.
components:
- item: Socket
  marking: Blue side entry 5P
  quantity: 1
  status: unmatched
- item: Cable
  marking: Loose five wires
  quantity: 1
  status: unmatched
- item: Sensor
  marking: BMP388 claimed
  quantity: 1
  status: unmatched
- item: ICs
  marking: Two six-lead and one small support package
  quantity: 3
  status: unmatched
- item: Indicator
  marking: White chip likely LED
  quantity: 1
  status: unmatched
- item: Passives
  marking: Chip R and C
  quantity: 1
  status: unmatched
breakout_pcb_width: 24
breakout_pcb_height: 32
corner_radius_mm: 1.3
thickness_mm: 1.6
mounting_holes:
- - -8.64
  - 3.83
- - 8.49
  - 3.9
geometry_evidence: G5 unhoused 32 by 24 by 9 used as approximate board extents with socket up. Four virtual
  corners extrapolated. Sensor top projects near 2 mm. Bores about 43 px horizontally. Socket tail span 10.97
  mm suggests apparent pitch 2.74, possibly 2.54 in reality. Use photo spacing only. Approximate radius 1.3
  and thickness 1.6. No tolerances.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 5.1
electronics:
  function: Black pressure sensor board with a blue five-position connector and two mounting holes.
  placement_assumption: Cable exits top with Pressure upside down.
  matching_notes: Tail markers at visible solder feet only. Photograph lacks underside.
  unknowns: Confirm footprint, chip code and logic levels.
interface:
  kind: mixed
  mask: Black
  orientation: Cable exits top with Pressure upside down.
  numbering: Local positions in physical order.
  row_order: Left to right along top.
  placement: Cable exits top with Pressure upside down.
  mounting_note: Two large upper ringed bores. Check ring clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Confirm footprint, chip code and logic levels.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Socket
    location_only: true
    location_basis: G5 solder feet, photograph only
    face: front
    pad1_mm:
    - 6.27
    - 7.61
    pitch_mm: 2.74
    marker_mm: 0.9
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - INT
    - SCL
    - SDA
    - V
    - G
    label_edge: top
  pin_descriptions:
    INT: Interrupt output
    SCL: I2C clock
    SDA: I2C data
    V: Supply per silk
    G: Ground per silk
  survey:
  - - Sensor
    - BMP388 listed
  - - Cable
    - Five wires
  - - Interface
    - I2C
  - - Pitch
    - Photo only
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Socket
    - blue
    - 11.75
    - 3.4
    - 0
    - 16.4
    - 6.8
    - 6
  - - Sensor
    - silver
    - 14.2
    - 24.3
    - 0
    - 2
    - 2
    - 0.75
  - - IC1
    - charcoal
    - 4.14
    - 21.25
    - 0
    - 3
    - 1.5
    - 1
  - - IC2
    - charcoal
    - 9.44
    - 24.14
    - 0
    - 3
    - 1.5
    - 1
  - - IC3
    - charcoal
    - 19.62
    - 23.61
    - 0
    - 3
    - 1.5
    - 1
  - - LED
    - ivory
    - 14.14
    - 17.92
    - 0
    - 2
    - 1
    - 0.8
photo_metrology:
  views:
  - image: G5 scaled 720
    source: Virtual corners at bare edges. Package lid width check approximate due to height.
    face: front
    option: Sgl Bd w 5P Wire
    error_px: 3
    bounds_px: &id001
    - - 547
      - 381
    - - 697
      - 475
    - - 509
      - 644
    - - 353
      - 541
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 24
        - 0
      - - 24
        - 32
      - - 0
        - 32
      check_span_px:
      - - 493
        - 550
      - - 506
        - 558
      check_span_mm: 2
      max_error_mm: 0.55
    points_px:
      H1:
      - 497
      - 453
      H2:
      - 606
      - 522
      J1.1:
      - 542
      - 442
      J1.2:
      - 559
      - 453
      J1.3:
      - 577
      - 464
      J1.4:
      - 594
      - 475
      J1.5:
      - 611
      - 486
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
| Socket · Blue side entry 5P | unmatched |
| Cable · Loose five wires | unmatched |
| Sensor · BMP388 claimed | unmatched |
| ICs · Two six-lead and one small support package | unmatched |
| Indicator · White chip likely LED | unmatched |
| Passives · Chip R and C | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
