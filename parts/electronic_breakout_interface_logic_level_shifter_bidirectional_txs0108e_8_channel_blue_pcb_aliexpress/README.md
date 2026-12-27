<!-- oomp:readme:start -->
# TXS0108E eight-channel logic level shifter

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs option, blue MRC008A board

Twenty contact markers are illustrations, not copper or drills; loose headers and passives omitted. Chip is a rough clearance box.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/logic_level_shifter/bidirectional/txs0108e/8_channel/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006825517960.html)

## Details

[oom.lt/7614ef](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_logic_level_shifter_bidirectional_txs0108e_8_channel_blue_pcb_aliexpress) · BIP39 **invite polar then hover** · MD5-6 `7614EF`

PCB outline · 15.8 × 26.3 mm<br>
[Part folder](./) · `electronic_breakout_interface_logic_level_shifter_bidirectional_txs0108e_8_channel_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: logic_level_shifter
taxonomy_5: bidirectional
taxonomy_6: txs0108e
taxonomy_7: 8_channel
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 55
webpage_aliexpress: https://www.aliexpress.com/item/1005006825517960.html
part_number_aliexpress: '1005006825517960'
sources:
  listing: https://www.aliexpress.com/item/1005006825517960.html
title: TXS0108E eight-channel logic level shifter
description: Blue eight-channel bidirectional logic level converter with two parallel
  pad rows.
variant: 1pcs option, blue MRC008A board
identity_evidence: Seller title identifies TXS0108E eight-channel converter; image
  shows blue board marked MRC008A with two rows of pads and loose headers.
listing_review:
  checked: '2026-12-22'
  item: '1005006825517960'
  store: Good Luck Electronic Products Store
  selected_variant: 1pcs
  source: Exact AliExpress listing in visible in-app browser and product image.
  observations:
  - Board image shows labelled A and B signal rows, supply connections and an OE output-enable
    connection.
  - Seller offers multiple pack counts; the selected option is one board.
  conflicts:
  - Dimensioned image 26.3 x 15.8 mm conflicts with expanded text 21 x 15 mm; the
    latter is shorter than the span of ten contacts at assumed 2.54 mm pitch.
open_questions:
- Verify OE pad position and polarity, header pin order, chip marking, PCB outline
  and voltage limits on a sample.
- Verify the width conflict, hole sizes and positions, OE polarity and side A/B operating
  voltages on a sample.
breakout_pcb_width: 15.8
breakout_pcb_height: 26.3
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.2
mounting_holes:
- - 0
  - 10.55
- - 0
  - -10.85
coordinate_system: 'Component face up, photograph rotated clockwise: UA row left,
  UB row right, UA and UB uppermost. Contact coordinates from upper left (+Y down),
  holes from centre (+Y up), mm.'
geometry_evidence:
  seller: Dimensioned gallery image labels 26.3 x 15.8 mm. Expanded text instead claims
    21 x 15 mm; 21 mm is shorter than nine 2.54 mm intervals (22.86 mm) in the pictured
    ten-contact rows, so the dimensioned image is provisional.
  estimate: Rotate front photo clockwise. Its outline corners approximately (577,211),
    (888,428), (756,614), (445,397) px; bore centres near (541,326) and (794,503).
    Affine interpolation against this outline gives long-axis offsets about 2.6 and
    24.0 mm and short-axis centre about 7.9 mm. Contact rows estimated at x 1.3 and
    14.5 mm, y 1.72 through 24.58 on assumed 2.54 mm pitch.
  limits: Bore diameter 3.2 mm estimated; board thickness 1.6 mm and square corners
    assumed. Markers 1.2 mm diameter show contact locations, not measured copper or
    drills.
study_review:
  checked: '2026-12-23'
  option: 1pcs blue MRC008A
  evidence:
  - Dimensioned gallery labels 26.3 x 15.8 mm and shows two mounting holes and two
    ten-contact rows; loose header strips shown separately.
  - With the front photo rotated clockwise, left row UA A1 A2 A3 A4 A5 A6 A7 A8 OE,
    right row UB B1 B2 B3 B4 B5 B6 B7 B8 GND, each top to bottom.
  - Seller description claims 21 x 15 mm and VCCA 3.3 V / VCCB 5 V example; buyer
    comment asserts an opposing ordering, so supply conditions remain unverified.
  uncertainty: Measure bare PCB, hole diameter and centres, contact construction and
    row pitch. Confirm chip, label orientation, OE and voltage limits.
electronics:
  function: Eight-channel bidirectional logic-level converter with A- and B-side supply
    and I/O contacts.
  placement_assumption: Component side up, image rotated clockwise, UA row left and
    UB row right.
  matching_notes: Two loose ten-pin 2.54 mm header strips are candidate accessories;
    contact copper and drill details are not measured.
  unknowns: Fitted chip identity, OE behaviour, correct A/B supply ranges and actual
    contact and bore geometry require specimen verification.
components:
- item: Solder lands
  quantity: 20
  marking: Two rows of ten; UA to OE and UB to GND
  status: unmatched
- item: Loose ten-pin header strips
  quantity: 2
  marking: Straight headers shown separately
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_10_pin
- item: Logic level converter IC
  quantity: 1
  marking: TXS0108E per seller
  status: unmatched
- item: Small passives
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component side up, image rotated clockwise; UA row left and UB row
    right.
  numbering: Each displayed contact is independent; actual pad numbering unverified.
  row_order: Left UA A1 through A8 OE; right UB B1 through B8 GND, top to bottom.
  placement: 26.3 x 15.8 mm dimensioned photo; centres estimated, pitch assumed 2.54
    mm.
  land_location_note: 'Twenty drawing-only contact locations: exact copper extent
    and drill sizes are not established; headers shown loose.'
  mounting_note: Two mounting bores estimated from dimensioned image; verify centres
    and diameter.
  model_note: Twenty contact markers are illustrations, not copper or drills; loose
    headers and passives omitted. Chip is a rough clearance box.
  pinout_note: Confirm sample pin order, OE, supply limits, hole positions and contact
    geometry.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 1.72
    pads:
    - 1
    signals:
    - UA
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 4.26
    pads:
    - 1
    signals:
    - A1
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 6.8
    pads:
    - 1
    signals:
    - A2
    label_edge: left
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 9.34
    pads:
    - 1
    signals:
    - A3
    label_edge: left
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 11.88
    pads:
    - 1
    signals:
    - A4
    label_edge: left
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 14.42
    pads:
    - 1
    signals:
    - A5
    label_edge: left
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 16.96
    pads:
    - 1
    signals:
    - A6
    label_edge: left
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 19.5
    pads:
    - 1
    signals:
    - A7
    label_edge: left
  - ref: J9
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 22.04
    pads:
    - 1
    signals:
    - A8
    label_edge: left
  - ref: J10
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.3
    - 24.58
    pads:
    - 1
    signals:
    - OE
    label_edge: left
  - ref: J11
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 1.72
    pads:
    - 1
    signals:
    - UB
    label_edge: right
  - ref: J12
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 4.26
    pads:
    - 1
    signals:
    - B1
    label_edge: right
  - ref: J13
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 6.8
    pads:
    - 1
    signals:
    - B2
    label_edge: right
  - ref: J14
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 9.34
    pads:
    - 1
    signals:
    - B3
    label_edge: right
  - ref: J15
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 11.88
    pads:
    - 1
    signals:
    - B4
    label_edge: right
  - ref: J16
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 14.42
    pads:
    - 1
    signals:
    - B5
    label_edge: right
  - ref: J17
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 16.96
    pads:
    - 1
    signals:
    - B6
    label_edge: right
  - ref: J18
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 19.5
    pads:
    - 1
    signals:
    - B7
    label_edge: right
  - ref: J19
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 22.04
    pads:
    - 1
    signals:
    - B8
    label_edge: right
  - ref: J20
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.5
    - 24.58
    pads:
    - 1
    signals:
    - GND
    label_edge: right
  pin_descriptions:
    UA: A-side supply, marked UA; seller describes VCCA.
    UB: B-side supply, marked UB; seller describes VCCB.
    OE: Output-enable control; verify polarity and default.
    GND: Supply return per board legend.
    A1: A-side bidirectional logic channel 1.
    B1: B-side bidirectional logic channel 1.
    A2: A-side bidirectional logic channel 2.
    B2: B-side bidirectional logic channel 2.
    A3: A-side bidirectional logic channel 3.
    B3: B-side bidirectional logic channel 3.
    A4: A-side bidirectional logic channel 4.
    B4: B-side bidirectional logic channel 4.
    A5: A-side bidirectional logic channel 5.
    B5: B-side bidirectional logic channel 5.
    A6: A-side bidirectional logic channel 6.
    B6: B-side bidirectional logic channel 6.
    A7: A-side bidirectional logic channel 7.
    B7: B-side bidirectional logic channel 7.
    A8: A-side bidirectional logic channel 8.
    B8: B-side bidirectional logic channel 8.
  survey:
  - - Contacts
    - Twenty drawing-only locations
  - - Headers
    - Two loose 10-pin strips
  - - Outline
    - Image 26.3 x 15.8 mm
  - - Size conflict
    - Text says 21 x 15 mm
study_geometry:
  basis: Estimated chip clearance box; 20 contact relief markers are illustrative
    and not physical copper. Loose headers and passives omitted.
  contact_relief_mm: 0.05
  boxes:
  - - Converter
    - charcoal
    - 7.9
    - 13.15
    - 0
    - 5
    - 6
    - 1.5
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
| Solder lands · Two rows of ten; UA to OE and UB to GND | unmatched |
| [Loose ten-pin header strips · Straight headers shown separately](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Candidate — unverified |
| Logic level converter IC · TXS0108E per seller | unmatched |
| Small passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
