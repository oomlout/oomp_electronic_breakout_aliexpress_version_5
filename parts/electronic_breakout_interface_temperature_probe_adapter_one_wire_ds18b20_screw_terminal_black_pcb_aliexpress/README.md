<!-- oomp:readme:start -->
# DS18B20 probe terminal adapter

AI-generated CAD images and instructions. Errors possible.

## Summary

DS18B20 Adapter option

Candidate connector footprints are pads-only; terminal and bent header represented by estimated clearance bodies. Passives and probe omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/temperature_probe_adapter/one_wire/ds18b20/screw_terminal/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008029184485.html)

## Details

[oom.lt/b543c8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress) · BIP39 **relief bundle cart glue** · MD5-6 `B543C8`

PCB outline · 23.4 × 20.3 mm<br>
[Part folder](./) · `electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: temperature_probe_adapter
taxonomy_5: one_wire
taxonomy_6: ds18b20
taxonomy_7: screw_terminal
taxonomy_8: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 51
webpage_aliexpress: https://www.aliexpress.com/item/1005008029184485.html
part_number_aliexpress: '1005008029184485'
sources:
  listing: https://www.aliexpress.com/item/1005008029184485.html
title: DS18B20 probe terminal adapter
description: Black probe adapter PCB with three-way screw terminal and three-pin header.
variant: DS18B20 Adapter option
identity_evidence: Seller selected DS18B20 Adapter option image shows a black adapter
  board with green three-way terminal, resistor and three-pin header; the sensor probe
  is a separate listing option.
listing_review:
  checked: '2026-12-22'
  item: '1005008029184485'
  store: Shenzhen BaoXin Electronic Store Store
  selected_variant: DS18B20 Adapter
  source: Exact AliExpress listing in visible in-app browser and selected adapter
    option image.
  observations:
  - Adapter-only option is distinct from cable and adapter kits.
  - Photograph shows two mounting holes and an onboard resistor; resistor value and
    circuit function need confirmation.
  conflicts: []
open_questions:
- Verify pull-up resistance and wiring, screw terminal and header signal labels, hole
  centres and PCB dimensions before connector modelling.
- Confirm both connector orders and continuity, bore dimensions, nominal 3.5/2.54
  mm pitch, and fitted passive values.
breakout_pcb_width: 23.4
breakout_pcb_height: 20.3
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.2
mounting_holes:
- - 8.9
  - 7.2
- - 8.9
  - -7.2
coordinate_system: Component face up, terminal at left, three-pin header at right.
  Connector coordinates from upper left (+Y down); holes relative to board centre
  (+Y up), mm.
geometry_evidence:
  seller: Gallery dimensioned image labels board 23.4 x 20.3 mm. The photo appears
    to dimension the bare outline; verify on sample.
  estimate: Front image spans x 532..798 and y 157..389 px; hole centres about x 767
    y 190 and 359. Reverse spans x 532..798 and y 421..660; mirrored terminal solder
    centres x 722 y 501,543,585 and header centres x 557 y 514,543,572. Separate scales
    give front holes x 20.7, y 2.9 and 17.7, reverse terminal x 6.7, y 6.8,10.4,13.9
    and header x 21.2, y 7.9,10.4,12.8. Round and assume nominal 3.5 and 2.54 mm pitches;
    two independently photographed faces and image resampling may introduce errors.
  limits: Hole diameter 3.2 mm is a visual estimate; square corners and 1.6 mm thickness
    are assumptions. Photo suggests rounded corners, omitted from rectangular PCB
    study. Connector heights, polarity continuity and actual centre coordinates require
    physical measurement.
study_review:
  checked: '2026-12-23'
  option: DS18B20 Adapter
  evidence:
  - Dimensioned gallery image shows 23.4 x 20.3 mm, two bores at right and three-position
    terminal on left; header on right.
  - Component face labels both terminal and header DAT VCC GND top to bottom. Reverse
    shows three solder joints per connector; labels do not prove continuity.
  - Probe and cable are separate options; image also shows two small passive components
    with unreadable markings.
  uncertainty: Verify PCB geometry, solder pitches, bore diameter and coordinates,
    terminal/header continuity, resistor values and safe voltage on a physical sample.
electronics:
  function: Three-position terminal adapter for a DS18B20 probe and separate three-pin
    header.
  placement_assumption: Component face up, terminal left and header right, both labelled
    DAT VCC GND top to bottom.
  matching_notes: Local 3.5 mm three-position terminal and 2.54 mm three-pin header
    are candidates based on approximate photo spacing, both pads-only. Terminal-to-header
    continuity not assumed. Native terminal STEP is unavailable in the installed KiCad
    library, so the candidate body is omitted and a separate approximate clearance
    box is used.
  unknowns: Actual terminal wire entry, copper, connections, fitted passive values
    and probe electrical limits require confirmation.
components:
- item: Three-position screw terminal
  quantity: 1
  marking: DAT VCC GND
  status: candidate
  oomp: electronic_connector_terminal_block_3_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p3_5_mm
- item: Three-pin header
  quantity: 1
  marking: DAT VCC GND
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
- item: Passive components
  quantity: 2
  marking: Values and function unverified
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face up, terminal left, header right.
  numbering: Top to bottom on each connector; local pad numbers assigned for study,
    not verified.
  row_order: Terminal DAT VCC GND; header DAT VCC GND, top to bottom.
  placement: Seller 23.4 x 20.3 mm outline, positions estimated from front and mirrored
    rear photographs.
  mounting_note: Two right-side bores estimated from front image; verify diameter
    and centres.
  model_note: Candidate connector footprints are pads-only; terminal and bent header
    represented by estimated clearance bodies. Passives and probe omitted.
  pinout_note: Same printed labels do not establish continuity; verify all wiring
    and supply on a sample.
  connectors:
  - ref: J1
    family: terminal_block
    id: electronic_connector_terminal_block_3_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p3_5_mm
    pitch_mm: 3.5
    angle: 270
    direction: 1
    pad1_mm:
    - 6.7
    - 6.8
    pads:
    - 1
    - 2
    - 3
    signals:
    - T_DAT
    - T_VCC
    - T_GND
    pads_only: true
    label_edge: left
  - ref: J2
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 21.2
    - 7.9
    pads:
    - 1
    - 2
    - 3
    signals:
    - H_DAT
    - H_VCC
    - H_GND
    pads_only: true
    label_edge: right
  pin_descriptions:
    T_DAT: Terminal marked DAT, intended one-wire data; verify connection to header.
    T_VCC: Terminal marked VCC; verify supply and wiring.
    T_GND: Terminal marked GND; verify return and wiring.
    H_DAT: Header marked DAT, intended one-wire data; verify connection to terminal.
    H_VCC: Header marked VCC; verify supply and wiring.
    H_GND: Header marked GND; verify return and wiring.
  survey:
  - - Terminal
    - DAT VCC GND, top to bottom
  - - Header
    - DAT VCC GND, top to bottom
  - - Bores
    - Two; positions and diameter estimated
  - - Continuity
    - Not established by listing
study_geometry:
  basis: Terminal body and bent header are approximate clearance solids from the photo;
    passive parts, terminal openings and actual wiring omitted.
  boxes:
  - - Terminal
    - green
    - 6.7
    - 10.3
    - 0
    - 8
    - 11
    - 8
  - - HeaderBody
    - charcoal
    - 21.2
    - 10.44
    - 0
    - 2.54
    - 7.62
    - 2.54
  - - Pin1
    - silver
    - 24.5
    - 7.9
    - 1.1
    - 7
    - 0.64
    - 0.64
  - - Pin2
    - silver
    - 24.5
    - 10.44
    - 1.1
    - 7
    - 0.64
    - 0.64
  - - Pin3
    - silver
    - 24.5
    - 12.98
    - 1.1
    - 7
    - 0.64
    - 0.64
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
| [Three-position screw terminal · DAT VCC GND](https://oom.lt/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p3_5_mm) (J1) | Candidate — unverified |
| [Three-pin header · DAT VCC GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J2) | Candidate — unverified |
| Passive components · Values and function unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
