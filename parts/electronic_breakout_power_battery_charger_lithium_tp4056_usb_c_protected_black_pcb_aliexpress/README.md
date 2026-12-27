<!-- oomp:readme:start -->
# TP4056 USB-C lithium charger with protection

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS black USB-C charging board with protection

Six estimated contact locations only. Copper, drill and edge clearances remain unverified. The USB-C envelope omits the opening and internal contacts. Do not fabricate or wire from this study.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_charger/lithium/tp4056/usb_c/protected/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012528599442.html)

## Details

[oom.lt/a023f5](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress) · BIP39 **parent cabbage field much** · MD5-6 `A023F5`

PCB outline · 15 × 20 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_charger
taxonomy_5: lithium
taxonomy_6: tp4056
taxonomy_7: usb_c
taxonomy_8: protected
taxonomy_9: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 6
webpage_aliexpress: https://www.aliexpress.com/item/1005012528599442.html
part_number_aliexpress: '1005012528599442'
sources:
  listing: https://www.aliexpress.com/item/1005012528599442.html
title: TP4056 USB-C lithium charger with protection
description: USB-C single-cell lithium battery charging and discharge board, advertised with protection
  and separate battery and output negative pads.
variant: 1PCS black USB-C charging board with protection
identity_evidence: Selected image shows a black USB-C board with OUT- and B- pads, two positive pads and
  a small device; listing title identifies TP4056 with protection.
listing_review:
  checked: '2026-12-22'
  item: '1005012528599442'
  store: NovaLink Store
  selected_variant: 'Color: 1PCS'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and
    seller description.
  observations:
  - Selected photograph shows USB-C, separate OUT- and B- pads, two pads on the positive side and a plus
    marking.
  - Listing title claims TP4056 charging and discharge protection; component markings and protection behaviour
    are not verified from the photograph.
  - Gallery claims overall dimensions 2 x 1.5 x 0.5 cm; whether those dimensions include USB-C overhang
    is not clear.
  - Seller description lists Type-C and 3.7 V lithium batteries.
  conflicts: []
open_questions:
- Verify the positive pad connections, controller and protection components and the actual charge current
  on the selected board.
- Measure bare PCB dimensions, port overhang and pad centres, and check the protection behaviour before
  use.
breakout_pcb_width: 15
breakout_pcb_height: 20
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side up, USB-C at top; PCB X right and Y down from upper left, mm. There
  are no inferred mounting holes.
geometry_evidence:
  note: Seller gallery 4 states 2 x 1.5 x 0.5 cm for module. With USB-C at top use provisional 15 mm width
    and 20 mm height for bare PCB; whether the 20 mm includes port overhang is unconfirmed.
  estimate: 'Gallery 6 selected option near normal: apparent PCB spans x=172..329 and y=189..390 pixels.
    Separate X and Y scaling 15/157 and 20/201 mm per pixel: input lands near (183,221) and (320,221)
    give [1.05,3.18] and [14.14,3.18] mm; lower lands near (183,380),(212,380),(292,380),(320,380) give
    [1.05,19.00],[3.82,19.00],[11.46,19.00],[14.14,19.00] mm. Rough contact shape and size estimated at
    1.5 mm square. Rounded values are not measurements.'
  limits: Module dimensions may include port overhang; PCB thickness 1.6 mm, square corners, land size
    and component heights are assumptions. Photographs do not conclusively establish land drill or positive-pad
    continuity.
  contact_review: >-
    Rechecked the configured NovaLink 1PCS listing in the visible browser on 2026-12-23.
    Gallery 3 and 5 show round input contacts and four square contacts at the opposite edge.
    Gallery 4 and expanded seller description give the module dimensions only. The zoomed
    option shows the six bright centres. No copper dimensions or drill schedule are supplied.
    Retain the prior 1.5 mm illustrative extents and centre estimates in the drawing.
    Treating those extents as copper would give 0.11 to 0.30 mm edge gaps versus the 0.50 mm
    rule. Verify actual land dimensions, drilling and edge clearance before footprint design.
study_review:
  checked: '2026-12-23'
  option: 'Color: 1PCS'
  evidence:
  - Gallery 1 compatibility illustration; 2 staged power-bank scene; 3 oblique board image; 4 states 2
    x 1.5 x 0.5 cm; 5 shows component and reverse faces; 6 and selected 1PCS image show the black board.
  - Component side with USB-C at top has IN− at upper left and IN+ at upper right. Opposite edge left
    to right is OUT−, B−, and two contacts adjacent to a plus sign; the two positive contacts are not
    distinguished or assumed connected.
  - Reverse image has Voltage 4.2V and Current 1A text. Seller title says TP4056 with protection; the
    IC markings and circuit are not legible enough to confirm either.
  - Seller description says Type-C, 5–6 V supply, 3.7 V lithium battery, and module size 2 x 0.5 x 1.5
    cm. These are claims, not verified electrical limits.
  uncertainty: Bare PCB versus module overall size, solder land diameters and whether the visible white
    centres are drilled, USB-C contacts, two positive contacts, chip marking and charge/protection behaviour
    require a physical sample. Model does not reproduce USB opening, internal contacts, copper traces,
    LED or small passives.
