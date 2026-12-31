<!-- oomp:readme:start -->
# PAM8610 stereo amplifier with volume control

AI-generated CAD images and instructions. Errors possible.

## Summary

Single listed PAM8610 two-channel amplifier

Locations only. Fitted connector envelopes, no land patterns or copper.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/amplifier/stereo/pam8610/volume_control/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013550211445.html)

## Details

[oom.lt/970d73](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress) · BIP39 **novel high tape sign** · MD5-6 `970D73`

PCB outline · 44.15 × 48 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: amplifier
taxonomy_6: stereo
taxonomy_7: pam8610
taxonomy_8: volume_control
taxonomy_9: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N154
webpage_aliexpress: https://www.aliexpress.com/item/1005013550211445.html
part_number_aliexpress: '1005013550211445'
sources:
  listing: https://www.aliexpress.com/item/1005013550211445.html
title: PAM8610 stereo amplifier with volume control
description: Black stereo board with potentiometer, four-way speaker terminal, barrel jack, audio jack and mute
  connector.
variant: Single listed PAM8610 two-channel amplifier
identity_evidence: Single PAM8610 item. Gallery 6 shows PAM branding, rotary shaft opposite four green terminals.
  Distinct from blue XY-502 six-terminal and green PAM8403 layouts.
listing_review:
  checked: '2026-12-29'
  item: '1005013550211445'
  store: Flora's Automotive Supplies Store
  selected_variant: Single listed PAM8610 two-channel amplifier
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial browser
    export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 5 shows 2200 uF 25 V capacitor and Short Mute near two-pin socket. Seller claims 12 V, 15 W per channel,
    FR-4 and 3.5 mm input. Description 5 shows four mounting holes.
  conflicts:
  - Gallery 5 reads V0.0.3, description 1 shows HW-634. Revision and terminal mapping on dimensioned example require
    confirmation.
breakout_pcb_width: 44.15
breakout_pcb_height: 48
geometry_evidence:
  outline: Gallery 6 manual dimensions in mm, speaker terminals along upper edge, shaft below excluded. Unspecified
    measurement error. Use as a provisional envelope for the D1 / D4 HW-634 pictured on this single listing. D4
    front spans about 329 by 361 px. Interpret D1 rear rectangular interruption at the audio inlet as a clearance
    notch, about 5 x 3 mm. Depth and edge finish need sample confirmation. Square corners and 1.6 mm thickness assumed.
  placement: D4 front face-on rotated in plane. D1 reverse projected from corners with X mirrored. H4 at [490,318]
    in the raw D1 rear crop next to the shaft is a held-out check against D4 in rear coordinates. Allow 0.95 mm
    from about 3 px at 0.13 mm/px plus 2.5 px at 0.18 mm/px and corner uncertainty. D4 holes approximately 26 px
    inner diameters or 3.5 mm. Prefer D1 solder joints to raised screw and mute contacts. Audio tab locations estimated
    on D4. Confirm drill sizes and all edge distances.
  other_features: Two small white discs, near IN and V5, unclassified. D1 shows dark spots behind the audio port,
    not counted as external signals. Stereo pot joints and capacitor leads are internal. No continuity inferred
    from their positions.
observed_interface:
  reference: Description 1 HW-634 component face, pot down, green terminals at top, barrel jack to their right.
    Provisional for other photos.
  left_to_right: &id001
  - OUTR-
  - OUTR+
  - OUTL+
  - OUTL-
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S572ec0eefd05472ab81d54acffcaf99cI.pdf
  status: Unverified listing link.
open_questions:
- Resolve PCB revision and exact IC, hole and terminal centres, board thickness, jack polarity, audio contacts,
  shaft and connector projections. Verify output limits.
