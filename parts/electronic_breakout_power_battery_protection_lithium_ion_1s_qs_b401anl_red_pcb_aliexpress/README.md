<!-- oomp:readme:start -->
# QS-B401ANL 1S Li-ion protection board

AI-generated CAD images and instructions. Errors possible.

## Summary

1S 1PCS

Markers and MOSFET envelopes illustrative; no manufacturing copper.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_protection/lithium_ion/1s/qs_b401anl/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012683640316.html)

## Details

[oom.lt/fdcdd4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress) · BIP39 **worry huge admit card** · MD5-6 `FDCDD4`

PCB outline · 23.6 × 11.3 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_protection_lithium_ion_1s_qs_b401anl_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_protection
taxonomy_5: lithium_ion
taxonomy_6: 1s
taxonomy_7: qs_b401anl
taxonomy_8: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N123
webpage_aliexpress: https://www.aliexpress.com/item/1005012683640316.html
part_number_aliexpress: '1005012683640316'
sources:
  listing: https://www.aliexpress.com/item/1005012683640316.html
title: QS-B401ANL 1S Li-ion protection board
description: Single-series lithium battery protection module with solder pads and two power MOSFETs.
variant: 1S 1PCS
identity_evidence: 1S 1PCS selected. Gallery 6 and panel 3 match gallery 4. One B+ pad, B− and C−, no
  midpoint. Seller names QS-B401ANL-20A for 1S. Gallery 7 is separate two-cell layout.
listing_review:
  checked: '2026-12-29'
  item: '1005012683640316'
  store: Shop1105387042 Store
  selected_variant: 1S 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Panel 1 specifies 3.6/3.7 V polymer cell family, title Li-ion 18650. Gallery 6 shows KIA MOS KND2803A
    marking, two opposing tabs, six-lead control IC and 101 and 102 resistors.
  conflicts:
  - Title mixes channel options and current claims. Model suffix does not establish safe operating limits.
    Reverse in gallery 2 has two positive-side pads and may belong to 2S.
observed_interface:
  reference: Gallery 6 as shown, labels upside down, control IC at top
  labels: B+ upper left, B− lower left, C− upper right. Do not infer other nets.
open_questions:
- Obtain scaled same-option front and rear views, establish pad sizes and net continuity, identify control
  IC and verify chemistry, limits and thermal constraints independently.
study_review:
  checked: '2026-12-29'
  option: 1S 1PCS
  evidence: Selected 1S 1PCS gallery shows red QS-B401ANL-20A board with three marked pads and two KND2803A
    MOSFETs. Supplementary product photographs show the same layout and board marking; its dimensions
    are 23.6 x 11.3 x 3.4 mm overall.
breakout_pcb_width: 23.6
breakout_pcb_height: 11.3
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, control IC at top, B+ and B− left and C− right; X right, Y down from
  upper left.
geometry_evidence:
  source: https://www.bargainbasement.club/electronics-and-smart-devices/electronic-components/battery-charging-boards/1s-qs-b401anl-20a-high-current-ternary-polymer-lithium-battery-protection-board-10a-20a-generic-product-battery-charging-boards
  basis: Supplementary same-marking listing gives 23.6 x 11.3 x 3.4 mm overall; PCB outline taken as 23.6
    x 11.3 mm provisionally. Pad centres estimated from gallery relative to outline; simple markers do
    not represent copper geometry. PCB thickness and component envelope illustrative.
  uncertainty: Verify PCB edges, pad extents and position and overall height against a physical sample.
electronics:
  function: Single-series lithium-ion protection module.
  matching_notes: Markings B+, B− and C− indicate battery positive, battery negative and charger negative
    respectively according to supplementary listing.
  unknowns: Actual controller marking, protection thresholds, continuous current, heat dissipation, load
    connection and chemistry limits require independent verification.
components:
- item: Solder lands
  quantity: 3
  marking: B+ B− C−
  status: unmatched
- item: Power MOSFET
  quantity: 2
  marking: KND2803A
  status: unmatched
- item: Protection controller
  quantity: 1
  marking: Unread six-lead package
  status: unmatched
- item: Chip resistors and passives
  marking: 101 and 102 visible
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component face, control IC top; B+ and B− left, C− right.
  numbering: Three individual lands; study numbering only.
  row_order: B+ B− C−.
  placement: Approximate locations from selected gallery; markers are not copper extents.
  mounting_note: No dedicated mounting holes observed.
  land_location_note: Photos establish approximate three land locations but not exact copper shapes or
    dimensions. Schematic contacts and drawing markers only.
  model_note: Markers and MOSFET envelopes illustrative; no manufacturing copper.
  pinout_note: Verify polarity, load connection and operating limits on actual board.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 2.4
    - 2.7
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - B_POS
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 2.4
    - 8.6
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - B_NEG
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    inventory_item: Solder lands
    location_only: true
    outline: rect
    size_mm:
    - 1.5
    - 1.5
    pad1_mm:
    - 21.2
    - 2.7
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - C_NEG
    label_edge: right
  pin_names:
    B_POS: B+
    B_NEG: B−
    C_NEG: C−
  pin_descriptions:
    B_POS: Battery positive pad per marking; load positive connection requires verification.
    B_NEG: Battery negative pad per marking.
    C_NEG: Charger negative pad per marking; load negative connection requires verification.
  survey:
  - - Function
    - 1S lithium battery protection
  - - Contacts
    - Three separate solder lands
  - - Geometry
    - Same-marking seller dimensions; contact centres estimated
  - - Limits
    - Current and protection thresholds unverified
study_geometry:
  basis: Two MOSFET boxes estimated from photographs, height illustrative. Solder land relief is only
    a display marker.
  contact_relief_mm: 0.05
  boxes:
  - - MOSFET1
    - charcoal
    - 8
    - 5.8
    - 0
    - 5
    - 5
    - 1.8
  - - MOSFET2
    - charcoal
    - 15
    - 5.8
    - 0
    - 5
    - 5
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
| Solder lands · B+ B− C− | unmatched |
| Power MOSFET · KND2803A | unmatched |
| Protection controller · Unread six-lead package | unmatched |
| Chip resistors and passives · 101 and 102 visible | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
