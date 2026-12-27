<!-- oomp:readme:start -->
# HC-SR04 ultrasonic ranging module

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs Module, blue PCB, 2022 HC-SR04 style

Bent header represented by clearance solids and four candidate through pads. No circuit or operating range verified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/distance/ultrasonic/hc_sr04/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007252904201.html)

## Details

[oom.lt/4f81dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress) · BIP39 **exhibit auction knife spare** · MD5-6 `4F81DD`

PCB outline · 45 × 20 mm<br>
[Part folder](./) · `electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: distance
taxonomy_5: ultrasonic
taxonomy_6: hc_sr04
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 2
webpage_aliexpress: https://www.aliexpress.com/item/1005007252904201.html
part_number_aliexpress: '1005007252904201'
sources:
  listing: https://www.aliexpress.com/item/1005007252904201.html
title: HC-SR04 ultrasonic ranging module
description: Four-pin ultrasonic distance sensor module with trigger and echo signals
  and two transducers.
variant: 1pcs Module, blue PCB, 2022 HC-SR04 style
identity_evidence: The selected 1PCS image shows two cylindrical transducers and a
  four-pin header on a blue PCB marked HC-SR04; the gallery identifies an HC-SR04
  2022 revision.
listing_review:
  checked: '2026-12-22'
  item: '1005007252904201'
  store: CAG 222 Store
  selected_variant: 'Color: 1pcs Module'
  source: Exact AliExpress item, visible in-app browser, selected option, gallery,
    specifications and seller description.
  observations:
  - The selected image shows the HC-SR04 marking, two transducers and a four-pin header
    on a blue PCB.
  - The overview gallery labels the product HC-SR04P and 3-5.5V; another gallery image
    labels it HC-SR04 2022 and depicts the two faces.
  - Seller specifications and description state module size 45 x 20 x 15 mm; this
    is not confirmed to be the bare PCB size.
  - The seller description identifies trigger and echo and claims a 5 V working voltage.
  conflicts:
  - The title and gallery claim 3-5.5 V while the description specifies 5 V; confirm
    the actual revision and voltage range.
open_questions:
- Confirm the PCB outline, mounting-hole positions and pin order on the selected revision.
- Verify the operating voltage and 3.3 V logic compatibility from the actual board.
study_review:
  checked: '2026-12-22'
  option: 1pcs Module
  evidence:
    - Selected zoom and gallery pack views show two cans, a bent four-way row and a blue HC-SR04 board. Quantity pictures repeat the same view.
    - Gallery 2 advertises HC-SR04P. Gallery 3 shows HC-SR04, T on the left, R on the right and VCC, Trig, Echo, Gnd in the front view. Smaller alternate legends are indistinct.
    - Gallery 3 rear shows RCWL-9610 design, 2022, U1, J1, M1, M2 and GPIO, IIC, UART, 1-WIRE. Do not infer a fitted controller code or strap state.
    - Four corner openings appear on both faces. Gallery 4 shows an oblique laptop view. The pack count does not change the board inventory.
    - Expanded description lists a 10 us trigger, echo pulse and 45 × 20 × 15 mm module. Specifications agree on size, but quote up to 450 cm versus 400 cm in the description.
  uncertainty: Photo graphic also says 2.8–5.5 V. Confirm the delivered revision and logic levels separately.
breakout_pcb_width: 45
breakout_pcb_height: 20
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2
mounting_holes: [[-21, 8.5], [21, 8.5], [-21, -8.5], [21, -8.5]]
coordinate_system: Transducers facing viewer, T left and J1 down. Hole pairs are centre-origin mm with +Y up. Connector positions are mm from upper left with +Y down.
geometry_evidence: >-
  Provisional only. Use the first two seller module dimensions as the outline. Gallery 3 front crop spans about 210 × 100 px.
  Corner offsets of 7 px each way give 7 × 45/210 and 7 × 20/100 mm, rounded to 1.5 mm. Openings near 9 px suggest about 2 mm.
  J1 is centred about 7 px above the lower edge. A roughly 35 px three-pitch span supports a 2.54 mm candidate.
  Can centres are near 40 and 170 px from left, diameters about 80 px. Thickness, square corners, depth, bent pins and U1 body are study assumptions.
  No measured dimensions, material, fit tolerance or verified keepout is available.
electronics:
  function: Ultrasonic pulse ranging with separate trigger and echo.
  placement_assumption: Assumed GPIO mode. Pin positions follow the transducer face.
  matching_notes: The local 1x04 straight part supplies only a candidate pad pattern. The photograph shows a bent header. No verified local transducer or controller match.
  unknowns: Confirm can centres, header bend, controller marking, mode straps and logic thresholds.
components:
  - {item: Header J1, quantity: 1, marking: Four contacts with bent tails, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
  - {item: Ultrasonic transmitter, quantity: 1, marking: T, status: unmatched}
  - {item: Ultrasonic receiver, quantity: 1, marking: R, status: unmatched}
  - {item: Rear controller, quantity: 1, marking: U1 body code unreadable, status: unmatched}
  - {item: Configuration links, marking: M1 and M2 mode key, status: unmatched}
  - {item: Rear passives, marking: R and C references with unresolved values, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Transducers facing you, T at left and header below.
  numbering: Left to right on the transducer face.
  row_order: J1 from VCC to GND.
  placement: Centred on the lower edge, 1.5 mm provisional inset.
  model_note: Bent header represented by clearance solids and four candidate through pads. No circuit or operating range verified.
  pinout_note: GPIO names from the 2022 gallery. Check mode links, pin order and signal levels on the supplied unit.
  connectors:
    - {ref: J1, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [18.69, 18.5], pads: [1, 2, 3, 4], signals: [VCC, Trig, Echo, GND], pads_only: true}
  pin_descriptions:
    VCC: Module supply input. Confirm revision.
    Trig: Pulse input to start a distance reading.
    Echo: Pulse duration output for the return time.
    GND: Supply return and signal reference.
  survey:
    - [Transducers, T on left and R on right]
    - [Header, Four bent contacts below the board]
    - [Revision, Check the fitted mode and logic levels]
    - [Fit, Confirm bore centres and can height]
study_geometry:
  basis: Clearance envelopes only. Heights assume a 15 mm module depth including PCB and rear device.
  cylinders:
    - [Transmitter, silver, 8.9, 10, 0, 8, 11.5]
    - [Receiver, silver, 36.1, 10, 0, 8, 11.5]
    - [TxFace, charcoal, 8.9, 10, 11.5, 7.2, 0.1]
    - [RxFace, charcoal, 36.1, 10, 11.5, 7.2, 0.1]
  boxes:
    - [U1, charcoal, 22.5, 9, -3.2, 10, 5, 1.6]
    - [Insulator, charcoal, 22.5, 19.3, -4.1, 10.16, 2.54, 2.5]
    - [VccTail, silver, 18.69, 23.5, -3.2, 0.64, 6, 0.64]
    - [TrigTail, silver, 21.23, 23.5, -3.2, 0.64, 6, 0.64]
    - [EchoTail, silver, 23.77, 23.5, -3.2, 0.64, 6, 0.64]
    - [GroundTail, silver, 26.31, 23.5, -3.2, 0.64, 6, 0.64]
board_revision: null
measurements: null
component_review: null
connections: null
continuity_review: null
pinout_review: null
schematic_review: null
verification: null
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
| [Header J1 · Four contacts with bent tails](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1) | Candidate — unverified |
| Ultrasonic transmitter · T | unmatched |
| Ultrasonic receiver · R | unmatched |
| Rear controller · U1 body code unreadable | unmatched |
| Configuration links · M1 and M2 mode key | unmatched |
| Rear passives · R and C references with unresolved values | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
