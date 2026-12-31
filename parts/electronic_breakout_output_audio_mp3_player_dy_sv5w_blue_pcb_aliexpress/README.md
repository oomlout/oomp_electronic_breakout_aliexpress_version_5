<!-- oomp:readme:start -->
# DY-SV5W voice playback module

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/mp3_player/dy_sv5w/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012936718530.html)

## Details

[oom.lt/88f6dc](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress) · BIP39 **material report aspect special** · MD5-6 `88F6DC`

PCB outline · 40 × 40 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_mp3_player_dy_sv5w_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: mp3_player
taxonomy_6: dy_sv5w
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N212
webpage_aliexpress: https://www.aliexpress.com/item/1005012936718530.html
part_number_aliexpress: '1005012936718530'
sources:
  listing: https://www.aliexpress.com/item/1005012936718530.html
title: DY-SV5W voice playback module
description: Blue audio player with a card slot, audio jack, Micro USB, onboard trimmer and three mode switches.
variant: Single pictured module
identity_evidence: Hapyday Store single module. G1 shows DY1703A and SV5W, with red DIP bank beside the card
  slot. Distinct from the small black DFPlayer Mini.
listing_review:
  checked: '2026-12-29'
  item: '1005012936718530'
  store: Hapyday Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. All
    six gallery views saved. The importer rejected the external image hosts for D1 to D5. Visual review found
    the same views as G4, G3, G5, G2 and G1 respectively. Use the gallery originals for measurements.
  observations:
  - G5 and G6 show three corner bores and a 12-position edge row divided into supply pair and ten pads. Separate
    Speaker pair near the jack.
  - G1 shows CON1 through CON3, H and L. Seller describes UART, IO triggers and single-wire operation. No reverse
    photo.
  conflicts:
  - Seller specification categorises this as hand tool parts, inconsistent with gallery and detailed playback
    description. Overall size 40 x 40 x 9 mm may include protruding parts.
open_questions:
- Check bare dimensions, row pitch, speaker polarity, underside labels, switch mapping, socket clearances and
  amplifier marking.
geometry_evidence: Seller size 40 x 40 x 9 mm without delineated PCB edges or tolerance. G1 nearly square.
  Three visible bores, slot covers fourth corner. G1 rotated 180, crop x238 y222 width390 height390, inspected
  at 3x with first corner lower left then clockwise. Rotate crop clockwise for study. Raw 357 px square estimated
  as 40 mm after comparing nine header intervals about 23.2 vs nominal 22.86. Three bores around 86 px at 3x.
  R2 estimate, thickness assumed 1.6.
observed_interface:
  reference: G6 switches upright, edge contacts below
  row: First pair -5V+ as printed, then ten positions beginning with square pad. No verified pin mapping.
  speaker: Two holes within Speaker outline.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Hapyday Store. G1 S2bbd3cbec30 SV5W and DY1703A, G5 S03c303979cc G6 S848ca0b4a57 for contacts under overprint.
    All gallery IDs match. Expanded DY-SV5W text 40 x 40 x 9, DC 5V, UART 9600, IO and one-line. Five external
    description photos not used as separate evidence.
  - G1 rotated 90 counterclockwise so card at lower left and Micro USB right. Three holes, jack near speaker,
    no reverse. Estimate visible tail count and attachment points, check hidden joints. Speaker polarity not
    marked clearly.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012936718530.html
  option: Single pictured module
  question: Header order, amp, DIP
  sources:
  - url: https://cdck-file-uploads-europe1.s3.dualstack.eu-west-1.amazonaws.com/arduino/original/3X/9/b/9b40787eb54a8cb73ea73276e1a876e8610e1055.pdf
    status: matched
    match: DiYDIANZI DY-SV5W p3 same three bores, pin shapes, 10+2, audio jack, three switches, eight lead
      amplifier. Rotate reference clockwise into study.
    finding: GND +5 TXD/IO0 RXD/IO1 IO2 IO3 OneLine/IO4 IO5 IO6 IO7 BUSY GND. p4 BUSY low while playing, CON1-3
      toward ON high. Pin table first UART label conflicts with IO1 prose.
    use: Use diagram order, TX on IO0 provisionally. Speaker polarity unknown.
  next_check: Verify mode, terminals and jack switching.
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012936718530.html
  option: Single pictured module
  question: Plan dimensions
  sources:
  - url: https://www.robotics.org.za/electronic-components/DY-SV5W
    status: candidate
    match: DY-SV5W microSD, mode selection and UART.
    finding: 40 x 40 mm matches listing. G1 row and capacitor placement support square PCB.
    use: Corroboration only. Use G1 observed board edges and header as scale check.
  next_check: Measure thickness and protrusions separately.
