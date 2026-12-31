<!-- oomp:readme:start -->
# XY-502 TPA3116D2 stereo amplifier

AI-generated CAD images and instructions. Errors possible.

## Summary

Single listed TPA3116D2 2x50W board with switch

Heatsink, terminal, jack and shaft envelopes illustrative; jack internals omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/amplifier/stereo/tpa3116d2/xy_502/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013559316663.html)

## Details

[oom.lt/fdb41e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_stereo_tpa3116d2_xy_502_blue_pcb_aliexpress) · BIP39 **world path satoshi scale** · MD5-6 `FDB41E`

PCB outline · 61.5 × 49.0 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_amplifier_stereo_tpa3116d2_xy_502_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: amplifier
taxonomy_6: stereo
taxonomy_7: tpa3116d2
taxonomy_8: xy_502
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N145
webpage_aliexpress: https://www.aliexpress.com/item/1005013559316663.html
part_number_aliexpress: '1005013559316663'
sources:
  listing: https://www.aliexpress.com/item/1005013559316663.html
title: XY-502 TPA3116D2 stereo amplifier
description: Blue stereo amplifier module with switched volume control, audio jack and separate input
  and power/speaker terminal blocks.
variant: Single listed TPA3116D2 2x50W board with switch
identity_evidence: Single listing. Gallery 3 reads XY-502 and shows three and six terminal solder rows,
  gallery 4 confirms this layout with four inductors marked 100. Distinct from the PAM8403 volume board.
listing_review:
  checked: '2026-12-29'
  item: '1005013559316663'
  store: Super Electric modules Market
  selected_variant: Single listed TPA3116D2 2x50W board with switch
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 4 shows four corner holes, Audio above three terminals and Volume below on left, six terminals
    on right. Seller claims 2 x 50 W and 4.5 to 27 V DC, unverified.
  conflicts:
  - Gallery 4 shows heatsink, 2 and 5 show U1 exposed with marking obscured. TPA3116D2 from listing title
    and audio description. Sensor specifications inconsistent with board.
  - Seller product envelope 63 x 51 x 22 mm, no indication of shaft inclusion or PCB limits.
observed_interface:
  reference: Gallery 3 underside, shaft right and below jack, top to bottom
  left:
  - R+
  - R-
  - VCC
  - GND
  - L+
  - L-
  right:
  - IN-R
  - GND
  - IN-L
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sd7dcbe5f887641698158edd7328d7956y.pdf
  status: Unverified listing link.
open_questions:
- Verify U1, thermal assembly, shaft and jack dimensions, outline, holes, terminal pitch and offsets.
  Confirm power limits independently.
study_review:
  checked: '2026-12-30'
  option: Single listed TPA3116D2 2x50W board with switch
  evidence: Single XY-502 amplifier listing; gallery 4 near-straight front shows four mounting holes,
    three-contact input block left, six-contact speaker/power block right and volume shaft; gallery 3
    reverse provides terminal legends.
breakout_pcb_width: 61.5
breakout_pcb_height: 49.0
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -27.8
  - 21.5
- - 27.8
  - 21.5
- - -27.8
  - -21.5
- - 27.8
  - -21.5
hole_diameter_mm: 3.0
coordinate_system: Component face, jack and shaft left, six-contact terminal right. Contacts X right Y
  down from upper-left; holes X right Y up from centre.
geometry_evidence:
  basis: Gallery 4 near-straight photo shows five intervals on six-contact terminal approximately 105
    pixels across a 254 x 202 pixel PCB. Assuming 5.08 mm pitch yields approximately 61.5 x 49 mm PCB;
    seller claims 63 x 51 mm overall but datum unclear. Holes estimated 3 mm inset; contact centres from
    image. Terminal, heatsink, jack and shaft envelopes illustrative.
  uncertainty: Verify terminal pitch, PCB and hole dimensions, jack and shaft projections, and fitted
    heatsink on sample.
electronics:
  function: Stereo audio amplifier advertised as TPA3116D2 with volume and switch.
  conflict: Some gallery views show heatsink and others exposed chip; fitted thermal assembly uncertain.
  unknowns: IC marking, supply and speaker limits, exact audio-jack contact assignment require verification.
