<!-- oomp:readme:start -->
# TEMT6000 analogue ambient light sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

TEMT6000 single pictured sensor with header

Outline, hole and contact offsets estimated assuming header pitch.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/ambient_light/analog/temt6000/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012756987059.html)

## Details

[oom.lt/cc2a12](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ambient_light_analog_temt6000_purple_pcb_aliexpress) · BIP39 **slow explain retire miss** · MD5-6 `CC2A12`

PCB outline · 7.6 × 13.9 mm<br>
[Part folder](./) · `electronic_breakout_sensor_ambient_light_analog_temt6000_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: ambient_light
taxonomy_5: analog
taxonomy_6: temt6000
taxonomy_7: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N103
webpage_aliexpress: https://www.aliexpress.com/item/1005012756987059.html
part_number_aliexpress: '1005012756987059'
sources:
  listing: https://www.aliexpress.com/item/1005012756987059.html
title: TEMT6000 analogue ambient light sensor
description: Phototransistor breakout with an analogue output for visible-light sensing.
variant: TEMT6000 single pictured sensor with header
identity_evidence: Single option. Title and reverse TEMT6000 legend match a small purple board with transparent
  optical package, R1 and one large hole. Three contacts unlike I²C GY-302.
listing_review:
  checked: '2026-12-29'
  item: '1005012756987059'
  store: HESUI GLOBAL Store
  selected_variant: TEMT6000 single pictured sensor with header
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 1 shows a loose three-pin strip, gallery 2 shows CJMCU reverse and VCC GND OUT. Seller states
    NPN phototransistor and ±60° half sensitivity.
  conflicts: []
observed_interface:
  reference: Gallery 1 face with hole below header, left to right, confirmed by gallery 2 back.
  row: V G S
  signals: VCC, ground, analogue output
open_questions:
- Check board and hole geometry, pin pitch, light path and package height. Verify R1 value, output response
  and voltage limits.
study_review:
  checked: '2026-12-29'
  option: TEMT6000 single pictured sensor with header
  evidence: HESUI GLOBAL single pictured purple TEMT6000 board with loose three-pin strip, one lower hole,
    optical package and R1; front marked V G S, reverse VCC GND OUT.
breakout_pcb_width: 7.6
breakout_pcb_height: 13.9
thickness_mm: 1.6
corner_radius_mm: 0.1
mounting_holes:
- - 0
  - -4.55
hole_diameter_mm: 3.4
coordinate_system: Component face, header top, hole bottom; contacts upper-left origin X right Y down,
  hole centre-origin X right Y up.
geometry_evidence: 'Gallery 1 face estimate using assumed 2.54 mm header pitch: three contact centres
  approximately 43 pixels apart, outline approximately 129 x 235 pixels, giving about 7.6 x 13.9 mm. Hole
  centre approximately x 3.8, y 11.5 mm and bore 3.4 mm. Header first centre approx x 1.2 y 1.5 mm. Image
  and bore edges have unquantified error; thickness and corners illustrative, verify sample.'
electronics:
  function: TEMT6000 phototransistor ambient-light breakout with analogue signal.
  matching_notes: Selected purple CJMCU-style carrier; V G S front and VCC GND OUT reverse.
  unknowns: R1 value, output response, operating voltage and optical package height need verification.
components:
- item: Header contacts
  quantity: 3
  marking: V G S
  status: unmatched
- item: Phototransistor
  quantity: 1
  marking: TEMT6000 per listing
  status: unmatched
- item: Resistor
  quantity: 1
  marking: R1, value unread
  status: unmatched
- item: Loose header strip
  quantity: 1
  marking: Three pins
  status: unmatched
- item: Mounting hole
  quantity: 1
  marking: Lower end
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Component face, header at top, hole below.
  numbering: Header left to right.
  row_order: V G S.
  placement: Location markers only; loose strip omitted.
  mounting_note: Single bore estimated from image.
  model_note: Outline, hole and contact offsets estimated assuming header pitch.
  pinout_note: Verify supply range and output response before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header contacts
    location_only: true
    location_basis: Gallery 1 centres; assumed 2.54 mm pitch.
    face: front
    pad1_mm:
    - 1.2
    - 1.5
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - V
    - G
    - S
    label_edge: top
  pin_names:
    V: V
    G: G
    S: S
  pin_descriptions:
    V: Supply input; permitted voltage unverified.
    G: Ground return.
    S: Analogue phototransistor output; response and range unverified.
  survey:
  - - Sensor
    - TEMT6000 per listing
  - - Output
    - Analogue
  - - Mounting
    - One hole
  - - Geometry
    - Photo estimate using header pitch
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
| Header contacts · V G S | unmatched |
| Phototransistor · TEMT6000 per listing | unmatched |
| Resistor · R1, value unread | unmatched |
| Loose header strip · Three pins | unmatched |
| Mounting hole · Lower end | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
