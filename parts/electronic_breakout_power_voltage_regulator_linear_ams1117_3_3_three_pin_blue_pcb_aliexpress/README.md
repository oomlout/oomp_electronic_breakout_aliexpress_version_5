<!-- oomp:readme:start -->
# AMS1117-3.3 three-pin regulator module

AI-generated CAD images and instructions. Errors possible.

## Summary

5Pcs 4.5-7V to 3.3V option

Header uses candidate pads only; bent header and rear regulator are estimated envelopes. Small parts omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/voltage_regulator/linear/ams1117_3_3/three_pin/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008499370031.html)

## Details

[oom.lt/427f26](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress) · BIP39 **draw weird pluck army** · MD5-6 `427F26`

PCB outline · 8.6 × 12.33 mm<br>
[Part folder](./) · `electronic_breakout_power_voltage_regulator_linear_ams1117_3_3_three_pin_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: voltage_regulator
taxonomy_5: linear
taxonomy_6: ams1117_3_3
taxonomy_7: three_pin
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 46
webpage_aliexpress: https://www.aliexpress.com/item/1005008499370031.html
part_number_aliexpress: '1005008499370031'
sources:
  listing: https://www.aliexpress.com/item/1005008499370031.html
title: AMS1117-3.3 three-pin regulator module
description: Blue three-pin 3.3 V regulator breakout module.
variant: 5Pcs 4.5-7V to 3.3V option
identity_evidence: Seller title identifies AMS1117 and selected option image explicitly
  labels AMS1117-3.3V; blue PCB with three-pin header is shown.
listing_review:
  checked: '2026-12-22'
  item: '1005008499370031'
  store: Cityking Store
  selected_variant: 5Pcs 4.5-7V to 3.3V
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Seller lists separate 3.3 V and 5 V options and the selected option is the 3.3
    V version.
  - Seller calls the product a buck module; AMS1117 is a linear regulator, and output
    capability depends on heat dissipation.
  conflicts:
  - Seller uses buck terminology for the AMS1117 regulator; verify fitted device and
    circuit.
open_questions:
- Confirm device marking, pin order and pitch, physical dimensions, thermal performance
  and safe input and output limits on a sample.
breakout_pcb_width: 8.6
breakout_pcb_height: 12.33
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, header at bottom; connector and bodies from
  upper left, +X right +Y down, mm.
geometry_evidence:
  seller: Expanded description lists 3.3 V module size 8.6 x 12.33 mm; treat as provisional
    PCB dimensions. Its 5 V paragraph describes a different 25 x 11 mm board and two-pin
    connectors.
  estimate: Selected image shows a three-position fitted header on the short end;
    center at y=10.3 mm and x=4.3 mm assumed from photo, with 2.54 mm pitch candidate.
  limits: Measure board and header positions, pitch, orientation, copper and projection.
    Thickness 1.6 mm and square corners assumed. Seller current and input limits are
    unverified and thermal performance must be tested.
study_review:
  checked: '2026-12-23'
  option: 5Pcs 4.5-7V to 3.3V
  evidence:
  - Selected option shows AMS1117-3.3V modules, three fitted bent pins and legends
    GND OUT VIN. Rotating the front photo with pins downward gives VIN OUT GND left
    to right.
  - Expanded seller description gives 8.6 x 12.33 mm for 3.3 V module, versus unrelated
    25 x 11 mm and two-pin interface described for 5 V version.
  - Seller calls module buck but AMS1117 is a linear regulator; its 800 mA claim is
    unverified and thermal limitations matter.
  uncertainty: Confirm exact board size, header position, pin order, device marking
    and safe thermal and voltage limits.
electronics:
  function: Linear regulator module for nominal 3.3 V output.
  placement_assumption: Component face up, pin header at bottom, VIN at left.
  matching_notes: Local 2.54 mm three-pin header is a candidate; bent projecting tails
    represented by clearance solids, not the straight 3D model.
  unknowns: Confirm exact dimensions, input/output characteristics and thermal capacity
    on a physical specimen.
components:
- item: Three-pin header
  quantity: 1
  marking: VIN OUT GND
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
- item: Linear regulator
  quantity: 1
  marking: AMS1117-3.3 per option
  status: unmatched
- item: Capacitors and indicator
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  mounting_note: No separate mounting bores visible.
  orientation: Component face up, pins at bottom, VIN at left.
  numbering: VIN OUT GND left to right based on rotated seller image; physical pad
    number unverified.
  row_order: VIN OUT GND
  placement: Seller 8.6 x 12.33 mm module claim; connector center photo-estimated
    with 2.54 mm pitch assumed.
  model_note: Header uses candidate pads only; bent header and rear regulator are
    estimated envelopes. Small parts omitted.
  pinout_note: Verify selected module geometry, pin order, output voltage and thermal
    behavior.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 1.76
    - 10.3
    pads:
    - 1
    - 2
    - 3
    signals:
    - VIN
    - OUT
    - GND
    pads_only: true
  pin_descriptions:
    VIN: Unregulated input; seller claims 4.5–7 V.
    OUT: Nominal 3.3 V output per selected option.
    GND: Common supply return.
  survey:
  - - Header
    - VIN OUT GND
  - - PCB
    - Seller 8.6 x 12.33 mm
  - - Regulator
    - Linear; thermal limits unverified
  - - Mounting
    - No separate bores visible
study_geometry:
  basis: Header body and projecting bent tails approximated as clearance boxes. Regulator
    sits on rear and is omitted until its offset and envelope are measured.
  boxes:
  - - HeaderBody
    - charcoal
    - 4.3
    - 10.3
    - 0
    - 7.62
    - 2.54
    - 2.54
  - - Pin1
    - silver
    - 1.76
    - 14
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin2
    - silver
    - 4.3
    - 14
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin3
    - silver
    - 6.84
    - 14
    - 1.1
    - 0.64
    - 7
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
| [Three-pin header · VIN OUT GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J1) | Candidate — unverified |
| Linear regulator · AMS1117-3.3 per option | unmatched |
| Capacitors and indicator | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
