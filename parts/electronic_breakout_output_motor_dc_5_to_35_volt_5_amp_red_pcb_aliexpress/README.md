<!-- oomp:readme:start -->
# DC motor speed controller · PWM

AI-generated CAD images and instructions. Errors possible.

## Summary

Red PCB with switched rotary control and a blue four-way terminal. Sold as a pack of three. The inventory describes one board.

Photo-based fit study with approximate component shapes. Check the two mounting holes, pin order and clearances on a sample. No internal circuit is modelled.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/5_to_35_volt_5_amp/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006501277429.html)

## Details

[oom.lt/d689e4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress) · BIP39 **story execute absurd hill** · MD5-6 `D689E4` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_30_5_mm_width_26_5_mm_height_red_pcb_aliexpress)

PCB outline · 30.5 × 26.5 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: 5_to_35_volt_5_amp
taxonomy_7: red_pcb
taxonomy_14: aliexpress
webpage_aliexpress: https://www.aliexpress.com/item/1005006501277429.html
title: DC motor speed controller · PWM
part_number_aliexpress: '1005006501277429'
variant: Red PCB with switched rotary control and a blue four-way terminal. Sold as a pack of three. The inventory describes one board.
identity_evidence: >-
  The configured AliExpress page loaded in the in-app browser on 2026-12-20.
  UMLIFE Store displayed the 3pcs option under AOKIN. The first image shows three modules.
  The second pairs top and reverse views. No revision or actual manufacturer was legible.
sources:
  listing: https://www.aliexpress.com/item/1005006501277429.html
  manual_link_only: https://ae-pic-a1.aliexpress-media.com/kf/S80e04c6699044c67ac16282b1ac37108f.pdf
listing_review:
  checked: '2026-12-20'
  item: '1005006501277429'
  store: UMLIFE Store
  brand_on_listing: AOKIN
  selected_variant: 3pcs
  unit_of_record: one board
  source: Exact item viewed in the in-app browser. Seller gallery and expanded Description. The manual link was recorded only. AI overview excluded.
  observations:
    - '01 · Three red modules. The green radial can lies on its side and the blue terminal faces away from the knob.'
    - '02 · Reverse view shows two mounting bores flanking four terminal joints. Five control joints, two capacitor joints and small vias are visible. No large holes at the control end.'
    - '03 · Component view with knob up. Indicator at upper left, motor on left two terminals and power on right two. Q1 appears marked D4184. D4 is adjacent.'
    - '04 · Dimensions shown as 30, 26 and 15 mm. The 7 mm hole arrow points at the control bushing. It is not a PCB drill diameter.'
    - '05 · Battery and motor example has the control facing down. Use the silk in image 02 for signs, not lead colours.'
    - '06 · Bare splined shaft shown without knob. The 5 mm arrow follows the thread. Meaning unconfirmed. U1 sits underneath the capacitor. D1 and D3 are close to the control.'
  conflicts:
    - The title and expanded description say 5–35 V. Image 03 and underside say 4.5–35 V. Minimum input remains unverified.
    - The seller labels a specification as dissipation power in amperes and classifies the item as a buck regulator. Neither establishes circuit topology or power.
    - The seller claims continuous 5 A, 20 kHz PWM and 0–100% adjustment without test conditions. No operating or thermal limits were established.
    - The description mentions a default open shorting point. Its location and purpose are unclear.
shape: breakout_board
breakout_pcb_width: 30.5
breakout_pcb_height: 26.5
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.7
mounting_holes: [[-13, -10.25], [13, -10.25]]
coordinate_system: Component face, shaft up and terminal edge down. Hole centres in mm from PCB centre with +X right and +Y up. Drawing and envelope coordinates start at upper left with +Y down.
geometry_evidence: >-
  The model uses an outline of 30.5 × 26.5 mm. The seller image shows approximately 30 × 26 mm.
  The reverse image spans roughly 320 × 280 pixels. Hole centres sit about 25 pixels in from each side and 31 pixels above the terminal edge.
  The two visible holes give an estimated 26 mm span with 2.7 mm bores, unlike the legacy four-hole pattern. Check before drilling.
  Thickness and square corners are study assumptions. The panel bushing and knob overhang are excluded from PCB dimensions.
interface:
  kind: screw_terminal
  terminal_id: electronic_connector_terminal_block_5_mm_pitch_through_hole_4_pin_screw_terminal_1x04_p5_mm
  pitch_mm: 5
  pad_inset_mm: 3.5
  J1: [M-, M+, V+, V-]
  orientation: Top view with knob up and terminals down.
  numbering: J1 counts from left to right on the component side.
  row_order: The reverse image reads V-, V+, M+, M- from left to right with knob up. Mirror it once for the top view. Verify on a sample.
  placement: Four solder centres span about 163 of 320 pixels. The estimated pitch is about 5.2 mm. A centred 5 mm library terminal approximates that spacing. Check 5.08 mm and a pair of two-way blocks.
  legend: [Motor return, Motor positive, Supply positive, Supply return]
  body_rgb: [0.08, 0.36, 0.83]
  mask: Red
  model_note: Photo-based fit study with approximate component shapes. Check the two mounting holes, pin order and clearances on a sample. No internal circuit is modelled.
  survey:
    - [Seller claims, '5–35 V DC · 5 A · 20 kHz PWM']
    - [Voltage discrepancy, 'Gallery shows 4.5–35 V. Limits untested.']
    - [Mounting estimate, 'Two Ø2.7 mm holes on 26 mm centres']
    - [Check on a sample, 'Terminal pitch, polarity and shaft offset']
