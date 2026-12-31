<!-- oomp:readme:start -->
# TMC5160-BOB V1.2 stepper controller

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/stepper/driver/tmc5160/bob_v1_2/white_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012041940583.html)

## Details

[oom.lt/10ca12](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress) · BIP39 **awkward explain rally mad** · MD5-6 `10CA12`

PCB outline · 38.1 × 27.94 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: stepper
taxonomy_6: driver
taxonomy_7: tmc5160
taxonomy_8: bob_v1_2
taxonomy_9: white_pcb
taxonomy_14: aliexpress
intake_queue_id: N194
webpage_aliexpress: https://www.aliexpress.com/item/1005012041940583.html
part_number_aliexpress: '1005012041940583'
sources:
  listing: https://www.aliexpress.com/item/1005012041940583.html
title: TMC5160-BOB V1.2 stepper controller
description: White stepper driver carrier with separate power devices, encoder and reference inputs, and serial
  control pads.
variant: 1pcs
identity_evidence: Single 1pcs choice. G2 front TMC5160-BOB-V1.2 and G3 rear TMC5160 BOB 1.2 with Chip TMC5160-TA.
  Eleven positions per side, unpopulated polarity pair and four power packages distinguish it from TMC2209
  and eight-per-side StepStick carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005012041940583'
  store: AllChip Electronics Store
  selected_variant: 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 shows loose black strip and blue finned heatsink. G2–3 mirrored views show plated edge rows and a separate
    two-hole circular footprint. Rear has exposed square via field.
  - Rear supply and phase claims 9–36 V and 2.8 A RMS are silk only. Expanded seller panels repeat first three
    views.
  conflicts:
  - Audio equipment category conflicts with the stepper board photos and title.
open_questions:
- Confirm row pitch and spacing, CLK lettering, thermal land access, polarity pair function, package markings,
  strip quantity, physical outline and heatsink clearance.
observed_interface:
  orientation: G2 front with VCC_IO top left and VS top right. Read down each edge. G3 rear reflected once.
  left:
  - VCC_IO
  - GND
  - CSN
  - SCK
  - SDI
  - SDO
  - GND
  - CLK16
  - DRV_ENN
  - REFL
  - REFR
  right:
  - VS
  - GND
  - B2
  - B1
  - A2
  - A1
  - GND
  - DIAG0
  - ENCA
  - ENCB
  - ENCN
  internal:
  - +
  - '-'
study_review:
  checked: '2026-12-31'
  option: 1pcs
  evidence:
  - AllChip Electronics Store 1pcs. G2 S11bfe822087 TMC5160-BOB-V1.2 and G3 S2b28427f994 rear BOB 1.2 CLK16.
    Expanded D1 to D3 match. Audio category disregarded. Loose heat sink separate.
  - G2 zoom near DRV_ENN shows unstuffed pads then 0 link. Plus sign adjacent to left hole of unfilled capacitor.
    G3 gold thermal field with vias behind IC. Treat as thermal feature. No mounting bores.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012041940583.html
  option: 1pcs
  question: Pitch, outline, pin names and mode option
  sources:
  - url: https://www.analog.com/media/en/technical-documentation/data-sheets/tmc5160-bob_datasheet_rev1.10.pdf
    status: matched
    match: TRINAMIC BOB, 22 contacts in same order, matching supply and phase silk, four SOP8 packages, polarized
      radial footprint.
    finding: 1.5 by 1.1 inches. Two rows of eleven on 0.1 inch pitch. CLK16. Optional 150 uF low ESR electrolytic.
      R2 alone selects internal ramp, R1 alone step and direction.
    use: Use reference outline, names and pitch, verify mode and voltage ratings separately.
  next_check: Check row span and resistor identity on sample.
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012041940583.html
  option: 1pcs
  question: Confirm controller and bridge family
  sources:
  - url: https://www.analog.com/media/en/evaluation-documentation/evaluation-design-files/tmc5160_bob_layout_data_v1.2.pdf
    status: matched
    match: Analog Devices TMC5160_BOB_V1_2 reference matches both silk versions, CLK16 and control names.
    finding: Schematic and BOM show TMC5160-TA, Q1 to Q4 AO4882 and R11 R12 75 milliohm.
    use: Component families only. G2 sense markings appear 080, do not assume reference current scaling.
  next_check: Confirm FET suffix and sense values.
