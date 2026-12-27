<!-- oomp:readme:start -->
# One-channel relay module · blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

1 Way, 12V selected; one board. Option photo depicts 24VDC case.

Provisional fit study. Terminal contact identities and internal wiring are unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/relay/1_channel/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005002867727977.html)

## Details

[oom.lt/ae7acb](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_1_channel_aliexpress) · BIP39 **purpose stone write love** · MD5-6 `AE7ACB`

PCB outline · 17 × 43 mm<br>
[Part folder](./) · `electronic_breakout_output_relay_1_channel_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: relay
taxonomy_5: 1_channel
taxonomy_14: aliexpress
webpage_aliexpress: https://www.aliexpress.com/item/1005002867727977.html
part_number_aliexpress: '1005002867727977'
relay_count: 1
listing_selection:
  size: 1 Way
  current_range: 12V
title: One-channel relay module · blue PCB
variant: '1 Way, 12V selected; one board. Option photo depicts 24VDC case.'
identity_evidence: >-
  Exact item 1005002867727977 at EARU AUTO Store viewed 2026-12-20 in the
  in-app browser. 1 Way and 12V were actively selected and read back; option
  image shows one relay on blue PCB. No physical board was examined.
sources:
  listing: 'https://www.aliexpress.com/item/1005002867727977.html'
  manual_link_only: 'https://ae-pic-a1.aliexpress-media.com/kf/S1378371f18d74d5daed236d7d13f439bW.pdf'
listing_review:
  checked: '2026-12-20'
  item: '1005002867727977'
  store: EARU AUTO Store
  selected_variant: '1 Way, 12V'
  unit_of_record: one board
  source: Exact listing, option image, gallery and expanded seller description and specifications. Manual link not reviewed. AI overview and reviews excluded.
  observations:
    - '01 · Video thumbnail depicts the relay family.'
    - '02 · Family group photo includes several board sizes and channel counts.'
    - '03 · One-channel blue PCB with one blue relay, three screw positions and three control pins.'
    - '04–06 · Four-way, eight-way and two-way boards are other variants; their layout is not transferred to this record.'
    - '07 · One-way product-character graphic labels relay contacts NO, COM and NC and shows LEDs and control connection labels. Check their actual order on the delivered board.'
    - '1 Way option · Outline arrows say 17 mm across the screws and 43 mm front to back. Blue PCB, one blue relay, three output screws, a three-position control header, one red and one green LED. No mounting bore is apparent from the component-side image; reverse not shown.'
    - '1 Way option zoom · Relay case reads HONG WEI and JQC3F-24VDC-C. Control silk reads VCC, GND, IN, in that left-to-right order with screws at top. Individual semiconductor and resistor codes remain unreadable.'
    - 'Seller family description claims electromagnetic SPDT relay and low-level pull-in; it also mentions 3.1 mm holes and optocoupler isolation, which cannot be assumed for this different single-channel board. Limits are not verified.'
  conflicts:
    - '12V selected; photo case reads 24VDC. Delivered coil voltage is unknown.'
    - 'Family description claims four mounting holes, but none are apparent on the one-way option photograph.'
shape: breakout_board
breakout_pcb_width: 17
breakout_pcb_height: 43
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.1
mounting_holes: []
coordinate_system: Component side, screw edge at top. Centre-origin hole coordinates would use +Y up; connector and envelope positions use upper-left origin and +Y down.
geometry_evidence: >-
  One-way option diagram labels 17 mm parallel to the screw row and 43 mm
  perpendicular. No mounting holes are apparent on the component face; reverse
  is not shown. The family description claims 3.1 mm holes but it is not
  established for this variant; no bores are modelled. Thickness 1.6 mm and
  square corners are assumptions. Connector and envelope placements are rough
  visual clearance estimates from the angled image, not measurements. Confirm
  all dimensions and actual mounting provision on a sample.
interface:
  kind: mixed
  mask: Blue
  body_rgb: [0.08, 0.36, 0.83]
  orientation: Component side, output screws at top and control header at bottom.
  numbering: Physical output positions from left to right, followed by control header left to right.
  row_order: Output screw row, then control header. Physical contact order is unverified.
  placement: Centre-positioned terminal and header. Connector pitches and positions are estimates.
  model_note: Provisional fit study. Terminal contact identities and internal wiring are unverified.
  mounting_note: No bores modelled; verify mounting provision on a sample.
  pinout_note: Verify output contact order and coil voltage on a physical board.
  connectors:
    - {ref: J1, family: terminal_block, id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm, pitch_mm: 5, angle: 180, direction: -1, pad1_mm: [13.5, 4], pads: [3, 2, 1], signals: [T1, T2, T3]}
    - {ref: J2, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [5.96, 38.5], pads: [1, 2, 3], signals: [VCC, GND, IN]}
  pin_descriptions:
    T1: Left output terminal; contact identity unverified.
    T2: Centre output terminal; contact identity unverified.
    T3: Right output terminal; contact identity unverified.
    VCC: Supply positive per seller graphic; verify on sample.
    GND: Supply ground per seller graphic; verify on sample.
    IN: Control input per seller graphic; trigger level unverified.
  survey:
    - [Selection, '1 Way · 12V; photo says 24VDC']
    - [Seller outline, '17 × 43 mm; verify on a sample']
    - [Mounting, 'No holes apparent in option photo']
    - [Check, 'Output order, pitch and coil voltage']
electronics:
  function: Seller describes a one-channel relay output; operating and isolation claims need verification.
  placement_assumption: Only external connectors and approximate clearance solids modelled. No internal wiring inferred.
  matching_notes: Three-position terminal and header are catalogue candidates with assumed pitches. The family description is not a reliable source for this option's physical contact order.
  unknowns: Verify delivered coil, terminal order, control header position, connector pitch, mounting, isolation, ratings and reverse side.
components:
  - {item: Relay, quantity: 1, marking: 'HONG WEI JQC3F-24VDC-C in photo; delivered marking unknown', status: unmatched}
  - {item: Output screw block, quantity: 1, marking: 'Three positions · 5 mm assumed', status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm}
  - {item: Control header, quantity: 1, marking: 'VCC GND IN · 2.54 mm assumed', status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin}
  - {item: LEDs, quantity: 2, marking: 'Red and green in photo', status: unmatched}
  - {item: Semiconductor devices and diode, marking: 'Codes unreadable', status: unmatched}
  - {item: Chip resistors, marking: 'Values and package unverified', status: unmatched}
study_geometry:
  basis: Approximate envelopes from the angled option photo; clearance only.
  boxes:
    - [Relay, blue, 8.5, 18, 0, 15, 19, 15]
    - [Driver, charcoal, 8.5, 31, 0, 4, 5, 2.5]
    - [IndicatorA, green, 3, 38, 0, 3, 3, 3]
    - [IndicatorB, red, 14, 38, 0, 3, 3, 3]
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
| Relay · HONG WEI JQC3F-24VDC-C in photo; delivered marking unknown | unmatched |
| [Output screw block · Three positions · 5 mm assumed](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J1) | Candidate — unverified |
| [Control header · VCC GND IN · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J2) | Candidate — unverified |
| LEDs · Red and green in photo | unmatched |
| Semiconductor devices and diode · Codes unreadable | unmatched |
| Chip resistors · Values and package unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
