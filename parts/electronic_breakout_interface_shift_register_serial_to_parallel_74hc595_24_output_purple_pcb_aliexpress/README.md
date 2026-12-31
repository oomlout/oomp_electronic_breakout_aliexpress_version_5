<!-- oomp:readme:start -->
# 74HC595 three-stage 24-output shift register

AI-generated CAD images and instructions. Errors possible.

## Summary

1PC

Drawing only. Copper, drills and strip fit unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/shift_register/serial_to_parallel/74hc595/24_output/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012970157722.html)

## Details

[oom.lt/e96174](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress) · BIP39 **truly arm country aunt** · MD5-6 `E96174`

PCB outline · 61.4 × 19.4 mm<br>
[Part folder](./) · `electronic_breakout_interface_shift_register_serial_to_parallel_74hc595_24_output_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: shift_register
taxonomy_5: serial_to_parallel
taxonomy_6: 74hc595
taxonomy_7: 24_output
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N146
webpage_aliexpress: https://www.aliexpress.com/item/1005012970157722.html
part_number_aliexpress: '1005012970157722'
sources:
  listing: https://www.aliexpress.com/item/1005012970157722.html
title: 74HC595 three-stage 24-output shift register
description: Cascaded shift register board with a long output row and matching control connections at the ends.
variant: 1PC
identity_evidence: 1PC. Gallery 1 and description 10 show the purple 24-way board, U1 to U3, separate header strip
  and Q7 prime cascade output. Distinct from I2C GPIO expanders.
listing_review:
  checked: '2026-12-29'
  item: '1005012970157722'
  store: NEW GREAT BOBOT Store
  selected_variant: 1PC
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Description 3 drawing reads MQ01AS. Three 16-lead packages visible without legible device codes. R1 appears
    472.
  - No separate mounting holes visible in description 10 to 12. Seller table describes LDSCK shift clock, LDSTR
    latch clock, LDSI data input, LDEN output enable and Q7 prime serial output.
  conflicts:
  - Photo dimensions 6.1 by 1.9 cm rounded compared with detailed drawing. Drawing pad alignment should be checked
    against actual board.
breakout_pcb_width: 61.4
breakout_pcb_height: 19.4
geometry_evidence: Description 3 and 4 dimensioned artwork rotated counterclockwise to photo 10 orientation. Nominal
  millimetres, no tolerances. D10 front 1000 x 801, X scale 61.4/974 and Y 19.4/307 mm per px. Approximate skew
  and edge reading 3 px. D3 pitch matches end rows and long row within photo error. Inner lands about 465 px across
  23 gaps. Thickness 1.6 mm and corner radius 0 mm are study assumptions. Verify on sample.
observed_interface:
  reference: Description 10, output row at bottom, ends top down, 2.54 mm nominal pitch both axes in panel 3
  left:
  - LDEN
  - GND
  - VCC
  - LDSI
  - LDSTR
  - LDSCK
  right:
  - LDEN
  - GND
  - VCC
  - Q7'
  - LDSTR
  - LDSCK
  bottom_left_to_right: &id001
  - 1_Q0
  - 1_Q1
  - 1_Q2
  - 1_Q3
  - 1_Q4
  - 1_Q5
  - 1_Q6
  - 1_Q7
  - 2_Q0
  - 2_Q1
  - 2_Q2
  - 2_Q3
  - 2_Q4
  - 2_Q5
  - 2_Q6
  - 2_Q7
  - 3_Q0
  - 3_Q1
  - 3_Q2
  - 3_Q3
  - 3_Q4
  - 3_Q5
  - 3_Q6
  - 3_Q7
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S621ce290a77e4a6b8c441ed0ddc82ecfq.pdf
  status: Unverified listing link.
open_questions:
- Check enable polarity, device markings, voltage limits, PCB thickness, holes and pin offsets.
study_review:
  checked: '2026-12-31'
  option: 1PC
  evidence:
  - NEW GREAT BOBOT Store, 1PC reselected. Six gallery and twelve expanded description image IDs match registration
    capture. G1 and G5 show loose header and purple carrier, G6 rounded dimensions.
  - D3 MQ01AS, D4 outline and D5-6 signal table. D10 front and D11-12 reverse show six control holes per side
    plus 24 bottom holes. The apparent seventh at each end belongs to the 24-way row. This corrects the initial
    registration count. D10 also shows a short central row of 24 exposed output lands. Verify routing.
  - Specifications say 5v and Voltage Regulator. D1 advertises 2-6 V and D1-2 claim 30 mA. Treat ratings as unverified
    and prefer the observed shift register layout.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.
electronics:
  function: Serial to 24 parallel outputs with cascade.
  placement_assumption: U1 left, outputs along bottom. Header loose.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin and _24_pin have suitable
    pitch but first-pad shape and drills unconfirmed. Inner lands are not headers. SOIC-16 fits the lead count
    and body proportions.
  unknowns: Verify LDEN polarity, land continuity and voltage.
components:
- item: Register
  marking: U1 to U3, no readable body code
  status: candidate
  quantity: 3
  oomp: electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_nexperia_74hc595d_118
- item: Resistor
  marking: R1 472
  status: unmatched
  quantity: 1
- item: Capacitors
  marking: C1 to C3
  status: unmatched
  quantity: 3
- item: Header rows
  marking: Loose strip, six holes each end and 24 outputs
  status: unmatched
  quantity: 3
- item: Solder lands
  marking: Inner bank 1_Q0 through 3_Q7
  status: unmatched
  quantity: 24
interface:
  kind: mixed
  mask: Purple
  orientation: U1 left, outputs along bottom. Header loose.
  numbering: Local positions in physical order.
  row_order: Left and right down, outputs and inner lands left to right.
  placement: U1 left, outputs along bottom. Header loose.
  mounting_note: D10-12 show no separate mounting bores.
  model_note: Drawing only. Copper, drills and strip fit unverified.
  pinout_note: Verify LDEN polarity, land continuity and voltage.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header rows
    location_only: true
    location_basis: D3 pitch and D10 six bare holes. Fit unknown.
    face: front
    pad1_mm:
    - 1.37
    - 1.97
    pitch_mm: 2.54
    marker_mm: 1.1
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
    - L_LDEN
    - L_GND
    - L_VCC
    - L_LDSI
    - L_LDSTR
    - L_LDSCK
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header rows
    location_only: true
    location_basis: D3 pitch and D10 six bare holes. Fit unknown.
    face: front
    pad1_mm:
    - 60.15
    - 1.84
    pitch_mm: 2.54
    marker_mm: 1.1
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
    - R_LDEN
    - R_GND
    - R_VCC
    - R_Q7prime
    - R_LDSTR
    - R_LDSCK
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_24
    inventory_item: Header rows
    location_only: true
    location_basis: D3 pitch, D10 long bare row.
    face: front
    pad1_mm:
    - 1.5
    - 17.83
    pitch_mm: 2.54
    marker_mm: 1.1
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    - 19
    - 20
    - 21
    - 22
    - 23
    - 24
    signals: *id001
    label_edge: bottom
  - ref: J4
    family: contact_row
    id: study_contact_row_24
    inventory_item: Solder lands
    location_only: true
    location_basis: D10 short inner row. No dimensions for copper.
    face: front
    pad1_mm:
    - 18.1
    - 12.46
    pitch_mm: 1.277
    marker_mm: 0.65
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    - 19
    - 20
    - 21
    - 22
    - 23
    - 24
    signals:
    - P1_Q0
    - P1_Q1
    - P1_Q2
    - P1_Q3
    - P1_Q4
    - P1_Q5
    - P1_Q6
    - P1_Q7
    - P2_Q0
    - P2_Q1
    - P2_Q2
    - P2_Q3
    - P2_Q4
    - P2_Q5
    - P2_Q6
    - P2_Q7
    - P3_Q0
    - P3_Q1
    - P3_Q2
    - P3_Q3
    - P3_Q4
    - P3_Q5
    - P3_Q6
    - P3_Q7
    label_edge: top
  pin_descriptions:
    L_LDEN: Output enable, check level
    L_GND: Ground label
    L_VCC: Supply label
    L_LDSI: Serial input
    L_LDSTR: Latch clock
    L_LDSCK: Shift clock
    R_LDEN: Output enable, check level
    R_GND: Ground label
    R_VCC: Supply label
    R_Q7prime: Cascade output
    R_LDSTR: Latch clock
    R_LDSCK: Shift clock
    1_Q0: Bank 1 output 0
    1_Q1: Bank 1 output 1
    1_Q2: Bank 1 output 2
    1_Q3: Bank 1 output 3
    1_Q4: Bank 1 output 4
    1_Q5: Bank 1 output 5
    1_Q6: Bank 1 output 6
    1_Q7: Bank 1 output 7
    2_Q0: Bank 2 output 0
    2_Q1: Bank 2 output 1
    2_Q2: Bank 2 output 2
    2_Q3: Bank 2 output 3
    2_Q4: Bank 2 output 4
    2_Q5: Bank 2 output 5
    2_Q6: Bank 2 output 6
    2_Q7: Bank 2 output 7
    3_Q0: Bank 3 output 0
    3_Q1: Bank 3 output 1
    3_Q2: Bank 3 output 2
    3_Q3: Bank 3 output 3
    3_Q4: Bank 3 output 4
    3_Q5: Bank 3 output 5
    3_Q6: Bank 3 output 6
    3_Q7: Bank 3 output 7
    P1_Q0: Bank 1 bit 0 land, verify
    P1_Q1: Bank 1 bit 1 land, verify
    P1_Q2: Bank 1 bit 2 land, verify
    P1_Q3: Bank 1 bit 3 land, verify
    P1_Q4: Bank 1 bit 4 land, verify
    P1_Q5: Bank 1 bit 5 land, verify
    P1_Q6: Bank 1 bit 6 land, verify
    P1_Q7: Bank 1 bit 7 land, verify
    P2_Q0: Bank 2 bit 0 land, verify
    P2_Q1: Bank 2 bit 1 land, verify
    P2_Q2: Bank 2 bit 2 land, verify
    P2_Q3: Bank 2 bit 3 land, verify
    P2_Q4: Bank 2 bit 4 land, verify
    P2_Q5: Bank 2 bit 5 land, verify
    P2_Q6: Bank 2 bit 6 land, verify
    P2_Q7: Bank 2 bit 7 land, verify
    P3_Q0: Bank 3 bit 0 land, verify
    P3_Q1: Bank 3 bit 1 land, verify
    P3_Q2: Bank 3 bit 2 land, verify
    P3_Q3: Bank 3 bit 3 land, verify
    P3_Q4: Bank 3 bit 4 land, verify
    P3_Q5: Bank 3 bit 5 land, verify
    P3_Q6: Bank 3 bit 6 land, verify
    P3_Q7: Bank 3 bit 7 land, verify
  survey:
  - - Stages
    - Three 8-bit banks
  - - Ends
    - Six holes each
  - - Outputs
    - 24 holes and 24 lands
  - - Scope
    - Locations only
  pin_names:
    L_LDEN: LDEN
    L_GND: GND
    L_VCC: VCC
    L_LDSI: LDSI
    L_LDSTR: LDSTR
    L_LDSCK: LDSCK
    R_LDEN: LDEN
    R_GND: GND
    R_VCC: VCC
    R_Q7prime: Q7'
    R_LDSTR: LDSTR
    R_LDSCK: LDSCK
    P1_Q0: 1_Q0
    P1_Q1: 1_Q1
    P1_Q2: 1_Q2
    P1_Q3: 1_Q3
    P1_Q4: 1_Q4
    P1_Q5: 1_Q5
    P1_Q6: 1_Q6
    P1_Q7: 1_Q7
    P2_Q0: 2_Q0
    P2_Q1: 2_Q1
    P2_Q2: 2_Q2
    P2_Q3: 2_Q3
    P2_Q4: 2_Q4
    P2_Q5: 2_Q5
    P2_Q6: 2_Q6
    P2_Q7: 2_Q7
    P3_Q0: 3_Q0
    P3_Q1: 3_Q1
    P3_Q2: 3_Q2
    P3_Q3: 3_Q3
    P3_Q4: 3_Q4
    P3_Q5: 3_Q5
    P3_Q6: 3_Q6
    P3_Q7: 3_Q7
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component envelopes from front image. Heights illustrative. Marker sizes and relief for display
    only.
  boxes:
  - - U1
    - charcoal
    - 19.4
    - 5.4
    - 0
    - 10.2
    - 3.95
    - 1.75
  - - C1
    - ivory
    - 12.7
    - 2.95
    - 0
    - 1.15
    - 2.75
    - 1
  - - U2
    - charcoal
    - 33.25
    - 5.4
    - 0
    - 10.2
    - 3.95
    - 1.75
  - - C2
    - ivory
    - 26.55
    - 2.95
    - 0
    - 1.15
    - 2.75
    - 1
  - - U3
    - charcoal
    - 46.85
    - 5.4
    - 0
    - 10.2
    - 3.95
    - 1.75
  - - C3
    - ivory
    - 40.15
    - 2.95
    - 0
    - 1.15
    - 2.75
    - 1
  - - R1
    - charcoal
    - 10.23
    - 2.95
    - 0
    - 1.15
    - 2.75
    - 0.65
photo_metrology:
  views:
  - image: D10 S7a7eab2cbef14451996c3ea7b50165e25
    source: D3 and D4 bare outline and pitch, D10 component face
    face: front
    option: 1PC
    straight_on: true
    bounds_px:
    - 4
    - 170
    - 978
    - 477
    error_px: 3
    points_px:
      J1.1:
      - 24
      - 201
      J1.2:
      - 24
      - 242
      J1.3:
      - 24
      - 283
      J1.4:
      - 24
      - 324
      J1.5:
      - 24
      - 365
      J1.6:
      - 24
      - 406
      J2.1:
      - 958
      - 199
      J2.2:
      - 958
      - 240
      J2.3:
      - 958
      - 281
      J2.4:
      - 958
      - 321
      J2.5:
      - 958
      - 362
      J2.6:
      - 958
      - 402
      J3.1:
      - 26
      - 455
      J3.2:
      - 66
      - 455
      J3.3:
      - 107
      - 455
      J3.4:
      - 148
      - 455
      J3.5:
      - 189
      - 455
      J3.6:
      - 230
      - 455
      J3.7:
      - 271
      - 454
      J3.8:
      - 311
      - 454
      J3.9:
      - 352
      - 454
      J3.10:
      - 393
      - 454
      J3.11:
      - 434
      - 454
      J3.12:
      - 475
      - 454
      J3.13:
      - 515
      - 453
      J3.14:
      - 556
      - 453
      J3.15:
      - 597
      - 453
      J3.16:
      - 637
      - 453
      J3.17:
      - 677
      - 453
      J3.18:
      - 717
      - 453
      J3.19:
      - 757
      - 451
      J3.20:
      - 798
      - 451
      J3.21:
      - 838
      - 451
      J3.22:
      - 878
      - 451
      J3.23:
      - 918
      - 451
      J3.24:
      - 958
      - 451
      J4.1:
      - 291
      - 368
      J4.2:
      - 311
      - 368
      J4.3:
      - 332
      - 368
      J4.4:
      - 352
      - 368
      J4.5:
      - 373
      - 368
      J4.6:
      - 393
      - 368
      J4.7:
      - 413
      - 368
      J4.8:
      - 434
      - 368
      J4.9:
      - 454
      - 368
      J4.10:
      - 474
      - 368
      J4.11:
      - 494
      - 368
      J4.12:
      - 514
      - 368
      J4.13:
      - 534
      - 368
      J4.14:
      - 555
      - 368
      J4.15:
      - 575
      - 368
      J4.16:
      - 595
      - 368
      J4.17:
      - 615
      - 368
      J4.18:
      - 636
      - 368
      J4.19:
      - 656
      - 368
      J4.20:
      - 676
      - 368
      J4.21:
      - 696
      - 368
      J4.22:
      - 716
      - 368
      J4.23:
      - 736
      - 368
      J4.24:
      - 757
      - 368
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
      J3:
        axis: x
        points:
        - J3.1
        - J3.2
        - J3.3
        - J3.4
        - J3.5
        - J3.6
        - J3.7
        - J3.8
        - J3.9
        - J3.10
        - J3.11
        - J3.12
        - J3.13
        - J3.14
        - J3.15
        - J3.16
        - J3.17
        - J3.18
        - J3.19
        - J3.20
        - J3.21
        - J3.22
        - J3.23
        - J3.24
      J4:
        axis: x
        points:
        - J4.1
        - J4.2
        - J4.3
        - J4.4
        - J4.5
        - J4.6
        - J4.7
        - J4.8
        - J4.9
        - J4.10
        - J4.11
        - J4.12
        - J4.13
        - J4.14
        - J4.15
        - J4.16
        - J4.17
        - J4.18
        - J4.19
        - J4.20
        - J4.21
        - J4.22
        - J4.23
        - J4.24
    size_mm:
    - 61.4
    - 19.4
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
| [Register · U1 to U3, no readable body code](https://oom.lt/electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_nexperia_74hc595d_118) | Candidate — unverified |
| Resistor · R1 472 | unmatched |
| Capacitors · C1 to C3 | unmatched |
| Header rows · Loose strip, six holes each end and 24 outputs | unmatched |
| Solder lands · Inner bank 1_Q0 through 3_Q7 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
