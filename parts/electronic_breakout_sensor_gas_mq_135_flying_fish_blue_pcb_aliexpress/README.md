<!-- oomp:readme:start -->
# MQ-135 Flying-Fish sensor module

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS

Sensor can and holes not modelled. Header geometry estimated.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/gas/mq_135/flying_fish/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012968399645.html)

## Details

[oom.lt/e53d1f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_gas_mq_135_flying_fish_blue_pcb_aliexpress) · BIP39 **topple trophy victory dad** · MD5-6 `E53D1F`

PCB outline · 20 × 32 mm<br>
[Part folder](./) · `electronic_breakout_sensor_gas_mq_135_flying_fish_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: gas
taxonomy_5: mq_135
taxonomy_6: flying_fish
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N064
webpage_aliexpress: https://www.aliexpress.com/item/1005012968399645.html
part_number_aliexpress: '1005012968399645'
sources:
  listing: https://www.aliexpress.com/item/1005012968399645.html
title: MQ-135 Flying-Fish sensor module
description: Blue gas sensor carrier with an MQ-135 can, four contacts, adjustable threshold and LM393
  comparator.
variant: 1PCS
identity_evidence: 1PCS. Gallery 4 zoom reads MQ-135 and Flying-Fish. Although similar to the MQ-2 carrier,
  the populated sensor is different. Gallery 3 reverse shows FC-22 SBX and LM393.
listing_review:
  checked: '2026-12-29'
  item: '1005012968399645'
  store: Shop1105788090 Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 4 labels 8 g. Gallery 3 shows four corner holes, trimmer, power and DO indicators. Gallery
    5 depicts alternative sensor packages and a generic sensing circuit.
  conflicts:
  - Do not apply generic can drawings to the carrier or assume calibration, selectivity or alarm performance
    from seller text.
breakout_pcb_width: 20
breakout_pcb_height: 32
geometry_evidence: Selected photo, gallery 4 and panel 1. Header on short bottom edge, pins excluded.
  No tolerance. Thickness, square corners, row position and 2.54 mm pitch are provisional estimates. Four
  mounting holes visible but centres and bores are unmeasured.
observed_interface:
  reference: Gallery 3 reverse facing viewer with pins pointing down. Check obscured characters against
    sample.
  left_to_right: AO DO GND VCC
open_questions:
- Verify the reverse matches the selected revision, can envelope, contact pitch and net order, bore sizes
  and centres, heater circuit and thresholds.
study_review:
  checked: '2026-12-29'
  option: 1PCS
  evidence: Live Shop1105788090 1PCS listing shows blue Flying-Fish carrier with MQ-135 can, four corner
    holes and four header pins. Gallery 3 shows FC-22 SBX reverse.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Sensor component side, header bottom; X right and Y down.
electronics:
  function: MQ-135 gas-sensitive element with analog output and adjustable comparator threshold.
  matching_notes: Seller selected MQ-135 and reverse shows LM393.
  unknowns: Supply and heater limits, calibration, sensitivity and threshold unverified.
components:
- item: Host contacts
  quantity: 4
  marking: AO DO GND VCC on reverse
  status: unmatched
- item: Gas sensor
  quantity: 1
  marking: MQ-135
  status: unmatched
- item: Comparator
  quantity: 1
  marking: LM393 per reverse
  status: unmatched
- item: Trimmer
  quantity: 1
  marking: Unverified
  status: unmatched
- item: Status LEDs
  quantity: 2
  marking: Power and DO
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Sensor side up, header bottom.
  numbering: Header left to right as mirrored from reverse view; verify on physical unit.
  row_order: Four-pin header.
  placement: Estimated location markers.
  mounting_note: Four corner holes visible, diameters and centres unverified and omitted.
  model_note: Sensor can and holes not modelled. Header geometry estimated.
  pinout_note: Order inferred by mirroring rear-view labels, confirm actual silk and supply voltage before
    connection.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Host contacts
    location_only: true
    location_basis: Estimated from seller image, assumed 2.54 mm pitch.
    face: front
    pad1_mm:
    - 6.19
    - 30
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VCC
    - GND
    - DO
    - AO
    label_edge: bottom
  pin_names:
    VCC: VCC
    GND: GND
    DO: DO
    AO: AO
  pin_descriptions:
    VCC: Supply input; check rated voltage.
    GND: Common ground.
    DO: Comparator digital output; level and polarity unverified.
    AO: Analog sensor output; range unverified.
  survey:
  - - Sensor
    - MQ-135
  - - Comparator
    - LM393
  - - Output
    - Analog and digital
  - - Calibration
    - Unverified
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
| Host contacts · AO DO GND VCC on reverse | unmatched |
| Gas sensor · MQ-135 | unmatched |
| Comparator · LM393 per reverse | unmatched |
| Trimmer · Unverified | unmatched |
| Status LEDs · Power and DO | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
