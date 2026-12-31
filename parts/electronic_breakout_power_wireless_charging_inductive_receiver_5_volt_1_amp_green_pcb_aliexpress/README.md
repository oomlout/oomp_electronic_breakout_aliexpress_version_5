<!-- oomp:readme:start -->
# 5 V 1 A inductive receiver board

AI-generated CAD images and instructions. Errors possible.

## Summary

5V1A

IC envelope and markers illustrative. Coil remains separate flexible component.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/wireless_charging/inductive_receiver/5_volt/1_amp/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013056953212.html)

## Details

[oom.lt/b70db7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress) · BIP39 **require horror survey figure** · MD5-6 `B70DB7`

PCB outline · 23.5 × 10 mm<br>
[Part folder](./) · `electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: wireless_charging
taxonomy_5: inductive_receiver
taxonomy_6: 5_volt
taxonomy_7: 1_amp
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N142
webpage_aliexpress: https://www.aliexpress.com/item/1005013056953212.html
part_number_aliexpress: '1005013056953212'
sources:
  listing: https://www.aliexpress.com/item/1005013056953212.html
title: 5 V 1 A inductive receiver board
description: Green receiver PCB with attached inductive coil and two output leads from a wireless power
  pair.
variant: 5V1A
identity_evidence: 5V1A selected. Gallery 8 explicitly identifies the lower PCB as the 5V1A receiver,
  distinct from the shorter transmitter above and the 2 A boards in gallery 9. No matching inductive receiver
  in catalogue.
listing_review:
  checked: '2026-12-29'
  item: '1005013056953212'
  store: FLW Technology Store Store
  selected_variant: 5V1A
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Component side with coil to left has coil leads on left and red over black output leads on right.
    Eight-lead IC and an inductor visible.
  - Description quotes 38 mm OD, 28 mm ID and 1.3 mm thickness for the 1 A coils. Seller rates receiver
    for 1 A.
  conflicts:
  - Receiver length 23.5 mm on selected photo vs 24 mm in description. Text gives 5.5 mm module height,
    not PCB thickness. Numbered connections in description include transmitter, do not infer receiver
    mapping.
breakout_pcb_width: 23.5
breakout_pcb_height: 10
geometry_evidence:
  basis: Selected receiver image gives 23.5 x 10 mm; description rounds length to 24 mm, use image value.
    Listing describes 1 A coil 38 mm outside, 28 mm inside, 1.3 mm thickness. Four solder connection centres
    are visual estimates; PCB thickness and chip height illustrative.
  uncertainty: Coil offset and lead path are flexible; actual pad copper, board thickness and output polarity
    require sample measurement.
open_questions:
- Resolve receiver length and check PCB thickness, winding and lead clearances, IC identity, polarity,
  pad centres and mounting provisions.
study_review:
  checked: '2026-12-30'
  option: 5V1A
  evidence: 5V1A selected. Seller option photograph identifies lower PCB as receiver, 2.35 x 1 cm, with
    coil on left and red/black output leads on right; upper shorter PCB is transmitter.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Receiver component face, coil left and output wires right; X right Y down from upper
  left.
electronics:
  function: Inductive wireless power receiver with attached coil and two output leads.
  seller_claims: 5 V 1 A receiver, subject to operating conditions and independent verification.
  unknowns: Polarity, current rating, coil connection net, IC marking and thermal limits unverified.
components:
- item: Solder lands
  quantity: 4
  marking: Two coil connections and red/black output leads
  status: unmatched
- item: Receiver coil
  quantity: 1
  marking: 38 mm OD, 28 mm ID, 1.3 mm thick per seller
  status: unmatched
- item: Output leads
  quantity: 2
  marking: Red and black; polarity unverified
  status: unmatched
- item: Controller
  quantity: 1
  marking: Eight-lead, unread
  status: unmatched
- item: Inductor
  quantity: 1
  marking: Unread
  status: unmatched
interface:
  kind: mixed
  mask: Green
  orientation: Receiver component face, coil left, output wires right.
  numbering: Each end top to bottom; study numbering only.
  row_order: Coil A/B; red/black output leads.
  placement: Connection centres estimated; flexible wires and coil not positioned rigidly.
  mounting_note: No dedicated mounting holes visible.
  land_location_note: Photos show attached leads, but copper and exact solder geometry are unknown; four
    location-only markers.
  model_note: IC envelope and markers illustrative. Coil remains separate flexible component.
  pinout_note: Verify lead polarity and coil connections on actual unit.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1
    - 1
    pad1_mm:
    - 1.2
    - 3
    pitch_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - COIL_A
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1
    - 1
    pad1_mm:
    - 1.2
    - 7
    pitch_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - COIL_B
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1
    - 1
    pad1_mm:
    - 22.3
    - 3
    pitch_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - RED
    label_edge: right
  - ref: J4
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1
    - 1
    pad1_mm:
    - 22.3
    - 7
    pitch_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - BLACK
    label_edge: right
  pin_names:
    COIL_A: Coil A
    COIL_B: Coil B
    RED: Red
    BLACK: Black
  pin_descriptions:
    COIL_A: One winding connection; exact net and position unverified.
    COIL_B: Other winding connection; exact net and position unverified.
    RED: Red output lead; polarity unverified.
    BLACK: Black output lead; polarity unverified.
  survey:
  - - Function
    - Inductive receiver
  - - PCB
    - 23.5 x 10 mm seller image
  - - Coil
    - 38 mm OD seller claim
  - - Output
    - Red and black leads; polarity unverified
study_geometry:
  basis: IC box and contact relief illustrative; off-board flexible coil and wires not rigidly modelled.
  contact_relief_mm: 0.05
  boxes:
  - - Controller
    - charcoal
    - 12
    - 5
    - 0
    - 5
    - 4
    - 1.8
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
| Solder lands · Two coil connections and red/black output leads | unmatched |
| Receiver coil · 38 mm OD, 28 mm ID, 1.3 mm thick per seller | unmatched |
| Output leads · Red and black; polarity unverified | unmatched |
| Controller · Eight-lead, unread | unmatched |
| Inductor · Unread | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