study_review:
  checked: '2026-12-31'
  option: Single listed PAM8610 two-channel amplifier
  evidence:
  - Flora's Automotive Supplies Store. Single PAM8610 listing. Six live gallery and fourteen description image identifiers
    match the saved capture. Specifications give no outline. Seller says FR-4, 3.5 mm input, stereo amplifier with
    loose knob, washer and nut.
  - D1 and D4 HW-634 front show -OUTR+ +OUTL-, IN, V5, Short Mute and four holes. Use D1 HW-634 rear with this front.
    G6 and D12 give matching overall outline and port arrangement. G5 V0.0.3 and D5 different notch or via pattern
    retained as comparisons only. Check the shipped revision.
  - Capacitor C3 and PAM-marked IC visible. The 2200 uF 25 V print is on G5 and cannot establish the fitted rating
    on HW-634. Power, polarity, jack switching and speaker wiring unverified.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.5
coordinate_system: Component side facing viewer, speaker block upper left, shaft down. Mounting centres in mm from
  centre with Y up. Contacts from upper left with Y down.
breakout_outline:
  outer:
  - - 0
    - 0
  - - 35.4
    - 0
  - - 35.4
    - 3
  - - 40.5
    - 3
  - - 40.5
    - 0
  - - 44.15
    - 0
  - - 44.15
    - 48
  - - 0
    - 48
  - - 0
    - 0
mounting_holes:
- - -19.61
  - 12.87
- - 19.1
  - 4.5
- - 19.11
  - -20.49
- - -19.13
  - -20.8
photo_metrology:
  views:
  - option: Single listed PAM8610 two-channel amplifier
    face: front
    image: D4 HW-634 front 800 x 800
    source: G6 bare board arrows, D4 rotated to pot down.
    straight_on: true
    corners_px:
    - - 389
      - 689
    - - 191
      - 426
    - - 477
      - 209
    - - 677
      - 469
    size_mm:
    - 44.15
    - 48
    error_px: 3
    points_px:
      H1:
      - 444
      - 623
      H2:
      - 321
      - 355
      H3:
      - 471
      - 242
      H4:
      - 644
      - 468
      J1.1:
      - 399
      - 654
      J1.2:
      - 377
      - 624
      J1.3:
      - 354
      - 593
      J1.4:
      - 330
      - 561
      J2.1:
      - 554
      - 358
      J2.2:
      - 543
      - 343
      J6.1:
      - 265
      - 467
      J7.1:
      - 305
      - 437
      J8.1:
      - 222
      - 417
      J9.1:
      - 244
      - 402
      J10.1:
      - 278
      - 376
      V5disc:
      - 615
      - 485
      INdisc:
      - 208
      - 429
  - option: Single listed PAM8610 two-channel amplifier
    face: rear
    image: D1 HW-634 reverse 800 x 800
    source: G6 nominal size. D4 H4 held out for rear projection.
    error_px: 2.5
    plane:
      px:
      - - 494
        - 667
      - - 306
        - 502
      - - 491
        - 294
      - - 683
        - 450
      mm:
      - - 0
        - 0
      - - 44.15
        - 0
      - - 44.15
        - 48
      - - 0
        - 48
      check_px:
      - 490
      - 318
      check_mm:
      - 41.21
      - 44.8
      max_error_mm: 0.95
    bounds_px:
    - - 494
      - 667
    - - 306
      - 502
    - - 491
      - 294
    - - 683
      - 450
    points_px:
      H1:
      - 360
      - 465
      H2:
      - 558
      - 566
      H3:
      - 656
      - 453
      H4:
      - 490
      - 318
      J1.1:
      - 332
      - 496
      J1.2:
      - 354
      - 515
      J1.3:
      - 375
      - 534
      J1.4:
      - 396
      - 553
      J3.1:
      - 440
      - 532
      J4.1:
      - 449
      - 562
      J5.1:
      - 474
      - 534
      J2.1:
      - 565
      - 388
      J2.2:
      - 577
      - 397
      INdisc:
      - 493
      - 653
      V5disc:
      - 475
      - 337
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
electronics:
  function: Stereo audio amplifier with volume shaft and mute input.
  placement_assumption: HW-634 photographed example, no knob or loose fasteners fitted.
  matching_notes: OOMP electronic_connector_terminal_block_5_mm_pitch_through_hole_4_pin_screw_terminal_1x04_p5_mm
    is close to the estimated 5.14 mm row, but 5 vs 5.08 mm, housing and drills unresolved. White mute shroud near
    2.67 mm estimated contact spacing, exact series unknown. Use surveyed locations only.
  unknowns: Confirm delivered revision, audio and DC pin functions, output order, amplifier code, isolation, ratings
    and clearance.
