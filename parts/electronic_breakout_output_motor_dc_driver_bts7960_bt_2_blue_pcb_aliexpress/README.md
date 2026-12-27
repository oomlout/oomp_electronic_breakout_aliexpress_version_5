<!-- oomp:readme:start -->
# BTS7960 BT_2 motor driver module, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue BT_2 module from the BTS7960 43A single-board option.

All twelve contacts are drawing-only. Power terminal, control housing, components and heatsink omitted; no thermal envelope.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/motor/dc/driver/bts7960/bt_2/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006570513212.html)

## Details

[oom.lt/06b97b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_bts7960_bt_2_blue_pcb_aliexpress) · BIP39 **allow slim welcome endorse** · MD5-6 `06B97B`

PCB outline · 50 × 50 mm<br>
[Part folder](./) · `electronic_breakout_output_motor_dc_driver_bts7960_bt_2_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: motor
taxonomy_5: dc
taxonomy_6: driver
taxonomy_7: bts7960
taxonomy_8: bt_2
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 24
webpage_aliexpress: https://www.aliexpress.com/item/1005006570513212.html
part_number_aliexpress: '1005006570513212'
sources:
  listing: https://www.aliexpress.com/item/1005006570513212.html
title: BTS7960 BT_2 motor driver module, blue PCB
description: DC motor H-bridge driver with a four-position power terminal, control
  header and finned underside heatsink.
variant: Blue BT_2 module from the BTS7960 43A single-board option.
identity_evidence: Selected BTS7960 43A option shows blue BT_2 PCB, two power devices,
  four-screw terminal and black heatsink.
breakout_pcb_width: 50
breakout_pcb_height: 50
geometry_evidence:
  seller: Gallery dimension claim 5 cm by 5 cm; assumed bare PCB bounding box. Thickness
    1.6 mm assumed.
  photo_estimate: 'Recovery uses component and rear views: approximate PCB 50 mm bounding
    square, clipped corners about 2 mm, mounting centres 4.5/45.5 mm across and 5.6/47.2
    mm down, bore diameter about 3 mm. Rear view mirrored once. Control row about
    x31.1 to 39.0 mm, y45.5 and 48.3 mm; power contacts x23.5 to 38.4 mm, y5.2 mm.
    Pixel resolution and assembly overhang limit precision; all coordinates and features
    are illustrative estimates requiring a specimen.'
  limits: Heatsink, board corners, bores, every contact centre, pitches, terminal
    construction and all electrical ratings must be checked physically; no claim of
    measured geometry.
listing_review:
  checked: '2026-12-22'
  item: '1005006570513212'
  store: EGBO Store
  selected_variant: BTS7960 43A
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and seller description.
  observations:
  - Gallery shows blue PCB marked BT_2, four mounting holes, four-screw power terminal,
    control header and finned heatsink on reverse.
  - Seller dimensioned image indicates 50 by 50 mm board; heatsink extends beyond
    the PCB in some directions.
  - Seller calls it a double BTS7960 module and claims 43 A; component identity and
    current rating remain unverified.
  - Seller description section contained promotional images with no additional technical
    description.
  conflicts: []
open_questions:
- Measure PCB and mounting-hole centres, terminal projections and heatsink envelope
  including below-board clearance.
- Verify header and power-terminal physical order, pitch, signal functions and component
  markings.
- Confirm supply, thermal and current limitations against the exact module.
study_review:
  checked: '2026-12-23'
  option: 'Color: BTS7960 43A'
  evidence:
  - Selected option and gallery show one blue BT_2 board with four-position green
    screw terminal, two-row four-column control header, four corner bores, two power
    devices and a rear finned heatsink.
  - A later gallery image labels 5 cm in both directions. Reverse image with terminal
    at top reads M− M+ B+ B− left to right; mirroring once to the component face gives
    B− B+ M+ M−.
  - Reverse has a two-row legend containing RPWM, LPWM, R_EN, L_EN, R_IS, L_IS, VCC
    and GND. The printed table is offset from the two-row header and does not unambiguously
    establish every contact mapping or pad 1. Expanded description contains promotions
    without technical details.
  - The 43 A claim is a seller description and has not been verified.
  - 'Geometry recovery: front and rear gallery views show clipped PCB corners and
    the two-by-four control housing. The mirrored rear shows four power joints with
    M- M+ B+ B- left to right, and two rows of four control joints. The legend is
    offset, so its individual pin mapping is not assigned.'
  uncertainty: Measure bare outline, corner bores, terminal pitch and centre offsets,
    individual control-header positions and mapping, heatsink underside and overhang;
    verify voltage, thermal and current limits.
  investigation: The existing mixed recipe models only one-dimensional header rows;
    the pictured connector is one two-row four-column housing. The local electronics
    catalogue has no KiCad-ready matching 2x4 header found, and its two-row OOBB entry
    has no KiCad symbol or footprint. Splitting a single housing into independent
    abutting single-row bodies would assert an unsupported match. A source-driven
    two-row connector recipe and audit plus verified mapping are needed.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.0
mounting_holes:
- - -20.5
  - 19.4
- - 20.5
  - 19.4
- - -20.5
  - -22.2
- - 20.5
  - -22.2
coordinate_system: Component face up, four-screw terminal at top; positions in mm
  from upper left (+Y down); mounting offsets from board centre (+Y up).
breakout_outline:
  outer:
  - - 2
    - 0
  - - 48
    - 0
  - - 50
    - 2
  - - 50
    - 48
  - - 48
    - 50
  - - 2
    - 50
  - - 0
    - 48
  - - 0
    - 2
electronics:
  function: H-bridge motor driver module with four screw terminals and one two-by-four
    control housing.
  placement_assumption: Terminal at top, control housing at lower right, component
    face up. Rear view mirrored once.
  matching_notes: The power block and one two-by-four housing remain unmatched. Two
    surveyed rows represent positions in the same housing, not two separate fitted
    connectors. Four power positions and eight control positions are drawing-only;
    copper and drills unknown.
  unknowns: Actual dimensions, connector land patterns, heatsink envelope, individual
    control mapping and electrical ratings.
components:
- item: Four-position power terminal
  quantity: 1
  marking: Rear legend M- M+ B+ B-
  status: unmatched
- item: Two-row four-column control housing
  quantity: 1
  marking: Offset eight-signal legend; physical assignments unknown
  status: unmatched
- item: Power driver packages
  quantity: 2
  marking: BTS7960 claimed by seller; markings unverified
  status: unmatched
- item: Rear heatsink
  quantity: 1
  marking: Black finned metal assembly
  status: unmatched
- item: Capacitor, logic and passives
  marking: Dimensions and markings unverified
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, power terminal at top; control housing at lower
    right.
  numbering: Local positional IDs for two control rows; no assumed signal mapping.
  row_order: Power left to right B- B+ M+ M-; control A1 to A4 then C1 to C4.
  placement: All contact centres and pitches estimated from seller views; verify sample.
  mounting_note: Four photo-estimated corner bores; verify diameters and centres.
  model_note: All twelve contacts are drawing-only. Power terminal, control housing,
    components and heatsink omitted; no thermal envelope.
  pinout_note: Power legend derived by mirroring rear once. All control assignments,
    copper, drills and electrical ratings are unverified.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Four-position power terminal
    location_only: true
    location_basis: Four visible contact centres estimated from seller front and mirrored
      rear image; actual copper and drills unknown.
    pad1_mm:
    - 23.5
    - 5.2
    pitch_mm: 4.97
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - BMIN
    - BPLUS
    - MPLUS
    - MMIN
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Two-row four-column control housing
    location_only: true
    location_basis: Four visible contact centres estimated from seller front and mirrored
      rear image; actual copper and drills unknown.
    pad1_mm:
    - 31.1
    - 45.5
    pitch_mm: 2.63
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - A1
    - A2
    - A3
    - A4
    label_edge: inline
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Two-row four-column control housing
    location_only: true
    location_basis: Four visible contact centres estimated from seller front and mirrored
      rear image; actual copper and drills unknown.
    pad1_mm:
    - 31.1
    - 48.3
    pitch_mm: 2.63
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - C1
    - C2
    - C3
    - C4
    label_edge: bottom
  pin_names:
    BMIN: B-
    BPLUS: B+
    MPLUS: M+
    MMIN: M-
  pin_descriptions:
    BMIN: Battery negative per mirrored rear legend; verify physically.
    BPLUS: Battery positive per mirrored rear legend; verify physically.
    MPLUS: Motor positive per mirrored rear legend; verify physically.
    MMIN: Motor negative per mirrored rear legend; verify physically.
    A1: Control housing position A1; signal assignment unverified.
    A2: Control housing position A2; signal assignment unverified.
    A3: Control housing position A3; signal assignment unverified.
    A4: Control housing position A4; signal assignment unverified.
    C1: Control housing position C1; signal assignment unverified.
    C2: Control housing position C2; signal assignment unverified.
    C3: Control housing position C3; signal assignment unverified.
    C4: Control housing position C4; signal assignment unverified.
  survey:
  - - Power
    - B- B+ M+ M-; verify
  - - Control
    - One 2x4 housing; functions unknown
  - - Mounting
    - Four photo-estimated bores
  - - Heatsink
    - Rear fins omitted; measure clearance
study_geometry:
  contact_relief_mm: 0.04
  basis: Markers denote estimated contact locations only and are not copper. Heatsink
    and all fitted bodies omitted.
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
| Four-position power terminal · Rear legend M- M+ B+ B- | unmatched |
| Two-row four-column control housing · Offset eight-signal legend; physical assignments unknown | unmatched |
| Power driver packages · BTS7960 claimed by seller; markings unverified | unmatched |
| Rear heatsink · Black finned metal assembly | unmatched |
| Capacitor, logic and passives · Dimensions and markings unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
