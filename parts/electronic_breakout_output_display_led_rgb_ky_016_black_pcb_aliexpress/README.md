<!-- oomp:readme:start -->
# KY-016 common-cathode RGB LED

AI-generated CAD images and instructions. Errors possible.

## Summary

Single KY-016 four-pin RGB LED board

Joint markers and approximate bent header envelope. No header copper or drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/led/rgb/ky_016/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009235505823.html)

## Details

[oom.lt/ca75e9](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress) · BIP39 **skill quantum home swift** · MD5-6 `CA75E9`

PCB outline · 18.8 × 14.9 mm<br>
[Part folder](./) · `electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: led
taxonomy_6: rgb
taxonomy_7: ky_016
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N162
webpage_aliexpress: https://www.aliexpress.com/item/1005009235505823.html
part_number_aliexpress: '1005009235505823'
sources:
  listing: https://www.aliexpress.com/item/1005009235505823.html
title: KY-016 common-cathode RGB LED
description: Single through-hole RGB LED with three series resistors and four right-angle pins for independent colour
  control.
variant: Single KY-016 four-pin RGB LED board
identity_evidence: Only listed module. KY-016 in description drawing. Gallery 1 to 3 show a clear LED, two fixing
  holes and a four-pin header with RGB markings on both faces. No addressable ring or controller.
listing_review:
  checked: '2026-12-29'
  item: '1005009235505823'
  store: FDKJGECF Authorization Store
  selected_variant: Single KY-016 four-pin RGB LED board
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial browser
    export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller panel 1 specifies 5 V common cathode and PWM. Gallery 1 resistors R1 to R3 marked 151.
  conflicts: []
breakout_pcb_width: 18.8
breakout_pcb_height: 14.9
geometry_evidence:
  outline: Description 1 dimension arrows along PCB edges with header on right, excludes projecting pins. Tolerance
    unspecified. Rectangular corners, assumed 1.6 mm thickness. Provisional interface only. Use PCB face corners,
    excluding thickness shadow.
  front_reference:
    image: G2 800 square, LED up
    corners_px:
    - - 43
      - 384
    - - 510
      - 193
    - - 680
      - 534
    - - 201
      - 735
    corners_mm:
    - - 0
      - 0
    - - 18.8
      - 0
    - - 18.8
      - 14.9
    - - 0
      - 14.9
    via_px:
    - 121
    - 412
    via_mm:
    - 2.19
    - 2.21
    error_px: 3
  check: Reflect X once since header shifts to left on rear. H1 held out from corner fit. Allow 0.55 mm given 3
    px front at roughly 0.04 mm/px, 3 px rear at about 0.09 mm/px and corner uncertainty. H2 independently projects
    to 2.17, 12.72 on G2 versus 1.99, 12.61 on G3. Use rear for joint centres. G2 near inner bore spans roughly
    67 px at both holes, about 2.5 mm. Confirm drill sizes and minimum edge web near 0.74 mm.
  led: G3 four internal lead joints near [473,449], [432,495], [467,517], [430,561] px. Approximate centre from
    their centroid. Clear lens projects about 130 px across G1, near 5 mm. Height unknown.
observed_interface:
  reference: Gallery 2 top side with pins pointing right, checked against gallery 3 underside
  top_to_bottom:
  - '-'
  - R
  - G
  - B
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sced6f6b28d3040e187bee48b8daf599cP.pdf
  status: Unverified listing link.
open_questions:
- Confirm resistance and LED package, lens centre and height, board thickness, mounting drill and offsets, pin pitch
  and overhang.
study_review:
  checked: '2026-12-31'
  option: Single KY-016 four-pin RGB LED board
  evidence:
  - FDKJGECF Authorization Store, single four-pin module. G1 to G3 and D1 match saved images. D1 KY-016 gives 18.8
    and 14.9 mm arrows, common cathode, 5 V and PWM. Generic Voltage Regulator category conflicts with pictured
    RGB LED.
  - G1 R1, R2 and R3 read 151. G2 component side pins pointing right reads minus, R, G, B from top to bottom. G3
    rear mirrors pin side and confirms minus at square end, B at opposite end. Two fixing holes and offset LED lead
    group agree.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.5
mounting_holes:
- - -7.2
  - 5.22
- - -7.41
  - -5.16
coordinate_system: Looking at LED, pins point right, minus uppermost. Connector centres in mm from upper left with
  Y down. Mounts from board centre with Y up.
photo_metrology:
  views:
  - image: G3 rear 800 square
    face: rear
    option: Single KY-016 four-pin RGB LED board
    source: D1 dimension arrows and G2 upper bore as held-out landmark. Header left on reverse.
    error_px: 3
    plane:
      px:
      - - 498
        - 193
      - - 617
        - 510
      - - 411
        - 757
      - - 280
        - 447
      mm:
      - - 0
        - 0
      - - 18.8
        - 0
      - - 18.8
        - 14.9
      - - 0
        - 14.9
      check_px:
      - 573
      - 511
      check_mm:
      - 16.61
      - 2.21
      max_error_mm: 0.55
    bounds_px:
    - - 498
      - 193
    - - 617
      - 510
    - - 411
      - 757
    - - 280
      - 447
    points_px:
      H1:
      - 573
      - 511
      H2:
      - 430
      - 687
      J1.1:
      - 465
      - 298
      J1.2:
      - 429
      - 343
      J1.3:
      - 390
      - 384
      J1.4:
      - 355
      - 429
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
electronics:
  function: RGB LED with independent channel inputs and a common cathode per D1.
  placement_assumption: Lens and resistors up, bent pins right.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin agrees
    in nominal pitch and first-pad shape, but drill and projection are unverified and long-pin version possible.
    No copper pattern adopted. 151 suggests 150 ohms. Approximate chip lengths around 3 mm support a 1206 candidate.
  unknowns: Confirm LED pinout, actual resistor values, allowed current, lens and header fit.
components:
- item: RGB LED
  quantity: 1
  marking: Clear four-lead lens, common cathode per D1
  status: unmatched
- item: Resistors
  quantity: 3
  marking: R1-R3 151
  status: candidate
  oomp: electronic_resistor_1206_150_ohm
- item: Bent header
  quantity: 1
  marking: '- R G B'
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Lens up, pins right.
  numbering: Down right edge from minus to B.
  row_order: Minus, R, G, B.
  placement: G3 rear joints projected onto component view.
  mounting_note: Two estimated 2.5 mm bores. Verify edge web.
  model_note: Joint markers and approximate bent header envelope. No header copper or drills.
  pinout_note: Confirm common cathode and drive limits before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Bent header
    location_only: true
    location_basis: G3 solder centres, observed 2.48 to 2.61 mm gaps support 2.54 mm candidate. No confirmed drill.
    face: rear
    pad1_mm:
    - 16.14
    - 3.54
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - K
    - R
    - G
    - B
    label_edge: right
  pin_names:
    K: '-'
  pin_descriptions:
    K: Common cathode per seller
    R: Red channel input
    G: Green channel input
    B: Blue channel input
  survey:
  - - Lens
    - Clear RGB
  - - Inputs
    - Separate R G B
  - - Common
    - Cathode per D1
  - - Scope
    - Joint locations only
study_geometry:
  basis: G1 projected chip locations, G3 projected LED leads. Heights, simplified lens envelope and contact relief
    illustrative. G2 raised tips appear around 5.5 mm past edge and G1 nearer 4 mm, allow 5.64 mm nominal projection
    for study only. Verify actual bent posts.
  contact_relief_mm: 0.04
  boxes:
  - - Housing
    - charcoal
    - 16.14
    - 7.35
    - 0
    - 2.54
    - 10.16
    - 2.5
  - - R1
    - graphite
    - 10.52
    - 3.61
    - 0
    - 3.2
    - 1.6
    - 0.65
  - - R2
    - graphite
    - 11.95
    - 7.31
    - 0
    - 1.6
    - 3.2
    - 0.65
  - - R3
    - graphite
    - 10.41
    - 11.88
    - 0
    - 3.2
    - 1.6
    - 0.65
  - - Bent0
    - silver
    - 16.14
    - 3.54
    - 2.5
    - 0.64
    - 0.64
    - 1.1
  - - Post0
    - silver
    - 20.13
    - 3.54
    - 3.6
    - 8.62
    - 0.64
    - 0.64
  - - Bent1
    - silver
    - 16.14
    - 6.08
    - 2.5
    - 0.64
    - 0.64
    - 1.1
  - - Post1
    - silver
    - 20.13
    - 6.08
    - 3.6
    - 8.62
    - 0.64
    - 0.64
  - - Bent2
    - silver
    - 16.14
    - 8.62
    - 2.5
    - 0.64
    - 0.64
    - 1.1
  - - Post2
    - silver
    - 20.13
    - 8.62
    - 3.6
    - 8.62
    - 0.64
    - 0.64
  - - Bent3
    - silver
    - 16.14
    - 11.16
    - 2.5
    - 0.64
    - 0.64
    - 1.1
  - - Post3
    - silver
    - 20.13
    - 11.16
    - 3.6
    - 8.62
    - 0.64
    - 0.64
  cylinders:
  - - Collar
    - silver
    - 8.5
    - 8.1
    - 1
    - 2.95
    - 1
  - - Lens
    - ivory
    - 8.5
    - 8.1
    - 2
    - 2.5
    - 8
  - - Lead0
    - silver
    - 9.718
    - 5.95
    - 0
    - 0.22
    - 1
  - - Lead1
    - silver
    - 9.818
    - 8.785
    - 0
    - 0.22
    - 1
  - - Lead2
    - silver
    - 7.223
    - 7.534
    - 0
    - 0.22
    - 1
  - - Lead3
    - silver
    - 7.218
    - 10.148
    - 0
    - 0.22
    - 1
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
| RGB LED · Clear four-lead lens, common cathode per D1 | unmatched |
| [Resistors · R1-R3 151](https://oom.lt/electronic_resistor_1206_150_ohm) | Candidate — unverified |
| Bent header · - R G B | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
