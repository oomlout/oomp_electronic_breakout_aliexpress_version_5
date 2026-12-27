<!-- oomp:readme:start -->
# Four-channel relay module · blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

4 Way, 12V selected; one board. Option photo depicts 5VDC cases.

Provisional fit study; no internal circuit or contact order inferred.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/relay/4_channel/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005002867727977.html)

## Details

[oom.lt/771c20](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_4_channel_aliexpress) · BIP39 **jacket three critic primary** · MD5-6 `771C20`

PCB outline · 76 × 56 mm<br>
[Part folder](./) · `electronic_breakout_output_relay_4_channel_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: relay
taxonomy_5: 4_channel
taxonomy_14: aliexpress
webpage_aliexpress: https://www.aliexpress.com/item/1005002867727977.html
part_number_aliexpress: '1005002867727977'
relay_count: 4
listing_selection:
  size: 4 Way
  current_range: 12V
title: Four-channel relay module · blue PCB
variant: '4 Way, 12V selected; one board. Option photo depicts 5VDC cases.'
identity_evidence: >-
  Exact AliExpress item 1005002867727977 viewed at EARU AUTO Store on 2026-12-20.
  Both 4 Way and 12V were actively selected and read back. The option image
  shows four relay cases on a blue PCB; no physical sample was examined.
sources:
  listing: 'https://www.aliexpress.com/item/1005002867727977.html'
  manual_link_only: 'https://ae-pic-a1.aliexpress-media.com/kf/S1378371f18d74d5daed236d7d13f439bW.pdf'
listing_review:
  checked: '2026-12-20'
  item: '1005002867727977'
  store: EARU AUTO Store
  selected_variant: '4 Way, 12V'
  unit_of_record: one board
  source: Exact listing, four-way option image, gallery and expanded seller description and specifications. Manual link not reviewed. AI overview and reviews excluded.
  observations:
    - '01–02 · Video thumbnail and group photo show the relay family; multiple variants appear.'
    - '03 · One-way board, different layout.'
    - '04 · Four-way component-side board view; four relays and twelve output screws.'
    - '05–07 · Eight-way, two-way and one-way explanatory images depict other variants; do not transfer their contact order.'
    - '4 Way option · Seller arrows show 76 mm along the screw row and 56 mm perpendicular. Four relay cases, twelve screws, blue PCB and four apparent corner holes. No reverse view observed.'
    - '4 Way zoom · Case reads JQC-3FF-S-Z and 5VDC. Control header silk appears GND, IN1, IN2, IN3, IN4, VCC. A blue jumper shunt is visible at the right end, but its pin count and legends are obscured; it is not assigned connector pins in the model.'
    - '4 Way zoom · Four black four-pin devices, individual indicator positions, diodes and chip resistors appear; device codes and values are unreadable. K, Q, D, R and IN references appear, but not all suffixes are reliably legible.'
    - 'Expanded description claims four 3.1 mm fixing holes, SPDT relays, optocoupler isolation and low-level pull-in. Seller electrical limits are not verified.'
    - 'Expanded specifications list DC electromagnetic relay, 12V and 5V 12V 24V for the family.'
  conflicts:
    - '12V selected, but the pictured relay cases read 5VDC. Delivered coil voltage is unconfirmed.'
    - 'Description says Songle while photo says JQC-3FF-S-Z; exact delivered component remains unknown.'
shape: breakout_board
breakout_pcb_width: 76
breakout_pcb_height: 56
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.1
mounting_holes: []
coordinate_system: Component side with output screws at top; board centre-origin hole coordinates use +Y up, component-envelope coordinates upper-left origin and +Y down.
geometry_evidence: >-
  Four-way option image labels 76 mm along the screw row and 56 mm perpendicular.
  Four apparent component-side corner bores; reverse not shown. Seller family
  description claims 3.1 mm bore diameter. Perspective does not establish
  dependable hole centres, so no bores are modelled. Thickness 1.6 mm and square
  corners are study assumptions. Four block centres are placed on 18 mm centres
  as a visual approximation; actual pitch and all component positions require
  sample measurements. These are estimates, not physical measurements.
interface:
  kind: mixed
  mask: Blue
  body_rgb: [0.08, 0.36, 0.83]
  orientation: Component side, output screws at top, controls at bottom.
  numbering: Output groups left to right, then the control header.
  row_order: Four output groups then control header. Output contacts and input-to-block mapping unverified.
  placement: Four candidate three-position blocks on 18 mm centres; connector pitches and coordinates are provisional.
  model_note: Provisional fit study; no internal circuit or contact order inferred.
  mounting_note: Bores omitted from study, locations unverified.
  pinout_note: Confirm each output contact, input mapping, pin pitch and jumper on a sample.
  connectors:
    - {ref: J1, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 180, direction: -1, pad1_mm: [16, 4], pads: [3, 2, 1], signals: [K1_T1, K1_T2, K1_T3]}
    - {ref: J2, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 180, direction: -1, pad1_mm: [34, 4], pads: [3, 2, 1], signals: [K2_T1, K2_T2, K2_T3]}
    - {ref: J3, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 180, direction: -1, pad1_mm: [52, 4], pads: [3, 2, 1], signals: [K3_T1, K3_T2, K3_T3]}
    - {ref: J4, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 180, direction: -1, pad1_mm: [70, 4], pads: [3, 2, 1], signals: [K4_T1, K4_T2, K4_T3]}
    - {ref: J5, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [54, 51], pads: [1, 2, 3, 4, 5, 6], signals: [GND, IN1, IN2, IN3, IN4, VCC]}
  pin_descriptions:
    K1_T1: Left terminal of left output group; function unverified.
    K1_T2: Middle terminal of left output group; function unverified.
    K1_T3: Right terminal of left output group; function unverified.
    K2_T1: Left terminal of second output group; function unverified.
    K2_T2: Middle terminal of second output group; function unverified.
    K2_T3: Right terminal of second output group; function unverified.
    K3_T1: Left terminal of third output group; function unverified.
    K3_T2: Middle terminal of third output group; function unverified.
    K3_T3: Right terminal of third output group; function unverified.
    K4_T1: Left terminal of right output group; function unverified.
    K4_T2: Middle terminal of right output group; function unverified.
    K4_T3: Right terminal of right output group; function unverified.
    GND: Control ground silk; verify on sample.
    IN1: Control input; output block mapping unverified.
    IN2: Control input; output block mapping unverified.
    IN3: Control input; output block mapping unverified.
    IN4: Control input; output block mapping unverified.
    VCC: Control supply silk; verify on sample.
  survey:
    - [Selection, '4 Way · 12V; photo says 5VDC']
    - [Seller outline, '76 × 56 mm; verify on a sample']
    - [Mounting, 'Four shown; bores omitted pending check']
    - [Check, 'Output order, input mapping and jumper']
electronics:
  function: Seller describes a four-channel relay output with optocouplers and low-level control.
  placement_assumption: Connector positions and case envelopes approximate the option photograph; no internal circuit or output order inferred.
  matching_notes: Terminal blocks and control header are unverified dimensional candidates with assumed pitches. The jumper has no assigned pin locations. The local 12V JQC-3FF SPST-NO candidate conflicts with seller SPDT description and is rejected.
  unknowns: Verify actual coil voltage, all contact and input mapping, header silk, jumper, dimensions, bores, device markings, isolation and reverse artwork.
components:
  - {item: Relay cases, quantity: 4, marking: 'JQC-3FF-S-Z · 5VDC in photo; delivered coil unknown', status: unmatched}
  - {item: Output screw blocks, quantity: 4, marking: 'Three positions each · 5 mm assumed', status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm}
  - {item: Control header, quantity: 1, marking: 'GND IN1 IN2 IN3 IN4 VCC · 2.54 mm assumed', status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin}
  - {item: Jumper shunt, quantity: 1, marking: 'Blue; header count and legend obscured', status: unmatched}
  - {item: Four-pin devices, quantity: 4, marking: 'Black packages · codes unreadable', status: unmatched}
  - {item: Drivers and diodes, marking: 'Q and D references · codes unreadable', status: unmatched}
  - {item: Chip resistors and indicators, marking: 'Values and LED colour unverified', status: unmatched}
study_geometry:
  basis: Approximate envelopes from four-way option photo, for clearance only.
  boxes:
    - [Relay1, blue, 11, 19, 0, 15, 19, 15]
    - [Relay2, blue, 29, 19, 0, 15, 19, 15]
    - [Relay3, blue, 47, 19, 0, 15, 19, 15]
    - [Relay4, blue, 65, 19, 0, 15, 19, 15]
    - [Device1, charcoal, 11, 36, 0, 4, 6, 2.5]
    - [Device2, charcoal, 29, 36, 0, 4, 6, 2.5]
    - [Device3, charcoal, 47, 36, 0, 4, 6, 2.5]
    - [Device4, charcoal, 65, 36, 0, 4, 6, 2.5]
    - [Shunt, blue, 70, 46, 0, 4, 3, 4]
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
| Relay cases · JQC-3FF-S-Z · 5VDC in photo; delivered coil unknown | unmatched |
| [Output screw blocks · Three positions each · 5 mm assumed](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J1, J2, J3, J4) | Candidate — unverified |
| [Control header · GND IN1 IN2 IN3 IN4 VCC · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) (J5) | Candidate — unverified |
| Jumper shunt · Blue; header count and legend obscured | unmatched |
| Four-pin devices · Black packages · codes unreadable | unmatched |
| Drivers and diodes · Q and D references · codes unreadable | unmatched |
| Chip resistors and indicators · Values and LED colour unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
