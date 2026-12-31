<!-- oomp:readme:start -->
# Water Sensor conductive level board

AI-generated CAD images and instructions. Errors possible.

## Summary

3 pcs

Provisional rectangular bounding outline, no actual neck, copper, electrode geometry or drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/liquid/water_level/conductive_trace/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009887964542.html)

## Details

[oom.lt/a107dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_liquid_water_level_conductive_trace_red_pcb_aliexpress) · BIP39 **patient discover gate search** · MD5-6 `A107DD`

PCB outline · 20 × 70 mm<br>
[Part folder](./) · `electronic_breakout_sensor_liquid_water_level_conductive_trace_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: liquid
taxonomy_5: water_level
taxonomy_6: conductive_trace
taxonomy_7: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N045
webpage_aliexpress: https://www.aliexpress.com/item/1005009887964542.html
part_number_aliexpress: '1005009887964542'
sources:
  listing: https://www.aliexpress.com/item/1005009887964542.html
title: Water Sensor conductive level board
description: Red liquid-level sensor with exposed tracks, a power indicator and a bent three-pin connection.
variant: 3 pcs
identity_evidence: 3 pcs read back. One sensor per definition. Gallery 2 and 4 show Water Sensor on both
  faces, a necked outline and two holes either side of the header. Distinct from separate probe and comparator
  boards.
listing_review:
  checked: '2026-12-29'
  item: '1005009887964542'
  store: VancomNotion Store
  selected_variant: 3 pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 2 shows alternating exposed conductors, a three-lead device, resistors and Power LED. Gallery
    4 shows the reverse via row.
  conflicts:
  - Cover shows five units irrespective of the selected lot. Only the selected pack text establishes quantity.
    No seller dimensions supplied.
observed_interface:
  reference: Gallery 2, components facing viewer with pins up.
  left_to_right: S + -
open_questions:
- Check neck profile, drill positions, electrode area and finish, pin pitch and bend, signal circuit and
  operating limits.
study_review:
  checked: '2026-12-29'
  option: 3 pcs
  evidence: Live VancomNotion listing has the 3 pcs option selected. The pictured red modules have long
    exposed conductive traces and a right-angle three-pin connection. The selected option specifies pack
    quantity, while the catalogue definition represents one board.
breakout_pcb_width: 20
breakout_pcb_height: 70
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, header at top, electrodes down; +X right and +Y down.
geometry_evidence:
  estimate: Approximately 20 by 70 mm inferred from the selected listing angled photo and a candidate
    2.54 mm three-pin header. This rough scale and rectangular bounding outline omit the neck and are
    illustrative. The 1.6 mm thickness and square corners are assumptions. Verify dimensions, header pitch,
    mounting openings and electrode area on a physical board.
electronics:
  function: Conductive water level sensing using exposed PCB tracks.
  placement_assumption: Header at top, electrode tracks on front.
  matching_notes: Gallery shows Power LED and three-lead device. Exact component markings not established.
  unknowns: Operating voltage, sensor circuit, electrode finish, corrosion behaviour and mounting holes
    unverified.
components:
- item: Header contacts
  quantity: 3
  marking: S + -
  status: unmatched
- item: Electrodes
  marking: Parallel exposed tracks
  status: unmatched
- item: Indicator
  quantity: 1
  marking: Power LED
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component face up, header at top.
  numbering: Header left to right.
  row_order: S + -
  placement: Right-angle header shown as contact markers.
  mounting_note: Two openings near header are visible; their size and positions are unverified and omitted.
  model_note: Provisional rectangular bounding outline, no actual neck, copper, electrode geometry or
    drills.
  pinout_note: Supply voltage and output circuit are unverified. Confirm polarity before wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Header contacts
    location_only: true
    location_basis: Photo estimate from candidate 2.54 mm right-angle header. Verify pitch and position.
    face: front
    pad1_mm:
    - 7.46
    - 2
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - S
    - PLUS
    - MINUS
    label_edge: top
  pin_names:
    S: S
    PLUS: +
    MINUS: '-'
  pin_descriptions:
    S: Signal label. Output characteristics unverified.
    PLUS: Positive supply label. Voltage unverified.
    MINUS: Negative supply label. Verify polarity.
  survey:
  - - Orientation
    - Header at top
  - - Electrodes
    - Parallel exposed tracks
  - - Scale
    - Estimated from header
  - - Scope
    - Bounding outline only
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
| Header contacts · S + - | unmatched |
| Electrodes · Parallel exposed tracks | unmatched |
| Indicator · Power LED | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
