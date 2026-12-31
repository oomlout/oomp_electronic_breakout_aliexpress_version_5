<!-- oomp:readme:start -->
# TCS3200 colour-to-frequency module

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

TCS3200

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/colour/rgb/frequency/tcs3200/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013038259219.html)

## Details

[oom.lt/35378b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress) · BIP39 **cry rough tower manual** · MD5-6 `35378B`

PCB outline · 23.56 × 31.1 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_colour_rgb_frequency_tcs3200_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: colour
taxonomy_5: rgb
taxonomy_6: frequency
taxonomy_7: tcs3200
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N179
webpage_aliexpress: https://www.aliexpress.com/item/1005013038259219.html
part_number_aliexpress: '1005013038259219'
sources:
  listing: https://www.aliexpress.com/item/1005013038259219.html
title: TCS3200 colour-to-frequency module
description: Colour sensor with a central optical package, four clear illumination LEDs and opposed four-pin
  banks.
variant: TCS3200
identity_evidence: TCS3200 selected. Gallery 7 is the unshrouded black eight-contact board also in description
  11. The other selector explicitly reads GY-31 TCS230 with a blue shrouded board and different header layout.
  Different from existing TCS34725 I²C board.
listing_review:
  checked: '2026-12-29'
  item: '1005013038259219'
  store: Shop1105406148 Store
  selected_variant: TCS3200
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - Gallery 5 black reverse reads Color Sensor. Four small corner bores and fitted headers. Description 11
    with GND upper left shows GND OE S1 S0 across top and VCC OUT S2 S3 below.
  - U1 is transparent with eight leads. C1 and C2 visible along with R1–R5 and R7–R9. Description panels 8–10
    show the other board.
  conflicts:
  - Gallery 1 groups both as GY-31 TCS3200 but prose says TCS230. TCS3200 is the exact selector only. No readable
    IC code or GY-31 marking on the black PCB.
open_questions:
- Confirm optical part number and frequency response, pin pitch and order, bores, illumination height and board
  dimensions.
observed_interface:
  orientation: Description 11, component side up with OE bank at top, both rows left to right.
  top:
  - GND
  - OE
  - S1
  - S0
  bottom:
  - VCC
  - OUT
  - S2
  - S3
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S61398eb04f914d8fb9b7173f74dc937bQ.pdf
  status: Reviewed one page. Generic electronics notice with Model None.
study_review:
  checked: '2026-12-31'
  option: TCS3200
  evidence:
  - Shop1105406148 Store. Selected TCS3200, G7 S7cbb327533c. G5 black rear shows fitted posts. D11 S00beace057b
    gives two four-way legends. Expanded text names TCS230. Separate GY-31 TCS230 blue carrier excluded. Linked
    generic manual unchanged.
  - Eight surveyed locations. G7, D11 and D12 agree on bare optical package and four clear LEDs. Verify actual
    IC code before using filter table.
components:
- item: Header
  marking: Fitted four-way strips
  quantity: 2
  status: unmatched
- item: Colour sensor
  marking: Clear eight-lead U1, TCS3200 option
  quantity: 1
  status: unmatched
- item: Illumination
  marking: Clear domed LED
  quantity: 4
  status: unmatched
- item: Resistors
  marking: R1 to R5 and R7 to R9. Four 331 marks
  quantity: 8
  status: unmatched
- item: Capacitors
  marking: C1 and C2
  quantity: 2
  status: unmatched
photo_metrology:
  views:
  - image: D11 S00beace057b 1000 square
    source: G5 black rear confirms two strips. D11 front solder joints. Exclude G5 blue board.
    option: TCS3200
    face: front
    straight_on: true
    bounds_px:
    - 228
    - 116
    - 800
    - 871
    error_px: 6
    points_px:
      J1.1:
      - 418
      - 150
      J1.2:
      - 479
      - 149
      J1.3:
      - 539
      - 150
      J1.4:
      - 603
      - 150
      J2.1:
      - 413
      - 824
      J2.2:
      - 476
      - 823
      J2.3:
      - 540
      - 823
      J2.4:
      - 600
      - 824
      H1:
      - 276
      - 166
      H2:
      - 761
      - 165
      H3:
      - 268
      - 825
      H4:
      - 761
      - 826
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
      J2:
        axis: x
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
    axis: x
    pitch_points:
    - J1.1
    - J1.2
    - J1.3
    - J1.4
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    basis: Black G5 and D12 have fitted single-row posts. D11 gap about 62 px versus eight-lead package spacing
      near 31 px supports 2.54 over 2.0. Package identity not established.
    limits: Drawing only. Check pitch, edge offsets and outline on a sample. Lengths scale with actual pitch
      divided by assumed pitch.
