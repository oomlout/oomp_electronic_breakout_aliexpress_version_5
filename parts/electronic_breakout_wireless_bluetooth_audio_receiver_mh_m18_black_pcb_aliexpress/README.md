<!-- oomp:readme:start -->
# MH-M18 Bluetooth stereo audio receiver

AI-generated CAD images and instructions. Errors possible.

## Summary

M18

Castellations and side pads estimated from oblique seller photo.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/bluetooth/audio_receiver/mh_m18/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012967387276.html)

## Details

[oom.lt/01533e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress) · BIP39 **access okay nation desert** · MD5-6 `01533E`

PCB outline · 16 × 23 mm<br>
[Part folder](./) · `electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: bluetooth
taxonomy_5: audio_receiver
taxonomy_6: mh_m18
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N098
webpage_aliexpress: https://www.aliexpress.com/item/1005012967387276.html
part_number_aliexpress: '1005012967387276'
sources:
  listing: https://www.aliexpress.com/item/1005012967387276.html
title: MH-M18 Bluetooth stereo audio receiver
description: Compact wireless receiver with stereo outputs for an external amplifier.
variant: M18
identity_evidence: Selected M18. Gallery 7 IC reads MH-M18 1826 and description 19 reverse reads MH-M18.
  Six castellations, four auxiliary pads and printed antenna distinguish the M18 from USB M28/M38 boards
  and serial radio modules.
listing_review:
  checked: '2026-12-29'
  item: '1005012967387276'
  store: WAVGAT authorization Store
  selected_variant: M18
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Description 4–6 give a six-pin table and external key network. No mechanical holes visible. Gallery
    7 states 0.9 g.
  conflicts:
  - Family power and amplifier claims cover multiple products. M18 diagram shows external amplification.
    Verify the unusual 2.45 mm annotation independently.
breakout_pcb_width: 16
breakout_pcb_height: 23
geometry_evidence:
  source: Seller gallery 7 gives nominal 16 x 23 mm, contact pitch 2.45 mm and indicated hole diameter
    0.9 mm.
  estimate: Bottom contact first centre about x 1.5 mm and y 22.5 mm. Right-side four pad centres about
    x 15.3 mm, starting y 13.4 mm at approximately 2.45 mm spacing, estimated from angled photo. Thickness
    and corner radius illustrative. Verify pitch, castellation profiles and side-pad positions on a sample.
observed_interface:
  reference: Panel 19 underside, pins across top from left. Numbering from panels 4 and 5.
  row: 6 R, 5 L, 4 GND, 3 VCC, 2 MUTE, 1 KEY
  signals: Right and left audio outputs, supply return, 5 V input, mute status (3.3 V muted, low playing),
    resistor-key input.
  seller_key_resistors_kohm:
    pause: 51
    next: 33
    previous: 91
    power: 9
open_questions:
- Establish actual castellation spacing, end offsets, side-pad functions, PCB thickness, RF keepout, output
  levels and mute behaviour.
study_review:
  checked: '2026-12-29'
  option: M18
  evidence: WAVGAT M18 selected; enlarged gallery 7 shows MH-M18 marking, 16 x 23 mm outline, six lower-edge
    contacts and four unlabelled pads along right side. Excludes USB M28/M38 variants.
thickness_mm: 1.0
corner_radius_mm: 0.2
mounting_holes: []
coordinate_system: Component face, antenna up and six-contact edge down; X right Y down from upper left.
electronics:
  function: Bluetooth stereo line-level audio receiver for an external amplifier.
  matching_notes: Selected MH-M18 with printed antenna; family 5 W claims are not established for this
    option.
  unknowns: Four side pad functions, RF keepout, supply range, output levels and mute logic remain unverified.
components:
- item: Six edge contacts
  quantity: 6
  marking: KEY MUTE VCC GND L R, front view
  status: unmatched
- item: Four side contacts
  quantity: 4
  marking: Unlabelled
  status: unmatched
- item: Bluetooth receiver IC
  quantity: 1
  marking: MH-M18 1826
  status: unmatched
- item: Crystal or oscillator
  quantity: 1
  marking: Unread
  status: unmatched
- item: Printed antenna
  quantity: 1
  marking: Copper meander
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face with antenna up and six contacts at bottom.
  numbering: Bottom left to right and right side top to bottom; bottom row mirrors labelled underside.
  row_order: KEY MUTE VCC GND L R; four unidentified side contacts.
  placement: Location markers only, no contact copper or castellated profile.
  mounting_note: No separate mounting holes observed.
  model_note: Castellations and side pads estimated from oblique seller photo.
  pinout_note: Do not assume function or electrical continuity of unlabelled pads; verify supply limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Six edge contacts
    location_only: true
    location_basis: Seller photo and nominal 2.45 mm pitch; positions estimated, verify actual board.
    face: front
    pad1_mm:
    - 1.5
    - 22.5
    pitch_mm: 2.45
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - KEY
    - MUTE
    - VCC
    - GND
    - L
    - R
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Four side contacts
    location_only: true
    location_basis: Seller photo and nominal 2.45 mm pitch; positions estimated, verify actual board.
    face: front
    pad1_mm:
    - 15.3
    - 13.4
    pitch_mm: 2.45
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - P1
    - P2
    - P3
    - P4
    label_edge: right
  pin_names:
    KEY: KEY
    MUTE: MUTE
    VCC: VCC
    GND: GND
    L: L
    R: R
    P1: P1
    P2: P2
    P3: P3
    P4: P4
  pin_descriptions:
    KEY: Resistor-key input; network values and behavior to verify.
    MUTE: Mute or playback status per seller; levels to verify.
    VCC: Supply input; seller family range varies, verify selected module.
    GND: Ground return.
    L: Left line-level audio output; load and level unverified.
    R: Right line-level audio output; load and level unverified.
    P1: Unlabelled side contact; function and continuity unknown.
    P2: Unlabelled side contact; function and continuity unknown.
    P3: Unlabelled side contact; function and continuity unknown.
    P4: Unlabelled side contact; function and continuity unknown.
  survey:
  - - Module
    - MH-M18 Bluetooth audio receiver
  - - Antenna
    - Printed PCB
  - - Contacts
    - Six edge, four unknown side pads
  - - Geometry
    - Seller dimensions and photo estimate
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
| Six edge contacts · KEY MUTE VCC GND L R, front view | unmatched |
| Four side contacts · Unlabelled | unmatched |
| Bluetooth receiver IC · MH-M18 1826 | unmatched |
| Crystal or oscillator · Unread | unmatched |
| Printed antenna · Copper meander | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
