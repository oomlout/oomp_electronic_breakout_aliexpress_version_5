<!-- oomp:readme:start -->
# KY-040 rotary encoder module

AI-generated CAD images and instructions. Errors possible.

## Summary

One black KY-040 encoder module with knob cap

Encoder housing and shaft are estimated clearance shapes; separate knob and encoder terminals omitted. Header footprint is pads-only with illustrative bent tails.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/rotary_encoder/ky_040/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008796691020.html)

## Details

[oom.lt/8dfcaf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress) · BIP39 **mistake tornado upper else** · MD5-6 `8DFCAF`

PCB outline · 18.4 × 21 mm<br>
[Part folder](./) · `electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: rotary_encoder
taxonomy_5: ky_040
taxonomy_6: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 15
webpage_aliexpress: https://www.aliexpress.com/item/1005008796691020.html
part_number_aliexpress: '1005008796691020'
sources:
  listing: https://www.aliexpress.com/item/1005008796691020.html
title: KY-040 rotary encoder module
description: Rotary encoder module with push switch, five-pin header and separate knob cap.
variant: One black KY-040 encoder module with knob cap
identity_evidence: Selected 1 PCS photograph shows a black PCB with rotary shaft, separate black knob, two mounting
  holes and a five-pin header marked CLK DT SW + GND.
listing_review:
  checked: '2026-12-22'
  item: '1005008796691020'
  store: Monkey Electronic Kit Store
  selected_variant: 'Color: 1 PCS'
  source: Exact AliExpress listing in visible in-app browser; selected option, gallery, specifications and expanded
    description images.
  observations:
  - Selected option shows one black board with rotary encoder and separate knob cap. The gallery shows two mounting
    holes and a five-pin header.
  - Gallery photograph labels the header CLK, DT, SW, + and GND; the push-switch contact wiring and encoder phase
    behaviour are not tested.
  - Seller title identifies KY-040 and advertises a 5 V rotary switch module; no reliable PCB or shaft dimensions
    are supplied.
  conflicts: []
open_questions:
- Measure PCB outline, hole centres, shaft height and panel offset on the selected unit.
- Verify the encoder phase pinout and push-switch connections and check the supplied knob fits the shaft.
breakout_pcb_width: 18.4
breakout_pcb_height: 21
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.7
mounting_holes:
- - -6.6
  - 7.4
- - -6.6
  - -6.3
coordinate_system: Encoder face up, five-pin row along bottom, left pair of mounting holes. Bore coordinates from
  centre with +Y up; connector and solids from upper left with +Y down, mm.
geometry_evidence:
  note: No board, bore or shaft measurements supplied in the selected listing. Estimates are based on assumed header
    pitch.
  estimate: 'Gallery 1 near-normal front: board spans x approximately 213 to 394 and y 184 to 391 pixels. Five header
    centres span approximately 100 px; assuming four 2.54 mm intervals gives 10.16/100 = 0.1016 mm/px. Outline estimates
    181 by 207 px, or about 18.4 by 21 mm. Hole centres near (239,214) and (239,349) give approximately [2.6,3.1]
    and [2.6,16.8] mm from upper left; visible openings roughly 27 px suggest 2.7 mm diameter. Header at about x
    6.5 through 16.66 mm, y 18.4 mm. Optical perspective and uncertain pixel positions limit accuracy.'
  limits: Dimensions, assumed 2.54 mm pitch, 1.6 mm thickness, square corners, hole diameter and shaft and knob
    geometry require physical verification.
study_review:
  checked: '2026-12-23'
  option: 'Color: 1 PCS'
  evidence:
  - Gallery 1 shows the shaft and component face with two holes at the left and a five-pin row at the bottom; with
    that orientation the visible legends read GND + SW DT CLK from left to right.
  - Gallery 2 shows the black knob fitted; gallery 3 and the selected option show the knob separate and a flat-sided
    shaft. Remaining gallery images show multiple packs. The rear face is not shown clearly.
  - Seller title calls the module KY-040 and advertises 5 V. Push-switch continuity, phase direction, fitted knob
    and electrical limits are unverified.
  uncertainty: Verify the PCB and hole geometry, header pitch and actual pad 1, bent pin projection, shaft height,
    encoder centre, knob fit and switch contacts. The rear illustration is generated and is not evidence.
electronics:
  function: Rotary encoder and push switch with five external connections.
  placement_assumption: Component face up, holes left, header at bottom; legends GND + SW DT CLK left to right.
  matching_notes: Local 2.54 mm five-pin straight footprint is a pitch candidate only and is pads-only because the
    photo shows bent projecting tails. The encoder and separate knob have no confirmed OOMP match; clearance envelopes
    are not matched components.
  unknowns: Measure bore positions, shaft and housing, header orientation and pitch; verify phase behaviour and
    switch connections.
components:
- item: Five-pin header
  quantity: 1
  marking: GND + SW DT CLK
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_5_pin
- item: Rotary encoder and switch
  quantity: 1
  marking: shaft with flat side
  status: unmatched
- item: Knob cap
  quantity: 1
  marking: black
  status: unmatched
- item: Chip passives
  marking: reverse unseen
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Encoder face up, mounting holes left, five-pin row at bottom.
  numbering: Board positions left to right; local pad 1 assigned to GND, actual pad shape unverified.
  row_order: GND + SW DT CLK left to right.
  placement: Candidate 2.54 mm pitch with photo-estimated row position. Header tail geometry is illustrative.
  model_note: Encoder housing and shaft are estimated clearance shapes; separate knob and encoder terminals omitted.
    Header footprint is pads-only with illustrative bent tails.
  pinout_note: Component-side order GND + SW DT CLK. Check pad 1, shaft clearances and switch wiring on a physical
    board.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_5_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 6.5
    - 18.4
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - GND
    - VCC
    - SW
    - DT
    - CLK
    pads_only: true
  pin_names:
    VCC: +
  pin_descriptions:
    GND: Ground connection per visible legend.
    VCC: Supply connection marked plus; voltage unverified.
    SW: Push-switch output; contact wiring unverified.
    DT: Encoder phase output; phase behaviour unverified.
    CLK: Encoder phase output; phase behaviour unverified.
  survey:
  - - Header
    - GND + SW DT CLK left to right
  - - Mounting
    - Two photo-estimated holes on left
  - - Outline
    - Estimated from assumed header pitch
  - - Shaft
    - Knob separate; verify fit and height
study_geometry:
  basis: Encoder housing, shaft and bent header bodies are estimated from photos; knob cap, solder joints, terminals
    and reverse components omitted. Sizes are not physical measurements.
  boxes:
  - - Encoder
    - silver
    - 10.9
    - 6.5
    - 0
    - 11
    - 11
    - 6
  - - HeaderBody
    - charcoal
    - 11.58
    - 18.4
    - 0
    - 12.7
    - 2.54
    - 2.54
  - - Pin1
    - silver
    - 6.5
    - 22.5
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin2
    - silver
    - 9.04
    - 22.5
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin3
    - silver
    - 11.58
    - 22.5
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin4
    - silver
    - 14.12
    - 22.5
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin5
    - silver
    - 16.66
    - 22.5
    - 1.1
    - 0.64
    - 7
    - 0.64
  cylinders:
  - - Shaft
    - silver
    - 10.9
    - 6.5
    - 6
    - 3
    - 14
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
| [Five-pin header · GND + SW DT CLK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) (J1) | Candidate — unverified |
| Rotary encoder and switch · shaft with flat side | unmatched |
| Knob cap · black | unmatched |
| Chip passives · reverse unseen | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