breakout_pcb_width: 23.56
breakout_pcb_height: 31.1
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -9.8
  - 13.49
- - 10.17
  - 13.53
- - -10.13
  - -13.65
- - 10.17
  - -13.69
geometry_evidence: D11 185 px upper and 187 lower span. Left edge drifts by about 10 px, bounds midpoint used.
  G5 shows four holes with similar proportions. Inner bores approximately 28 px. Straight sides assumed, slight
  upper left image step not clear as machining. Assume square corners and 1.6 mm laminate. LED lenses tilted
  in photo, centre estimates use bases.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 1.16
electronics:
  function: Colour sensor with a central optical package, four clear illumination LEDs and opposed four-pin
    banks.
  placement_assumption: Optics facing viewer, GND at top left. Rear posts.
  matching_notes: Two 4-way header candidates. Fitted rear strips visible but drill and copper unknown.
  unknowns: Verify sensor type, OE logic and LED height.
interface:
  kind: mixed
  mask: Black
  orientation: Optics facing viewer, GND at top left. Rear posts.
  numbering: Local positions in physical order.
  row_order: Rows left to right. Read lower text after rotating.
  placement: Optics facing viewer, GND at top left. Rear posts.
  mounting_note: Four small corner bores. Confirm diameter and purpose.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify sensor type, OE logic and LED height.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: D11 upper row
    face: rear
    pad1_mm:
    - 7.83
    - 1.4
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - GND
    - OE
    - S1
    - S0
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header
    location_only: true
    location_basis: D11 lower row
    face: rear
    pad1_mm:
    - 7.67
    - 29.14
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VCC
    - OUT
    - S2
    - S3
    label_edge: bottom
  pin_descriptions:
    GND: Supply return
    OE: Output enable
    S1: Frequency scale bit 1
    S0: Frequency scale bit 0
    VCC: Supply input
    OUT: Light dependent frequency
    S2: Filter select line 2
    S3: Filter select line 3
  survey:
  - - Optics
    - Four illumination LEDs
  - - Scale
    - S0 and S1
  - - Filter
    - S2 and S3
  - - Output
    - Frequency
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U1
    - ivory
    - 11.8
    - 15.62
    - 0
    - 5.1
    - 4
    - 1.7
  - - C1
    - amber
    - 1.7
    - 15.65
    - 0
    - 1.6
    - 3.2
    - 1.6
  - - C2
    - amber
    - 5.05
    - 15.65
    - 0
    - 1
    - 1.9
    - 1
  - - R1
    - charcoal
    - 15.45
    - 7.6
    - 0
    - 0.9
    - 2
    - 0.6
  - - R2
    - charcoal
    - 7.02
    - 7.6
    - 0
    - 0.9
    - 2
    - 0.6
  - - R3
    - charcoal
    - 6.84
    - 23.7
    - 0
    - 0.9
    - 2
    - 0.6
  - - R4
    - charcoal
    - 16.74
    - 23.7
    - 0
    - 0.9
    - 2
    - 0.6
  - - R5
    - charcoal
    - 12.74
    - 7.6
    - 0
    - 0.9
    - 2
    - 0.6
  - - R7
    - charcoal
    - 9.7
    - 23.7
    - 0
    - 0.9
    - 2
    - 0.6
  - - R8
    - charcoal
    - 10
    - 7.6
    - 0
    - 0.9
    - 2
    - 0.6
  - - R9
    - charcoal
    - 20.35
    - 15.65
    - 0
    - 0.9
    - 2
    - 0.6
  cylinders:
  - - LED1
    - ivory
    - 2.87
    - 7.91
    - 0
    - 2.45
    - 7
  - - LED2
    - ivory
    - 20.42
    - 7.59
    - 0
    - 2.45
    - 7
  - - LED3
    - ivory
    - 2.86
    - 23.2
    - 0
    - 2.45
    - 7
  - - LED4
    - ivory
    - 20.27
    - 23.25
    - 0
    - 2.45
    - 7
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
| Header · Fitted four-way strips | unmatched |
| Colour sensor · Clear eight-lead U1, TCS3200 option | unmatched |
| Illumination · Clear domed LED | unmatched |
| Resistors · R1 to R5 and R7 to R9. Four 331 marks | unmatched |
| Capacitors · C1 and C2 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
