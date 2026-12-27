<!-- oomp:readme:start -->
# Eight-channel relay module · blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

8 Way, 12V selected; one board. No physical sample examined.

Provisional connector and clearance study. No internal circuit or contact functions inferred.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/relay/8_channel/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005002867727977.html)

## Details

[oom.lt/b26e49](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_8_channel_aliexpress) · BIP39 **raven inch inner gaze** · MD5-6 `B26E49`

PCB outline · 138 × 56 mm<br>
[Part folder](./) · `electronic_breakout_output_relay_8_channel_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: relay
taxonomy_5: 8_channel
taxonomy_14: aliexpress
webpage_aliexpress: https://www.aliexpress.com/item/1005002867727977.html
part_number_aliexpress: '1005002867727977'
relay_count: 8
listing_selection:
  size: 8 Way
  current_range: 12V
title: Eight-channel relay module · blue PCB
variant: 8 Way, 12V selected; one board. No physical sample examined.
identity_evidence: On 2026-12-21 exact item 1005002867727977 was reviewed in the in-app
  browser at EARU AUTO Store. 8 Way and 12V were actively selected and read back.
  The option photo shows eight relay cases on a blue PCB.
sources:
  listing: https://www.aliexpress.com/item/1005002867727977.html
  manual_link_only: https://ae-pic-a1.aliexpress-media.com/kf/S1378371f18d74d5daed236d7d13f439bW.pdf
listing_review:
  checked: '2026-12-21'
  item: '1005002867727977'
  store: EARU AUTO Store
  selected_variant: 8 Way, 12V
  unit_of_record: one board
  source: Exact listing, selected option and gallery, expanded description and specifications
    in in-app browser. Manual link recorded only. AI overview and reviews excluded.
  observations:
  - 01–02 · Video and group photo show multiple channel variants.
  - 03–04 · One- and four-way boards have different layouts.
  - 05 · Eight-way gallery image depicts eight blue relays and a blue board.
  - 06–07 · Two-way image and one-way explanatory graphic depict other variants; do
    not transfer their contact orders.
  - 8 Way option · Eight relay cases and twenty-four screw positions. Seller arrows
    say 138 mm along the output row and 56 mm perpendicular. Four apparent component-side
    corner bores; reverse not shown.
  - 8 Way zoom · Blue relay cases and eight repeated black four-pin devices. Case
    suffix and coil voltage are not reliably legible; delivered hardware unconfirmed.
  - 8 Way zoom · A roughly ten-position control header sits near the control edge;
    individual silk labels are not reliably legible. Blue shunt at the right end;
    its header count and legend are obscured.
  - Expanded family description claims four 3.1 mm bores, SPDT contacts, optocouplers
    and low-level control. Seller current and load claims are not independently verified.
  - Expanded specifications list DC electromagnetic relay and family supply options
    5V, 12V and 24V.
  conflicts:
  - Selector is 12V; photographed case marking cannot be reliably read, so delivered
    coil voltage remains unknown.
  - Family claims do not establish this variant’s contact order, jumper, ratings or
    actual footprint.
shape: breakout_board
breakout_pcb_width: 138
breakout_pcb_height: 56
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.1
mounting_holes: []
coordinate_system: Component side with output screws at top. Hole centres would use
  board centre origin and +Y up; connector and envelope coordinates use upper-left
  origin and +Y down.
geometry_evidence: 'The eight-way option image labels 138 mm along the screw row and
  56 mm perpendicular. Four apparent component-side corner holes; reverse not shown.
  Family description claims 3.1 mm bore diameter, but perspective prevents dependable
  centres so they are omitted. Thickness 1.6 mm and square corners are assumptions.
  Eight provisional blocks use 17.5 mm centre spacing to fit the labelled width: 7
  × 17.5 + 15 = 137.5 mm. This is a low-confidence fit approximation, not a measurement;
  check actual board outline, pitch, clearances and hole centres on a sample.'
interface:
  kind: mixed
  mask: Blue
  body_rgb:
  - 0.08
  - 0.36
  - 0.83
  orientation: Component side, output screws at top and control edge at bottom.
  numbering: Eight output groups left to right, then control header.
  row_order: Output groups first, then control header. Contact functions and input
    mapping unverified.
  placement: Eight candidate blocks on 17.5 mm centres; header and all connector positions
    are provisional.
  model_note: Provisional connector and clearance study. No internal circuit or contact
    functions inferred.
  mounting_note: Bores omitted from study, locations unverified.
  pinout_note: Verify all output contacts and control header positions on a sample.
  connectors:
  - ref: J1
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 12.75
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K1_T1
    - K1_T2
    - K1_T3
  - ref: J2
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 30.25
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K2_T1
    - K2_T2
    - K2_T3
  - ref: J3
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 47.75
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K3_T1
    - K3_T2
    - K3_T3
  - ref: J4
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 65.25
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K4_T1
    - K4_T2
    - K4_T3
  - ref: J5
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 82.75
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K5_T1
    - K5_T2
    - K5_T3
  - ref: J6
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 100.25
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K6_T1
    - K6_T2
    - K6_T3
  - ref: J7
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 117.75
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K7_T1
    - K7_T2
    - K7_T3
  - ref: J8
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 135.25
    - 4
    pads:
    - 3
    - 2
    - 1
    signals:
    - K8_T1
    - K8_T2
    - K8_T3
  - ref: J9
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_10_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 57.5
    - 51
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    - 9
    - 10
    signals:
    - H1
    - H2
    - H3
    - H4
    - H5
    - H6
    - H7
    - H8
    - H9
    - H10
  pin_descriptions:
    K1_T1: Left terminal of output group 1; function unverified.
    K1_T2: Middle terminal of output group 1; function unverified.
    K1_T3: Right terminal of output group 1; function unverified.
    K2_T1: Left terminal of output group 2; function unverified.
    K2_T2: Middle terminal of output group 2; function unverified.
    K2_T3: Right terminal of output group 2; function unverified.
    K3_T1: Left terminal of output group 3; function unverified.
    K3_T2: Middle terminal of output group 3; function unverified.
    K3_T3: Right terminal of output group 3; function unverified.
    K4_T1: Left terminal of output group 4; function unverified.
    K4_T2: Middle terminal of output group 4; function unverified.
    K4_T3: Right terminal of output group 4; function unverified.
    K5_T1: Left terminal of output group 5; function unverified.
    K5_T2: Middle terminal of output group 5; function unverified.
    K5_T3: Right terminal of output group 5; function unverified.
    K6_T1: Left terminal of output group 6; function unverified.
    K6_T2: Middle terminal of output group 6; function unverified.
    K6_T3: Right terminal of output group 6; function unverified.
    K7_T1: Left terminal of output group 7; function unverified.
    K7_T2: Middle terminal of output group 7; function unverified.
    K7_T3: Right terminal of output group 7; function unverified.
    K8_T1: Left terminal of output group 8; function unverified.
    K8_T2: Middle terminal of output group 8; function unverified.
    K8_T3: Right terminal of output group 8; function unverified.
    H1: Control header position; silk and function unverified.
    H2: Control header position; silk and function unverified.
    H3: Control header position; silk and function unverified.
    H4: Control header position; silk and function unverified.
    H5: Control header position; silk and function unverified.
    H6: Control header position; silk and function unverified.
    H7: Control header position; silk and function unverified.
    H8: Control header position; silk and function unverified.
    H9: Control header position; silk and function unverified.
    H10: Control header position; silk and function unverified.
  survey:
  - - Selection
    - 8 Way · 12V · eight cases shown
  - - Seller outline
    - 138 × 56 mm; verify on sample
  - - Mounting
    - Four apparent; bores omitted
  - - Check
    - Contact order, control header and jumper
electronics:
  function: Seller describes an eight-channel relay output with low-level control
    and optocouplers.
  placement_assumption: Only external connectors and approximate clearance shapes
    modelled; no internal wiring inferred.
  matching_notes: Terminal and control headers use unverified candidate footprints
    with assumed pitches. The control-header count is a photo estimate; silk and jumper
    details are unverified.
  unknowns: Confirm coil voltage, contact and input mapping, header count and pitch,
    jumper, hole pattern, isolation, ratings and reverse side.
components:
- item: Relay cases
  quantity: 8
  marking: Case code and delivered coil voltage unconfirmed
  status: unmatched
- item: Output screw blocks
  quantity: 8
  marking: Three positions each · 5 mm assumed
  status: candidate
  oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
- item: Control header
  quantity: 1
  marking: Ten positions estimated · 2.54 mm assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_10_pin
- item: Jumper shunt
  quantity: 1
  marking: Blue; header count and legends obscured
  status: unmatched
- item: Four-pin devices
  quantity: 8
  marking: Black packages · codes unreadable
  status: unmatched
- item: Drivers and diodes
  marking: Repeated parts, codes and values unknown
  status: unmatched
- item: Chip resistors and indicators
  marking: Values and LED colours unverified
  status: unmatched
study_geometry:
  basis: Low-confidence estimated envelopes from the eight-way option image; clearance
    only.
  boxes:
  - - Relay1
    - blue
    - 7.75
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device1
    - charcoal
    - 7.75
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Relay2
    - blue
    - 25.25
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device2
    - charcoal
    - 25.25
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Relay3
    - blue
    - 42.75
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device3
    - charcoal
    - 42.75
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Relay4
    - blue
    - 60.25
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device4
    - charcoal
    - 60.25
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Relay5
    - blue
    - 77.75
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device5
    - charcoal
    - 77.75
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Relay6
    - blue
    - 95.25
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device6
    - charcoal
    - 95.25
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Relay7
    - blue
    - 112.75
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device7
    - charcoal
    - 112.75
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Relay8
    - blue
    - 130.25
    - 19
    - 0
    - 15
    - 19
    - 15
  - - Device8
    - charcoal
    - 130.25
    - 37
    - 0
    - 4
    - 6
    - 2.5
  - - Shunt
    - blue
    - 125
    - 46
    - 0
    - 4
    - 3
    - 4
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
| Relay cases · Case code and delivered coil voltage unconfirmed | unmatched |
| [Output screw blocks · Three positions each · 5 mm assumed](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J1, J2, J3, J4, J5, J6, J7, J8) | Candidate — unverified |
| [Control header · Ten positions estimated · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) (J9) | Candidate — unverified |
| Jumper shunt · Blue; header count and legends obscured | unmatched |
| Four-pin devices · Black packages · codes unreadable | unmatched |
| Drivers and diodes · Repeated parts, codes and values unknown | unmatched |
| Chip resistors and indicators · Values and LED colours unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
