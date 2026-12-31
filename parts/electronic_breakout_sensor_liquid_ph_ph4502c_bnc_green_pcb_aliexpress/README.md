<!-- oomp:readme:start -->
# PH4502C pH electrode interface

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/liquid/ph/ph4502c/bnc/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012842330749.html)

## Details

[oom.lt/0049e0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress) · BIP39 **able excuse cupboard work** · MD5-6 `0049E0`

PCB outline · 42 × 32 mm<br>
[Part folder](./) · `electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: liquid
taxonomy_5: ph
taxonomy_6: ph4502c
taxonomy_7: bnc
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N167
webpage_aliexpress: https://www.aliexpress.com/item/1005012842330749.html
part_number_aliexpress: '1005012842330749'
sources:
  listing: https://www.aliexpress.com/item/1005012842330749.html
title: PH4502C pH electrode interface
description: Green electrode interface with panel-mount BNC socket and two adjustment trimmers. The detachable
  pH probe is outside the board study.
variant: Single pictured module
identity_evidence: Single pictured kit. Title and seller description identify PH4502C. Gallery 5 shows BNC
  on left, two W103 trimmers above and six-pin right-angle header on right. No comparable BNC pH board in the
  catalogue.
listing_review:
  checked: '2026-12-29'
  item: '1005012842330749'
  store: Benni makeu online Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 3 confirms the board and probe set. Gallery 4 shows the probe alone. Gallery 5 shows four corner
    mounting holes, three eight-lead packages and a black disc near header.
  conflicts:
  - Seller warns that batch markings may differ. No clear rear view or readable IC codes.
open_questions:
- Obtain header legend and signal assignments, component codes, side and rear views, board outline and thickness,
  fixing hole geometry, BNC overhang and trimmer height.
observed_interface:
  reference: Gallery 5 component side with trimmers above
  left: BNC jack for probe
  right: Six right-angle male pins, sequence unresolved
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - Benni makeu online Store. Single PH4502C green probe kit. All six gallery IDs match. G2 has four fasteners.
    G5 S6afd75fa268 shows two W103 controls, three ICs, BNC and right angle header. Expanded text warns of
    batch variations.
  - Eleven drawing-only positions. Pin mapping from matching comparison, no continuity, copper or drill claim.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012842330749.html
  option: Single pictured module
  question: Header order, BNC tails and PCB size
  sources:
  - url: https://thinkrobotics.com/products/ph4502c-ph-meter
    status: matched
    match: ThinkRobotics ff63777869e6b96bdc4f90f83670f474e0f901d1_original.jpg front rotated half turn, rear
      reflected once. Four holes, paired W103 with outside screws, three ICs, black disc and six posts match
      G5. Diymore rear branding not confirmed on primary.
    finding: 42 x 32 x 20 mm listing. 510 x 389 px PCB agrees with first two dimensions. Right header V+ G
      G Po Do To. Five square BNC joints.
    use: Use 42 x 32 nominal for estimates. No transfer of branding or exact ratings.
  next_check: Check rear, grounds, thermal element and BNC shield on sample.
components:
- item: Header
  marking: Six male right-angle pins
  quantity: 1
  status: unmatched
- item: BNC jack
  marking: Threaded body and five solder joints
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: W103
  quantity: 2
  status: unmatched
- item: Eight lead IC
  marking: Codes unclear, analog conditioning likely
  quantity: 3
  status: unmatched
- item: Three lead package
  marking: Between controls
  quantity: 1
  status: unmatched
- item: Disc
  marking: Black, temperature element candidate
  quantity: 1
  status: unmatched
- item: LED candidate
  marking: White chip packages
  quantity: 2
  status: unmatched
- item: Chip passives
  marking: Assorted, values unresolved
  quantity: 1
  status: unmatched
- item: Solder lands
  marking: BNC square rear joints, extents estimated
  quantity: 5
  status: unmatched
breakout_pcb_width: 42
breakout_pcb_height: 32
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - -17.75
  - 12.9
- - 17.85
  - 12.9
- - -17.75
  - -12.65
- - 17.85
  - -12.65
geometry_evidence: Matched ThinkRobotics nominal PCB extent. 153 px over five gaps implies 2.52 mm, use nominal
  2.54. G5 lower bores about 26 px on 650 px preview vs 300 px centre separation, giving 3.1 mm. G5 lower mounting
  span about 85 percent of PCB width as in comparison. Screw centres used for hidden bores. Right angle pins
  project about 6 mm, BNC about 20 mm. Assume sharp corners and 1.6 mm board.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 3.1
electronics:
  function: Green electrode interface with panel-mount BNC socket and two adjustment trimmers. The detachable
    pH probe is outside the board study.
  placement_assumption: BNC left, trimmers at top. Header projects right.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_6_pin and long
    version unresolved. No local BNC candidate. Two square joint pairs surround one central joint.
  unknowns: Confirm V+, temperature function, ground roles and jack continuity.
interface:
  kind: mixed
  mask: Green
  orientation: BNC left, trimmers at top. Header projects right.
  numbering: Local positions in physical order.
  row_order: J1 top down. J2 to J6 are rear lands of one BNC viewed through front.
  placement: BNC left, trimmers at top. Header projects right.
  mounting_note: Four corner fixings. Check diameter, insulation and hardware clearance.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Confirm V+, temperature function, ground roles and jack continuity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: Right-angle header, rear joints, projected to front.
    face: front
    pad1_mm:
    - 40.47
    - 9.5
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - V+
    - G1
    - G2
    - Po
    - Do
    - To
    label_edge: right
  - ref: J2
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.4
    size_mm:
    - 2.4
    - 2.4
    angle: 0
    direction: 1
    pad1_mm:
    - 1.65
    - 10.07
    pads:
    - 1
    signals:
    - SH1
    label_edge: top
  - ref: J3
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.4
    size_mm:
    - 2.4
    - 2.4
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 10.07
    pads:
    - 1
    signals:
    - SH2
    label_edge: top
  - ref: J4
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.4
    size_mm:
    - 2.4
    - 2.4
    angle: 0
    direction: 1
    pad1_mm:
    - 5.69
    - 14.15
    pads:
    - 1
    signals:
    - PROBE
    label_edge: left
  - ref: J5
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.4
    size_mm:
    - 2.4
    - 2.4
    angle: 0
    direction: 1
    pad1_mm:
    - 1.65
    - 18.35
    pads:
    - 1
    signals:
    - SH3
    label_edge: bottom
  - ref: J6
    family: solder_land
    location_only: true
    outline: rect
    id: study_solder_land
    pitch_mm: 2.4
    size_mm:
    - 2.4
    - 2.4
    angle: 0
    direction: 1
    pad1_mm:
    - 9.9
    - 18.35
    pads:
    - 1
    signals:
    - SH4
    label_edge: bottom
  pin_descriptions:
    V+: Supply input, verify voltage
    G1: Upper ground, verify return
    G2: Lower ground, verify return
    Po: Analog pH output
    Do: Limit comparator output
    To: Temperature output candidate
    SH1: Upper outer shell lug candidate
    SH2: Upper inner shell lug candidate
    PROBE: Probe centre input candidate
    SH3: Lower outer shell lug candidate
    SH4: Lower inner shell lug candidate
  survey:
  - - Header
    - Right angle, six pins
  - - Input
    - BNC probe
  - - Controls
    - Offset and threshold likely
  - - Scale
    - Comparison estimate
  land_location_note: J2 to J6 approximate square joint extents on reverse, projected once. No claim of electrical
    continuity.
  pin_names:
    G1: G
    G2: G
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - BNC base
    - charcoal
    - 5.5
    - 14
    - 0
    - 10.8
    - 11.5
    - 11
  - - Trim L
    - charcoal
    - 13.6
    - 2.55
    - 0
    - 9.7
    - 4.5
    - 10
  - - Trim R
    - charcoal
    - 28.8
    - 2.55
    - 0
    - 9.7
    - 4.5
    - 10
  - - TO92
    - charcoal
    - 20.8
    - 2.65
    - 0
    - 4.2
    - 3.4
    - 6
  - - IC1
    - charcoal
    - 16.25
    - 17.55
    - 0
    - 5
    - 4
    - 1.6
  - - IC2
    - charcoal
    - 32.1
    - 17.15
    - 0
    - 5
    - 4
    - 1.6
  - - IC3
    - charcoal
    - 15.6
    - 27.8
    - 0
    - 4
    - 5
    - 1.6
  - - Disc
    - charcoal
    - 35
    - 26.7
    - 0
    - 4.5
    - 2.1
    - 6
photo_metrology:
  views:
  - image: ThinkRobotics ff63777869e6 1000 square lower panel
    source: PH-4502C rear with trimmers above, fastener centres estimated
    option: Single pictured module
    face: rear
    straight_on: true
    bounds_px:
    - 165
    - 538
    - 675
    - 927
    error_px: 5
    points_px:
      H1:
      - 635
      - 576
      H2:
      - 204
      - 576
      H3:
      - 635
      - 887
      H4:
      - 204
      - 883
      J1.1:
      - 184
      - 653
      J1.2:
      - 184
      - 683
      J1.3:
      - 184
      - 713
      J1.4:
      - 184
      - 744
      J1.5:
      - 184
      - 775
      J1.6:
      - 184
      - 806
      J2.1:
      - 655
      - 660
      J3.1:
      - 555
      - 660
      J4.1:
      - 606
      - 710
      J5.1:
      - 655
      - 761
      J6.1:
      - 555
      - 761
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
    size_mm:
    - 42
    - 32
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
| Header · Six male right-angle pins | unmatched |
| BNC jack · Threaded body and five solder joints | unmatched |
| Trimmer · W103 | unmatched |
| Eight lead IC · Codes unclear, analog conditioning likely | unmatched |
| Three lead package · Between controls | unmatched |
| Disc · Black, temperature element candidate | unmatched |
| LED candidate · White chip packages | unmatched |
| Chip passives · Assorted, values unresolved | unmatched |
| Solder lands · BNC square rear joints, extents estimated | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
