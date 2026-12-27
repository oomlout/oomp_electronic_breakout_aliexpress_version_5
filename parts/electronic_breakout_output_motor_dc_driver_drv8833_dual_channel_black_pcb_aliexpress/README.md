<!-- oomp:readme:start -->
# DRV8833 dual H-bridge motor driver

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS black PCB

12 drawing-only locations. Copper, drills, IC, rear link and loose headers omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/driver/drv8833/dual_channel/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012665166822.html)

## Details

[oom.lt/c9847d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress) · BIP39 **sister catalog hurry spray** · MD5-6 `C9847D`

PCB outline · 18.5 × 16 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: driver
taxonomy_7: drv8833
taxonomy_8: dual_channel
taxonomy_9: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 84
webpage_aliexpress: https://www.aliexpress.com/item/1005012665166822.html
part_number_aliexpress: '1005012665166822'
sources:
  listing: https://www.aliexpress.com/item/1005012665166822.html
title: DRV8833 dual H-bridge motor driver
description: Black compact DRV8833 dual motor driver carrier with two parallel header rows.
variant: 1PCS black PCB
identity_evidence: Seller identifies DRV8833 dual H-bridge; selected image shows black carrier with two
  pad rows and loose headers.
breakout_pcb_width: 18.5
breakout_pcb_height: 16
geometry_evidence:
  initial: Seller image labels 18.5 by 16 mm; confirm orientation and physical dimensions before modelling.
  estimate: Gallery 2, rotation removed from measured top edge. X scales at 0.0872 and Y at 0.0884 mm/px.
    Approximate reading uncertainty 0.36 mm plus lens and edge effects. Left gaps 2.47 to 2.56 and right
    2.56 to 2.65 mm, drift 0.18 and 0.07 mm. Mean intervals 2.55 and 2.58. Use 18.5 mm arrows over 18.4
    mm prose, a 0.09 mm difference at right row. Assume square corners.
  limits: Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component
    rating and copper on a sample. Material, stack and tolerances unknown.
listing_review:
  checked: '2026-12-22'
  item: '1005012665166822'
  store: Nextronics Store
  selected_variant: 1PCS
  source: Exact AliExpress listing in visible in-app browser and selected option images.
  observations:
  - Board has two parallel pad rows and a central driver IC; seller illustrates 18.5 by 16 mm.
  - Sleep and fault signal access cannot be read from the available images.
  - Expanded seller description gives 18.4 x 16 mm, compared with 18.5 x 16 mm image; 3–10 V and 1.5 A
    per H-bridge are seller claims only.
  conflicts:
  - Seller feature text calls ULT sleep and EEP protection; later instructions reverse those functions.
    Physical row signal order is not clear.
open_questions:
- Verify sleep and fault pad exposure, both row pin orders, chip marking, dimensions and practical current
  limits.
- Resolve the contradictory seller descriptions for ULT and EEP and determine physical pin positions.
- Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component rating
  and copper on a sample.
photo_metrology:
  views:
  - image: Gallery 2 magnified, 505 x 470 crop
    option: 'Color: 1PCS'
    source: Gallery 1 arrows span the bare PCB. Gallery 2 shows both loose headers.
    face: front
    straight_on: true
    size_mm:
    - 18.5
    - 16
    corners_px:
    - - 172
      - 195
    - - 383
      - 189
    - - 388
      - 370
    - - 175
      - 376
    error_px: 2
    points_px:
      J1.1:
      - 188
      - 214
      J1.2:
      - 188
      - 242
      J1.3:
      - 189
      - 271
      J1.4:
      - 189
      - 300
      J1.5:
      - 190
      - 329
      J1.6:
      - 190
      - 358
      J2.1:
      - 367
      - 208
      J2.2:
      - 368
      - 237
      J2.3:
      - 369
      - 266
      J2.4:
      - 369
      - 295
      J2.5:
      - 370
      - 325
      J2.6:
      - 371
      - 354
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
      J2:
        axis: y
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
        - J2.5
        - J2.6
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, white D1 at top, yellow capacitor below. Origin upper left, mm, X right,
  Y down. Bore offsets from centre, Y up.
study_review:
  checked: '2026-12-23'
  option: 'Color: 1PCS'
  evidence:
  - Nextronics Store, selected 1PCS, gallery 1-6 and expanded description and specifications. Gallery
    1 puts arrows on bare PCB edges. Gallery 2 shows twelve contacts and two loose strips, gallery 4 rotates
    the board. No distinct mounting holes.
  - Rear photos 3 and 6, DRV8833 V1.0 reading upright. Left top to bottom IN4 IN3 GND VCC IN2 IN1. Right
    EEP OUT1 OUT2 OUT3 OUT4 ULT. The J1 link is beside EEP. No secure asymmetric feature matches this
    top edge to the front. Study J1 and J2 are local row references.
  - Seller alternately calls ULT and EEP sleep and alarm. Do not wire by this guide.
  uncertainty: Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component
    rating and copper on a sample.
