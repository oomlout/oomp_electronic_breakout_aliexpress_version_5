<!-- oomp:readme:start -->
# MAX485 TTL to RS485 module

AI-generated CAD images and instructions. Errors possible.

## Summary

Single blue MAX485 module

Candidate connector footprints are pads-only; estimated terminal housing is clearance only. IC, passives and copper tracks omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/rs485/transceiver/max485/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008258254062.html)

## Details

[oom.lt/ec7ea4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress) · BIP39 **unaware vivid account lunar** · MD5-6 `EC7EA4`

PCB outline · 44 × 14 mm<br>
[Part folder](./) · `electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: rs485
taxonomy_5: transceiver
taxonomy_6: max485
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 16
webpage_aliexpress: https://www.aliexpress.com/item/1005008258254062.html
part_number_aliexpress: '1005008258254062'
sources:
  listing: https://www.aliexpress.com/item/1005008258254062.html
title: MAX485 TTL to RS485 module
description: TTL to RS485 transceiver board with a two-position screw terminal and separate receive and transmit
  enable connections.
variant: Single blue MAX485 module
identity_evidence: Seller gallery shows a blue narrow PCB with an eight-pin device, two-position green screw terminal
  and header pads; title identifies MAX485.
breakout_pcb_width: 44
breakout_pcb_height: 14
geometry_evidence:
  note: Seller gallery labels outline 44 x 14 mm; assume it is the bare PCB. Thickness 1.6 mm and square corners
    assumed. No mounting bores visible.
  estimate: Seller description diagram shows board x 147..733 and y 172..360 pixels, with RO/RE/DE/DI centres x168
    y214,248,282,315 and VCC/B/A/GND centres x711 at the same y. Two terminal contacts x612 y233 and 300. Separate
    axis scales 44/586 and 14/188 mm/px give row x about 1.6 and 42.4, first y about 3.1 and terminal x about 34.9,
    first y about 4.5. Header pitch assumed 2.54 mm. Seller claims 5.08 mm terminal pitch; 5 mm footprint is a provisional
    close candidate, not a measurement.
  limits: Diagram proportions, all centre coordinates, assumed board outline and thickness, terminal pitch and footprint,
    wire entry and height require checking on a physical sample.
listing_review:
  checked: '2026-12-22'
  item: '1005008258254062'
  store: HONGWEIWEI Factory Store
  selected_variant: Single product listing; no option selector shown.
  source: Exact AliExpress listing in visible in-app browser; gallery, specifications and expanded seller description.
  observations:
  - Gallery shows a narrow blue board, green two-position screw terminal and header pads; the listing title identifies
    MAX485 and RS485.
  - The seller description claims 5 V supply and a two-pole terminal with 5.08 mm pitch; the gallery marks a 44
    x 14 mm outline.
  - Seller describes separate RE and DE direction controls; exact labels and electrical behaviour need confirmation
    on the supplied unit.
  conflicts: []
open_questions:
- Verify board outline, pad centres, connector pitch and terminal and header labels on the actual module.
- Confirm fitted IC, termination and direction-control wiring before detailed modelling.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side up, RO row at left and terminal at right. Connector and body coordinates from
  upper left, +Y down, mm.
study_review:
  checked: '2026-12-23'
  option: Single item; no option selector shown
  evidence:
  - Gallery 1 marks 44 x 14 mm; galleries 2 to 4 show the blue board and green two-screw block; gallery 5 shows
    both faces with two four-pin rows and two terminal solder joints.
  - 'Expanded seller description contains an illustrated component-face diagram: with RO row on left the left row
    reads RO RE DE DI top to bottom and right row reads VCC B A GND. Terminal positions are shown but terminal to
    header continuity is not established.'
  - Seller claims 5 V supply and 5.08 mm terminal pitch and describes RE and DE control. The gallery does not establish
    exact fitted component part numbers or ratings.
  uncertainty: Check outline and contact centres, actual 5 versus 5.08 mm terminal pitch, terminal-to-header wiring,
    all fitted components and safe operating conditions.
electronics:
  function: TTL to RS485 transceiver board with two four-position header rows and a two-position screw terminal.
  placement_assumption: Component side up; RO row at left and terminal towards right. Terminal positions named independently
    because continuity to A and B is not tested.
  matching_notes: The local 2.54 mm four-pin header is a pitch candidate. Local 5 mm two-pole screw terminal footprint
    approximates the seller-claimed 5.08 mm pitch; a 5.08 mm local entry is a pluggable socket without KiCad files
    and is not a physical match. Both candidate bodies omitted.
  unknowns: Verify footprint pitch, geometry, fitting, terminal signal mapping, exact MAX485 device and board electrical
    limits.
components:
- item: Four-position header rows
  quantity: 2
  marking: RO RE DE DI; VCC B A GND
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
- item: Two-position screw terminal
  quantity: 1
  marking: Green two screw; seller claims 5.08 mm pitch
  status: candidate
  oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
- item: Transceiver IC
  quantity: 1
  marking: MAX485 per seller
  status: unmatched
- item: Chip resistors, capacitor and indicator
  marking: Several small parts visible
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, RO row left, terminal towards right.
  numbering: Rows top to bottom; local pad 1 assigned top position for all rows. Actual pad-1 markings not verified.
  row_order: Left RO RE DE DI; terminal T1 T2; right VCC B A GND, all top to bottom.
  placement: Estimated from seller diagram. Header pitch assumed 2.54 mm. Terminal candidate 5 mm, seller claims
    5.08 mm.
  mounting_note: No mounting bores visible in listing gallery or diagram.
  model_note: Candidate connector footprints are pads-only; estimated terminal housing is clearance only. IC, passives
    and copper tracks omitted.
  pinout_note: 'Terminal positions are independent unknowns: verify their continuity to A/B. Check header order
    and all dimensions on a sample.'
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.6
    - 3.1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - RO
    - RE
    - DE
    - DI
    pads_only: true
  - ref: J2
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 42.4
    - 3.1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VCC
    - B
    - A
    - GND
    pads_only: true
  - ref: J3
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
    pitch_mm: 5
    angle: 270
    direction: 1
    pad1_mm:
    - 34.9
    - 4.5
    pads:
    - 1
    - 2
    signals:
    - T1
    - T2
    pads_only: true
    label_edge: split
  pin_descriptions:
    RO: Receiver output, seller description.
    RE: Receiver enable, active low per seller.
    DE: Driver enable, active high per seller.
    DI: Driver input, seller description.
    VCC: Supply marked VCC; seller claims 5 V.
    B: RS485 signal marked B; terminal continuity unverified.
    A: RS485 signal marked A; terminal continuity unverified.
    GND: Supply return per diagram.
    T1: Upper screw terminal, signal and continuity unverified.
    T2: Lower screw terminal, signal and continuity unverified.
  survey:
  - - Left row
    - RO RE DE DI top to bottom
  - - Right row
    - VCC B A GND top to bottom
  - - Terminal
    - Two positions; verify A/B continuity
  - - Outline
    - Seller 44 x 14 mm; verify bare board
study_geometry:
  basis: Terminal clearance body only, estimated from listing; actual component heights, wire access, semiconductor
    and passive bodies omitted.
  boxes:
  - - Terminal
    - green
    - 34.9
    - 7
    - 0
    - 7.5
    - 10
    - 9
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
| [Four-position header rows · RO RE DE DI; VCC B A GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1, J2) | Candidate — unverified |
| [Two-position screw terminal · Green two screw; seller claims 5.08 mm pitch](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm) (J3) | Candidate — unverified |
| Transceiver IC · MAX485 per seller | unmatched |
| Chip resistors, capacitor and indicator · Several small parts visible | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
