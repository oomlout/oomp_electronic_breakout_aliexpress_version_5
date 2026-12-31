<!-- oomp:readme:start -->
# PCM5102A I²S stereo DAC

AI-generated CAD images and instructions. Errors possible.

## Summary

GY-PCM5102 stereo DAC module

Jack envelope illustrative; jack terminal geometry and overhang need measurement.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/dac/i2s/pcm5102a/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013419686940.html)

## Details

[oom.lt/c26a5d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress) · BIP39 **second fancy language upon** · MD5-6 `C26A5D`

PCB outline · 31.9 × 16.9 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: dac
taxonomy_6: i2s
taxonomy_7: pcm5102a
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N115
webpage_aliexpress: https://www.aliexpress.com/item/1005013419686940.html
part_number_aliexpress: '1005013419686940'
sources:
  listing: https://www.aliexpress.com/item/1005013419686940.html
title: PCM5102A I²S stereo DAC
description: Converts digital audio to stereo line output on a jack and separate pads.
variant: GY-PCM5102 stereo DAC module
identity_evidence: Only option. Gallery 5 IC marked PCM5102A. Purple board has line jack, six input holes
  and nine auxiliary holes. Distinct from MAX98357A speaker amplifier.
listing_review:
  checked: '2026-12-29'
  item: '1005013419686940'
  store: Study-Stationery Store
  selected_variant: GY-PCM5102 stereo DAC module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 3 reverse has four high/low solder links and shared PCM5100/5101/5102 markings. Seller lists
    5 V, 2.54 mm 15-pin strip and six leads.
  - Gallery 5 drawing excludes jack projection. No dedicated mounting holes apparent.
  conflicts:
  - Seller PHAT wording does not establish mechanical Pi compatibility. Description 10 and 11 round size
    to 32 × 17 mm.
breakout_pcb_width: 31.9
breakout_pcb_height: 16.9
geometry_evidence: Seller drawing gives 31.9 x 16.9 mm excluding jack projection, versus 32 x 17 mm text
  rounding. Header pitch 2.54 mm per seller. Gallery 5 photo estimates left row first centre x 1.4 y 2
  mm, top row first x 7.8 y 1.4 mm; jack body about 7 x 12 mm and extends beyond edge. Thickness, corner
  radius and height illustrative; confirm fit.
observed_interface:
  reference: Gallery 5 component face jack right, using gallery 3 reverse for long-row functions.
  left_down: SCK BCK DIN LCK GND VIN
  top_rightward: FLT DEMP XSMT FMT A3V3 AGND ROUT AGND LROUT
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sc82712775bcf4887ad5d20b1bcc9cd3dO.pdf
  status: Unverified listing link.
open_questions:
- Verify pad offsets and pitch, jack seating and support holes, link defaults, I²S clock roles and analogue
  return.
study_review:
  checked: '2026-12-29'
  option: GY-PCM5102 stereo DAC module
  evidence: Study-Stationery single GY-PCM5102 module; front gallery 5 shows purple board, six-pin left
    row, nine-pin top row, stereo jack and 31.9 x 16.9 mm PCB. Reverse shows jumper labels.
thickness_mm: 1.6
corner_radius_mm: 1.2
mounting_holes: []
coordinate_system: Component face, six contacts left, jack right. X right Y down from upper-left.
electronics:
  function: PCM5102A I2S stereo digital-to-analogue converter with line jack and separate outputs.
  matching_notes: PCM5102A marking visible; shared reverse legend includes PCM5100/5101/5102.
  unknowns: Clock configuration, link defaults, jack contact topology, supply and output limits and actual
    connector dimensions.
components:
- item: Digital input contacts
  quantity: 6
  marking: SCK BCK DIN LCK GND VIN
  status: unmatched
- item: Control and audio contacts
  quantity: 9
  marking: FLT DEMP XSMT FMT A3V3 AGND ROUT AGND LROUT
  status: unmatched
- item: Stereo audio jack
  quantity: 1
  marking: LINE OUT
  status: unmatched
- item: DAC IC
  quantity: 1
  marking: PCM5102A
  status: unmatched
- item: Configuration solder links
  quantity: 4
  marking: High/low defaults unverified
  status: unmatched
- item: Loose pin strip
  quantity: 1
  marking: Seller says 15 pins
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Component face, digital row left, stereo jack right.
  numbering: Left row top to bottom; top row left to right.
  row_order: Digital six, control/audio nine.
  placement: Contact markers only; loose strips omitted.
  mounting_note: No dedicated mounting holes apparent; jack support holes are not assumed.
  model_note: Jack envelope illustrative; jack terminal geometry and overhang need measurement.
  pinout_note: Check solder-link defaults and analogue ground before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Digital input contacts
    location_only: true
    location_basis: Seller 2.54 mm pitch, photo-estimated first centre.
    face: front
    pad1_mm:
    - 1.4
    - 2.0
    pitch_mm: 2.54
    marker_mm: 0.8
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
    - SCK
    - BCK
    - DIN
    - LCK
    - GND
    - VIN
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_9
    inventory_item: Control and audio contacts
    location_only: true
    location_basis: Seller 2.54 mm pitch, photo-estimated first centre.
    face: front
    pad1_mm:
    - 7.8
    - 1.4
    pitch_mm: 2.54
    marker_mm: 0.8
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
    - FLT
    - DEMP
    - XSMT
    - FMT
    - A3V3
    - AGND1
    - ROUT
    - AGND2
    - LROUT
    label_edge: top
  pin_names:
    SCK: SCK
    BCK: BCK
    DIN: DIN
    LCK: LCK
    GND: GND
    VIN: VIN
    FLT: FLT
    DEMP: DEMP
    XSMT: XSMT
    FMT: FMT
    A3V3: A3V3
    AGND1: AGND
    ROUT: ROUT
    AGND2: AGND
    LROUT: LROUT
  pin_descriptions:
    SCK: System clock input; configuration unverified.
    BCK: I2S bit clock input.
    DIN: I2S data input.
    LCK: I2S word or channel clock input.
    GND: Digital ground label.
    VIN: Supply input; seller says 5 V, limits unverified.
    FLT: Filter selection control; link setting unverified.
    DEMP: De-emphasis control; link setting unverified.
    XSMT: Mute control; link setting unverified.
    FMT: Audio format control; link setting unverified.
    A3V3: Analogue 3.3 V label; rail direction and limit unverified.
    AGND1: Analogue ground contact; verify continuity.
    ROUT: Right line-level analogue output.
    AGND2: Analogue ground contact; verify continuity.
    LROUT: Left line-level analogue output.
  survey:
  - - DAC
    - PCM5102A
  - - Input
    - I2S
  - - Output
    - Stereo line jack and pads
  - - Geometry
    - Seller dimensions and estimated positions
study_geometry:
  basis: Audio jack rectangular envelope estimated from gallery 5, including approximate projection; dimensions
    and height illustrative, verify actual hardware.
  boxes:
  - - AudioJack
    - charcoal
    - 26.6
    - 10.8
    - 0
    - 6.5
    - 12
    - 5.0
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
| Digital input contacts · SCK BCK DIN LCK GND VIN | unmatched |
| Control and audio contacts · FLT DEMP XSMT FMT A3V3 AGND ROUT AGND LROUT | unmatched |
| Stereo audio jack · LINE OUT | unmatched |
| DAC IC · PCM5102A | unmatched |
| Configuration solder links · High/low defaults unverified | unmatched |
| Loose pin strip · Seller says 15 pins | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