components:
- item: Header
  marking: Two eleven-position rows, loose strip
  quantity: 2
  status: unmatched
- item: Cap option
  marking: Unfilled polarized through pair
  quantity: 1
  status: unmatched
- item: Mode links
  marking: One empty, one zero marked
  quantity: 2
  status: unmatched
- item: Driver
  marking: TMC5160-TA per rear
  quantity: 1
  status: unmatched
- item: MOSFETs
  marking: AO4882 candidates
  quantity: 4
  status: unmatched
- item: Sense
  marking: 080 apparent marking
  quantity: 2
  status: unmatched
- item: Bulk ceramics
  marking: Near VS
  quantity: 2
  status: unmatched
- item: Heatsink
  marking: Loose blue finned
  quantity: 1
  status: unmatched
breakout_pcb_width: 38.1
breakout_pcb_height: 27.94
corner_radius_mm: 0.5
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: Reference inch outline and grid converted to mm. G2 tangent corners, left row span 25.25
  mm, right 25.59 mm against 25.4. Observed row spacing about 35.6. G2 mode pads estimated individually. Small
  corner breaks approximated R0.5 and 1.6 mm nominal laminate.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: White stepper driver carrier with separate power devices, encoder and reference inputs, and serial
    control pads.
  placement_assumption: Front, VCC_IO upper left, VS upper right. Loose heatsink not placed.
  matching_notes: No confirmed strip or cap drill dimensions. Thermal field behind controller in G3 about 4.5
    mm square centred near (11.6,13.3) projected through front. Keep clear.
  unknowns: Verify mode links, sense values, thermal path and voltage limits.
interface:
  kind: mixed
  mask: White
  orientation: Front, VCC_IO upper left, VS upper right. Loose heatsink not placed.
  numbering: Local positions in physical order.
  row_order: Down left, down right, across capacitor, then down each link.
  placement: Front, VCC_IO upper left, VS upper right. Loose heatsink not placed.
  mounting_note: No separate mounts. Allow underside thermal clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify mode links, sense values, thermal path and voltage limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_11
    inventory_item: Header
    location_only: true
    location_basis: G2 left
    face: front
    pad1_mm:
    - 1.27
    - 1.27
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
    - 6
    - 7
    - 8
    - 9
    - 10
    - 11
    signals:
    - VCC_IO
    - G1
    - CSN
    - SCK
    - SDI
    - SDO
    - G2
    - CLK16
    - DRV_ENN
    - REFL
    - REFR
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_11
    inventory_item: Header
    location_only: true
    location_basis: G2 right
    face: front
    pad1_mm:
    - 36.83
    - 1.27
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
    - 6
    - 7
    - 8
    - 9
    - 10
    - 11
    signals:
    - VS
    - G3
    - B2
    - B1
    - A2
    - A1
    - G4
    - DIAG0
    - ENCA
    - ENCB
    - ENCN
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Cap option
    location_only: true
    location_basis: G2 plus left, G3 confirms both holes
    face: front
    pad1_mm:
    - 27.87
    - 11.03
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - C+
    - C-
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Mode links
    location_only: true
    location_basis: Empty select site near CLK16
    face: front
    pad1_mm:
    - 5.25
    - 19.49
    pitch_mm: 1.71
    marker_mm: 0.72
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - U1
    - U2
    label_edge: bottom
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Mode links
    location_only: true
    location_basis: Adjacent 0 link near DRV_ENN
    face: front
    pad1_mm:
    - 6.85
    - 19.29
    pitch_mm: 1.92
    marker_mm: 0.72
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - L1
    - L2
    label_edge: bottom
  pin_descriptions:
    VCC_IO: Logic supply
    CSN: SPI select low
    SCK: SPI clock
    SDI: SPI data input
    SDO: SPI data output
    CLK16: Clock select or input
    DRV_ENN: Driver enable low
    REFL: Left limit or step
    REFR: Right limit or direction
    VS: Motor supply
    DIAG0: Diagnostic output 0
    ENCA: Encoder channel A
    ENCB: Encoder channel B
    ENCN: Encoder index
    U1: Empty mode pad upper
    U2: Empty mode pad lower
    L1: Linked mode pad upper
    L2: Linked mode pad lower
    G1: Ground return
    G2: Ground return
    G3: Ground return
    G4: Ground return
    B2: Winding B end 2
    B1: Winding B end 1
    A2: Winding A end 2
    A1: Winding A end 1
    C+: Optional cap positive
    C-: Optional cap negative
  survey:
  - - Driver
    - TMC5160-TA
  - - Control
    - SPI
  - - Option
    - Mode links
  - - Revision
    - BOB 1.2
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  pin_names:
    G1: GND
    G2: GND
    G3: GND
    G4: GND
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Controller
    - charcoal
    - 11.59
    - 13.32
    - 0
    - 7
    - 7
    - 1.2
  - - Q1
    - charcoal
    - 17.54
    - 2.9
    - 0
    - 4.9
    - 4
    - 1.7
  - - Q2
    - charcoal
    - 25.69
    - 2.75
    - 0
    - 4.9
    - 4
    - 1.7
  - - Q3
    - charcoal
    - 18.02
    - 24.83
    - 0
    - 4.9
    - 4
    - 1.7
  - - Q4
    - charcoal
    - 25.99
    - 23.87
    - 0
    - 4.9
    - 4
    - 1.7
  - - Sense A
    - charcoal
    - 12
    - 1.82
    - 0
    - 3.2
    - 1.6
    - 0.6
  - - Sense B
    - charcoal
    - 12.49
    - 25.67
    - 0
    - 3.2
    - 1.6
    - 0.6
  - - Bulk pair
    - amber
    - 31.66
    - 2.49
    - 0
    - 4.4
    - 3.2
    - 1.6