components:
- item: Audio input contacts
  quantity: 3
  marking: IN-R GND IN-L
  status: unmatched
- item: Power and speaker contacts
  quantity: 6
  marking: R+ R− VCC GND L+ L−
  status: unmatched
- item: Audio jack
  quantity: 1
  marking: 3.5 mm claimed; internal contacts unverified
  status: unmatched
- item: Volume potentiometer
  quantity: 1
  marking: Switched shaft
  status: unmatched
- item: Amplifier IC
  quantity: 1
  marking: TPA3116D2 per seller; package obscured
  status: unmatched
- item: Inductors
  quantity: 4
  marking: '100'
  status: unmatched
- item: Mounting holes
  quantity: 4
  marking: Corners
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, input jack and shaft left, output terminal right.
  numbering: Terminal groups top to bottom, rear labels mirrored to front.
  row_order: IN-R GND IN-L; R+ R− VCC GND L+ L−.
  placement: Location markers approximate; terminal mounting geometry unverified.
  mounting_note: Four photo-estimated holes.
  model_note: Heatsink, terminal, jack and shaft envelopes illustrative; jack internals omitted.
  pinout_note: Verify terminal polarity, class-D outputs and supply limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Audio input contacts
    location_only: true
    location_basis: Near-straight photo with assumed 5.08 mm terminal pitch; rear labels mirrored.
    face: front
    pad1_mm:
    - 2.5
    - 18.4
    pitch_mm: 5.08
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - IN_R
    - IN_GND
    - IN_L
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Power and speaker contacts
    location_only: true
    location_basis: Near-straight photo with assumed 5.08 mm terminal pitch; rear labels mirrored.
    face: front
    pad1_mm:
    - 59
    - 11.1
    pitch_mm: 5.08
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
    signals:
    - R_POS
    - R_NEG
    - VCC
    - GND
    - L_POS
    - L_NEG
    label_edge: right
  pin_names:
    IN_R: IN-R
    IN_GND: GND
    IN_L: IN-L
    R_POS: R+
    R_NEG: R−
    VCC: VCC
    GND: GND
    L_POS: L+
    L_NEG: L−
  pin_descriptions:
    IN_R: Right audio input marking.
    IN_GND: Audio input ground marking; continuity unverified.
    IN_L: Left audio input marking.
    R_POS: Right speaker positive marking; output topology unverified.
    R_NEG: Right speaker negative marking; output topology unverified.
    VCC: DC power input positive marking; operating limits unverified.
    GND: DC power return marking.
    L_POS: Left speaker positive marking; output topology unverified.
    L_NEG: Left speaker negative marking; output topology unverified.
  survey:
  - - Function
    - Stereo audio amplifier
  - - IC
    - TPA3116D2 seller claim
  - - Inputs
    - Audio jack and three terminals
  - - Outputs
    - Speaker and power terminals
  - - Geometry
    - Photo-scaled provisional
study_geometry:
  basis: Component envelopes estimated from photo; shaft extension and heatsink height illustrative.
  boxes:
  - - InputTerminal
    - blue
    - 3.5
    - 23.5
    - 0
    - 7
    - 15.2
    - 9
  - - OutputTerminal
    - blue
    - 58
    - 23.8
    - 0
    - 7
    - 30.5
    - 9
  - - Heatsink
    - silver
    - 22
    - 24
    - 0
    - 14
    - 20
    - 7
  - - AudioJack
    - charcoal
    - 3
    - 8
    - 0
    - 7
    - 8
    - 5
  - - PotBody
    - green
    - 8
    - 38
    - 0
    - 12
    - 10
    - 8
  cylinders:
  - - Shaft
    - silver
    - 2
    - 38
    - 2
    - 3
    - 10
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
| Audio input contacts · IN-R GND IN-L | unmatched |
| Power and speaker contacts · R+ R− VCC GND L+ L− | unmatched |
| Audio jack · 3.5 mm claimed; internal contacts unverified | unmatched |
| Volume potentiometer · Switched shaft | unmatched |
| Amplifier IC · TPA3116D2 per seller; package obscured | unmatched |
| Inductors · 100 | unmatched |
| Mounting holes · Corners | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
