<!-- oomp:readme:start -->
# AM312 mini PIR motion sensor module

AI-generated CAD images and instructions. Errors possible.

## Summary

1PC option, green PCB

Header candidate uses pads only; lens and projecting pins are rough clearance envelopes, not detailed optical geometry.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/pir/am312/mini/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009455778257.html)

## Details

[oom.lt/abc929](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress) · BIP39 **profit enable gasp gun** · MD5-6 `ABC929`

PCB outline · 8 × 10 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_pir_am312_mini_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: pir
taxonomy_6: am312
taxonomy_7: mini
taxonomy_8: green_pcb
taxonomy_14: aliexpress
shortlist_rank: 45
webpage_aliexpress: https://www.aliexpress.com/item/1005009455778257.html
part_number_aliexpress: '1005009455778257'
sources:
  listing: https://www.aliexpress.com/item/1005009455778257.html
title: AM312 mini PIR motion sensor module
description: Green mini PIR motion sensor board with white lens and three-pin header.
variant: 1PC option, green PCB
identity_evidence: Seller title and selected single-piece option identify AM312; photo
  shows green narrow board, white domed lens and three pins.
listing_review:
  checked: '2026-12-22'
  item: '1005009455778257'
  store: EXinko Electronics Store
  selected_variant: 1PC
  source: Exact AliExpress listing in visible in-app browser and selected option photographs.
  observations:
  - Photo shows no trimmers, unlike larger adjustable PIR boards.
  - Listing offers single, five and ten piece packs.
  conflicts: []
open_questions:
- Verify lens and PCB dimensions, header pitch and pin order, board markings, supply
  limits and sensing characteristics on a sample.
breakout_pcb_width: 8
breakout_pcb_height: 10
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, lens end at top, header at bottom. Positions
  from upper left, +X right and +Y down, mm.
geometry_evidence:
  seller: Seller description claims PCB 10 x 8 mm and overall size approximately 12
    x 25 mm. Use 8 mm across header by 10 mm along module as provisional PCB dimensions.
  estimate: Seller pin diagram shows VCC VOUT GND top to bottom with lens to the right;
    rotating counterclockwise puts them left to right with lens at top. Header row
    center near y=8.0 mm estimated from the diagram; 2.54 mm pitch assumed and centered
    at x=4.
  limits: Measure actual PCB and row position, header pitch and tails, lens axis,
    diameter, height and projection. Thickness 1.6 mm and square corners assumed;
    dome and header are rough clearance envelopes.
study_review:
  checked: '2026-12-23'
  option: 1PC
  evidence:
  - Seller description states PCB 10 x 8 mm and overall approx 12 x 25 mm; photos
    show three fitted projecting header pins and dome.
  - Gallery pin diagram labels VCC VOUT GND top-to-bottom with lens pointing right.
  - Seller claims 2.7–12 V supply and a nominal 2 second delay; actual revision and
    performance need verification.
  uncertainty: Confirm physical pin order and layout, bent pin projection, dome orientation
    and envelope, supply and detection characteristics.
electronics:
  function: AM312 mini passive infrared motion detector with three-pin digital output.
  placement_assumption: Green component face up with lens pointing to top, header
    toward bottom.
  matching_notes: Local 2.54 mm three-pin header is a candidate; the pictured projecting
    pins require a pads-only footprint and simplified clearance envelopes.
  unknowns: Physical PCB and lens dimensions, pin layout, sensing and electrical limits
    require specimen testing.
components:
- item: Three-pin header
  quantity: 1
  marking: VCC VOUT GND per seller diagram
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
- item: PIR detector and lens
  quantity: 1
  marking: AM312 per seller
  status: unmatched
- item: Passives
  status: unmatched
interface:
  kind: mixed
  mask: Green
  mounting_note: No separate mounting bores visible.
  orientation: Component face up, lens at top, connector at bottom.
  numbering: VCC VOUT GND left to right based on rotated seller diagram; physical
    pin numbering unverified.
  row_order: VCC VOUT GND
  placement: Seller 8 x 10 mm PCB; row position is diagram-estimated and 2.54 mm pitch
    assumed.
  model_note: Header candidate uses pads only; lens and projecting pins are rough
    clearance envelopes, not detailed optical geometry.
  pinout_note: Confirm dimensions, orientation and pin order on the selected specimen.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 1.46
    - 8
    pads:
    - 1
    - 2
    - 3
    signals:
    - VCC
    - VOUT
    - GND
    pads_only: true
  pin_descriptions:
    VCC: Supply input; seller claims 2.7–12 V.
    VOUT: Digital motion-detection output.
    GND: Supply return.
  survey:
  - - Header
    - VCC VOUT GND
  - - PCB
    - Seller claims 8 x 10 mm
  - - Lens
    - Clearance envelope only
  - - Mounting
    - No separate holes visible
study_geometry:
  basis: Lens dome approximated by a rectangular optical clearance envelope. Header
    body and outward tails are simplified and unmeasured.
  boxes:
  - - Lens
    - ivory
    - 4
    - 0
    - 0
    - 12
    - 8
    - 7
  - - HeaderBody
    - charcoal
    - 4
    - 8
    - 0
    - 7.62
    - 2.54
    - 2.54
  - - Pin1
    - silver
    - 1.46
    - 12
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin2
    - silver
    - 4
    - 12
    - 1.1
    - 0.64
    - 7
    - 0.64
  - - Pin3
    - silver
    - 6.54
    - 12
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
| [Three-pin header · VCC VOUT GND per seller diagram](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J1) | Candidate — unverified |
| PIR detector and lens · AM312 per seller | unmatched |
| Passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
