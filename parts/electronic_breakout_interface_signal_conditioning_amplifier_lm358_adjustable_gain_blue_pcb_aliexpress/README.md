<!-- oomp:readme:start -->
# LM358 adjustable gain module

AI-generated CAD images and instructions. Errors possible.

## Summary

LM358 100x adjustable gain module

Dimensions seller nominal and contact offsets photo-estimated.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/signal_conditioning/amplifier/lm358/adjustable_gain/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012276373029.html)

## Details

[oom.lt/2acadf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_signal_conditioning_amplifier_lm358_adjustable_gain_blue_pcb_aliexpress) · BIP39 **client finger symbol depend** · MD5-6 `2ACADF`

PCB outline · 32.7 × 13.3 mm<br>
[Part folder](./) · `electronic_breakout_interface_signal_conditioning_amplifier_lm358_adjustable_gain_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: signal_conditioning
taxonomy_5: amplifier
taxonomy_6: lm358
taxonomy_7: adjustable_gain
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N097
webpage_aliexpress: https://www.aliexpress.com/item/1005012276373029.html
part_number_aliexpress: '1005012276373029'
sources:
  listing: https://www.aliexpress.com/item/1005012276373029.html
title: LM358 adjustable gain module
description: Conditions a weak analogue signal using an adjustable DC amplifier.
variant: LM358 100x adjustable gain module
identity_evidence: Single LIZAO LM358 board. Gallery 1 shows eight-lead IC, four-pin header beside LED
  and blue screw trimmer opposite. Different from LM386 audio and microphone amplifier layouts.
listing_review:
  checked: '2026-12-29'
  item: '1005012276373029'
  store: WAVGAT authorization Store
  selected_variant: LM358 100x adjustable gain module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 3 and description 2 show a 103 trimmer, seller specifies 10 kΩ and 100× design. Gallery 6
    reverse shows the two through-hole groups without mounting holes.
  conflicts:
  - Specifications give 3.3–12 V versus 5–12 V in the product description. Gain range and usable voltage
    limits untested.
breakout_pcb_width: 32.7
breakout_pcb_height: 13.3
geometry_evidence: Seller description nominal 32.7 x 13.3 mm. Gallery top view suggests first contact
  x about 0.8 mm and y about 3.0 mm, 2.54 mm pitch assumed. Thickness and corner radius illustrative;
  socket height and actual dimensions require measurement.
observed_interface:
  reference: Gallery 1, component face with header at top left to right
  row: VCC IN OUT GND
open_questions:
- Confirm fitted IC suffix, gain network, operating range, pin pitch and offsets, component heights and
  reverse clearance.
study_review:
  checked: '2026-12-29'
  option: LM358 100x adjustable gain module
  evidence: WAVGAT single LIZAO LM358 module. Front gallery with trimmer right shows four-contact row
    at left, GND OUT IN VCC from top to bottom; 103 trimmer and eight-pin IC. Reverse gallery shows no
    separate mounting holes.
thickness_mm: 1.6
corner_radius_mm: 0.2
mounting_holes: []
coordinate_system: Component face, header left, trimmer right. X right and Y down from upper-left in mm.
electronics:
  function: Adjustable-gain weak analogue signal amplifier.
  matching_notes: LM358 per listing, trimmer 103; seller describes 100x design.
  unknowns: Seller cites both 3.3–12 V and 5–12 V; operating limits, gain range and actual component markings
    unverified.
components:
- item: Header contacts
  quantity: 4
  marking: GND OUT IN VCC
  status: unmatched
- item: Operational amplifier
  quantity: 1
  marking: LM358 per listing
  status: unmatched
- item: Adjustable trimmer
  quantity: 1
  marking: '103'
  status: unmatched
- item: Indicator LED
  quantity: 1
  marking: Unverified
  status: unmatched
- item: Passive components
  marking: Values partly visible; verify
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, trimmer right, header left.
  numbering: Header top to bottom.
  row_order: GND OUT IN VCC.
  placement: Contact locations only.
  mounting_note: No separate mounting holes visible.
  model_note: Dimensions seller nominal and contact offsets photo-estimated.
  pinout_note: Verify supply and signal limits before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header contacts
    location_only: true
    location_basis: Gallery top view; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 0.8
    - 3.0
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - GND
    - OUT
    - IN
    - VCC
    label_edge: left
  pin_names:
    GND: GND
    OUT: OUT
    IN: IN
    VCC: VCC
  pin_descriptions:
    GND: Ground return.
    OUT: Amplifier analogue output; voltage limits unverified.
    IN: Amplifier analogue input; input range unverified.
    VCC: Supply input; conflicting seller ranges require verification.
  survey:
  - - Amplifier
    - LM358 per listing
  - - Adjustment
    - 103 trimmer
  - - Contact row
    - Four pins
  - - Geometry
    - Seller nominal and photo offsets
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
| Header contacts · GND OUT IN VCC | unmatched |
| Operational amplifier · LM358 per listing | unmatched |
| Adjustable trimmer · 103 | unmatched |
| Indicator LED · Unverified | unmatched |
| Passive components · Values partly visible; verify | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