electronics:
  function: DRV8833 dual H-bridge motor driver per seller.
  placement_assumption: Component face, white D1 at top, yellow capacitor below.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin has a symbol, footprint
    and model but loose strips do not establish drill or pitch. Show observed positions only.
  unknowns: Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component
    rating and copper on a sample.
components:
- item: Solder lands
  marking: Two six-way rows
  status: unmatched
  quantity: 12
- item: Loose header strips
  marking: Six pins each
  status: unmatched
  quantity: 2
- item: Motor driver
  marking: DRV8833 per seller
  status: unmatched
  quantity: 1
- item: LED
  marking: D1
  status: unmatched
  quantity: 1
- item: Passives
  marking: Capacitors and resistors
  status: unmatched
- item: Rear solder link
  marking: J1 near EEP, state unverified
  status: unmatched
  quantity: 1
interface:
  kind: mixed
  mask: Black
  orientation: Component face, white D1 at top, yellow capacitor below.
  numbering: Horizontal rows left to right, vertical rows top to bottom.
  row_order: Local L and R positions only. Verify rear orientation and ULT / EEP before wiring.
  placement: Gallery 2, rotation removed from measured top edge. X scales at 0.0872 and Y at 0.0884 mm/px.
    Approximate reading uncertainty 0.36 mm plus lens and edge effects. Left gaps 2.47 to 2.56 and right
    2.56 to 2.65 mm, drift 0.18 and 0.07 mm. Mean intervals 2.55 and 2.58. Use 18.5 mm arrows over 18.4
    mm prose, a 0.09 mm difference at right row. Assume square corners.
  mounting_note: No separate bores visible on either face.
  model_note: 12 drawing-only locations. Copper, drills, IC, rear link and loose headers omitted.
  pinout_note: Local L and R positions only. Verify rear orientation and ULT / EEP before wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Solder lands
    location_only: true
    location_basis: Gallery 2 shows six exposed contacts. Loose strip and unresolved hole sizes.
    pad1_mm:
    - 1.35
    - 1.7
    pitch_mm: 2.55
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J1_1
    - J1_2
    - J1_3
    - J1_4
    - J1_5
    - J1_6
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Solder lands
    location_only: true
    location_basis: Gallery 2 shows six exposed contacts. Loose strip and unresolved hole sizes.
    pad1_mm:
    - 17.06
    - 1.65
    pitch_mm: 2.58
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J2_1
    - J2_2
    - J2_3
    - J2_4
    - J2_5
    - J2_6
  pin_names:
    J1_1: L1
    J1_2: L2
    J1_3: L3
    J1_4: L4
    J1_5: L5
    J1_6: L6
    J2_1: R1
    J2_2: R2
    J2_3: R3
    J2_4: R4
    J2_5: R5
    J2_6: R6
  pin_descriptions:
    J1_1: Left row, 1 from top. Signal unverified.
    J1_2: Left row, 2 from top. Signal unverified.
    J1_3: Left row, 3 from top. Signal unverified.
    J1_4: Left row, 4 from top. Signal unverified.
    J1_5: Left row, 5 from top. Signal unverified.
    J1_6: Left row, 6 from top. Signal unverified.
    J2_1: Right row, 1 from top. Signal unverified.
    J2_2: Right row, 2 from top. Signal unverified.
    J2_3: Right row, 3 from top. Signal unverified.
    J2_4: Right row, 4 from top. Signal unverified.
    J2_5: Right row, 5 from top. Signal unverified.
    J2_6: Right row, 6 from top. Signal unverified.
  survey:
  - - Contacts
    - Two exposed rows of six
  - - Scale
    - 18.5 mm image, 18.4 mm text
  - - Model
    - 12 markers, loose pins omitted
  - - Check
    - Rear map and sleep function
study_geometry:
  contact_relief_mm: 0.04
  basis: Marker diameter and 0.04 mm relief are illustrative. Assume 1.6 mm thickness. 12 drawing-only
    locations. Copper, drills, IC, rear link and loose headers omitted.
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
| Solder lands · Two six-way rows | unmatched |
| Loose header strips · Six pins each | unmatched |
| Motor driver · DRV8833 per seller | unmatched |
| LED · D1 | unmatched |
| Passives · Capacitors and resistors | unmatched |
| Rear solder link · J1 near EEP, state unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
