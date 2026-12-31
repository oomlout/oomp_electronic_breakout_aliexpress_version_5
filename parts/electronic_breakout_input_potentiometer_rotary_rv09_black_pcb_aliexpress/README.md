<!-- oomp:readme:start -->
# RV09 rotary potentiometer module

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs module

Shaft and potentiometer body envelopes illustrative.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/potentiometer/rotary/rv09/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005011897805317.html)

## Details

[oom.lt/7f3500](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_potentiometer_rotary_rv09_black_pcb_aliexpress) · BIP39 **left pool damage prize** · MD5-6 `7F3500`

PCB outline · 23.9 × 21.3 mm<br>
[Part folder](./) · `electronic_breakout_input_potentiometer_rotary_rv09_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: potentiometer
taxonomy_5: rotary
taxonomy_6: rv09
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N116
webpage_aliexpress: https://www.aliexpress.com/item/1005011897805317.html
part_number_aliexpress: '1005011897805317'
sources:
  listing: https://www.aliexpress.com/item/1005011897805317.html
title: RV09 rotary potentiometer module
description: Three-pin analogue control with a slotted knurled shaft.
variant: 1pcs module
identity_evidence: 1pcs module selected. Gallery 4 shows Rotation Sensor, three resistor terminals and
  GND VCC OUT. Distinct from quadrature encoder boards.
listing_review:
  checked: '2026-12-29'
  item: '1005011897805317'
  store: Shop1105387042 Store
  selected_variant: 1pcs module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 2 shows two mounting holes flanking the angled header, two retaining tabs and one chip capacitor.
    Seller lists 100 kΩ, 270 degrees, 3.3 V or 5 V and output between zero and VCC.
  conflicts:
  - Title and model also use encoder. Analogue description and single output support a potentiometer.
    Text size 26 × 20 mm conflicts with dimension arrows.
breakout_pcb_width: 23.9
breakout_pcb_height: 21.3
geometry_evidence: Dimensioned seller photo gives PCB 23.9 x 21.3 mm; text rounds to 26 x 20 mm. Use drawing,
  with 2.54 mm header pitch assumed. Hole centres estimated x 2.55, y 2.65 and 18.65 mm, bores about 3.2
  mm. Header x 2.5 y 8.1 mm; shaft axis about x 14.5 y 10.65 mm. Thickness, radii and heights illustrative,
  verify on sample.
observed_interface:
  reference: Gallery 2 top to bottom with header left
  row: GND VCC OUT
open_questions:
- Confirm actual board size, hole diameters, pitch and centres, shaft axis and height, taper, resistance
  and rotation direction.
study_review:
  checked: '2026-12-29'
  option: 1pcs module
  evidence: Shop1105387042 1pcs module selected. Dimensioned front photo shows 23.9 x 21.3 mm black Rotation
    Sensor board, three-pin header labelled GND VCC OUT, two mounting holes and shaft potentiometer.
thickness_mm: 1.6
corner_radius_mm: 0.8
mounting_holes:
- - -9.4
  - 8.0
- - -9.4
  - -8.0
hole_diameter_mm: 3.2
coordinate_system: Component face, header left, shaft right; contacts upper-left origin X right Y down,
  holes centre-origin X right Y up.
electronics:
  function: Rotary analogue potentiometer module.
  matching_notes: Seller uses encoder terminology, but single OUT and analogue description support potentiometer;
    seller claims 100 kOhm and 270 degrees.
  unknowns: Resistance, taper, direction, shaft height and full electrical limits require confirmation.
components:
- item: Header contacts
  quantity: 3
  marking: GND VCC OUT
  status: unmatched
- item: Rotary potentiometer
  quantity: 1
  marking: RV09 per seller; resistance unverified
  status: unmatched
- item: Capacitor
  quantity: 1
  marking: Value unread
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Either side of header
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face, header left, shaft right.
  numbering: Header top to bottom.
  row_order: GND VCC OUT.
  placement: Contact locations only.
  mounting_note: Two hole positions and diameters estimated from dimensioned view.
  model_note: Shaft and potentiometer body envelopes illustrative.
  pinout_note: Verify resistance and direction on actual board.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header contacts
    location_only: true
    location_basis: Gallery photo estimate; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 2.5
    - 8.1
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND
    - VCC
    - OUT
    label_edge: left
  pin_names:
    GND: GND
    VCC: VCC
    OUT: OUT
  pin_descriptions:
    GND: Ground end of potentiometer per label.
    VCC: Supply end per label; operating range unverified.
    OUT: Potentiometer wiper analogue output; rotation direction unverified.
  survey:
  - - Control
    - Rotary potentiometer
  - - Resistance
    - 100 kOhm seller claim
  - - Holes
    - Two beside header
  - - Geometry
    - Seller size and photo estimates
study_geometry:
  basis: Body and shaft envelopes estimated from listing; height and exact shaft shape illustrative, measure
    sample.
  boxes:
  - - Potentiometer
    - silver
    - 14.5
    - 10.65
    - 0
    - 9
    - 9
    - 5
  cylinders:
  - - Shaft
    - graphite
    - 14.5
    - 10.65
    - 5
    - 3
    - 12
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
| Header contacts · GND VCC OUT | unmatched |
| Rotary potentiometer · RV09 per seller; resistance unverified | unmatched |
| Capacitor · Value unread | unmatched |
| Mounting holes · Either side of header | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
