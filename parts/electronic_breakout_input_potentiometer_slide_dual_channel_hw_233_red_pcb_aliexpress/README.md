<!-- oomp:readme:start -->
# HW-233 dual slide potentiometer

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs

Track and yellow slider cap are illustrative; cap shown at one approximate position, full travel unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/potentiometer/slide/dual_channel/hw_233/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013400534460.html)

## Details

[oom.lt/511f92](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_potentiometer_slide_dual_channel_hw_233_red_pcb_aliexpress) · BIP39 **extra wish muscle strong** · MD5-6 `511F92`

PCB outline · 91 × 21 mm<br>
[Part folder](./) · `electronic_breakout_input_potentiometer_slide_dual_channel_hw_233_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: potentiometer
taxonomy_5: slide
taxonomy_6: dual_channel
taxonomy_7: hw_233
taxonomy_8: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N141
webpage_aliexpress: https://www.aliexpress.com/item/1005013400534460.html
part_number_aliexpress: '1005013400534460'
sources:
  listing: https://www.aliexpress.com/item/1005013400534460.html
title: HW-233 dual slide potentiometer
description: Two analogue outputs follow a single yellow-capped sliding control.
variant: 1pcs
identity_evidence: 1pcs selected. Gallery 2 Slide Pot and HW-233, two groups of three pins and four corner
  holes. Distinct from rotary RV09.
listing_review:
  checked: '2026-12-29'
  item: '1005013400534460'
  store: Shop1104111898 Store
  selected_variant: 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 4 shows yellow cap with black index and angled headers. Seller specifies dual 10 kΩ, ±5%,
    linear and 3.3–5 V.
  conflicts:
  - Linear motion visible, electrical taper and independence of the two outputs not measured.
breakout_pcb_width: 91
breakout_pcb_height: 21
geometry_evidence:
  basis: Seller gallery states 91 x 21 mm. From dimensioned view hole centres about x 2.4/88.6 and y 2.1/18.9
    mm; 3 mm bore estimated. Header first contacts x 9.2 and 20.2 y 18.1 mm with 2.54 mm assumed pitch.
    Track and slider dimensions and heights estimated.
  uncertainty: Measure hole bores, header and slider travel before fit-critical use.
observed_interface:
  reference: Gallery 2 front, pins below, left to right
  left: GND VCC OTB
  right: GND VCC OTA
open_questions:
- Verify resistance versus travel, shared power nets and output direction. Check stroke, height, cap sweep,
  mounting holes and header positions.
study_review:
  checked: '2026-12-30'
  option: 1pcs
  evidence: 1pcs selected. Dimensioned gallery 2 shows 91 x 21 mm red HW-233 board with four corner holes
    and two three-pin groups. Gallery 4 shows right-angle pins and yellow slider cap.
thickness_mm: 1.6
corner_radius_mm: 1.5
mounting_holes:
- - -43.1
  - 8.4
- - 43.1
  - 8.4
- - -43.1
  - -8.4
- - 43.1
  - -8.4
hole_diameter_mm: 3.0
coordinate_system: Component face, track horizontal and pins below. Contact coordinates X right Y down
  from upper-left; holes X right Y up from centre.
electronics:
  function: Two slider-controlled potentiometer outputs on one mechanical travel.
  seller_claims: Two 10 kΩ linear elements; electrical taper and independence not measured.
  unknowns: Shared power continuity, travel, output direction and limits require confirmation.
components:
- item: Left contacts
  quantity: 3
  marking: GND VCC OTB
  status: unmatched
- item: Right contacts
  quantity: 3
  marking: GND VCC OTA
  status: unmatched
- item: Slide potentiometer
  quantity: 1
  marking: HW-233; dual 10 kΩ per seller
  status: unmatched
- item: Slider cap
  quantity: 1
  marking: Yellow
  status: unmatched
- item: Mounting holes
  quantity: 4
  marking: Corners
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component face with track horizontal and header pins below.
  numbering: Each header left to right.
  row_order: GND VCC OTB; GND VCC OTA.
  placement: Estimated contact centres only; right-angle pins omitted.
  mounting_note: Four corner bores estimated.
  model_note: Track and yellow slider cap are illustrative; cap shown at one approximate position, full
    travel unverified.
  pinout_note: Verify output direction and shared supply nets.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Left contacts
    location_only: true
    location_basis: Seller dimensioned photo estimate; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 9.2
    - 18.1
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND1
    - VCC1
    - OTB
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Right contacts
    location_only: true
    location_basis: Seller dimensioned photo estimate; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 20.2
    - 18.1
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND2
    - VCC2
    - OTA
    label_edge: bottom
  pin_names:
    GND1: GND
    VCC1: VCC
    OTB: OTB
    GND2: GND
    VCC2: VCC
    OTA: OTA
  pin_descriptions:
    GND1: First channel ground marking; continuity unverified.
    VCC1: First channel supply marking; limits unverified.
    OTB: Channel B analogue slider output; direction unverified.
    GND2: Second channel ground marking; continuity unverified.
    VCC2: Second channel supply marking; limits unverified.
    OTA: Channel A analogue slider output; direction unverified.
  survey:
  - - Control
    - Dual-output slide potentiometer
  - - Resistance
    - 10 kΩ seller claim
  - - Mounting
    - Four corner bores
  - - Geometry
    - Seller outline; contact locations estimated
study_geometry:
  basis: Track and cap envelopes from photograph; cap position, actual height and travel illustrative.
  boxes:
  - - Track
    - charcoal
    - 46
    - 7
    - 0
    - 77
    - 8
    - 4
  - - SliderCap
    - yellow
    - 76
    - 7
    - 4
    - 14
    - 9
    - 7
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
| Left contacts · GND VCC OTB | unmatched |
| Right contacts · GND VCC OTA | unmatched |
| Slide potentiometer · HW-233; dual 10 kΩ per seller | unmatched |
| Slider cap · Yellow | unmatched |
| Mounting holes · Corners | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