components:
- item: Interface
  marking: Ten holes and separate supply pair
  quantity: 1
  status: unmatched
- item: Speaker
  marking: Two empty holes
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: USB wings x2, jack x6 and card tabs x4
  quantity: 12
  status: unmatched
- item: Card
  marking: Nine visible joints
  quantity: 1
  status: unmatched
- item: USB
  marking: Micro USB five tails
  quantity: 1
  status: unmatched
- item: Player
  marking: DY1703A
  quantity: 1
  status: unmatched
- item: Amplifier
  marking: Eight leads, suffix uncertain
  quantity: 1
  status: unmatched
- item: Mode
  marking: CON1 to CON3
  quantity: 1
  status: unmatched
- item: Volume
  marking: Blue trimmer
  quantity: 1
  status: unmatched
- item: Audio
  marking: 3.5 mm stereo jack
  quantity: 1
  status: unmatched
- item: Capacitor
  marking: 100 10V
  quantity: 1
  status: unmatched
breakout_pcb_width: 40
breakout_pcb_height: 40
corner_radius_mm: 2
thickness_mm: 1.6
mounting_holes:
- - -17.69
  - 17.56
- - 17.76
  - 17.63
- - 17.77
  - -17.65
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.2
electronics:
  function: Blue audio player with a card slot, audio jack, Micro USB, onboard trimmer and three mode switches.
  placement_assumption: USB right, card bottom left, supply at top right.
  matching_notes: Socket contacts indexed by joint only. DIP part body shown, internal routing unknown. CON1-3
    correspond to switch numbers.
  unknowns: Confirm speaker polarity, pads under jack, card switch and USB roles.
