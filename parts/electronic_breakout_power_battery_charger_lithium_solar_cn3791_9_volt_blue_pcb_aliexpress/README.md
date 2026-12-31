<!-- oomp:readme:start -->
# CN3791 solar charger for a 9 V panel

AI-generated CAD images and instructions. Errors possible.

## Summary

9V

Socket centres and pad row pitch are illustrative; no matched socket footprint.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/battery_charger/lithium/solar/cn3791/9_volt/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012217950914.html)

## Details

[oom.lt/20b494](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_charger_lithium_solar_cn3791_9_volt_blue_pcb_aliexpress) · BIP39 **camera pigeon demise canal** · MD5-6 `20B494`

PCB outline · 45 × 20 mm<br>
[Part folder](./) · `electronic_breakout_power_battery_charger_lithium_solar_cn3791_9_volt_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: battery_charger
taxonomy_5: lithium
taxonomy_6: solar
taxonomy_7: cn3791
taxonomy_8: 9_volt
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N076
webpage_aliexpress: https://www.aliexpress.com/item/1005012217950914.html
part_number_aliexpress: '1005012217950914'
sources:
  listing: https://www.aliexpress.com/item/1005012217950914.html
title: CN3791 solar charger for a 9 V panel
description: Blue single-cell charger with paired input and battery sockets, status indicators and a four-pad
  connection row.
variant: 9V
identity_evidence: 9V selected in gallery 7 and panel 3. Gallery 2 reverse reads CN3791 MPPT Solar Charger
  v1.0 and has a 9V tick. Four two-pin sockets distinguish this design from the Micro-USB CN3065. Exclude
  the other voltage options.
listing_review:
  checked: '2026-12-29'
  item: '1005012217950914'
  store: Susan Digital Store
  selected_variant: 9V
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Photos show an apparent HW-032 legend, R050 shunt, 100 inductor, 47 50V capacitor, OK and CH indicators.
    Seller describes PH2.0/JST connections and nominal single-cell output.
  conflicts:
  - Generic specifications show Rated Voltage 12V for every choice. Option readback, 9V badge and reverse
    tick support 9V. Front photography is reused, so divider population and actual voltage are unverified.
breakout_pcb_width: 45
breakout_pcb_height: 20
geometry_evidence: Panel 1 arrows, gallery 6 and seller dimensions. Long edge horizontal, no tolerance.
  Seller weight 8.85 g includes leads. Thickness, square corners and connector centres are provisional
  estimates. Seller describes PH2.0 sockets, but polarity and spacing must be checked.
observed_interface:
  reference: Gallery 7 component view, pads at top.
  top_left_to_right: BAT GND GND VCC
  left: Two BAT sockets
  right: Two IN sockets
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S5f6fa08f87644ce2a7d3043517466ce3R.pdf
  status: Unverified listing link.
open_questions:
- Check programming resistors, HW marking, charger current, pad and socket geometry, polarity and matching
  manual.
study_review:
  checked: '2026-12-29'
  option: 9V
  evidence: Live Susan Digital listing has 9V selected. Blue CN3791 carrier has two battery sockets, two
    input sockets and a separate pad row.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, four pads at top, BAT sockets left and IN sockets right; X right and
  Y down.
electronics:
  function: Solar charger for nominal single lithium cell, 9 V panel option.
  matching_notes: Selected 9V, but front images reused and divider programming unverified.
  unknowns: Charge current, panel operating point, protection and socket polarity unverified.
components:
- item: Battery sockets
  quantity: 2
  marking: BAT
  status: unmatched
- item: Solar input sockets
  quantity: 2
  marking: IN
  status: unmatched
- item: Solder contacts
  quantity: 4
  marking: BAT GND GND VCC
  status: unmatched
- item: Charge controller
  quantity: 1
  marking: CN3791 per seller
  status: unmatched
- item: Inductor
  quantity: 1
  marking: '100'
  status: unmatched
- item: Status LEDs
  quantity: 2
  marking: OK CH
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Pad row at top; BAT sockets left, IN sockets right.
  numbering: Sockets top to bottom, pad row left to right.
  row_order: Battery sockets, input sockets, solder pads.
  placement: Location markers only.
  mounting_note: No dedicated mounting holes identified in listing photographs.
  model_note: Socket centres and pad row pitch are illustrative; no matched socket footprint.
  pinout_note: Socket pin polarity and duplicate connections require confirmation before power is applied.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Battery sockets
    location_only: true
    location_basis: Estimated from selected photo; seller describes PH2.0 sockets. Verify pitch, centre
      and polarity.
    face: front
    pad1_mm:
    - 3
    - 4
    pitch_mm: 2
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - B11
    - B12
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Battery sockets
    location_only: true
    location_basis: Estimated from selected photo; seller describes PH2.0 sockets. Verify pitch, centre
      and polarity.
    face: front
    pad1_mm:
    - 3
    - 12
    pitch_mm: 2
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - B21
    - B22
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solar input sockets
    location_only: true
    location_basis: Estimated from selected photo; seller describes PH2.0 sockets. Verify pitch, centre
      and polarity.
    face: front
    pad1_mm:
    - 42
    - 4
    pitch_mm: 2
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - I11
    - I12
    label_edge: right
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solar input sockets
    location_only: true
    location_basis: Estimated from selected photo; seller describes PH2.0 sockets. Verify pitch, centre
      and polarity.
    face: front
    pad1_mm:
    - 42
    - 12
    pitch_mm: 2
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - I21
    - I22
    label_edge: right
  - ref: J5
    family: contact_row
    id: study_contact_row_4
    inventory_item: Solder contacts
    location_only: true
    location_basis: Estimated from photo; pitch and pad centre unmeasured.
    face: front
    pad1_mm:
    - 18
    - 1.8
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - BAT
    - GND1
    - GND2
    - VCC
    label_edge: top
  pin_names:
    B11: B11
    B12: B12
    B21: B21
    B22: B22
    I11: I11
    I12: I12
    I21: I21
    I22: I22
    BAT: BAT
    GND1: GND
    GND2: GND
    VCC: VCC
  pin_descriptions:
    B11: Battery socket contact; polarity and connection unverified.
    B12: Battery socket contact; polarity and connection unverified.
    B21: Battery socket contact; polarity and connection unverified.
    B22: Battery socket contact; polarity and connection unverified.
    I11: Input socket contact; polarity and connection unverified.
    I12: Input socket contact; polarity and connection unverified.
    I21: Input socket contact; polarity and connection unverified.
    I22: Input socket contact; polarity and connection unverified.
    BAT: Battery pad label; verify polarity and voltage.
    GND1: First ground pad label; connectivity unverified.
    GND2: Second ground pad label; connectivity unverified.
    VCC: Input supply pad label; confirm voltage.
  survey:
  - - Option
    - 9 V panel
  - - Battery
    - Single lithium cell per seller
  - - Sockets
    - Four two-pin
  - - Polarity
    - Verify each socket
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
| Battery sockets · BAT | unmatched |
| Solar input sockets · IN | unmatched |
| Solder contacts · BAT GND GND VCC | unmatched |
| Charge controller · CN3791 per seller | unmatched |
| Inductor · 100 | unmatched |
| Status LEDs · OK CH | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
