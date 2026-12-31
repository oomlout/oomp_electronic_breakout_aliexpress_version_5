<!-- oomp:readme:start -->
# HJduino turbidity sensor interface

AI-generated CAD images and instructions. Errors possible.

## Summary

module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/liquid/turbidity/optical/hjduino/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009317379325.html)

## Details

[oom.lt/4b362b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress) · BIP39 **enroll rally tower manual** · MD5-6 `4B362B`

PCB outline · 41 × 24 mm<br>
[Part folder](./) · `electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: liquid
taxonomy_5: turbidity
taxonomy_6: optical
taxonomy_7: hjduino
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N199
webpage_aliexpress: https://www.aliexpress.com/item/1005009317379325.html
part_number_aliexpress: '1005009317379325'
sources:
  listing: https://www.aliexpress.com/item/1005009317379325.html
title: HJduino turbidity sensor interface
description: Optical turbidity probe interface with analogue and digital outputs, an adjustable threshold and
  two indicators.
variant: module
identity_evidence: Selected module alone, G6. Blue HJduino PCB with four small corner bores, three larger openings
  in a vertical line and a 3362 trimmer. Distinct from the existing TDS, pH and conductive water level carriers.
  Exclude separate probe and cable packages.
listing_review:
  checked: '2026-12-29'
  item: '1005009317379325'
  store: SUNMINDS Electronic Store
  selected_variant: module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G6 and D1 show an MCP6002-like code on an eight-lead device, L1 and L2, left bent P2 pins and right white
    P1 socket. G3 rear confirms AOUT DOUT +5 GND with square AOUT pad.
  - Seller describes potentiometer adjustment and an active-low threshold event on DOUT. No calibrated turbidity
    transfer function established.
  conflicts: []
open_questions:
- Check probe roles and keyed orientation, IC suffix, signal ranges, calibration, opening diameters and centres,
  edge bevels and connector overhang.
breakout_pcb_width: 41
breakout_pcb_height: 24
geometry_evidence: Selected G6 arrows and D1 give 41 × 24 mm PCB, 48 mm across projecting connectors. Four
  smaller corner holes and three larger openings. Seller nominal without tolerance. G3 rear reflected. Small
  openings 40 px or 3.2 mm. Larger circles about 67 px clear. Separate cutouts, purpose unknown. Bevels 0.8
  to 1.2 mm estimated from G6. Assumed 1.6 mm laminate. P2 tips about 4.7 mm out, P1 body about 3 mm. Study
  rotated 180 degrees relative to registration for label clearance. G6 overhangs follow the connector. Original
  P1 right becomes left.
observed_interface:
  orientation: Component side with P2 left. Both groups top to bottom. Mirror G3 rear horizontally.
  P2:
  - G
  - T
  - V
  P1:
  - A
  - D
  - V
  - G
  P1_reverse_legends:
  - AOUT
  - DOUT
  - '+5'
  - GND
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S22cb231b7444441a845efa7a2a3b98e8w.pdf
  status: Generic electronics manual, no carrier-specific data used.
study_review:
  checked: '2026-12-31'
  option: module
  evidence:
  - SUNMINDS Electronic Store module selected. G6 Sea4a5fb9891 repeated D1 S1a5760a3d60. G3 Sf9deea23482 rear.
    Five panels and generic manual match. Seller L1 indicates threshold and DOUT goes low. No calibration supplied.
  - G6 HJduino, MCP6002-like eight-lead IC, 3362, L1 L2. Left P2 G T V and right P1 A D V G. G3 mirrored rear
    gives square AOUT top, square probe V bottom. Do not substitute kit.
components:
- item: Probe strip
  marking: P2 right angle 3P
  quantity: 1
  status: unmatched
- item: Signal connector
  marking: P1 white shrouded 4P
  quantity: 1
  status: unmatched
- item: Amplifier
  marking: MCP6002 likely, suffix unclear
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: '3362'
  quantity: 1
  status: unmatched
- item: Indicators
  marking: L1 L2
  quantity: 2
  status: unmatched
- item: Resistors
  marking: 472 391 103 103 101 180 and three 102
  quantity: 9
  status: unmatched
- item: Capacitors
  marking: 104 per silk
  quantity: 3
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - 17.5
  - -9.32
- - -18.05
  - -9.32
- - 17.5
  - 9.3
- - -18.05
  - 9.3
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.2
electronics:
  function: Optical turbidity probe interface with analogue and digital outputs, an adjustable threshold and
    two indicators.
  placement_assumption: G6 rotated 180 degrees. P2 right and P1 left. Read rows downward.
  matching_notes: G3 spans 64 and 97 px consistent with nominal 2.54. P1 2.5 possible. No exact housing match.
  unknowns: Check probe roles, keyed cable, trip threshold and output range.
interface:
  kind: mixed
  mask: Blue
  orientation: G6 rotated 180 degrees. P2 right and P1 left. Read rows downward.
  numbering: Local positions in physical order.
  row_order: J1 is P2 and J2 is P1. V T G and G V D A from top.
  placement: G6 rotated 180 degrees. P2 right and P1 left. Read rows downward.
  mounting_note: Four corner holes plus three vertically aligned cutouts.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check probe roles, keyed cable, trip threshold and output range.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Probe strip
    location_only: true
    location_basis: G3 bent probe strip, V square
    face: front
    pad1_mm:
    - 37.7
    - 9.51
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - V
    - T
    - G
    label_edge: right
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Signal connector
    location_only: true
    location_basis: G3 shroud projected from rear
    face: front
    pad1_mm:
    - 4.58
    - 8.06
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - GND
    - V5
    - D
    - A
    label_edge: left
  pin_descriptions:
    G: Probe ground candidate
    T: Probe signal, verify
    V: Probe supply, verify
    A: Analogue output
    D: Threshold, active low
    V5: Supply marked +5
    GND: Supply return
  survey:
  - - Interface
    - HJduino
  - - Threshold
    - 3362 adjust
  - - L1
    - Threshold indicator
  - - Signal
    - Analogue and digital
  pin_names:
    V5: V
    GND: G
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - P1
    - ivory
    - 0.8
    - 11.7
    - 0
    - 7.2
    - 12.8
    - 6
  - - P2
    - charcoal
    - 38
    - 12
    - 0
    - 2.54
    - 7.62
    - 2.55
  - - Trim
    - charcoal
    - 30.7
    - 12.06
    - 0
    - 7.2
    - 7.2
    - 5
  - - IC
    - charcoal
    - 23.2
    - 13.2
    - 0
    - 5
    - 3.9
    - 1.6
  - - L1
    - ivory
    - 24.5
    - 4.1
    - 0
    - 3
    - 1.5
    - 0.8
  - - L2
    - ivory
    - 24.5
    - 1.1
    - 0
    - 3
    - 1.5
    - 0.8
breakout_outline:
  outer:
  - - 39.8
    - 24
  - - 1
    - 24
  - - 0
    - 23
  - - 0
    - 0.8
  - - 0.8
    - 0
  - - 39.85
    - 0
  - - 41
    - 1
  - - 41
    - 22.8
  cutouts:
  - center:
    - 10.75
    - 20.04
    diameter: 5.3
  - center:
    - 10.75
    - 11.92
    diameter: 5.3
  - center:
    - 10.75
    - 3.79
    diameter: 5.3
photo_metrology:
  views:
  - image: G3 rear native 800 rotated 180 degrees before measuring
    source: G6 bare dimensions. Reflect horizontally with P1 left in raw view.
    option: module
    face: rear
    straight_on: true
    bounds_px:
    - 166
    - 248
    - 691
    - 552
    error_px: 2
    points_px:
      H1:
      - 205
      - 519
      H2:
      - 660
      - 519
      H3:
      - 205
      - 282
      H4:
      - 659
      - 282
      J1.1:
      - 208
      - 369
      J1.2:
      - 208
      - 400
      J1.3:
      - 208
      - 433
      J2.1:
      - 632
      - 349
      J2.2:
      - 632
      - 382
      J2.3:
      - 632
      - 414
      J2.4:
      - 632
      - 446
      C1:
      - 553
      - 502
      C2:
      - 553
      - 399
      C3:
      - 553
      - 296
    size_mm:
    - 41
    - 24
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
| Probe strip · P2 right angle 3P | unmatched |
| Signal connector · P1 white shrouded 4P | unmatched |
| Amplifier · MCP6002 likely, suffix unclear | unmatched |
| Trimmer · 3362 | unmatched |
| Indicators · L1 L2 | unmatched |
| Resistors · 472 391 103 103 101 180 and three 102 | unmatched |
| Capacitors · 104 per silk | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
