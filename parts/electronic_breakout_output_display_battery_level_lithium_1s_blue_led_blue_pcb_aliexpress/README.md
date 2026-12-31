<!-- oomp:readme:start -->
# 1S four-bar lithium battery indicator

AI-generated CAD images and instructions. Errors possible.

## Summary

1S 3.7V blue

Rectangular envelope and contact positions are provisional. The display overhangs the PCB; end tabs and drill geometry need verification.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/battery_level/lithium/1s/blue_led/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012418318503.html)

## Details

[oom.lt/bf456b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_battery_level_lithium_1s_blue_led_blue_pcb_aliexpress) · BIP39 **satisfy clip unfold today** · MD5-6 `BF456B`

PCB outline · 43.5 × 17 mm<br>
[Part folder](./) · `electronic_breakout_output_display_battery_level_lithium_1s_blue_led_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: battery_level
taxonomy_6: lithium
taxonomy_7: 1s
taxonomy_8: blue_led
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N052
webpage_aliexpress: https://www.aliexpress.com/item/1005012418318503.html
part_number_aliexpress: '1005012418318503'
sources:
  listing: https://www.aliexpress.com/item/1005012418318503.html
title: 1S four-bar lithium battery indicator
description: Fixed single-cell battery level display with a red battery outline and four blue bars.
variant: 1S 3.7V blue
identity_evidence: 1S 3.7V blue in gallery 8 explicitly labelled 3.7 V and 4.2 V. Blue PCB with two end
  tabs and a black rectangular display differs from the adjustable green PCB option.
listing_review:
  checked: '2026-12-29'
  item: '1005012418318503'
  store: Shop1105387042 Store
  selected_variant: 1S 3.7V blue
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 5 and description 5–6 show 36 mm between M2 fixing centres, two holes and 31.3 × 20 × 8 mm
    display. Plus and minus pads are marked at one end.
  - Seller lists one through four bars above 3.3, 3.5, 3.7 and 3.9 V respectively for one cell. Voltage
    indication is not a measured capacity.
  conflicts:
  - Both 41.5 and 43.5 mm labels appear on the stepped PCB dimension line. Confirm the tab extent before
    CAD.
breakout_pcb_width: 43.5
breakout_pcb_height: 17
geometry_evidence: Gallery 5 and panels 5–6. Interpret longer dimension as overall including tabs, 41.5
  mm as shoulder length, short edge 17 mm. Provisional, no tolerances. Display overhangs PCB. Thickness
  1.6 mm and square rectangular outline are illustrative; actual tabs and display overhang require checking.
outline_observations:
  mounting_spacing_mm: 36
  fastener_label: M2
  reference: Gallery 5 along long axis.
open_questions:
- Check end tabs, drill diameter, absolute fixing offsets, pad roles and unmarked IC. Verify thresholds
  for the blue 1S revision.
study_review:
  checked: '2026-12-29'
  option: 1S 3.7V blue
  evidence: Live Shop1105387042 listing has 1S 3.7V blue selected. Its selected image shows the blue two-tab
    board and four-bar battery display, distinct from the green adjustable version.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Display facing up, solder pads to the left; X right and Y down.
electronics:
  function: Four-bar 1S lithium battery voltage indicator.
  matching_notes: Seller describes 3.7 V nominal and 4.2 V charged.
  unknowns: Controller identity, pad polarity order and exact thresholds unverified.
components:
- item: Battery input pads
  quantity: 2
  marking: Plus and minus, order unverified
  status: unmatched
- item: Four-bar display
  quantity: 1
  marking: Blue display
  status: unmatched
- item: Indicator controller
  quantity: 1
  marking: Unverified
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Display facing up, battery pads to the left.
  numbering: Input pads top to bottom; polarity order unverified.
  row_order: Input pad pair.
  placement: Location markers only.
  mounting_note: Two end mounting tabs with 36 mm between M2 fixing centres reported by seller. Hole diameter
    and absolute centres are unverified and omitted.
  model_note: Rectangular envelope and contact positions are provisional. The display overhangs the PCB;
    end tabs and drill geometry need verification.
  pinout_note: One input pad is positive and one is negative; verify their order on the physical board
    before wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Battery input pads
    location_only: true
    location_basis: Estimated from selected listing photograph; dimensions, pitch and orientation require
      confirmation.
    face: front
    pad1_mm:
    - 2.5
    - 6.0
    pitch_mm: 5.0
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - P1
    - P2
    label_edge: left
  pin_names:
    P1: P1
    P2: P2
  pin_descriptions:
    P1: Battery input pad; positive or negative assignment unverified.
    P2: Other battery input pad; positive or negative assignment unverified.
  survey:
  - - Battery
    - 1S lithium, 3.7 V nominal
  - - Display
    - Four blue bars
  - - Mounting
    - 36 mm reported centres
  - - Polarity
    - Verify before wiring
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
| Battery input pads · Plus and minus, order unverified | unmatched |
| Four-bar display · Blue display | unmatched |
| Indicator controller · Unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
