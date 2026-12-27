<!-- oomp:readme:start -->
# RC522 SPI RFID reader module

AI-generated CAD images and instructions. Errors possible.

## Summary

RC522 standard blue reader board; not MINI RC522

Photographic estimate of bare board and component envelopes, not a mechanical measurement.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/rfid/reader/mfrc522/spi/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006144976719.html)

## Details

[oom.lt/a1231d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress) · BIP39 **patrol body dose bundle** · MD5-6 `A1231D`

PCB outline · 40 × 60 mm<br>
[Part folder](./) · `electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: rfid
taxonomy_5: reader
taxonomy_6: mfrc522
taxonomy_7: spi
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 7
webpage_aliexpress: https://www.aliexpress.com/item/1005006144976719.html
part_number_aliexpress: '1005006144976719'
sources:
  listing: https://www.aliexpress.com/item/1005006144976719.html
title: RC522 SPI RFID reader module
description: Contactless RFID reader module with PCB antenna and SPI host interface. The board is the
  item of interest within the kit.
variant: RC522 standard blue reader board; not MINI RC522
identity_evidence: Selected RC522 option shows a blue rectangular RFID-RC522 board marked HW-126, an eight-position
  header row and PCB antenna, alongside a card and key fob.
breakout_pcb_width: 40
breakout_pcb_height: 60
geometry_evidence:
  note: Seller description claims 40 x 60 mm for standard RC522. Width is assigned parallel to the short
    header edge and height along the long board edge based on the selected image; verify on the actual
    PCB.
  estimate: 'Gallery 2 near-normal component face: PCB spans approximately x=95..249 and y=165..401 pixels.
    Applying seller 40/154 and 60/236 mm per pixel separately, estimated hole centres at (107,227), (237,227),
    (122,373), (223,373) correspond to roughly (3.1,15.8), (36.9,15.8), (7.0,52.9), (33.2,52.9) mm from
    upper left. Bores about 12 pixels suggest approximately 3 mm; all estimates are low confidence. Header
    spans roughly 68 pixels between outer pad centres, consistent with assumed 7 x 2.54 mm.'
  limits: Seller gives module size, not a dimensioned bare PCB drawing; thickness 1.6 mm and square corners
    are study assumptions. Photo estimates are not measured, and backside is not shown.
listing_review:
  checked: '2026-12-22'
  item: '1005006144976719'
  store: AITEXM ROBOT Choice Store
  selected_variant: 'Color: RC522'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and
    seller description.
  observations:
  - The selected RC522 image shows the blue HW-126 reader board, PCB antenna, header pads, separate card
    and fob; the listing also offers a distinct MINI RC522.
  - The seller description identifies SPI host communication and 13.56 MHz operation for the standard
    reader, and claims dimensions 40 x 60 mm.
  - The blue standard reader image has mounting holes near the middle of the long sides; exact centres
    and all visible circular features need confirmation.
  conflicts: []
open_questions:
- Measure the antenna board outline, mounting-hole centres and header position and check actual pin labels
  and orientation.
- Verify the fitted controller and electrical interface on the supplied revision.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.0
mounting_holes:
- - -16.9
  - 14.2
- - 16.9
  - 14.2
- - -13.0
  - -22.9
- - 13.2
  - -22.9
coordinate_system: Component face up, connector along top. Mounting hole coordinates from board centre
  with +Y up; connector and clearance coordinates from upper left with +Y down, in mm.
study_review:
  checked: '2026-12-22'
  option: 'Color: RC522'
  evidence:
  - Gallery 1 and 5 show the separate black MINI variant, excluded. Gallery 2 and selected option show
    blue HW-126 with antenna, four apparent bores, straight and bent loose headers, separate card and
    fob.
  - Gallery 3 shows component face; gallery 4 shows it obliquely. No clear reverse face is provided.
  - 'Zoomed gallery 2, left to right on component side: 3.3V, RST, GND, IRQ, MISO, MOSI, SCK, SDA; SDA
    pad is square. PCB has HW-126 and RFID-RC522 markings.'
  - Seller description claims 40 x 60 mm and SPI; dimensions and electrical characteristics not physically
    verified.
  uncertainty: Header is loose; no fitted orientation is established. IC top marking and rear routing
    are unreadable. Confirm hole count, diameters, centres and pin identities on a sample.
electronics:
  function: SPI host interface to contactless reader; antenna is on the board.
  placement_assumption: Photo component face with header at top; pad 1 assigned to square SDA pad.
  matching_notes: Local 1x08 straight header has eight numbered 2.54 mm through-hole pads and symbol;
    model and orientation are candidates only, so only pads are represented. No IC, resonator or passive
    is identified by an exact supported package.
  unknowns: Actual IC marking, fitted header direction, reverse side, component heights, conductor continuity
    and mounting dimensions require verification.
components:
- item: Eight-position header footprint
  quantity: 1
  marking: SDA square pad
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
- item: Reader controller
  quantity: 1
  marking: unreadable; seller says MFRC522
  status: unmatched
- item: Metal resonator
  quantity: 1
  marking: OSC silkscreen; value unverified
  status: unmatched
- item: Chip passives
  marking: multiple R and C references; values unverified
  status: unmatched
- item: PCB loop antenna
  quantity: 1
  marking: RFID-RC522
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component side up; host row at top; antenna below.
  numbering: Board positions left to right; square SDA pad is local pad 1 at right.
  row_order: 3.3V RST GND IRQ MISO MOSI SCK SDA, left to right.
  placement: Assume 2.54 mm pitch and estimate square pad centre at [30, 2.3] mm. Header provided loose.
  model_note: Photographic estimate of bare board and component envelopes, not a mechanical measurement.
  pinout_note: Square pad SDA at right; check actual labels and electrical function.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    pitch_mm: 2.54
    angle: 270
    direction: -1
    pad1_mm:
    - 30
    - 2.3
    pads:
    - 8
    - 7
    - 6
    - 5
    - 4
    - 3
    - 2
    - 1
    signals:
    - 3V3
    - RST
    - GND
    - IRQ
    - MISO
    - MOSI
    - SCK
    - SDA
    pads_only: true
  pin_names:
    3V3: 3.3V
  pin_descriptions:
    3V3: Supply connection; verify required voltage.
    RST: Reset control connection.
    GND: Ground return.
    IRQ: Interrupt output connection.
    MISO: Peripheral to host serial data.
    MOSI: Host to peripheral serial data.
    SCK: Serial clock connection.
    SDA: Select or data label on the board; verify SPI function.
  survey:
  - - Board
    - Blue HW-126 reader; loose headers
  - - Host row
    - Eight pads; SDA square pad at right
  - - Mounting
    - Four apparent bores; positions estimated
  - - Outline
    - Seller 40 x 60 mm; verify physically
study_geometry:
  basis: Component face envelopes estimated from gallery 2 proportions. Heights are provisional; no supplied
    component model is claimed.
  boxes:
  - - Controller
    - charcoal
    - 20
    - 10
    - 0
    - 6
    - 6
    - 1.2
  - - Resonator
    - silver
    - 37
    - 8
    - 0
    - 3
    - 9
    - 3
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
| [Eight-position header footprint · SDA square pad](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) (J1) | Candidate — unverified |
| Reader controller · unreadable; seller says MFRC522 | unmatched |
| Metal resonator · OSC silkscreen; value unverified | unmatched |
| Chip passives · multiple R and C references; values unverified | unmatched |
| PCB loop antenna · RFID-RC522 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