photo_metrology:
  views:
  - image: G2 800 square
    source: TRINAMIC BOB outline and 10 intervals left row held out.
    face: front
    option: 1pcs
    error_px: 3
    bounds_px: &id001
    - - 347
      - 131
    - - 731
      - 418
    - - 456
      - 658
    - - 70
      - 350
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 38.1
        - 0
      - - 38.1
        - 27.94
      - - 0
        - 27.94
      check_span_px:
      - - 347
        - 151
      - - 96
        - 349
      check_span_mm: 25.4
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 347
      - 151
      J1.2:
      - 323
      - 170
      J1.3:
      - 298
      - 190
      J1.4:
      - 274
      - 209
      J1.5:
      - 249
      - 228
      J1.6:
      - 224
      - 248
      J1.7:
      - 198
      - 268
      J1.8:
      - 173
      - 288
      J1.9:
      - 147
      - 308
      J1.10:
      - 122
      - 328
      J1.11:
      - 96
      - 349
      J2.1:
      - 706
      - 419
      J2.2:
      - 682
      - 440
      J2.3:
      - 658
      - 461
      J2.4:
      - 633
      - 483
      J2.5:
      - 608
      - 505
      J2.6:
      - 583
      - 526
      J2.7:
      - 558
      - 548
      J2.8:
      - 532
      - 571
      J2.9:
      - 507
      - 594
      J2.10:
      - 481
      - 616
      J2.11:
      - 455
      - 639
      J3.1:
      - 518
      - 429
      J3.2:
      - 545
      - 449
      J4.1:
      - 207
      - 322
      J4.2:
      - 190
      - 336
      J5.1:
      - 225
      - 333
      J5.2:
      - 205
      - 348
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
| Header · Two eleven-position rows, loose strip | unmatched |
| Cap option · Unfilled polarized through pair | unmatched |
| Mode links · One empty, one zero marked | unmatched |
| Driver · TMC5160-TA per rear | unmatched |
| MOSFETs · AO4882 candidates | unmatched |
| Sense · 080 apparent marking | unmatched |
| Bulk ceramics · Near VS | unmatched |
| Heatsink · Loose blue finned | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
