<!-- oomp:readme:start -->
# microSD SPI reader with level conversion

AI-generated CAD images and instructions. Errors possible.

## Summary

TF Card option, blue rectangular microSD reader

Socket and devices are estimated clearance envelopes; edge notch, slot opening and card insertion path omitted. Check mounting and electrical limits on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/storage/microsd/spi/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006248599786.html)

## Details

[oom.lt/b13f5e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress) · BIP39 **raise wife perfect media** · MD5-6 `B13F5E`

PCB outline · 24.2 × 42 mm<br>
[Part folder](./) · `electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: storage
taxonomy_5: microsd
taxonomy_6: spi
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 10
webpage_aliexpress: https://www.aliexpress.com/item/1005006248599786.html
part_number_aliexpress: '1005006248599786'
sources:
  listing: https://www.aliexpress.com/item/1005006248599786.html
title: microSD SPI reader with level conversion
description: Six-pin microSD reader board with SPI interface and seller-described level conversion.
variant: TF Card option, blue rectangular microSD reader
identity_evidence: Selected TF Card image shows the 42 x 24.2 mm blue microSD reader with six-pin header, socket,
  two IC packages and four corner holes.
breakout_pcb_width: 24.2
breakout_pcb_height: 42
hole_diameter_mm: 2.2
geometry_evidence:
  note: Selected TF Card option and gallery 2/6 show 24.2 mm across the header and 42 mm perpendicular. Seller text
    claims four 2.2 mm mounting holes. These are unverified seller claims.
  estimate: Expanded seller description shows an approximately face-on rotated component-side board, roughly 207
    px across the header edge and 360 px along the side. Four holes appear near the corners. Their rough offsets
    are about 2 mm on each axis, giving an approximate symmetric 20.2 by 38 mm centre grid. Six visible pins span
    five assumed 2.54 mm pitches; centre the row at X 12.1 mm with Y about 2.6 mm. Perspective, housing occlusion
    and image resolution limit these estimates.
  limits: 1.6 mm thickness and square corners assumed; the visible small notch on the card edge is omitted from the
    rectangular outline. Hole positions, pitch, exact copper geometry, socket dimensions and insertion clearance require physical measurement.
listing_review:
  checked: '2026-12-22'
  item: '1005006248599786'
  store: Sincere Company Store
  selected_variant: 'Color: TF Card'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and seller description.
  observations:
  - TF Card option shows a blue six-pin reader with a microSD socket; Mini SD Card and SD Card options depict different
    boards.
  - Selected photograph labels GND VCC MISO MOSI SCK CS and shows the card socket at the opposite end from the header.
  - Seller description claims level conversion, 4.5-5.5 V supply and four 2.2 mm mounting holes; selected image
    labels 42 x 24.2 mm.
  conflicts: []
open_questions:
- Measure PCB, card-edge notch and hole centres, socket overhang and clearance needed for card insertion.
- Verify the actual level-conversion circuit and safe supply and logic voltages for the selected board.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -10.1
  - 19
- - 10.1
  - 19
- - -10.1
  - -19
- - 10.1
  - -19
coordinate_system: Component face towards viewer, six-pin row at top, socket at bottom. Hole centres relative to
  board centre with +Y up; connectors and solids from upper left with +Y down, mm.
study_review:
  checked: '2026-12-23'
  option: 'Color: TF Card'
  evidence:
  - Gallery 1 shows the separate full-size SD variant; gallery 2 and 6 show the selected larger TF reader with 42
    by 24.2 mm label; gallery 3 and 5 show the smaller Mini SD variant; gallery 4 compares all three.
  - Expanded description front photo has six fitted pins, metal card socket, four corner bores, one multi-lead package
    and a three-lead tabbed package. With the header edge up, silkscreen left to right reads CS SCK MOSI MISO VCC
    GND; the reverse photograph is mirrored with the same edge up.
  - Seller description claims four 2.2 mm M2 holes, level conversion, 3.3 V regulator and 4.5 to 5.5 V supply. These
    claims and IC markings are unverified.
  uncertainty: Confirm board and hole geometry, header pin 1 shape and pitch, socket overhang and insertion path,
    regulator and logic parts, voltage limits and wiring. Model omits card-edge notch, socket opening, card, traces and passives.
electronics:
  function: SPI microSD card interface; seller claims level conversion and regulation.
  placement_assumption: Component face up, six-pin header at top, socket opening towards bottom.
  matching_notes: Six-pin 2.54 mm OOMP header is a candidate for the visible fitted strip; square local pad assigned
    to CS for convenience because photo solder obscures the pad shape. No exact local card socket or IC match established;
    clearance boxes are not matched components.
  unknowns: Physical connector pitch and pad shape, regulator and logic markings, socket profile, supply limits
    and level conversion require verification.
components:
- item: Six-pin header
  quantity: 1
  marking: CS SCK MOSI MISO VCC GND
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
- item: microSD socket
  quantity: 1
  marking: metal card slot
  status: unmatched
- item: Logic package
  quantity: 1
  marking: illegible; seller claims level conversion
  status: unmatched
- item: Three-lead tabbed package
  quantity: 1
  marking: illegible; seller claims regulator
  status: unmatched
- item: Chip resistors and capacitors
  marking: values unverified
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, header at top, card socket at bottom.
  numbering: Board positions left to right; local pad 1 assigned to CS. Square pad position is unverified.
  row_order: CS SCK MOSI MISO VCC GND left to right.
  placement: Candidate 2.54 mm pitch, centred at the top with approximately 2.6 mm inset.
  model_note: Socket and devices are estimated clearance envelopes; edge notch, slot opening and card insertion path omitted.
    Check mounting and electrical limits on a sample.
  pinout_note: Row reads CS SCK MOSI MISO VCC GND with component side towards viewer. Confirm local pad 1 and operating
    voltages.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 5.75
    - 2.6
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - CS
    - SCK
    - MOSI
    - MISO
    - VCC
    - GND
  pin_descriptions:
    CS: SPI card-select control input.
    SCK: SPI serial clock input.
    MOSI: SPI host-to-card data input.
    MISO: SPI card-to-host data output.
    VCC: Module supply input; voltage limits unverified.
    GND: Module ground return.
  survey:
  - - Header
    - CS at left and GND at right
  - - Mounting
    - Four 2.2 mm holes claimed by seller
  - - Outline
    - Seller claims 24.2 by 42 mm; confirm
  - - Socket
    - Card entry and clearances require measurement
study_geometry:
  basis: Socket and two device envelopes are rough photo proportions and assumed heights. Card opening, insertion
    path, traces, small components and solder joints omitted.
  boxes:
  - - Card_socket
    - silver
    - 12.1
    - 33.5
    - 0
    - 16
    - 16
    - 2
  - - Logic
    - charcoal
    - 6
    - 14
    - 0
    - 5
    - 8
    - 1.5
  - - Regulator
    - charcoal
    - 16
    - 12
    - 0
    - 6.5
    - 7
    - 2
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
| [Six-pin header · CS SCK MOSI MISO VCC GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) (J1) | Candidate — unverified |
| microSD socket · metal card slot | unmatched |
| Logic package · illegible; seller claims level conversion | unmatched |
| Three-lead tabbed package · illegible; seller claims regulator | unmatched |
| Chip resistors and capacitors · values unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
