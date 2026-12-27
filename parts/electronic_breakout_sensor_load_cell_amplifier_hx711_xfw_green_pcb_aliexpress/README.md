<!-- oomp:readme:start -->
# HX711 load-cell amplifier, green PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Green XFW-HX711 carrier from Only MINI HX711 option; load cell is excluded.

No inferred copper, drills or fitted header; marker sizes approximate visible bright areas, clearance bodies are illustrative.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/load_cell_amplifier/hx711/xfw/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006827930173.html)

## Details

[oom.lt/643a1a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress) · BIP39 **goddess speak quick license** · MD5-6 `643A1A`

PCB outline · 15.5 × 23.5 mm<br>
[Part folder](./) · `electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: load_cell_amplifier
taxonomy_5: hx711
taxonomy_6: xfw
taxonomy_7: green_pcb
taxonomy_14: aliexpress
shortlist_rank: 30
webpage_aliexpress: https://www.aliexpress.com/item/1005006827930173.html
part_number_aliexpress: '1005006827930173'
sources:
  listing: https://www.aliexpress.com/item/1005006827930173.html
title: HX711 load-cell amplifier, green PCB
description: Mini HX711 weighing amplifier carrier with separate bridge and host connection
  rows.
variant: Green XFW-HX711 carrier from Only MINI HX711 option; load cell is excluded.
identity_evidence: Selected Only MINI HX711 option shows green PCB marked XFW-HX711
  with separate 4-pad host and 6-pad bridge rows and loose header.
listing_review:
  checked: '2026-12-22'
  item: '1005006827930173'
  store: Estardyn Choice Store
  selected_variant: Only MINI HX711
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and seller description.
  observations:
  - Selected image shows green XFW-HX711 PCB, four host pads and six bridge pads,
    and separate straight header strip.
  - Host labels in zoomed option image read GND, DT, SCK and VCC; bridge row appears
    labelled E+, E-, A-, A+, B-, B+ and needs close confirmation.
  - Seller description claims 2.6 to 5.5 V operation and gives sample load-cell wiring;
    it also covers separate load-cell options.
  conflicts:
  - Generic specification labels the device a Hall sensor and biosensor; these do
    not describe the HX711 amplifier board.
open_questions:
- Measure PCB dimensions, row spacing, pad pitch and component heights.
- Confirm all bridge pad labels and host pin orientation and converter marking on
  the physical board.
- Verify compatibility and wiring with the specific load cell used later.
breakout_pcb_width: 15.5
breakout_pcb_height: 23.5
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face up, host row at top, bridge row at bottom; positions
  from upper left, +X right and +Y down, mm.
geometry_evidence:
  basis: 'Selected Only MINI HX711 front photograph: PCB spans approximately x196–342
    and y136–358 pixels; bottom row centers x209,233,257,281,305,329 at y347, top
    row x234,258,282,306 at y156. Assuming 2.54 mm pitch gives about 9.45 pixels/mm
    and provisional 15.5 x 23.5 mm outline.'
  contacts: Host centers approximately [4.0,2.1] to [11.62,2.1], bridge centers [1.4,22.3]
    to [14.1,22.3]; 2.54 mm pitch assumed. 1.8 mm circles approximate visible bright
    contact region only. Lower row marker bottom edge is about 0.3 mm from estimated
    outline; the actual copper, drilling and their clearance are unknown.
  limits: Image and assumed pitch are not measurements. Verify board outline and all
    contacts, especially edge copper and drilled holes, on a specimen. Thickness 1.6
    mm and square corners assumed.
study_review:
  checked: '2026-12-23'
  option: Only MINI HX711
  evidence:
  - Selected photo shows loose straight header, green XFW-HX711 PCB, four top and
    six lower exposed contact locations; no separate mounting holes visible.
  - Top labels left to right GND DT SCK VCC; lower labels left to right E+ E- A- A+
    B- B+.
  - Seller description claims 2.6–5.5 V and presents example load cell wiring. Sensor
    and header shown separately are not fitted to this model.
  uncertainty: Measure board and contact centers, copper and drill geometry, edge
    clearances, actual chip marking and operating characteristics.
electronics:
  function: HX711 load-cell amplifier and ADC with host and bridge contacts.
  placement_assumption: Green component face up, host contacts at top and bridge contacts
    below.
  matching_notes: Photo shows loose straight header; local 2.54 mm headers are possible
    accessories. Contact copper and drilling are not established.
  unknowns: Actual land pattern and distances to board edges, converter marking and
    load-cell compatibility.
components:
- item: Solder lands
  quantity: 10
  marking: GND DT SCK VCC / E+ E- A- A+ B- B+
  status: unmatched
- item: Loose header accessory
  quantity: 1
  marking: Straight male strip
  status: unmatched
- item: ADC
  quantity: 1
  marking: HX711 per seller
  status: unmatched
- item: Passive components
  status: unmatched
interface:
  kind: mixed
  mask: Green
  mounting_note: No separate mounting holes visible.
  orientation: Component face up, host row top and bridge row bottom.
  numbering: Host row left to right then bridge row left to right; independent contact
    locations.
  row_order: GND DT SCK VCC / E+ E- A- A+ B- B+
  placement: Photo-estimated positions and outline scaled using assumed 2.54 mm row
    pitch.
  land_location_note: Ten drawing-only contact locations; actual copper extents and
    drill sizes unverified. Lower markers lie close to estimated PCB edge, so actual
    clearance needs measurement.
  model_note: No inferred copper, drills or fitted header; marker sizes approximate
    visible bright areas, clearance bodies are illustrative.
  pinout_note: Confirm all positions, pin labels, copper and drill geometry and edge
    clearance on a physical board.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 4.0
    - 2.1
    pads:
    - 1
    signals:
    - GND
    label_edge: top
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 6.54
    - 2.1
    pads:
    - 1
    signals:
    - DT
    label_edge: top
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.08
    - 2.1
    pads:
    - 1
    signals:
    - SCK
    label_edge: top
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 11.62
    - 2.1
    pads:
    - 1
    signals:
    - VCC
    label_edge: top
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.4
    - 22.3
    pads:
    - 1
    signals:
    - E+
    label_edge: bottom
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 3.94
    - 22.3
    pads:
    - 1
    signals:
    - E-
    label_edge: bottom
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 6.48
    - 22.3
    pads:
    - 1
    signals:
    - A-
    label_edge: bottom
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 9.02
    - 22.3
    pads:
    - 1
    signals:
    - A+
    label_edge: bottom
  - ref: J9
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 11.56
    - 22.3
    pads:
    - 1
    signals:
    - B-
    label_edge: bottom
  - ref: J10
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.8
    - 1.8
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 14.1
    - 22.3
    pads:
    - 1
    signals:
    - B+
    label_edge: bottom
  pin_descriptions:
    GND: Supply return.
    DT: Serial data output.
    SCK: Serial clock input.
    VCC: Supply input; seller claims 2.6 to 5.5 V.
    E+: Bridge excitation positive.
    E-: Bridge excitation negative.
    A-: Channel A differential negative.
    A+: Channel A differential positive.
    B-: Channel B differential negative.
    B+: Channel B differential positive.
  survey:
  - - Host
    - GND DT SCK VCC
  - - Bridge
    - E+ E- A- A+ B- B+
  - - Contacts
    - Ten drawing-only locations
  - - Outline
    - Photo-scaled estimate only
study_geometry:
  basis: ADC clearance box estimated from front photo; loose header, leads and small
    parts omitted. Thin markers represent contact positions, not copper.
  contact_relief_mm: 0.05
  boxes:
  - - ADC
    - charcoal
    - 7.8
    - 9.6
    - 0
    - 10.6
    - 3.6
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
| Solder lands · GND DT SCK VCC / E+ E- A- A+ B- B+ | unmatched |
| Loose header accessory · Straight male strip | unmatched |
| ADC · HX711 per seller | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
