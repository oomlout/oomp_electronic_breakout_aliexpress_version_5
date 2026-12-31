<!-- oomp:readme:start -->
# Piezoelectric vibration sensor with wired disc

AI-generated CAD images and instructions. Errors possible.

## Summary

5V AD/DO piezoelectric sensor and wired disc

Mounting and contact positions estimated; confirm disc clearance separately.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/vibration/piezoelectric/analog_digital/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012560966923.html)

## Details

[oom.lt/3a0e20](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_vibration_piezoelectric_analog_digital_blue_pcb_aliexpress) · BIP39 **deliver illegal actress glow** · MD5-6 `3A0E20`

PCB outline · 21 × 20 mm<br>
[Part folder](./) · `electronic_breakout_sensor_vibration_piezoelectric_analog_digital_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: vibration
taxonomy_5: piezoelectric
taxonomy_6: analog_digital
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N101
webpage_aliexpress: https://www.aliexpress.com/item/1005012560966923.html
part_number_aliexpress: '1005012560966923'
sources:
  listing: https://www.aliexpress.com/item/1005012560966923.html
title: Piezoelectric vibration sensor with wired disc
description: Adjustable vibration detector with analogue and digital outputs and a separate wired piezoelectric
  element.
variant: 5V AD/DO piezoelectric sensor and wired disc
identity_evidence: Only pictured set. Gallery 1 shows blue four-hole carrier, sensitivity trimmer, four-pin
  header and wired round piezo element. Distinct from spring-based SW-420.
listing_review:
  checked: '2026-12-29'
  item: '1005012560966923'
  store: MAJOR Store
  selected_variant: 5V AD/DO piezoelectric sensor and wired disc
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Description 1 shows red wire to + and black to − opposite the header, eight-lead IC, indicator and
    trimmer. Seller describes 5 V, rising analogue voltage with vibration and active-high digital signal.
  conflicts:
  - Description text gives 20.5 × 20.5 mm versus 21 × 20 mm image. Output drive claim unverified.
breakout_pcb_width: 21
breakout_pcb_height: 20
geometry_evidence: Seller diagram gives 21 x 20 mm; description text says 20.5 x 20.5 mm, keep dimensioned
  diagram as more specific. Approximate front image yields hole centres x 1.9 and 19.0 mm, y 1.7 and 18.3
  mm; bores about 2 mm. Header x 19 mm y 6.2 mm and piezo contacts x 1.9 mm y 8.8 mm; pitches assumed
  2.54 mm. Thickness and corners illustrative, verify sample.
observed_interface:
  reference: Description 1 top to bottom, header right. Reverse confirms supply and return.
  row: G V AO DO
  signals: Ground, supply, analogue amplitude, digital threshold output.
open_questions:
- Resolve board outline and mounting centres, pitch, disc size and cable clearances. Identify IC and check
  output levels and polarity.
study_review:
  checked: '2026-12-29'
  option: 5V AD/DO piezoelectric sensor and wired disc
  evidence: MAJOR Store single pictured kit; enlarged dimensioned image shows blue carrier, four corner
    holes, 4-pin header, wired piezo disc, trimmer and two marked solder contacts.
thickness_mm: 1.6
corner_radius_mm: 0.8
mounting_holes:
- - -8.6
  - 8.3
- - 8.5
  - 8.3
- - -8.6
  - -8.3
- - 8.5
  - -8.3
hole_diameter_mm: 2.0
coordinate_system: Component face, header right, piezo wires left; contact positions upper-left origin
  X right Y down, holes centre-origin X right Y up.
electronics:
  function: Wired piezo vibration detector with analogue and adjustable-threshold digital outputs.
  matching_notes: Seller describes 5 V supply and active-high digital output, not independently tested.
  unknowns: Disc diameter and wiring length, comparator marking, output levels, gain, pitch and bore tolerances.
components:
- item: Output header contacts
  quantity: 4
  marking: G V AO DO
  status: unmatched
- item: Piezo solder contacts
  quantity: 2
  marking: Minus top, plus bottom
  status: unmatched
- item: Wired piezo disc
  quantity: 1
  marking: Red and black leads
  status: unmatched
- item: Comparator IC
  quantity: 1
  marking: Eight-lead, unread
  status: unmatched
- item: Sensitivity trimmer
  quantity: 1
  marking: Unverified
  status: unmatched
- item: Mounting holes
  quantity: 4
  marking: Corner bores
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, four-pin header right; disc wires left.
  numbering: Each row top to bottom.
  row_order: G V AO DO; piezo negative then positive.
  placement: Locations only; external disc and wire excluded.
  mounting_note: Four corner holes estimated from seller diagram.
  model_note: Mounting and contact positions estimated; confirm disc clearance separately.
  pinout_note: Seller states digital signal active high; verify with sample.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Output header contacts
    location_only: true
    location_basis: Gallery dimensioned front view; 2.54 mm pitch assumed, verify.
    face: front
    pad1_mm:
    - 19.0
    - 6.2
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
    - G
    - V
    - AO
    - DO
    label_edge: right
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Piezo solder contacts
    location_only: true
    location_basis: Gallery dimensioned front view; 2.54 mm pitch assumed, verify.
    face: front
    pad1_mm:
    - 1.9
    - 8.8
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - PNEG
    - PPOS
    label_edge: left
  pin_names:
    G: G
    V: V
    AO: AO
    DO: DO
    PNEG: −
    PPOS: +
  pin_descriptions:
    G: Ground return.
    V: Supply input; seller says 5 V.
    AO: Analogue vibration signal; range unverified.
    DO: Threshold output; polarity and loading unverified.
    PNEG: Piezo disc solder contact labelled minus, black lead.
    PPOS: Piezo disc solder contact labelled plus, red lead.
  survey:
  - - Sensor
    - External wired piezo disc
  - - Outputs
    - Analogue and digital
  - - Holes
    - Four corners
  - - Geometry
    - Seller nominal and photo estimate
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
| Output header contacts · G V AO DO | unmatched |
| Piezo solder contacts · Minus top, plus bottom | unmatched |
| Wired piezo disc · Red and black leads | unmatched |
| Comparator IC · Eight-lead, unread | unmatched |
| Sensitivity trimmer · Unverified | unmatched |
| Mounting holes · Corner bores | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
