<!-- oomp:readme:start -->
# XY-LPWM LCD pulse generator

AI-generated CAD images and instructions. Errors possible.

## Summary

XY-LPWM LCD generator module

Display and button envelopes approximate; copper and actual contacts not modelled.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/waveform_generator/pwm/xy_lpwm/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009718608121.html)

## Details

[oom.lt/d31b9c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress) · BIP39 **spread table dentist thought** · MD5-6 `D31B9C`

PCB outline · 52 × 32 mm<br>
[Part folder](./) · `electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: waveform_generator
taxonomy_5: pwm
taxonomy_6: xy_lpwm
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N137
webpage_aliexpress: https://www.aliexpress.com/item/1005009718608121.html
part_number_aliexpress: '1005009718608121'
sources:
  listing: https://www.aliexpress.com/item/1005009718608121.html
title: XY-LPWM LCD pulse generator
description: Adjustable PWM source with an LCD, frequency and duty buttons and serial control.
variant: XY-LPWM LCD generator module
identity_evidence: Single XY-LPWM module. Gallery 3 FREQ and DUTY key pairs, power and output banks on
  opposite sides. Separate from AD9833 DDS and MOSFET switches.
listing_review:
  checked: '2026-12-29'
  item: '1005009718608121'
  store: Module Maker Space Co., Ltd Store
  selected_variant: XY-LPWM LCD generator module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 2 shows four corner holes, two unmarked ICs, inner pad groups, J3 and a 1001 resistor. Seller
    specifies 1 Hz–150 kHz and serial 9600 8N1.
  conflicts:
  - Two PWM pads do not establish two independent outputs. Power bank inner positions lack individual
    labels.
breakout_pcb_width: 52
breakout_pcb_height: 32
geometry_evidence:
  basis: Seller gallery 4 specifies 52 x 32 mm. Hole centres approximately 2 mm inset and bores 2 mm estimated
    from photos. Contact groups and pitch (assumed 2.54 mm) are provisional photo estimates. Thickness,
    display, button heights and corner radius illustrative.
  uncertainty: Verify locations, pitch, hole diameters and component heights on a sample.
observed_interface:
  reference: Gallery 3 button face top to bottom. Rear J3 read from square pad in gallery 2.
  left_upper: VIN+ ? ? VIN−
  left_lower_j3: GND TXD RXD
  right: PWM PWM GND GND
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S8c9410d00c7f4bb69320ffc08490a036s.pdf
  status: Unverified listing link.
open_questions:
- Verify bore geometry, pad pitch and offsets, LCD and button heights, IC identities, duplicated terminals
  and serial voltage.
study_review:
  checked: '2026-12-30'
  option: XY-LPWM LCD generator module
  evidence: Single XY-LPWM option. Gallery 4 gives 52 x 32 mm PCB, LCD and four buttons. Front has four-position
    power and output groups, rear J3 serial contacts and four corner holes.
thickness_mm: 1.6
corner_radius_mm: 0.7
mounting_holes:
- - -24
  - 14
- - 24
  - 14
- - -24
  - -14
- - 24
  - -14
hole_diameter_mm: 2.0
coordinate_system: Front, LCD upper centre and buttons lower; contacts top-left X right Y down; holes
  centred X right Y up.
electronics:
  function: Adjustable-frequency and duty-cycle pulse generator with LCD and serial interface.
  unknowns: Power input inner pad functions, serial levels, output continuity and operating voltage limits
    require independent verification.
components:
- item: Power contacts
  quantity: 4
  marking: VIN+ unknown unknown VIN−
  status: unmatched
- item: Output contacts
  quantity: 4
  marking: PWM PWM GND GND
  status: unmatched
- item: Serial contacts
  quantity: 3
  marking: GND TXD RXD, J3
  status: unmatched
- item: LCD
  quantity: 1
  marking: Frequency and duty display
  status: unmatched
- item: Buttons
  quantity: 4
  marking: Frequency and duty plus/minus
  status: unmatched
- item: Mounting holes
  quantity: 4
  marking: Corners
  status: unmatched
- item: ICs and passives
  marking: Unmarked ICs and 1001 resistor
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Front, display above and buttons below.
  numbering: Each group top to bottom.
  row_order: Power VIN+ ? ? VIN−; output PWM PWM GND GND; serial GND TXD RXD.
  placement: Locations estimated; serial group projected from reverse, verify on hardware.
  mounting_note: Four estimated corner holes.
  model_note: Display and button envelopes approximate; copper and actual contacts not modelled.
  pinout_note: Unlabelled contacts and continuity unverified.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Power contacts
    location_only: true
    location_basis: Estimated from dimensioned gallery; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 3
    - 5
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VIN_POS
    - P2
    - P3
    - VIN_NEG
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Output contacts
    location_only: true
    location_basis: Estimated from dimensioned gallery; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 49
    - 5
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - PWM1
    - PWM2
    - GND1
    - GND2
    label_edge: right
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Serial contacts
    location_only: true
    location_basis: Estimated from dimensioned gallery; 2.54 mm pitch assumed.
    face: front
    pad1_mm:
    - 3
    - 18
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - SER_GND
    - TXD
    - RXD
    label_edge: left
  pin_names:
    VIN_POS: VIN+
    P2: '? 2'
    P3: '? 3'
    VIN_NEG: VIN−
    PWM1: PWM 1
    PWM2: PWM 2
    GND1: GND 1
    GND2: GND 2
    SER_GND: GND
    TXD: TXD
    RXD: RXD
  pin_descriptions:
    VIN_POS: Power positive per marking; input limits unverified.
    P2: Unlabelled power-side contact; function and continuity unverified.
    P3: Unlabelled power-side contact; function and continuity unverified.
    VIN_NEG: Power negative per marking.
    PWM1: PWM-marked output; verify continuity and level.
    PWM2: Second PWM-marked contact; independence unverified.
    GND1: Ground-marked contact; verify continuity.
    GND2: Second ground-marked contact; verify continuity.
    SER_GND: Serial ground per rear J3 marking.
    TXD: Serial transmit per rear J3 marking; voltage unverified.
    RXD: Serial receive per rear J3 marking; voltage unverified.
  survey:
  - - Function
    - PWM generator
  - - Controls
    - Four buttons and LCD
  - - Interfaces
    - Power, PWM and serial
  - - Geometry
    - Seller outline; positions estimated
study_geometry:
  basis: Display and button bodies estimated from photograph; heights and screen opening illustrative.
  boxes:
  - - Display
    - charcoal
    - 26
    - 11
    - 0
    - 31
    - 15
    - 4
  - - Button1
    - white
    - 10
    - 26
    - 0
    - 5
    - 4
    - 2
  - - Button2
    - white
    - 20
    - 26
    - 0
    - 5
    - 4
    - 2
  - - Button3
    - white
    - 31
    - 26
    - 0
    - 5
    - 4
    - 2
  - - Button4
    - white
    - 41
    - 26
    - 0
    - 5
    - 4
    - 2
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
| Power contacts · VIN+ unknown unknown VIN− | unmatched |
| Output contacts · PWM PWM GND GND | unmatched |
| Serial contacts · GND TXD RXD, J3 | unmatched |
| LCD · Frequency and duty display | unmatched |
| Buttons · Frequency and duty plus/minus | unmatched |
| Mounting holes · Corners | unmatched |
| ICs and passives · Unmarked ICs and 1001 resistor | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
