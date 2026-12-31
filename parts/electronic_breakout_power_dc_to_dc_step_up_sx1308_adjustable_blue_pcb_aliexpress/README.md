<!-- oomp:readme:start -->
# SX1308 adjustable boost converter

AI-generated CAD images and instructions. Errors possible.

## Summary

boost module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/dc_to_dc/step_up/sx1308/adjustable/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005011973968747.html)

## Details

[oom.lt/85d4f3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress) · BIP39 **magic pole sport comic** · MD5-6 `85D4F3`

PCB outline · 23 × 16 mm<br>
[Part folder](./) · `electronic_breakout_power_dc_to_dc_step_up_sx1308_adjustable_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: dc_to_dc
taxonomy_5: step_up
taxonomy_6: sx1308
taxonomy_7: adjustable
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N206
webpage_aliexpress: https://www.aliexpress.com/item/1005011973968747.html
part_number_aliexpress: '1005011973968747'
sources:
  listing: https://www.aliexpress.com/item/1005011973968747.html
title: SX1308 adjustable boost converter
description: Compact adjustable step-up board with a blue upright trimmer, four corner connections and a 4R7
  inductor.
variant: boost module
identity_evidence: Color boost module selected and read back. G6 and G7 match D2. Shorter than the MT3608 carrier
  with its 220 inductor and different trimmer position.
listing_review:
  checked: '2026-12-29'
  item: '1005011973968747'
  store: Shop1105387042 Store
  selected_variant: boost module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G3 and D6 show dimensions. G2 and G5 show rear GND pair, OUT and VIN beside four pierced square pads. No
    separate mounting holes visible.
  - Selected image shows SS34 at D1, 4R7, R1 marked 102, R2 trimmer, C1 C2 and six-lead U1.
  conflicts:
  - Specification says XY-P15W Bluetooth 5.0, unrelated to pictured converter and SX1308 title. U1 top code
    indistinct and seller current claim unverified.
open_questions:
- Confirm U1 identity, operating limits, pad centres, drill sizes and trimmer clearance.
breakout_pcb_width: 23
breakout_pcb_height: 16
geometry_evidence: G3 and D6 arrows across board edges, trimmer at top. Nominal mm without stated tolerance.
  G3 rotated in plane. Square lands about 96 px on 526 px width or 4.2 mm. Bores about 44 px or 1.9 mm. Marker
  4 mm, no drill claim. Assume 1.6 mm thickness.
observed_interface:
  reference: G2 rear, short edge at top, top to bottom. Reflect before mapping.
  left:
  - GND
  - GND
  right:
  - OUT
  - VIN
study_review:
  checked: '2026-12-31'
  option: boost module
  evidence:
  - Shop1105387042 Store boost module selected, G6 and G7 Sde1433d11ca. All ten description panels match. Model
    field XY-P15W Bluetooth 5.0 conflicts with visible converter and is disregarded. G3 S7359632ae37 top layout
    and size.
  - G5 rear S2b77f01fb28. Trimmer joints along GND side, SS34 near OUT with C2, C1 near VIN. Rotate G2 rear
    90 degrees clockwise then mirror X to G3. U1 code appears B628 family but indistinct. Do not rely on exact
    converter type or limits.
components:
- item: Solder lands
  marking: Pierced square corner lands
  quantity: 4
  status: unmatched
- item: Boost IC
  marking: U1 six leads, seller SX1308
  quantity: 1
  status: unmatched
- item: Diode
  marking: D1 SS34
  quantity: 1
  status: unmatched
- item: Inductor
  marking: 4R7
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: R2 134 apparent
  quantity: 1
  status: unmatched
- item: Resistor
  marking: R1 102
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: C1 C2
  quantity: 2
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Compact adjustable step-up board with a blue upright trimmer, four corner connections and a 4R7
    inductor.
  placement_assumption: Trimmer above, 4R7 below. Output left and input right.
  matching_notes: Wire pads only. Verify clearances and actual copper.
  unknowns: Check polarity, U1, trim setting and thermal limits.
interface:
  kind: mixed
  mask: Blue
  orientation: Trimmer above, 4R7 below. Output left and input right.
  numbering: Local positions in physical order.
  row_order: Top then bottom on left, repeat at right.
  placement: Trimmer above, 4R7 below. Output left and input right.
  mounting_note: No separate mounting holes. Four corner bores are electrical.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check polarity, U1, trim setting and thermal limits.
  connectors:
  - ref: J1
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 4
    size_mm:
    - 4
    - 4
    angle: 0
    direction: 1
    pad1_mm:
    - 2.41
    - 2.53
    pads:
    - 1
    signals:
    - GL
    label_edge: left
  - ref: J2
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 4
    size_mm:
    - 4
    - 4
    angle: 0
    direction: 1
    pad1_mm:
    - 2.39
    - 13.59
    pads:
    - 1
    signals:
    - OUT
    label_edge: left
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 4
    size_mm:
    - 4
    - 4
    angle: 0
    direction: 1
    pad1_mm:
    - 20.72
    - 2.55
    pads:
    - 1
    signals:
    - GR
    label_edge: right
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 4
    size_mm:
    - 4
    - 4
    angle: 0
    direction: 1
    pad1_mm:
    - 20.79
    - 13.51
    pads:
    - 1
    signals:
    - VIN
    label_edge: right
  pin_descriptions:
    GL: Output side ground
    OUT: Boost output
    GR: Input side ground
    VIN: Supply input
  survey:
  - - Type
    - Step up
  - - Inductor
    - 4R7
  - - Adjustment
    - R2
  - - Diode
    - SS34
  land_location_note: G3 pad centre from each opening, square illustrative extents.
  pin_names:
    GL: GND
    GR: GND
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - R2
    - charcoal
    - 10.75
    - 2.65
    - 0
    - 10.2
    - 4.95
    - 10
  - - U1
    - charcoal
    - 16.79
    - 8.04
    - 0
    - 1.6
    - 3
    - 1.1
  - - D1
    - charcoal
    - 7.39
    - 11.32
    - 0
    - 2.9
    - 4.6
    - 2.3
  - - C1
    - amber
    - 20.68
    - 7.71
    - 0
    - 1.6
    - 3.2
    - 1
  - - C2
    - amber
    - 2.22
    - 7.82
    - 0
    - 1.6
    - 3.2
    - 1
  - - R1
    - charcoal
    - 11.97
    - 7.92
    - 0
    - 2
    - 1.2
    - 0.6
  cylinders:
  - - 4R7
    - charcoal
    - 13.6
    - 13
    - 0
    - 2.85
    - 4.5
photo_metrology:
  views:
  - image: G3 800 square
    source: Seller arrows on G3, rotated rectangle. G2 and G5 confirm functions.
    option: boost module
    face: front
    straight_on: true
    error_px: 3
    points_px:
      J1.1:
      - 246
      - 163
      J2.1:
      - 141
      - 388
      J3.1:
      - 626
      - 340
      J4.1:
      - 523
      - 564
    corners_px:
    - - 220
      - 88
    - - 698
      - 310
    - - 545
      - 636
    - - 69
      - 414
    size_mm:
    - 23
    - 16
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
| Solder lands · Pierced square corner lands | unmatched |
| Boost IC · U1 six leads, seller SX1308 | unmatched |
| Diode · D1 SS34 | unmatched |
| Inductor · 4R7 | unmatched |
| Trimmer · R2 134 apparent | unmatched |
| Resistor · R1 102 | unmatched |
| Capacitors · C1 C2 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