components:
- item: Speaker terminal
  quantity: 1
  marking: Green four-way, -OUTR+ +OUTL-
  status: unmatched
- item: Mute socket
  quantity: 1
  marking: Short Mute
  status: unmatched
- item: DC jack
  quantity: 1
  marking: Barrel connector, polarity unknown
  status: unmatched
- item: Audio socket
  quantity: 1
  marking: IN, 3.5 mm seller claim
  status: unmatched
- item: Solder lands
  quantity: 8
  marking: Three DC tails and five exposed audio tabs
  status: unmatched
- item: Volume control
  quantity: 1
  marking: Green body, metal shaft
  status: unmatched
- item: Amplifier
  quantity: 1
  marking: PAM logo, exact top code unclear
  status: unmatched
- item: Electrolytic capacitor
  quantity: 1
  marking: C3
  status: unmatched
- item: Diode
  quantity: 1
  marking: D1
  status: unmatched
- item: Indicator
  quantity: 1
  marking: D2
  status: unmatched
- item: Loose hardware set
  quantity: 1
  marking: Knob, nut and washer
  status: unmatched
- item: Chip passives
  marking: C and R references around amplifier, values unknown
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component side, shaft down.
  numbering: Local positions, not plug numbers.
  row_order: Speaker and mute left to right. DC and IN by joint.
  placement: Rear joints mirrored to front. Speaker block at upper left.
  mounting_note: Four bores estimated from HW-634 front.
  model_note: Locations only. Fitted connector envelopes, no land patterns or copper.
  pinout_note: Verify HW-634 revision and jack polarity. Joint locations only.
  land_location_note: Rear solder spans and exposed front tabs approximated. Copper, slot geometry and plug assignment
    unknown.
  survey:
  - - Speaker
    - Right then left
  - - Mute
    - Two unverified posts
  - - Jacks
    - Tails and tabs only
  - - Revision
    - Pictured HW-634
  connectors:
  - family: contact_row
    id: study_contact_row_4
    inventory_item: Speaker terminal
    location_basis: D1 HW-634 underside joints, unknown drills.
    face: rear
    pad1_mm:
    - 2.82
    - 3.69
    pitch_mm: 5.14
    marker_mm: 1.4
    angle: 90
    label_edge: top
    ref: J1
    location_only: true
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals: *id001
  - family: contact_row
    id: study_contact_row_2
    inventory_item: Mute socket
    location_basis: D1 HW-634 underside joints, unknown drills.
    face: rear
    pad1_mm:
    - 21.38
    - 43.49
    pitch_mm: 2.67
    marker_mm: 1.4
    angle: 90
    label_edge: bottom
    ref: J2
    location_only: true
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - MUTE1
    - MUTE2
  - family: solder_land
    id: study_solder_land
    face: rear
    pad1_mm:
    - 21.62
    - 11.07
    pitch_mm: 1.5
    outline: rect
    size_mm:
    - 1.8
    - 3.4
    angle: 0
    label_edge: top
    ref: J3
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - DC1
  - family: solder_land
    id: study_solder_land
    face: rear
    pad1_mm:
    - 26.31
    - 8.24
    pitch_mm: 1.5
    outline: rect
    size_mm:
    - 3.4
    - 1.8
    angle: 0
    label_edge: top
    ref: J4
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - DC2
  - family: solder_land
    id: study_solder_land
    face: rear
    pad1_mm:
    - 26.36
    - 14.55
    pitch_mm: 1.5
    outline: rect
    size_mm:
    - 3.4
    - 1.8
    angle: 0
    label_edge: top
    ref: J5
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - DC3
  - family: solder_land
    id: study_solder_land
    face: front
    pad1_mm:
    - 33.68
    - 4.59
    pitch_mm: 1.5
    outline: rect
    size_mm: &id002
    - 2.4
    - 1.6
    angle: 0
    label_edge: right
    ref: J6
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - IN1
  - family: solder_land
    id: study_solder_land
    face: front
    pad1_mm:
    - 33.67
    - 11.24
    pitch_mm: 1.5
    outline: rect
    size_mm: *id002
    angle: 0
    label_edge: right
    ref: J7
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - IN2
  - family: solder_land
    id: study_solder_land
    face: front
    pad1_mm:
    - 42.52
    - 4.02
    pitch_mm: 1.5
    outline: rect
    size_mm: *id002
    angle: 0
    label_edge: right
    ref: J8
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - IN3
  - family: solder_land
    id: study_solder_land
    face: front
    pad1_mm:
    - 42.35
    - 7.56
    pitch_mm: 1.5
    outline: rect
    size_mm: *id002
    angle: 0
    label_edge: right
    ref: J9
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - IN4
  - family: solder_land
    id: study_solder_land
    face: front
    pad1_mm:
    - 42.4
    - 13.25
    pitch_mm: 1.5
    outline: rect
    size_mm: *id002
    angle: 0
    label_edge: right
    ref: J10
    location_only: true
    direction: 1
    pads:
    - 1
    signals:
    - IN5
  pin_descriptions:
    OUTR-: Right minus legend
    OUTR+: Right plus legend
    OUTL+: Left plus legend
    OUTL-: Left minus legend
    MUTE1: Mute pair left
    MUTE2: Mute pair right
    DC1: DC left tab
    DC2: DC centre near inlet
    DC3: DC centre inner tail
    IN1: IN left upper tab
    IN2: IN left lower tab
    IN3: IN right upper tab
    IN4: IN right middle tab
    IN5: IN right lower tab
  guide_layout: indexed_rows