electronics:
  function: Adjustable PWM control of a DC motor. Rotary speed switch and indicator shown.
  placement_assumption: Only J1 has electrical pads. The remaining solids illustrate approximate occupied space. No copper routing, control wiring or device pinout is inferred.
  matching_notes: J1 uses an OOMP footprint as a dimensional candidate. Resistor codes suggest values, packages are estimates. No exact component is confirmed. The indicator colour is unknown.
  unknowns: Check the switching device suffix, U1 marking, capacitor value, switch contacts, passive sizes, terminal spacing, leads and bottom artwork before tracing the circuit.
components:
  - {item: Screw terminal, quantity: 1, marking: '4 positions · 5 mm study', status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_4_pin_screw_terminal_1x04_p5_mm}
  - {item: Switched rotary control, quantity: 1, marking: '5 joints · resistance unknown', status: unmatched}
  - {item: Q1 power device, quantity: 1, marking: 'D4184? · tabbed package', status: unmatched}
  - {item: Bulk electrolytic, quantity: 1, marking: 'Chenxing · value obscured', status: unmatched}
  - {item: U1 controller, quantity: 1, marking: 'Under capacitor · code obscured', status: unmatched}
  - {item: D3 indicator, quantity: 1, marking: 'SMD · colour unknown', status: unmatched}
  - {item: D1 and D2, quantity: 2, marking: 'Glass bodies · type unknown', status: unmatched}
  - {item: D4 diode, quantity: 1, marking: 'Black SMD · code obscured', status: unmatched}
  - {item: C1 and C2, quantity: 2, marking: 'Chip capacitors · values unknown', status: unmatched}
  - {item: R4, quantity: 1, marking: '222? · 2.2 kΩ if read correctly', status: assumed candidate, oomp: electronic_resistor_0603_2200_ohm}
  - {item: Resistor near Q1, quantity: 1, marking: '100? · 10 Ω if read correctly', status: assumed candidate, oomp: electronic_resistor_0603_10_ohm}
  - {item: R1 and R2, marking: 'Designators visible · population unclear', status: unresolved}
study_geometry:
  basis: Approximate, scaled visually from seller images 02–06. Each solid is a clearance estimate in mm. Excludes electrical leads and small passives without a clear location.
  # box = centre x,y, base z, width, depth, height. shaft = x, starting y, z centre, radius, length towards -Y.
  boxes:
    - [control, turquoise, 11.2, 5, 0, 10, 10, 10.5]
    - [plate, silver, 11.2, -0.5, 0, 10, 1, 10.5]
    - [U1, charcoal, 23.5, 8, 0, 4, 5, 1.5]
    - [lead_A, silver, 4.2, 11.8, 0, 2.1, 0.8, 0.5]
    - [lead_B, silver, 4.2, 16.4, 0, 2.1, 0.8, 0.5]
    - [Q1_tab, silver, 8.7, 14.1, 0, 6.3, 6.2, 0.4]
    - [Q1, charcoal, 8.1, 14.1, 0.4, 5.8, 6.4, 2]
    - [D4_pads, silver, 14.6, 14.1, 0, 2.1, 5.4, 0.2]
    - [D4, charcoal, 14.6, 14.1, 0.2, 2.6, 4.2, 1.9]
    - [D3, ivory, 1.8, 2.5, 0, 1.4, 2.4, 0.9]
    - [D1, amber, 4.5, 2.5, 0, 1.2, 3.2, 1.1]
    - [D2, amber, 17.8, 2.5, 0, 1.2, 3.2, 1.1]
    - [R4, charcoal, 1.8, 7, 0, 0.8, 1.6, 0.5]
    - [R, charcoal, 3.4, 14.1, 0, 1.6, 0.8, 0.5]
  shafts:
    - [bushing, silver, 11.2, -1, 5.5, 3.5, 4]
    - [collar, graphite, 11.2, -5, 5.5, 7.3, 3]
    - [knob, charcoal, 11.2, -8, 5.5, 5.4, 12]
    - [capacitor, green, 24, 16.7, 7, 5, 16.5]
    - [end, silver, 24, 0.2, 7, 4.6, 0.3]
  ribs: {shaft: knob, count: 18, radius: 0.32}
board_revision: null
measurements: null
component_review: null
connections: null
continuity_review: null
pinout_review: null
schematic_review: null
verification: null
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
| [Screw terminal · 4 positions · 5 mm study](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_4_pin_screw_terminal_1x04_p5_mm) (J1) | Candidate — unverified |
| Switched rotary control · 5 joints · resistance unknown | unmatched |
| Q1 power device · D4184? · tabbed package | unmatched |
| Bulk electrolytic · Chenxing · value obscured | unmatched |
| U1 controller · Under capacitor · code obscured | unmatched |
| D3 indicator · SMD · colour unknown | unmatched |
| D1 and D2 · Glass bodies · type unknown | unmatched |
| D4 diode · Black SMD · code obscured | unmatched |
| C1 and C2 · Chip capacitors · values unknown | unmatched |
| [R4 · 222? · 2.2 kΩ if read correctly](https://oom.lt/electronic_resistor_0603_2200_ohm) | Candidate — assumed, unverified |
| [Resistor near Q1 · 100? · 10 Ω if read correctly](https://oom.lt/electronic_resistor_0603_10_ohm) | Candidate — assumed, unverified |
| R1 and R2 · Designators visible · population unclear | unresolved |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
