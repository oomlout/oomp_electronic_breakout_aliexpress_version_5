<!-- oomp:readme:start -->
# HC-SR505 mini PIR motion sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/pir/hc_sr505/mini/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012353861330.html)

## Details

[oom.lt/9645da](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress) · BIP39 **north conduct motion fresh** · MD5-6 `9645DA`

PCB outline · 10 × 23 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_pir_hc_sr505_mini_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: pir
taxonomy_6: hc_sr505
taxonomy_7: mini
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N171
webpage_aliexpress: https://www.aliexpress.com/item/1005012353861330.html
part_number_aliexpress: '1005012353861330'
sources:
  listing: https://www.aliexpress.com/item/1005012353861330.html
title: HC-SR505 mini PIR motion sensor
description: Slim passive infrared motion sensor with an end-mounted dome and a right-angle three-pin header.
variant: 1pcs
identity_evidence: Single 1pcs choice and SR505 silk in gallery 2. Long green PCB with an eight-lead package
  and two tan parts between lens and pins distinguishes it from the short AM312 carrier and the adjustable
  blue HC-SR501.
listing_review:
  checked: '2026-12-29'
  item: '1005012353861330'
  store: Suzpng Limited Store
  selected_variant: 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before CAD.
  observations:
  - Gallery 1 and 2 share a picture. Dome at one end, bent pins at the other. D+ and S near the lens are not
    connector legends. No trimmer visible.
  - Description panel 1 states 4.5–20 V, high 3.3 V and low 0 V, retriggerable with nominal 8 s delay ±30%,
    10 mm lens diameter and range within 3 m.
  conflicts:
  - Idle current below 50 µA in text versus below 60 µA in table.
open_questions:
- Confirm header solder centres and pin order from rear, IC code, exact board and lens clearances and delivered
  delay.
breakout_pcb_width: 10
breakout_pcb_height: 23
geometry_evidence: Description 1 explicitly gives PCB dimensions 10 × 23 mm. Lens up, pins down. Seller nominal,
  tolerance unknown. Lens diameter separate. Rapid 78-4110 page 1 embedded 1180 x 952 graphic. Rear crop origin
  (360,715). Measured across short edge y44 to 195. Joints (343,82), (343,120), (343,158), header end x361.
  Approx 3 px reading error. Span 76/151 x 10 gives 5.03 mm and setback 18/151 x 10 gives 1.19 mm. Use 2.54
  nominal. Cropped lens end excluded from scale. Primary image shows centred strip. Assume square corners,
  1.6 mm laminate. Header projects roughly 7 mm from board and axial dome about 10 mm beyond opposite end,
  illustrative only.
observed_interface:
  header: Three bent pins opposite lens, function order unknown.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S9a5bbbbab1ac47ce8db3607aa9ff6bb6q.pdf
  status: 2026-12-31 same link in live item, document unavailable to research tool. No manual data transferred.
study_review:
  checked: '2026-12-31'
  option: 1pcs
  evidence:
  - Suzpng Limited Store, 1pcs. G1 and G2 repeat S42b519a1a7f. SR505, S and D+ silk, eight leads, two tan parts
    and a bent male row. Expanded description panel Scbeb2ffdf76 states 10 x 23 mm PCB and 10 mm lens. Three
    drawing-only contacts.
  - Seller reports retriggerable high output. Standby limit differs between text and table. Do not treat D+
    by detector as connector pin legend.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012353861330.html
  option: 1pcs
  question: Hidden underside header joints and orientation
  sources:
  - url: https://static.rapidonline.com/pdf/78-4110_v1.pdf
    status: matched
    match: Rapid 78-4110 p1. Same narrow green HC-SR505, axial dome, eight leads, two tan capacitors, bent
      strip and S and D+ detector marks. Primary silk prefix differs.
    finding: DC Load Project 3 image is a modified reverse. Top minus and bottom plus with pins right, D+ near
      lower edge. With dome up, project rear once to front. Interface diagram alone does not identify face.
    use: Use physical row and provisional polarity only. Ignore modification and unrelated component values.
  next_check: Verify minus with meter and check pin legend on sample before applying power.
components:
- item: Header
  marking: Right angle three posts
  quantity: 1
  status: unmatched
- item: PIR detector
  marking: Axial dome, S and D+
  quantity: 1
  status: unmatched
- item: Controller
  marking: Eight leads, unreadable code
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: Two tan polarised packages
  quantity: 2
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Slim passive infrared motion sensor with an end-mounted dome and a right-angle three-pin header.
  placement_assumption: Two tan parts up, dome at top facing out along board, bent posts project down.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin candidate.
    Tail and insulator dimensions uncertain. Rear modification excluded.
  unknowns: Verify outer polarity, lens clearance and delivered delay.
  lens:
    diameter_mm: 10
    axis: Along negative Y from top edge, centred approximately x=5 mm. Height and axial setback unknown. Dome
      omitted from rectangular envelopes.
interface:
  kind: mixed
  mask: Green
  orientation: Two tan parts up, dome at top facing out along board, bent posts project down.
  numbering: Local positions in physical order.
  row_order: Left to right with dome above IC. Reverse polarity marks projected through board.
  placement: Two tan parts up, dome at top facing out along board, bent posts project down.
  mounting_note: No distinct fixing holes visible. Keep lens clear.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Verify outer polarity, lens clearance and delivered delay.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header
    location_only: true
    location_basis: Rapid rear comparison. Outer polarities conditional, middle output per interface diagram.
    face: front
    pad1_mm:
    - 2.46
    - 21.81
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND
    - OUT
    - VCC
    label_edge: bottom
  pin_descriptions:
    GND: Likely negative supply, verify
    OUT: Motion signal, active high
    VCC: Likely positive supply, verify
  survey:
  - - Sensor
    - Passive infrared
  - - Output
    - Retriggerable
  - - Delay
    - Seller nominal 8 s
  - - Lens
    - 10 mm diameter
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Controller
    - charcoal
    - 5
    - 8.8
    - 0
    - 5
    - 4
    - 1.6
  - - C1
    - amber
    - 5
    - 14.35
    - 0
    - 4.2
    - 2.65
    - 1.9
  - - C2
    - amber
    - 5
    - 18.1
    - 0
    - 4.2
    - 2.65
    - 1.9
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
| Header · Right angle three posts | unmatched |
| PIR detector · Axial dome, S and D+ | unmatched |
| Controller · Eight leads, unreadable code | unmatched |
| Capacitors · Two tan polarised packages | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
