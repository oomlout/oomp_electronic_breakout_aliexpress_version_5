<!-- oomp:readme:start -->
# XH-M609 low-voltage disconnect controller

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/relay/1_channel/low_voltage_disconnect/xh_m609/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012437842356.html)

## Details

[oom.lt/4f761e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_1_channel_low_voltage_disconnect_xh_m609_blue_pcb_aliexpress) · BIP39 **exhaust rail save warrior** · MD5-6 `4F761E`

PCB outline · 57 × 42 mm<br>
[Part folder](./) · `electronic_breakout_output_relay_1_channel_low_voltage_disconnect_xh_m609_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: relay
taxonomy_5: 1_channel
taxonomy_6: low_voltage_disconnect
taxonomy_7: xh_m609
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N083
webpage_aliexpress: https://www.aliexpress.com/item/1005012437842356.html
part_number_aliexpress: '1005012437842356'
sources:
  listing: https://www.aliexpress.com/item/1005012437842356.html
title: XH-M609 low-voltage disconnect controller
description: Blue single-relay voltage monitor with a three-digit display, two adjustment buttons and separate
  two-screw input and output terminals.
variant: Single pictured module
identity_evidence: Shop1104927568 Store sole XH-M609. G6 rear code and G2 to G5 layout match. Distinct from
  XY-J02 timer and XH-M203 water controller. VIN and VOUT by one black case and a toroidal inductor.
listing_review:
  store: Shop1104927568 Store
  observations:
  - G1 video sampled at start and end. G2 angled, G3 hand and G4 opposite angle agree with G5 front S902967e1b9b.
    G6 Sdff8c9b8873 rear and front. Four mounting holes and four unlabelled edge contacts. Rear + OUT - .
  - Expanded specifications panel gives XH-M609 57 by 42 mm. Input described as 12 to 36 V. No separate manual
    seen.
  conflicts:
  - Seller load range differs from relay case. Verify thresholds, supply, polarity, relay connections and ratings
    independently.
  checked: '2026-12-31'
  item: '1005012437842356'
  selected_variant: Single pictured module
  source: Exact AliExpress listing in one visible in-app tab, option check, gallery inspection and expanded
    seller sections. Supplementary material separately identified.
open_questions:
- Check four side pads, switching path, coil, terminal orientation, slots and outline on a sample.
relay_count: 1
listing_selection:
  single: Single pictured module
selector_evidence: Fully loaded product, one XH-M609 shown. No Size, Current Range or other SKU choice. One
  relay on each front. Single product description and specifications.
coil_evidence: G5 single HeFeng SRA-S-105DM apparent 105 code. Coil voltage not explicitly marked or verified.
  Board input separate from coil.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Shop1104927568 Store only XH-M609. G1 video opening and late views, G2-G5 one black HeFeng SRA-S-105DM,
    no visible contact schematic. G6 XH-M609 underside + OUT - and front - VIN +. VOUT + at outer right, minus
    toward relay. G5 + and - below display are button legends. No jumper, shunt or optocoupler identified.
  - G5 relay print appears 20A 14VDC and 10A 250VAC, code 2556. No safety or rating inference. No loose coil
    or separate COM NC NO terminals. G6 appears to have four relay joints. Two large pads and two smaller ones,
    check assignment and switching side by continuity.
components:
- item: Terminal blocks
  marking: Two screws each, green
  quantity: 2
  status: candidate
  oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
- item: Edge row
  marking: Unpopulated
  quantity: 1
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
- item: Relay
  marking: HeFeng SRA-S-105DM apparent
  quantity: 1
  status: unmatched
- item: Display
  marking: Three digit, 11 visible joints
  quantity: 1
  status: unmatched
- item: Buttons
  marking: Plus and minus
  quantity: 2
  status: unmatched
- item: LED
  marking: Red LED
  quantity: 1
  status: unmatched
- item: Inductor
  marking: Wound toroid
  quantity: 1
  status: unmatched
- item: Capacitors
  marking: Electrolytic pair
  quantity: 2
  status: unmatched
- item: IC
  marking: Left SO8 code unreadable
  quantity: 1
  status: unmatched
- item: Chip diode
  marking: SS34 apparent and two near blocks
  quantity: 3
  status: unmatched
- item: Passives
  marking: R and C groups, codes unresolved
  quantity: 1
  status: unmatched
- item: Driver
  marking: Small transistor candidate
  quantity: 1
  status: unmatched
breakout_pcb_width: 57
breakout_pcb_height: 42
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -25.38
  - 18.06
- - 25.21
  - 17.95
- - 25.03
  - -17.68
- - -25.39
  - -17.76
geometry_evidence: Expanded Details panel 57 by 42 mm. G6 rear projected across four virtual edge intersections.
  Check side pad span separately against three nominal pitch intervals. Bores about 23 px or 3.3 mm. Minor
  edge skew. Assume thickness 1.6. Slot-like dark features under blocks and relay unmeasured. No fit tolerance.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.3
electronics:
  function: Blue single-relay voltage monitor with a three-digit display, two adjustment buttons and separate
    two-screw input and output terminals.
  placement_assumption: Display readable with VIN left and VOUT right at top.
  matching_notes: 5 mm OOMP versus 5.08 and 5.06 estimated. Assume wire entry outward, square windows inward.
    Terminal pads 2 then 1. Four-pin grid candidate for holes only. No confirmed SRA or exact HeFeng match.
    Hongfa HF32F 12 V SPDT has five pads. Reject.
  unknowns: Check all polarity and switching. Edge pads unknown.
interface:
  kind: mixed
  mask: Blue
  orientation: Display readable with VIN left and VOUT right at top.
  numbering: Local positions in physical order.
  row_order: Screw pairs left to right then edge row down.
  placement: Display readable with VIN left and VOUT right at top.
  mounting_note: Four ringed screw bores. Check slots and edge clearances.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check all polarity and switching. Edge pads unknown.
  connectors:
  - ref: J1
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 14.35
    - 5.92
    pads:
    - 2
    - 1
    signals:
    - IN-
    - IN+
  - ref: J2
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 47.41
    - 5.81
    pads:
    - 2
    - 1
    signals:
    - OUT-
    - OUT+
  - ref: J3
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 53.37
    - 22.65
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - E1
    - E2
    - E3
    - E4
    pads_only: true
  pin_descriptions:
    IN-: VIN negative label
    IN+: VIN positive label
    OUT-: VOUT negative label
    OUT+: VOUT positive label
    E1: Top pad, unknown
    E2: Second pad, unknown
    E3: Third pad, unknown
    E4: Lowest pad, unknown
  survey:
  - - Model
    - XH-M609
  - - Relays
    - One
  - - Terminals
    - Four screws
  - - Display
    - Three digit
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Relay
    - charcoal
    - 28.6
    - 8.15
    - 0
    - 12.8
    - 15.6
    - 15
  - - Display
    - charcoal
    - 39
    - 24.85
    - 0
    - 24.5
    - 15.2
    - 7.4
  - - Plus
    - silver
    - 31.8
    - 38.1
    - 0
    - 6
    - 6
    - 4
  - - Minus
    - silver
    - 44.22
    - 38
    - 0
    - 6
    - 6
    - 4
  - - Coil
    - amber
    - 11.1
    - 37
    - 0
    - 14
    - 7
    - 12
  - - IC
    - charcoal
    - 3.45
    - 20.2
    - 0
    - 4
    - 4.8
    - 1.7
  - - D
    - charcoal
    - 4
    - 30.8
    - 0
    - 5
    - 2.6
    - 2
  cylinders:
  - - C1
    - charcoal
    - 12.8
    - 19.9
    - 0
    - 5.1
    - 13
  - - C2
    - charcoal
    - 14
    - 29.2
    - 0
    - 2.45
    - 7
  - - LED
    - red
    - 46.95
    - 13.45
    - 0
    - 1.7
    - 5
contact_map:
  basis: G2 minus outside VIN and G6 plus inside. G6 rear OUT reflected horizontally.
  order:
  - IN-
  - IN+
  - OUT-
  - OUT+
  unknowns: Continuity, switching side, isolation and load limits.
photo_metrology:
  views:
  - image: G6 upper image 800 square
    source: Seller Details dimensions. Check four exposed side pads, reflect X. Do not scale from screw heads.
    face: rear
    option: Single pictured module
    error_px: 2
    bounds_px: &id001
    - - 169
      - 70
    - - 574
      - 81
    - - 576
      - 371
    - - 176
      - 375
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 57
        - 0
      - - 57
        - 42
      - - 0
        - 42
      check_span_px:
      - - 199
        - 235
      - - 201
        - 291
      check_span_mm: 7.62
      max_error_mm: 0.4
    points_px:
      H1:
      - 553
      - 101
      H2:
      - 194
      - 93
      H3:
      - 201
      - 351
      H4:
      - 555
      - 349
      J1.1:
      - 476
      - 120
      J1.2:
      - 511
      - 121
      J2.1:
      - 237
      - 114
      J2.2:
      - 274
      - 115
      J3.1:
      - 199
      - 235
      J3.2:
      - 200
      - 254
      J3.3:
      - 201
      - 273
      J3.4:
      - 201
      - 291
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
| [Terminal blocks · Two screws each, green](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm) (J1, J2) | Candidate — unverified |
| [Edge row · Unpopulated](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J3) | Candidate — unverified |
| Relay · HeFeng SRA-S-105DM apparent | unmatched |
| Display · Three digit, 11 visible joints | unmatched |
| Buttons · Plus and minus | unmatched |
| LED · Red LED | unmatched |
| Inductor · Wound toroid | unmatched |
| Capacitors · Electrolytic pair | unmatched |
| IC · Left SO8 code unreadable | unmatched |
| Chip diode · SS34 apparent and two near blocks | unmatched |
| Passives · R and C groups, codes unresolved | unmatched |
| Driver · Small transistor candidate | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