interface:
  kind: mixed
  mask: Blue
  orientation: USB right, card bottom left, supply at top right.
  numbering: Local positions in physical order.
  row_order: Top edge from left. Speaker left to right. Card across then USB down.
  placement: USB right, card bottom left, supply at top right.
  mounting_note: Three 3.2 mm openings. Card occupies remaining corner.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Confirm speaker polarity, pads under jack, card switch and USB roles.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_10
    inventory_item: Interface
    location_only: true
    location_basis: G1 row reversed from manual. Square last.
    face: front
    pad1_mm:
    - 6.2
    - 1.35
    pitch_mm: 2.54
    marker_mm: 1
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
    signals:
    - GND
    - BUSY
    - IO7
    - IO6
    - IO5
    - IO4
    - IO3
    - IO2
    - RXD
    - TXD
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Interface
    location_only: true
    location_basis: G1 supply square positive
    face: front
    pad1_mm:
    - 31.8
    - 1.36
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - 5V
    - PG
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Speaker
    location_only: true
    location_basis: Speaker pair beside jack
    face: front
    pad1_mm:
    - 30.05
    - 37.25
    pitch_mm: 2.6
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - SP1
    - SP2
    label_edge: bottom
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 36.92
    - 5.72
    pads:
    - 1
    signals:
    - T1
    label_edge: right
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 37.08
    - 14.89
    pads:
    - 1
    signals:
    - T2
    label_edge: right
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 18.3
    - 26.18
    pads:
    - 1
    signals:
    - T3
    label_edge: left
  - ref: J7
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 18.32
    - 28.67
    pads:
    - 1
    signals:
    - T4
    label_edge: left
  - ref: J8
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 18.43
    - 35.87
    pads:
    - 1
    signals:
    - T5
    label_edge: left
  - ref: J9
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 26.4
    - 27.09
    pads:
    - 1
    signals:
    - T6
    label_edge: right
  - ref: J10
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 26.54
    - 32.44
    pads:
    - 1
    signals:
    - T7
    label_edge: right
  - ref: J11
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.35
    size_mm:
    - 1.35
    - 1.35
    angle: 0
    direction: 1
    pad1_mm:
    - 26.57
    - 35.7
    pads:
    - 1
    signals:
    - T8
    label_edge: right
  - ref: J12
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1
    size_mm:
    - 1
    - 1
    angle: 0
    direction: 1
    pad1_mm:
    - 0.68
    - 25.68
    pads:
    - 1
    signals:
    - T9
    label_edge: left
  - ref: J13
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1
    size_mm:
    - 1
    - 1
    angle: 0
    direction: 1
    pad1_mm:
    - 0.92
    - 35.27
    pads:
    - 1
    signals:
    - T10
    label_edge: left
  - ref: J14
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1
    size_mm:
    - 1
    - 1
    angle: 0
    direction: 1
    pad1_mm:
    - 15.45
    - 25.42
    pads:
    - 1
    signals:
    - T11
    label_edge: left
  - ref: J15
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1
    size_mm:
    - 1
    - 1
    angle: 0
    direction: 1
    pad1_mm:
    - 16.85
    - 35.09
    pads:
    - 1
    signals:
    - T12
    label_edge: left
  - ref: J16
    family: contact_row
    id: study_contact_row_9
    inventory_item: Card
    location_only: true
    location_basis: Card bank G1 and G5
    face: front
    pad1_mm:
    - 2.37
    - 24.44
    pitch_mm: 1.1
    marker_mm: 0.52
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
    signals:
    - S1
    - S2
    - S3
    - S4
    - S5
    - S6
    - S7
    - S8
    - S9
    label_edge: bottom
  - ref: J17
    family: contact_row
    id: study_contact_row_5
    inventory_item: USB
    location_only: true
    location_basis: Micro USB near 5V end
    face: front
    pad1_mm:
    - 33.47
    - 9.01
    pitch_mm: 0.65
    marker_mm: 0.34
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - U1
    - U2
    - U3
    - U4
    - U5
    label_edge: right
  pin_descriptions:
    GND: Signal reference
    BUSY: Low during playback
    IO4: Trigger 4 or one-line
    RXD: Receive or IO1
    TXD: Transmit or IO0
    PG: Power ground
    SP1: Speaker left, verify
    SP2: Speaker right, verify
    5V: Supply input
    IO2: Trigger 2
    IO3: Trigger 3
    IO5: Trigger 5
    IO6: Trigger 6
    IO7: Trigger 7
    T1: USB tab 1
    T2: USB tab 2
    T3: Jack 1, verify
    T4: Jack 2, verify
    T5: Jack 3, verify
    T6: Jack 4, verify
    T7: Jack 5, verify
    T8: Jack 6, verify
    T9: Card tab 1
    T10: Card tab 2
    T11: Card tab 3
    T12: Card tab 4
    S1: Card tail 1, verify
    S2: Card tail 2, verify
    S3: Card tail 3, verify
    S4: Card tail 4, verify
    S5: Card tail 5, verify
    S6: Card tail 6, verify
    S7: Card tail 7, verify
    S8: Card tail 8, verify
    S9: Card tail 9, verify
    U1: USB tail 1, verify
    U2: USB tail 2, verify
    U3: USB tail 3, verify
    U4: USB tail 4, verify
    U5: USB tail 5, verify
  survey:
  - - Player
    - DY1703A
  - - Serial
    - 9600 per seller
  - - Mode
    - CON1 to CON3
  - - Audio
    - Stereo jack
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  single_table: true
  landscape_details: true
  detail_refs:
  - J16
  second_detail_refs:
  - J17
  detail_title: A Card / B USB
  land_location_note: J4-5 USB, J6-11 jack left then right banks down. J12-15 candidate card tabs. Approximate
    visible solder shoulders only.
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Player
    - charcoal
    - 16.9
    - 13.19
    - 0
    - 4
    - 8.7
    - 1.3
  - - Amplifier
    - charcoal
    - 37.07
    - 29.29
    - 0
    - 4
    - 4.95
    - 1.4
  - - Trim
    - charcoal
    - 29.47
    - 20.41
    - 0
    - 7
    - 7
    - 5
  - - DIP
    - charcoal
    - 5.09
    - 11.66
    - 0
    - 9.8
    - 10.5
    - 5
  - - Card
    - silver
    - 8.42
    - 32.37
    - 0
    - 14.9
    - 15.5
    - 2
  - - Jack
    - charcoal
    - 22.28
    - 32.97
    - 0
    - 6.5
    - 15
    - 6
  - - USB
    - silver
    - 36.93
    - 10.48
    - 0
    - 5.9
    - 7.5
    - 2.8
  cylinders:
  - - 100 10V
    - silver
    - 30.69
    - 27.82
    - 0
    - 2.65
    - 6
