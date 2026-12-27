<!-- oomp:readme:start -->
# Four-channel bidirectional logic level shifter

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS 3.3V to 5V four-channel board

Twelve drawing-only positions; actual copper, drills and loose headers omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/logic_level_shifter/bidirectional/4_channel/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012826711321.html)

## Details

[oom.lt/5b9e1f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress) · BIP39 **fortune valley shove bachelor** · MD5-6 `5B9E1F`

PCB outline · 15 × 12.8 mm<br>
[Part folder](./) · `electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: logic_level_shifter
taxonomy_5: bidirectional
taxonomy_6: 4_channel
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 94
webpage_aliexpress: https://www.aliexpress.com/item/1005012826711321.html
part_number_aliexpress: '1005012826711321'
sources:
  listing: https://www.aliexpress.com/item/1005012826711321.html
title: Four-channel bidirectional logic level shifter
description: Blue four-channel level shifter with two parallel six-position header rows.
variant: 1PCS 3.3V to 5V four-channel board
identity_evidence: Seller identifies four-channel bidirectional converter and pictures a blue dual-row
  board.
breakout_pcb_width: 15
breakout_pcb_height: 12.8
geometry_evidence:
  seller: Gallery 1 labels selected blue board 15 x 12.8 mm; thickness 1.6 mm and square outline assumed.
  photo_estimate: Gallery 2 near-face-on rear board bounds approximately x198..295, y234..312 pixels.
    Six centres span x207..288 and row centres y239 and 304; 15/97 and 12.8/78 mm per pixel give pitch
    approximately 2.50 mm, row centres y0.8 and y11.5, and first centre x1.1 after reversing rear X. Estimation
    uncertainty is at least one pixel plus seller/image distortion. Board edges require specimen measurement.
  limits: Rows are exposed holes with loose header strip. Actual copper, drill sizes, electrical mapping,
    local axes and pair wiring need sample verification. Regulator and LED claims are disputed.
listing_review:
  checked: '2026-12-22'
  item: '1005012826711321'
  store: Nextronics Store
  selected_variant: 1PCS
  source: Exact AliExpress listing in visible in-app browser and dimensioned main image.
  observations:
  - Blue PCB has two rows of six holes and a separate strip of header pins.
  - Seller image labels the PCB 15 by 12.8 mm.
  conflicts:
  - Seller description claims an onboard 3.3 V LDO, LED and reverse protection, whereas selected image
    appears to show four MOSFETs and resistors; fitted regulation and required supply connections are
    unconfirmed.
open_questions:
- Verify pin pitch, row separation, signal order, component markings and seller dimensions.
- Resolve whether the selected board has an onboard regulator or needs both low- and high-voltage supplies.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side up, row 1 at top and row 2 at bottom; X right, Y down from board upper
  left, mm.
study_review:
  checked: '2026-12-23'
  option: 'Color: 1PCS'
  evidence:
  - Gallery 1 states 15 x 12.8 mm on the blue board, shows two six-position rows and a separate header
    strip.
  - Gallery 2 shows both rear rows, each six centres. Labels are left positional because the low-resolution
    images and conflicting seller description do not establish every physical signal.
  uncertainty: Verify all row labels, centres, copper and drills, loose header fit and whether separate
    supplies are required.
electronics:
  function: Four-channel bidirectional logic level shifter, function per seller.
  placement_assumption: Component face up, two six-position rows at top and bottom. Rear view mirrored
    once.
  matching_notes: The header strip is loose. The contact holes have no established copper or drill geometry;
    each row is represented by six surveyed locations only.
  unknowns: Actual row functions, continuity, supply requirements and claimed regulator and LED.
components:
- item: Solder lands
  quantity: 12
  marking: Two six-position rows; individual labels not securely readable
  status: unmatched
- item: Loose header strip
  quantity: 1
  marking: Two rows of six holes; pitch not independently verified
  status: unmatched
- item: Transistors and resistors
  marking: Four apparent transistor packages and resistors; markings unknown
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, two rows at top and bottom; rear mirrored once.
  numbering: Each row numbers locations left to right, component-side view.
  row_order: J1 and J2 are positional aliases, not verified signal names.
  placement: Seller dimension and rear image give approximate 2.50 mm contact pitch and 10.7 mm row separation.
  mounting_note: No separate mounting bores visible.
  model_note: Twelve drawing-only positions; actual copper, drills and loose headers omitted.
  pinout_note: All positions are positional aliases; verify actual supply and channel mapping before connecting.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Solder lands
    location_only: true
    location_basis: Six exposed hole centres visible on rear; copper and drills unknown. Header is supplied
      loose.
    pad1_mm:
    - 1.1
    - 0.8
    pitch_mm: 2.5
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J1P1
    - J1P2
    - J1P3
    - J1P4
    - J1P5
    - J1P6
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Solder lands
    location_only: true
    location_basis: Six exposed hole centres visible on rear; copper and drills unknown. Header is supplied
      loose.
    pad1_mm:
    - 1.1
    - 11.5
    pitch_mm: 2.5
    marker_mm: 0.7
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J2P1
    - J2P2
    - J2P3
    - J2P4
    - J2P5
    - J2P6
    label_edge: bottom
  pin_descriptions:
    J1P1: Physical location only; channel or supply function unverified.
    J1P2: Physical location only; channel or supply function unverified.
    J1P3: Physical location only; channel or supply function unverified.
    J1P4: Physical location only; channel or supply function unverified.
    J1P5: Physical location only; channel or supply function unverified.
    J1P6: Physical location only; channel or supply function unverified.
    J2P1: Physical location only; channel or supply function unverified.
    J2P2: Physical location only; channel or supply function unverified.
    J2P3: Physical location only; channel or supply function unverified.
    J2P4: Physical location only; channel or supply function unverified.
    J2P5: Physical location only; channel or supply function unverified.
    J2P6: Physical location only; channel or supply function unverified.
  survey:
  - - Contacts
    - Two rows of six; positions only
  - - Headers
    - Loose strip omitted
  - - Outline
    - Seller 15 x 12.8 mm; verify
  - - Supplies
    - Regulator claim unverified
study_geometry:
  contact_relief_mm: 0.04
  basis: Twelve marker circles and 0.04 mm relief are illustrative positions, not copper or drill dimensions.
    Transistors and loose headers omitted.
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
| Solder lands · Two six-position rows; individual labels not securely readable | unmatched |
| Loose header strip · Two rows of six holes; pitch not independently verified | unmatched |
| Transistors and resistors · Four apparent transistor packages and resistors; markings unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
