<!-- oomp:readme:start -->
# HW-773 USB-C PD source V0.0.0

AI-generated CAD images and instructions. Errors possible.

## Summary

Black

USB-C connector is inventoried but its pins and outline are not modelled. Overall and pad geometry provisional.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/usb_c_pd_source/hw_773/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010763555470.html)

## Details

[oom.lt/accbd1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_usb_c_pd_source_hw_773_black_pcb_aliexpress) · BIP39 **proud future layer satoshi** · MD5-6 `ACCBD1`

PCB outline · 32.2 × 20.2 mm<br>
[Part folder](./) · `electronic_breakout_power_usb_c_pd_source_hw_773_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: usb_c_pd_source
taxonomy_5: hw_773
taxonomy_6: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N058
webpage_aliexpress: https://www.aliexpress.com/item/1005010763555470.html
part_number_aliexpress: '1005010763555470'
sources:
  listing: https://www.aliexpress.com/item/1005010763555470.html
title: HW-773 USB-C PD source V0.0.0
description: DC-fed USB-C charging output board with a large inductor, two electrolytics and an output
  indicator.
variant: Black
identity_evidence: Black in gallery 5 and 7 reads HW-773 V0.0.0. Panel 9 labels Type-C Output Connector
  and shows a DC supply feeding the pads. Reverse reads DC 8-30V and UP TO 65W. Distinct from the registered
  selectable-voltage sink trigger.
listing_review:
  checked: '2026-12-29'
  item: '1005010763555470'
  store: 3C-top-world Store
  selected_variant: Black
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 5 shows a 220 inductor, cans marked 100 35V and 220 25V and four open side notches. No dedicated
    closed mounting holes identified.
  - Seller claims negotiated 3.3–20 V and up to 65 W, requires higher input than output and warns against
    input hot-plugging. Claims untested.
  conflicts:
  - Seller gives product size 32.20 × 20.20 × 5.00 mm with a generic 1–2 cm measurement disclaimer. Do
    not use 5 mm as PCB thickness or verified component clearance.
breakout_pcb_width: 32.2
breakout_pcb_height: 20.2
geometry_evidence: Provisional seller product dimensions in mm, gallery 5 orientation with USB left. Aspect
  consistent with panel 10, board-only extent and tolerance need verification. Thickness 1.6 mm and square
  outline are illustrative. Pad centres and pitch estimated; side notches omitted.
observed_interface:
  reference: Panel 9 component view, USB-C at left.
  right_top_down: DC negative, DC positive
  left: USB-C output, blue indicator above
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sc5223c31ba934394b36c42168d17a40bK.pdf
  status: Unverified listing link.
open_questions:
- Determine board-only length, socket projection and tabs, notch geometry, input pad dimensions, controller
  marking and supported profiles.
study_review:
  checked: '2026-12-29'
  option: Black
  evidence: Live 3C-top-world listing has Black selected and shows the HW-773 style USB-C source board
    with large 220 inductor and two electrolytics.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, USB-C output left and DC input pads right; X right, Y down.
electronics:
  function: DC-fed USB-C fast-charge source.
  matching_notes: Seller labels HW-773 and claims up to 65 W; profiles and limits untested.
  unknowns: Actual input range, output profiles, controller and thermal limits.
components:
- item: DC input pads
  quantity: 2
  marking: DC minus and plus
  status: unmatched
- item: USB-C connector
  quantity: 1
  marking: Type-C output
  status: unmatched
- item: Inductor
  quantity: 1
  marking: '220'
  status: unmatched
- item: Electrolytic capacitors
  quantity: 2
  marking: 100 35V and 220 25V
  status: unmatched
- item: Controller
  quantity: 1
  marking: Unverified
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: USB-C output left, DC input right.
  numbering: Input pads top to bottom in seller panel 9.
  row_order: DC input pair.
  placement: Approximate input contacts.
  mounting_note: Four side notches visible, no closed mounting holes identified. Notch dimensions unknown.
  model_note: USB-C connector is inventoried but its pins and outline are not modelled. Overall and pad
    geometry provisional.
  pinout_note: Verify supply polarity and limitations on the physical unit before connecting.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: DC input pads
    location_only: true
    location_basis: Estimated from selected listing photo, not measured.
    face: front
    pad1_mm:
    - 30.5
    - 4.0
    pitch_mm: 12.0
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - DC_N
    - DC_P
    label_edge: right
  pin_names:
    DC_N: DC −
    DC_P: DC +
  pin_descriptions:
    DC_N: Negative DC supply pad per seller panel; verify actual marking.
    DC_P: Positive DC supply pad per seller panel; verify actual marking and range.
  survey:
  - - Input
    - DC, seller claims 8–30 V
  - - Output
    - USB-C source
  - - Notches
    - Four, unmeasured
  - - Power
    - Claims unverified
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
| DC input pads · DC minus and plus | unmatched |
| USB-C connector · Type-C output | unmatched |
| Inductor · 220 | unmatched |
| Electrolytic capacitors · 100 35V and 220 25V | unmatched |
| Controller · Unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