photo_metrology:
  views:
  - image: G1 rotated 180, crop x238 y222 width390 height390 then turn clockwise
    source: G1 scaled by seller square plan. Check on nominal 2.54 mm row.
    face: front
    option: Single pictured module
    error_px: 2
    bounds_px: &id001
    - - 21.33
      - 12.0
    - - 377.33
      - 18.67
    - - 371.33
      - 376.67
    - - 12.33
      - 369.0
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 40
        - 0
      - - 40
        - 40
      - - 0
        - 40
      check_span_px:
      - - 75.33
        - 25.0
      - - 281.67
        - 28.33
      check_span_mm: 22.86
      max_error_mm: 0.55
    points_px:
      H1:
      - 41.33
      - 34.0
      H2:
      - 357.0
      - 39.33
      H3:
      - 351.67
      - 355.0
      J1.1:
      - 75.33
      - 25.0
      J1.2:
      - 98.33
      - 25.33
      J1.3:
      - 121.33
      - 26.0
      J1.4:
      - 144.0
      - 26.0
      J1.5:
      - 166.67
      - 26.67
      J1.6:
      - 190.0
      - 27.0
      J1.7:
      - 212.67
      - 27.33
      J1.8:
      - 235.33
      - 28.0
      J1.9:
      - 259.0
      - 28.67
      J1.10:
      - 281.67
      - 28.33
      J2.1:
      - 304.0
      - 29.33
      J2.2:
      - 327.0
      - 30.0
      J3.1:
      - 282.33
      - 350.33
      J3.2:
      - 306.0
      - 350.33
      J4.1:
      - 349.0
      - 69.0
      J5.1:
      - 349.0
      - 150.67
      J6.1:
      - 179.0
      - 248.33
      J7.1:
      - 178.67
      - 270.67
      J8.1:
      - 178.33
      - 335.33
      J9.1:
      - 251.33
      - 258.0
      J10.1:
      - 251.67
      - 306.0
      J11.1:
      - 251.33
      - 335.33
      J12.1:
      - 21.67
      - 240.67
      J13.1:
      - 21.67
      - 326.67
      J14.1:
      - 153.67
      - 241.0
      J15.1:
      - 164.33
      - 328.0
      J16.1:
      - 37.0
      - 230.67
      J16.2:
      - 46.67
      - 230.67
      J16.3:
      - 56.67
      - 230.67
      J16.4:
      - 66.0
      - 230.67
      J16.5:
      - 75.67
      - 230.67
      J16.6:
      - 85.67
      - 230.67
      J16.7:
      - 95.33
      - 230.67
      J16.8:
      - 105.0
      - 230.67
      J16.9:
      - 115.0
      - 230.67
      J17.1:
      - 317.33
      - 97.67
      J17.2:
      - 317.33
      - 103.67
      J17.3:
      - 317.33
      - 109.33
      J17.4:
      - 317.33
      - 115.33
      J17.5:
      - 317.33
      - 121.33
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
| Interface · Ten holes and separate supply pair | unmatched |
| Speaker · Two empty holes | unmatched |
| Solder lands · USB wings x2, jack x6 and card tabs x4 | unmatched |
| Card · Nine visible joints | unmatched |
| USB · Micro USB five tails | unmatched |
| Player · DY1703A | unmatched |
| Amplifier · Eight leads, suffix uncertain | unmatched |
| Mode · CON1 to CON3 | unmatched |
| Volume · Blue trimmer | unmatched |
| Audio · 3.5 mm stereo jack | unmatched |
| Capacitor · 100 10V | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