study_geometry:
  contact_relief_mm: 0.04
  basis: D4 component plane scaled about 0.134 mm per pixel. Approximate envelopes, shaft projection about 17 mm.
    Heights, bush profile and marker relief illustrative. Omit unattached knob, threads and pin details.
  boxes:
  - - Speaker
    - green
    - 10.55
    - 4.2
    - 0
    - 20.8
    - 8.4
    - 10
  - - Power
    - charcoal
    - 26.5
    - 7.9
    - 0
    - 9.3
    - 14.5
    - 11
  - - Audio
    - graphite
    - 37.9
    - 7.2
    - 0
    - 6
    - 15
    - 5
  - - Mute
    - ivory
    - 23.15
    - 43.5
    - 0
    - 7.6
    - 6
    - 6
  - - Pot
    - green
    - 13.6
    - 43.6
    - 0
    - 9.8
    - 9
    - 10
  - - PowerIC
    - charcoal
    - 10.1
    - 25.1
    - 0
    - 6.1
    - 6.1
    - 1.1
  - - Diode
    - graphite
    - 26.4
    - 21
    - 0
    - 2.8
    - 6
    - 2.3
  - - Indicator
    - ivory
    - 22.4
    - 29
    - 0
    - 1.7
    - 3.3
    - 1
  cylinders:
  - - Reservoir
    - charcoal
    - 33.75
    - 33.1
    - 0
    - 8.2
    - 20
  shafts:
  - - Bushing
    - silver
    - 13.6
    - 54.5
    - 5
    - 3.5
    - 6.4
  - - Shaft
    - silver
    - 13.6
    - 65
    - 5
    - 3
    - 10.5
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
| Speaker terminal · Green four-way, -OUTR+ +OUTL- | unmatched |
| Mute socket · Short Mute | unmatched |
| DC jack · Barrel connector, polarity unknown | unmatched |
| Audio socket · IN, 3.5 mm seller claim | unmatched |
| Solder lands · Three DC tails and five exposed audio tabs | unmatched |
| Volume control · Green body, metal shaft | unmatched |
| Amplifier · PAM logo, exact top code unclear | unmatched |
| Electrolytic capacitor · C3 | unmatched |
| Diode · D1 | unmatched |
| Indicator · D2 | unmatched |
| Loose hardware set · Knob, nut and washer | unmatched |
| Chip passives · C and R references around amplifier, values unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
