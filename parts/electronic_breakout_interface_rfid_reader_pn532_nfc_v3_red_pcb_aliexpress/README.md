<!-- oomp:readme:start -->
# PN532 V3 NFC RFID module, red PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Red NFC MODULE V3 reader PCB from the PN532 kit; card, key fob, cable and loose headers are accessories.

Loose headers are pads-only. Fine contacts are locations only. IC and selector are clearance boxes; PCB antenna, tracks, corner chamfers, small devices and separate accessories omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/rfid/reader/pn532/nfc/v3/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008333343115.html)

## Details

[oom.lt/6d6c95](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress) · BIP39 **hope gorilla educate sick** · MD5-6 `6D6C95`

PCB outline · 41 × 43 mm<br>
[Part folder](./) · `electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: rfid
taxonomy_5: reader
taxonomy_6: pn532
taxonomy_7: nfc
taxonomy_8: v3
taxonomy_9: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 23
webpage_aliexpress: https://www.aliexpress.com/item/1005008333343115.html
part_number_aliexpress: '1005008333343115'
sources:
  listing: https://www.aliexpress.com/item/1005008333343115.html
title: PN532 V3 NFC RFID module, red PCB
description: PN532 NFC and RFID reader board with a PCB perimeter antenna and selectable I2C, SPI or HSU interfaces.
variant: Red NFC MODULE V3 reader PCB from the PN532 kit; card, key fob, cable and loose headers are accessories.
identity_evidence: Selected PN532 listing option and gallery show a red ELECHOUSE NFC MODULE V3 PCB with perimeter
  antenna and two-switch selector.
breakout_pcb_width: 41
breakout_pcb_height: 43
geometry_evidence:
  note: Seller gallery 6 marks a 41 x 43 mm board. Approximate square outline omits visible corner chamfers; 1.6
    mm thickness assumed. No hole diameter is specified.
  estimate: 'Enlarged description image: board spans x302..718 and y201..638 px. Separate scales 41/416 and 43/437
    mm/px. Upper right bore centre (640,276) gives [33.3,7.4] mm; lower left (378,563) gives [7.5,35.6]. Visible
    openings roughly 31 px suggest 3.1 mm diameter. Eight-contact row x369, y298..481; four-contact row y571, x468..545.
    Fine row x615, y337..454, approximately 13 px spacing (1.28 mm). Candidate header pitch 2.54 mm.'
  limits: Physical PCB size, chamfers, bore and pad centres, drill and copper sizes, fine contact construction,
    antenna keepout and component heights require sample measurements.
listing_review:
  checked: '2026-12-22'
  item: '1005008333343115'
  store: Eyewink Store
  selected_variant: PN532
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and expanded
    seller description.
  observations:
  - Gallery shows a red board with perimeter antenna, two diagonally positioned mounting holes and a two-position
    DIP switch bank.
  - Seller dimensioned front image labels 41 by 43 mm; verify physically.
  - Front image shows SPI-labelled pads and a separate GND VCC SDA SCL group; selector table is visible but settings
    need confirmation.
  - Seller describes I2C, SPI and HSU interfaces and claims an onboard level shifter; confirm with hardware.
  conflicts: []
open_questions:
- Measure PCB, hole centres, connector pitch, antenna perimeter and keepout.
- Verify selector positions and pin assignments for each interface, component identity and voltage compatibility.
- Confirm which loose headers and cable are supplied and their installed heights.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.1
mounting_holes:
- - 12.8
  - 14.1
- - -13.0
  - -14.1
coordinate_system: Component face up, eight-hole row at left and four-hole row at bottom. Bore coordinates from
  centre, +Y up; pads and solids from upper left, +Y down, mm.
study_review:
  checked: '2026-12-23'
  option: 'Color: PN532'
  evidence:
  - Gallery 1 and 5 show red board, separate 8-pin and 4-pin strips, cable, card and key fob. Gallery 2 shows the
    fob; 3 and 4 show board faces; 6 marks 41 x 43 mm.
  - Expanded front image with eight-hole row left reads RSTO IRQ GND VCC SS MOSI MISO SCK from top to bottom; four-hole
    row at bottom reads GND VCC SDA SCL left to right. Two diagonal mounting holes are visible.
  - The front also shows a vertical fine-pitch row of ten exposed positions to the right of the chip. Their identities
    and physical land construction are not legible in this listing. The two-position selector and printed mode table
    are visible.
  - Seller claims level shifting and different interface logic levels; verify on actual board. The perimeter antenna
    geometry and keepout are not established by the simplified model.
  uncertainty: Measure all locations and contact construction, verify labels, mode settings, exact IC, logic levels,
    PCB chamfers, antenna clearance and accessory fit.
electronics:
  function: PN532-labelled NFC module with eight-position host row, four-position auxiliary row and ten fine-pitch
    exposed positions.
  placement_assumption: Component side up, eight-hole row left and four-hole row at bottom. Repeated supply legends
    and unlabelled fine positions are kept electrically independent.
  matching_notes: 'Local 2.54 mm 8-pin and 4-pin header patterns are candidates, pads-only because strips are supplied
    loose. Ten fine contacts are drawing locations only: actual copper/drills and function are unknown.'
  unknowns: Confirm fine row labels, actual pin geometry, mode switch settings, antenna keepout and voltage compatibility.
components:
- item: Eight-pin header strip
  quantity: 1
  marking: Loose in kit
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
- item: Four-pin header strip
  quantity: 1
  marking: Loose in kit
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
- item: Solder lands
  quantity: 10
  marking: Fine-pitch exposed row; functions unverified
  status: unmatched
- item: NFC controller
  quantity: 1
  marking: PN532 per seller
  status: unmatched
- item: Selector switch
  quantity: 1
  marking: Two switches
  status: unmatched
- item: PCB perimeter antenna
  quantity: 1
  marking: Visible loop
  status: unmatched
- item: Accessory card, fob and cable
  marking: Shown separate
  status: unmatched
- item: Small devices
  marking: Passives and additional ICs
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component face up, eight-position row left and four-position row bottom.
  numbering: Eight-row top to bottom and four-row left to right, local pad 1 at first position; fine contacts assigned
    individual J references top to bottom.
  row_order: RSTO IRQ GND VCC SS MOSI MISO SCK; bottom GND VCC SDA SCL; fine AUX1 to AUX10.
  placement: Photo-estimated positions. Header pitch assumed 2.54 mm; fine contact centres follow approximately
    1.27 mm photo spacing.
  land_location_note: Ten fine-pitch exposed locations are shown without known copper, mask or drilling; each marker
    is a drawing-only contact and carries no fabrication pad.
  model_note: Loose headers are pads-only. Fine contacts are locations only. IC and selector are clearance boxes;
    PCB antenna, tracks, corner chamfers, small devices and separate accessories omitted.
  pinout_note: Verify every signal, mode setting, repeated supply connection and fine contact on a sample.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 6.6
    - 9.6
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    signals:
    - RSTO
    - IRQ
    - GND1
    - VCC1
    - SS
    - MOSI
    - MISO
    - SCK
    pads_only: true
  - ref: J2
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 16.4
    - 36.4
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - GND2
    - VCC2
    - SDA
    - SCL
    pads_only: true
    label_edge: bottom
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 13.4
    pads:
    - 1
    signals:
    - AUX1
    label_edge: right
    ref_side: right
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 14.67
    pads:
    - 1
    signals:
    - AUX2
    label_edge: right
    ref_side: right
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 15.94
    pads:
    - 1
    signals:
    - AUX3
    label_edge: right
    ref_side: right
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 17.21
    pads:
    - 1
    signals:
    - AUX4
    label_edge: right
    ref_side: right
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 18.48
    pads:
    - 1
    signals:
    - AUX5
    label_edge: right
    ref_side: right
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 19.75
    pads:
    - 1
    signals:
    - AUX6
    label_edge: right
    ref_side: right
  - ref: J9
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 21.02
    pads:
    - 1
    signals:
    - AUX7
    label_edge: right
    ref_side: right
  - ref: J10
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 22.29
    pads:
    - 1
    signals:
    - AUX8
    label_edge: right
    ref_side: right
  - ref: J11
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 23.56
    pads:
    - 1
    signals:
    - AUX9
    label_edge: right
    ref_side: right
  - ref: J12
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 0.8
    - 0.8
    pitch_mm: 1.0
    angle: 0
    direction: 1
    pad1_mm:
    - 30.85
    - 24.83
    pads:
    - 1
    signals:
    - AUX10
    label_edge: right
    ref_side: right
  pin_names:
    GND1: GND
    VCC1: VCC
    GND2: GND
    VCC2: VCC
  pin_descriptions:
    RSTO: Reset-labelled position; behaviour unverified.
    IRQ: Interrupt-labelled position; behaviour unverified.
    GND1: Ground legend at eight-position row; continuity untested.
    VCC1: Supply legend at eight-position row; electrical limits unverified.
    SS: SPI select legend; mode settings unverified.
    MOSI: SPI MOSI legend; direction unverified.
    MISO: SPI MISO legend; direction unverified.
    SCK: SPI clock legend; settings unverified.
    GND2: Ground legend at four-position row; continuity untested.
    VCC2: Supply legend at four-position row; electrical limits unverified.
    SDA: SDA-labelled position; mode and logic level unverified.
    SCL: SCL-labelled position; mode and logic level unverified.
    AUX1: Fine-row contact 1 top to bottom; function and construction unknown.
    AUX2: Fine-row contact 2 top to bottom; function and construction unknown.
    AUX3: Fine-row contact 3 top to bottom; function and construction unknown.
    AUX4: Fine-row contact 4 top to bottom; function and construction unknown.
    AUX5: Fine-row contact 5 top to bottom; function and construction unknown.
    AUX6: Fine-row contact 6 top to bottom; function and construction unknown.
    AUX7: Fine-row contact 7 top to bottom; function and construction unknown.
    AUX8: Fine-row contact 8 top to bottom; function and construction unknown.
    AUX9: Fine-row contact 9 top to bottom; function and construction unknown.
    AUX10: Fine-row contact 10 top to bottom; function and construction unknown.
  survey:
  - - Left row
    - RSTO through SCK, top to bottom
  - - Bottom row
    - GND VCC SDA SCL
  - - Fine row
    - Ten unassigned locations only
  - - Antenna
    - Perimeter loop omitted; verify keepout
study_geometry:
  contact_relief_mm: 0.04
  basis: Controller and selector clearance boxes are estimated from photo; antenna traces, small parts and accessories
    omitted. Fine contacts have 0.04 mm illustrative marker relief only.
  boxes:
  - - Controller
    - charcoal
    - 20.5
    - 16.5
    - 0
    - 8
    - 8
    - 1.6
  - - Selector
    - charcoal
    - 29.5
    - 32.5
    - 0
    - 4
    - 7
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
| [Eight-pin header strip · Loose in kit](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) (J1) | Candidate — unverified |
| [Four-pin header strip · Loose in kit](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J2) | Candidate — unverified |
| Solder lands · Fine-pitch exposed row; functions unverified | unmatched |
| NFC controller · PN532 per seller | unmatched |
| Selector switch · Two switches | unmatched |
| PCB perimeter antenna · Visible loop | unmatched |
| Accessory card, fob and cable · Shown separate | unmatched |
| Small devices · Passives and additional ICs | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
