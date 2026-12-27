<!-- oomp:readme:start -->
# Two-channel relay module · black PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

2 Way, 12V selected; one board. The option photo depicts 5VDC cases.

Provisional fit study with accepted contact order. No internal circuitry or continuity test is implied.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/relay/2_channel/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005002867727977.html)

## Details

[oom.lt/464fe7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_2_channel_black_pcb_aliexpress) · BIP39 **edge left such slogan** · MD5-6 `464FE7` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress)

Legacy holder dimensions differ from the seller outline. Check fit before printing.

PCB outline · 39 × 51 mm<br>
[Part folder](./) · `electronic_breakout_output_relay_2_channel_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: relay
taxonomy_5: 2_channel
taxonomy_6: black_pcb
taxonomy_14: aliexpress
webpage_aliexpress: 'https://www.aliexpress.com/item/1005002867727977.html'
part_number_aliexpress: '1005002867727977'
relay_count: 2
listing_selection:
  size: 2 Way
  current_range: 12V
contact_map:
  status: accepted
  orientation: Component side facing you, screw terminals along the top edge.
  order_left_to_right: [[NC1, COM1, NO1], [NC2, COM2, NO2]]
  numbering: Blocks are numbered from the left. Input-to-block mapping is a separate check.
  evidence: Seller video at 00:07–00:08 on the configured item. Both printed switch symbols show the centre blade resting against the left contact. Order accepted by the user.
  descriptions:
    NC1: Connected to COM1 at rest. Opens when the coil energises.
    COM1: Switches from NC1 at rest to NO1 when energised.
    NO1: Open at rest. Connects to COM1 when the coil energises.
    NC2: Connected to COM2 at rest. Opens when the coil energises.
    COM2: Switches from NC2 at rest to NO2 when energised.
    NO2: Open at rest. Connects to COM2 when the coil energises.
title: Two-channel relay module · black PCB
variant: '2 Way, 12V selected; one board. The option photo depicts 5VDC cases.'
identity_evidence: >-
  On 2026-12-20 the exact item was checked in the in-app browser at EARU AUTO
  Store. Both 2 Way and 12V were actively selected and read back. The selected
  option image depicts two relay cases on a black PCB. No sample was examined.
sources:
  listing: 'https://www.aliexpress.com/item/1005002867727977.html'
  manual_link_only: 'https://ae-pic-a1.aliexpress-media.com/kf/S1378371f18d74d5daed236d7d13f439bW.pdf'
listing_review:
  checked: '2026-12-20'
  item: '1005002867727977'
  store: EARU AUTO Store
  selected_variant: '2 Way, 12V'
  unit_of_record: one board
  source: Exact listing in the in-app browser; option image, seller gallery and expanded description and specifications. Manual link recorded only; not reviewed. AI overview and reviews excluded.
  observations:
    - '01 · Video thumbnail shows the family. Accepted contact map records the two switch symbols at 00:07–00:08; input-to-block mapping remains open.'
    - '02 · Group photo includes multiple relay counts, including a black two-relay board.'
    - '03 · One-relay board, a different option.'
    - '04 · Four-relay board, a different option.'
    - '05 · Eight-relay board, a different option.'
    - '06 · Two-way diagram depicts four apparent corner bores; 39 mm parallel to six output screws, 51 mm perpendicular. Diagram calls A GND, B control port, C positive supply.'
    - '07 · Product-character graphic depicts a different single-channel board; its terminal diagram is not transferred here.'
    - '2 Way option · Two blue cases read 5VDC and JQC-3FF-S-Z. Six screws form two three-position groups. PCB silk reads 2 Relay Module. Four apparent mounting bores on the component face. No reverse view was found.'
    - '2 Way zoom · Four-pin header silk reads GND, IN1, IN2, VCC. Separate three-pin jumper header reads JD-VCC, VCC, GND; blue shunt covers two pins. References include Q1, D1, D2, R1, R2, R3, R4, IN1, IN2. Four-pin device codes and resistor values remain unreadable.'
    - 'Expanded description claims four 3.1 mm mounting holes, SPDT contacts, optocoupler isolation, low-level activation and electrical ratings. These are seller claims, not verified limits.'
    - 'Expanded specifications identify DC electromagnetic relay and list 12V as well as 5V 12V 24V for the family.'
  conflicts:
    - 'Selected 12V differs from the 5VDC case marking in the option photo; delivered hardware unknown.'
    - 'Description says Songle while the photographed relay case says JQC-3FF-S-Z; exact manufacturer and coil are unconfirmed.'
shape: breakout_board
breakout_pcb_width: 39
breakout_pcb_height: 51
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.1
mounting_holes: []
coordinate_system: Component face with output screws at top; hole coordinates would be centre-origin, +Y up. Connector and envelope coordinates use upper-left origin, +Y down.
geometry_evidence: >-
  Seller two-way diagram labels 39 mm along the screw row and 51 mm perpendicular.
  Four apparent bores are visible on the front; reverse not shown. Seller claims
  diameter 3.1 mm. Perspective does not establish dependable centres, so bores
  are omitted. Thickness 1.6 mm and square corners are study assumptions.
  In the near-front diagram the 39 mm edge spans roughly 140 pixels and the
  51 mm edge 180 pixels, about 0.279 and 0.283 mm/pixel respectively before
  perspective correction. Relay centres are about 65 pixels apart along the
  first edge, roughly 18 mm. Envelope and connector positions are low-confidence
  clearance estimates, not measurements. Check dimensions, bores, pitch and
  component placements on a sample before manufacturing.
interface:
  kind: mixed
  mask: Black
  body_rgb: [0.08, 0.36, 0.83]
  orientation: Component side, output screws at top, controls at bottom.
  numbering: Physical positions left to right, outputs then control and jumper headers.
  row_order: Two three-way output groups followed by the control and jumper headers. Input-to-block mapping is a separate check.
  placement: Candidate terminal blocks on approximately 18 mm centres; all pitch and positions are provisional.
  model_note: Provisional fit study with accepted contact order. No internal circuitry or continuity test is implied.
  mounting_note: Bores omitted from study, locations unverified.
  pinout_note: Contact order accepted from seller video. Verify on a sample; check which input controls each block.
  connectors:
    - {ref: J1, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 180, direction: -1, pad1_mm: [15.5, 4], pads: [3, 2, 1], signals: [NC1, COM1, NO1]}
    - {ref: J2, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 180, direction: -1, pad1_mm: [33.5, 4], pads: [3, 2, 1], signals: [NC2, COM2, NO2]}
    - {ref: J3, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [23, 46], pads: [1, 2, 3, 4], signals: [GND, IN1, IN2, VCC]}
    - {ref: J4, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [6, 46], pads: [1, 2, 3], signals: [JD-VCC, VCC_J, GND_J]}
  pin_names: {VCC_J: VCC, GND_J: GND}
  pin_descriptions:
    NC1: Connected to COM1 at rest. Opens when the coil energises.
    COM1: Switches from NC1 at rest to NO1 when energised.
    NO1: Open at rest. Connects to COM1 when the coil energises.
    NC2: Connected to COM2 at rest. Opens when the coil energises.
    COM2: Switches from NC2 at rest to NO2 when energised.
    NO2: Open at rest. Connects to COM2 when the coil energises.
    GND: Control supply ground, according to seller.
    IN1: Control input. Verify which relay operates.
    IN2: Control input. Verify which relay operates.
    VCC: Control supply positive, according to seller.
    JD-VCC: Relay supply label; jumper function unverified.
    VCC_J: Jumper header VCC silk; connection unverified.
    GND_J: Jumper header GND silk; connection unverified.
  survey:
    - [Selection, '2 Way · 12V; photo says 5VDC']
    - [Seller outline, '39 × 51 mm; verify on a sample']
    - [Mounting, 'Four shown; bores omitted pending check']
    - [Check, 'Input mapping, connector pitch and coil voltage']
electronics:
  function: Seller describes a two-channel relay output with optocouplers and low-level control.
  placement_assumption: Connector rows and clearance solids are approximate; no internal circuit or traces are inferred.
  matching_notes: Connector footprints are dimension candidates with assumed pitches. Local 12 V JQC-3FF SPST-NO relay is rejected because the seller describes SPDT and the photo says 5VDC.
  unknowns: Confirm delivered coil voltage, each input-to-output block mapping, pin pitch, jumper and isolation, electrical limits, markings, mounting centres and reverse artwork.
components:
  - {item: Relay cases, quantity: 2, marking: 'JQC-3FF-S-Z · 5VDC in photo; delivered coil unknown', status: unmatched}
  - {item: Output screw blocks, quantity: 2, marking: 'Three positions each · 5 mm assumed', status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm}
  - {item: Control header, quantity: 1, marking: 'GND IN1 IN2 VCC · 2.54 mm assumed', status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
  - {item: Jumper header, quantity: 1, marking: 'JD-VCC VCC GND · 2.54 mm assumed', status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin}
  - {item: Jumper shunt, quantity: 1, marking: 'Blue · bridges two positions', status: unmatched}
  - {item: Four-pin devices, quantity: 2, marking: 'Black packages · codes unreadable', status: unmatched}
  - {item: Driver devices, quantity: 2, marking: 'Q references · codes unreadable', status: unmatched}
  - {item: Diodes, quantity: 2, marking: 'D1 D2 · codes unreadable', status: unmatched}
  - {item: Chip resistors, quantity: 4, marking: 'R1 R2 R3 R4 · values unreadable', status: unmatched}
  - {item: Indicators, quantity: 2, marking: 'IN1 IN2 silk · colour unknown', status: unmatched}
study_geometry:
  basis: Low-confidence envelopes estimated from the selected option, for clearance only.
  boxes:
    - [Relay1, blue, 10.5, 18, 0, 15, 19, 15]
    - [Relay2, blue, 28.5, 18, 0, 15, 19, 15]
    - [Device1, charcoal, 10.5, 34, 0, 4, 6, 2.5]
    - [Device2, charcoal, 28.5, 34, 0, 4, 6, 2.5]
    - [Indicator1, ivory, 10.5, 40, 0, 2, 1.2, 1]
    - [Indicator2, ivory, 28.5, 40, 0, 2, 1.2, 1]
    - [Shunt, blue, 7.27, 46, 2.5, 5, 2.5, 3]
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

**Accepted contact order, left to right:** NC1 / COM1 / NO1 · NC2 / COM2 / NO2

- **NC1:** Connected to COM1 at rest. Opens when the coil energises.
- **COM1:** Switches from NC1 at rest to NO1 when energised.
- **NO1:** Open at rest. Connects to COM1 when the coil energises.
- **NC2:** Connected to COM2 at rest. Opens when the coil energises.
- **COM2:** Switches from NC2 at rest to NO2 when energised.
- **NO2:** Open at rest. Connects to COM2 when the coil energises.

Blocks are numbered from the left. Input-to-block mapping is a separate check.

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
| [Output screw blocks · Three positions each · 5 mm assumed](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J1, J2) | Candidate — unverified |
| [Control header · GND IN1 IN2 VCC · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J3) | Candidate — unverified |
| [Jumper header · JD-VCC VCC GND · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J4) | Candidate — unverified |
| Jumper shunt · Blue · bridges two positions | unmatched |
| Four-pin devices · Black packages · codes unreadable | unmatched |
| Driver devices · Q references · codes unreadable | unmatched |
| Diodes · D1 D2 · codes unreadable | unmatched |
| Chip resistors · R1 R2 R3 R4 · values unreadable | unmatched |
| Indicators · IN1 IN2 silk · colour unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
