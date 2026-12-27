<!-- oomp:readme:start -->
# MCP2515 and TJA1050 CAN bus interface

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS MCP2515

Approximate bodies. Posts omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/can_bus/spi/mcp2515/tja1050/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010305862869.html)

## Details

[oom.lt/dd9ca1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress) · BIP39 **talk topic illness dad** · MD5-6 `DD9CA1`

PCB outline · 28 × 40 mm<br>
[Part folder](./) · `electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: can_bus
taxonomy_5: spi
taxonomy_6: mcp2515
taxonomy_7: tja1050
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 60
webpage_aliexpress: https://www.aliexpress.com/item/1005010305862869.html
part_number_aliexpress: '1005010305862869'
sources:
  listing: https://www.aliexpress.com/item/1005010305862869.html
title: MCP2515 and TJA1050 CAN bus interface
description: Blue SPI CAN interface board with two-way screw terminal and jumper positions.
variant: 1PCS MCP2515
identity_evidence: Blue MCP2515 and TJA1050 with crystal, screw terminal and two auxiliary pairs.
  HW-184 has seven host pins. No interchangeability claim.
listing_review:
  checked: '2026-12-27'
  item: '1005010305862869'
  store: Shop1105166501 Store
  selected_variant: 1PCS MCP2515
  source: Visible AliExpress item and selected option.
  observations:
  - Selected 1PCS MCP2515. Rear solder row has seven joints. Front shows HW-184, TJA1050, blue terminal,
    two pairs of posts and four corner bores.
  conflicts:
  - Previous report of eight host pins does not apply to this replacement.
open_questions:
- Confirm screw terminal polarity and physical header pitch. Measure PCB and hole centres.
- Verify oscillator frequency from its marking and termination-jumper circuit and default state.
recovery_attempts:
- checked: '2026-12-23'
  option: MCP2515, 1 pcs
  images: Exact configured AliExpress item opened in visible in-app browser.
  observations: The item page reports the requested page cannot be found; its selected option and
    photographs are unavailable for this retry.
  limits: Previously recorded host row, CAN terminal order, oscillator marking and bare PCB geometry
    cannot be rechecked.
  needed: Restore the exact listing or obtain an approved measured specimen with both-face and contact
    evidence.
- checked: '2026-12-26'
  option: MCP2515, 1 pcs (requested, unavailable)
  images: No selected option or gallery in the signed-in in-app browser.
  observations: AliExpress kept item 1005012221661652 in the URL but reported the requested page
    could not be found.
  limits: Unable to check bare board dimensions, header, terminal order or jumper positions.
  needed: Restore this item or supply scaled front and rear photographs of the exact option with
    all contacts visible.
- checked: '2026-12-27'
  option: MCP2515, 1 pcs (requested, unavailable)
  images: Configured item in the visible in-app browser. No selectable variant or gallery.
  observations: AliExpress retained the original item number and displayed the page not found message
    again.
  limits: Item 1005012221661652 still reports page not found. No MCP2515 option or gallery to check
    the SPI header, link positions or terminal order.
  needed: Restore the exact listing or provide scaled photos of both faces of the same board showing
    the host row, CAN terminal and jumpers.
registration_history:
- title: MCP2515 and TJA1050 CAN bus interface
  description: Blue SPI CAN interface board with two-way screw terminal and jumper positions.
  variant: MCP2515, 1 pcs option
  identity_evidence: Seller title identifies MCP2515 controller and TJA1050 transceiver; image shows
    blue board with two ICs, crystal, screw terminal and jumper positions.
  listing_review:
    checked: '2026-12-22'
    item: '1005012221661652'
    store: Shop1105002259 Store
    selected_variant: MCP2515, 1 pcs
    source: Exact AliExpress listing in visible in-app browser and selected option photographs.
    observations:
    - Board has an SPI header along one short edge and a two-way CAN terminal at the opposite end.
    - Yellow jumper positions and a metal crystal are visible; their function and oscillator marking
      are not legible in the image.
    - Expanded seller description identifies MCP2515 plus TJA1050 with SPI interface but gives no
      PCB measurements.
    - Close-up shows fitted eight-way header and two-way screw terminal, but terminal polarity/order
      is obscured and crystal marking is not readable.
    conflicts: []
  sources:
    listing: https://www.aliexpress.com/item/1005012221661652.html
  webpage_aliexpress: https://www.aliexpress.com/item/1005012221661652.html
  part_number_aliexpress: '1005012221661652'
  id: electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress
  changed: '2026-12-27'
  reason: Original exact item still reports page not found. Use a new primary for the same function.
  comparison: Blue MCP2515 and TJA1050 with crystal, screw terminal and two auxiliary pairs. HW-184
    has seven host pins. No interchangeability claim.
study_review:
  checked: '2026-12-27'
  option: 1PCS MCP2515
  evidence:
  - Shop1105166501 Store 1005010305862869. Selected one board. Gallery 1 and 2 pair front and rear. Gallery 3 through 7 and six description panels confirm HW-184, seven host contacts, H and L on central pair, four holes and blue terminal.
  - Gallery 4 and 7 show INT SCK SI SO CS GND VCC. Gallery 6 shows MCP2515 and TJA1050. Description claims 5 V SPI, CAN 2.0B to 1 Mb/s and 120 ohm termination. Generic regulator fields. No manual or size found here.
  uncertainty: Confirm terminal order, link wiring, oscillator, voltage levels and tolerances on a sample.
breakout_pcb_width: 28
breakout_pcb_height: 40
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-11.63,17.84],[11.76,17.72],[-11.78,-17.61],[11.45,-17.80]]
hole_diameter_mm: 3.2
coordinate_system: Terminal up on front. Millimetres right and down from upper left. Bores right and up from centre.
geometry_evidence:
  scale: >-
    Assume 28 by 40 mm. Also reported on AliExpress item 1005003301996289
    for a seven-position module with green terminal. HW-184 family comparison
    https://www.destecmex.com/shop/modulo-can-bus-spi-mcp2515-hw-184-aa204-2107
    reports 40 by 28 by 11 mm. https://chip-center.ru/product/mcp2515-hw-184-adapter-can-shiny-tja1050-spi-interfeys/
    gives 28.5 instead. Different products, no coordinates transferred.
    Check on selected board using span 15.32 vs 15.24 mm, side pair
    2.49 and centre pair 2.57 vs 2.54 mm. Assume square corners and
    1.6 mm thickness. Material and tolerances unknown.
  front_reference:
    image: Gallery 6 front 800 square
    corners_px: [[249,247],[589,259],[596,592],[174,571]]
    corners_mm: [[0,0],[28,0],[28,40],[0,40]]
    via_px: [485,429]
    via_mm: [20.225,23.143]
    error_px: 3
  check: >-
    Asymmetric via next to C5. Reflect X once. Allow 0.75 mm for two
    3 pixel readings at about 0.12 mm per pixel. Residual 0.077 mm.
    Front bores [273,262] [560,273] [213,550] [561,567] agree within
    0.29 mm. Rear bore rim widths x229 to 261 at y202, 453 to 483
    at 184, 303 to 338 at 501 and 542 to 575 at 475 give 3.14 to
    3.28 mm. Recheck edge clearances.
  contacts: >-
    Use rear joint centres. Raised pins unreliable in oblique front views.
    Terminal spacing estimated 5.26 mm, check actual pitch. Two other
    joints [423,310] and [472,305] align with crystal near [330,371].
    No external contacts there. Component bodies approximate. Allow room
    for terminal wires, screw access and vertical jumpers.
photo_metrology:
  views:
  - image: Gallery 5 rear 800 square
    option: 1PCS MCP2515
    source: HW-184 nominal exterior checked against host pitch and gallery 6 via. Reflect X.
    face: rear
    error_px: 3
    plane:
      px: [[219,186],[485,166],[588,494],[299,524]]
      mm: [[0,0],[28,0],[28,40],[0,40]]
      check_px: [343,367]
      check_mm: [7.775,23.143]
      max_error_mm: 0.75
    bounds_px: [[219,186],[485,166],[588,494],[299,524]]
    points_px:
      J1.1: [521,489]
      J1.2: [496,492]
      J1.3: [470,495]
      J1.4: [443,498]
      J1.5: [416,501]
      J1.6: [390,504]
      J1.7: [364,508]
      J2.1: [386,200]
      J2.2: [336,205]
      J3.1: [389,255]
      J3.2: [364,257]
      J4.1: [258,253]
      J4.2: [263,273]
      H1: [468,184]
      H2: [245,202]
      H3: [559,475]
      H4: [321,501]
      via: [343,367]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7]}
      J2: {axis: x, points: [J2.1,J2.2]}
      J3: {axis: x, points: [J3.1,J3.2]}
      J4: {axis: y, points: [J4.1,J4.2]}
electronics:
  function: SPI to CAN controller and bus transceiver.
  placement_assumption: Screw access on front and host row at bottom.
  matching_notes: Straight seven-pin OOMP candidate has symbol, footprint and model. Check fit.
  unknowns: Verify logic levels, oscillator and termination link.
components:
- {item: Host strip, quantity: 1, status: unmatched, marking: Seven fitted vertical posts}
- {item: Strip candidate, quantity: 1, status: candidate, marking: Seven vertical posts, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin}
- {item: Terminal, quantity: 1, status: unmatched, marking: Blue two-way}
- {item: Bus pair, quantity: 1, status: unmatched, marking: H L}
- {item: Link pair, quantity: 1, status: unmatched, marking: Beside R2}
- {item: Controller, quantity: 1, status: unmatched, marking: MCP2515}
- {item: Transceiver, quantity: 1, status: unmatched, marking: TJA1050}
- {item: Crystal, quantity: 1, status: unmatched, marking: Check frequency}
- {item: Other devices, status: unmatched, marking: D1 and passives}
interface:
  kind: mixed
  mask: Blue
  orientation: Component side up. Screw terminal at top.
  numbering: Host left to right then terminal and two pairs.
  row_order: INT through VCC, terminal, bus pair, link.
  placement: Project rear joints onto front. H at left on centre pair.
  mounting_note: Check hole centres and thin webs before mounting.
  land_location_note: Markers only. Check holes and pitches.
  model_note: Approximate bodies. Posts omitted.
  pinout_note: Check screw order and link wiring before use.
  pin_descriptions:
    INT: Controller interrupt output.
    SCK: SPI clock input.
    SI: SPI data from host.
    SO: SPI data to host.
    CS: SPI chip select.
    GND: Supply and signal return.
    VCC: Supply. Check logic level.
    T1: Left screw. Check polarity.
    T2: Right screw. Check polarity.
    H: CAN high marking.
    L: CAN low marking.
    P1: Upper link post by R2.
    P2: Lower link post by R2.
  survey:
  - [Host, INT at left.]
  - [Terminal, Check bus order.]
  - [Link, Verify termination.]
  - [Crystal, Check frequency.]
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_7, inventory_item: Host strip, location_only: true, face: front, location_basis: Seven solder joints., pad1_mm: [6.3,38.83], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3,4,5,6,7], signals: [INT,SCK,SI,SO,CS,GND,VCC], label_edge: bottom}
  - {ref: J2, family: contact_row, id: study_contact_row_2, inventory_item: Terminal, location_only: true, face: front, location_basis: Two screw terminal joints., pad1_mm: [11.35,3.48], pitch_mm: 5.25, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2], signals: [T1,T2], label_edge: top}
  - {ref: J3, family: contact_row, id: study_contact_row_2, inventory_item: Bus pair, location_only: true, face: front, location_basis: Two joints below terminal., pad1_mm: [12.63,10.31], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2], signals: [H,L], label_edge: top}
  - {ref: J4, family: contact_row, id: study_contact_row_2, inventory_item: Link pair, location_only: true, face: front, location_basis: Two joints near R2., pad1_mm: [25.69,8.74], pitch_mm: 2.54, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2], signals: [P1,P2], label_edge: right}
study_geometry:
  basis: Approximate envelopes from front body bases. Heights assumed. Illustrative marker relief.
  contact_relief_mm: 0.04
  boxes:
  - [Controller, charcoal, 11.2, 25.2, 0, 12.5, 7.5, 2]
  - [Transceiver, charcoal, 19.55, 15.93, 0, 5, 4, 1.5]
  - [Crystal, silver, 8.3, 17, 0, 10.5, 4.5, 3.5]
  - [LED, ivory, 25.86, 25.88, 0, 1.5, 3, 1]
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
| Host strip · Seven fitted vertical posts | unmatched |
| [Strip candidate · Seven vertical posts](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| Terminal · Blue two-way | unmatched |
| Bus pair · H L | unmatched |
| Link pair · Beside R2 | unmatched |
| Controller · MCP2515 | unmatched |
| Transceiver · TJA1050 | unmatched |
| Crystal · Check frequency | unmatched |
| Other devices · D1 and passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