electronics:
  function: Seller advertises single-cell lithium charging and protection, pending functional verification.
  placement_assumption: Component face up, USB-C upper edge, four battery/output lands at lower edge.
    Every observed external land is kept electrically separate.
  matching_notes: No local solder-land match. Six independent schematic contacts correspond to labelled
    F.Fab outlines at photo-estimated centres. Drills and copper patterns are unknown. USB-C is an estimated
    clearance solid with no confirmed connector match.
  unknowns: Verify actual outline, USB port and land geometry, polarity and continuity, fitted components,
    safe charging and protection behaviour.
components:
- item: Solder lands
  quantity: 6
  marking: IN− IN+ OUT− B− and plus near two positive-side lands
  status: unmatched
- item: USB-C receptacle
  quantity: 1
  marking: unreadable
  status: unmatched
- item: Eight-pin controller
  quantity: 1
  marking: unreadable; seller claims TP4056
  status: unmatched
- item: Small protection package
  quantity: 1
  marking: unreadable; protection claimed by seller
  status: unmatched
- item: Chip passives and indicators
  marking: R 010 and 202 visible; others unverified
  status: unmatched
interface:
  kind: mixed
  mask: Black
  mounting_note: No mounting bores confirmed. Six contact positions only.
  orientation: Component side up, USB-C at top and four lands below.
  numbering: Input contacts left and right, then four opposite-edge lands left to right. Board numbers
    are study positions.
  row_order: IN−, IN+; OUT−, B−, positive-side A, positive-side B.
  placement: Contact centres estimated against provisional 15 x 20 mm outline. Single-land pitch values
    set the printed symbol span only.
  land_location_note: Photos locate six contacts but do not establish the copper or drill pattern.
    Each J reference pairs a drawing on F.Fab with a schematic contact. No manufacturing pads are defined.
  model_note: Six estimated contact locations only. Copper, drill and edge clearances remain unverified.
    The USB-C envelope omits the opening and internal contacts. Do not fabricate or wire from this study.
  pinout_note: Locations only. Check both positive contacts independently. Copper sizes and drills are unknown.
  connectors:
  - ref: J1
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 1.05
    - 3.18
    pads:
    - 1
    signals:
    - IN_NEG
    label_edge: top
  - ref: J2
    family: solder_land
    location_only: true
    outline: circle
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 14.14
    - 3.18
    pads:
    - 1
    signals:
    - IN_POS
    label_edge: top
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 1.05
    - 19
    pads:
    - 1
    signals:
    - OUT_NEG
    label_edge: bottom
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 3.82
    - 19
    pads:
    - 1
    signals:
    - B_NEG
    label_edge: bottom
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 11.46
    - 19
    pads:
    - 1
    signals:
    - POS_A
    label_edge: bottom
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 1.5
    size_mm:
    - 1.5
    - 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 14.14
    - 19
    pads:
    - 1
    signals:
    - POS_B
    label_edge: bottom
  pin_names:
    IN_NEG: IN−
    IN_POS: IN+
    OUT_NEG: OUT−
    B_NEG: B−
    POS_A: + A
    POS_B: + B
  pin_descriptions:
    IN_NEG: Input negative contact; verify continuity.
    IN_POS: Input positive contact; verify continuity.
    OUT_NEG: Output negative contact per silkscreen.
    B_NEG: Battery negative contact per silkscreen.
    POS_A: Positive-side contact A; function unverified.
    POS_B: Positive-side contact B; function unverified.
  survey:
  - - Input
    - USB-C and IN− / IN+ lands
  - - Opposite edge
    - OUT−, B−, two positive-side lands
  - - Outline
    - Seller module 20 × 15 mm; PCB unmeasured
  - - Model
    - Port envelope and six locations. No copper or drills.
study_geometry:
  contact_relief_mm: 0.04
  basis: USB-C body and IC clearance boxes estimated from seller images; opaque port omits the opening,
    internal contacts and mating path. Small devices, traces and indicators are omitted.
    Silver contact markers have 0.04 mm display relief only. This is not a measured copper thickness.
  boxes:
  - - USB_C_envelope
    - silver
    - 7.5
    - 1.7
    - 0
    - 9.5
    - 8
    - 3.2
  - - Controller
    - charcoal
    - 7.4
    - 11.8
    - 0
    - 5
    - 5
    - 1.3
  - - Small_package
    - charcoal
    - 7.4
    - 17.4
    - 0
    - 2.8
    - 2
    - 1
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
| Solder lands · IN− IN+ OUT− B− and plus near two positive-side lands | unmatched |
| USB-C receptacle · unreadable | unmatched |
| Eight-pin controller · unreadable; seller claims TP4056 | unmatched |
| Small protection package · unreadable; protection claimed by seller | unmatched |
| Chip passives and indicators · R 010 and 202 visible; others unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
