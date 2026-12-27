<!-- oomp:readme:start -->
# MT3608 adjustable boost converter

AI-generated CAD images and instructions. Errors possible.

## Summary

MT3608 1 pcs four-pad board

No contact drills, copper, fitted bodies or internal wiring. Verify the estimated length.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/dc_to_dc/step_up/mt3608/adjustable/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008598209388.html)

## Details

[oom.lt/de3448](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress) · BIP39 **taste pelican column casino** · MD5-6 `DE3448`

PCB outline · 35.44 × 16 mm<br>
[Part folder](./) · `electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: dc_to_dc
taxonomy_5: step_up
taxonomy_6: mt3608
taxonomy_7: adjustable
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 93
webpage_aliexpress: https://www.aliexpress.com/item/1005008598209388.html
part_number_aliexpress: '1005008598209388'
sources:
  listing: https://www.aliexpress.com/item/1005008598209388.html
title: MT3608 adjustable boost converter
description: Compact blue step-up converter with four input and output pads and an
  adjustment trimmer.
variant: MT3608 1 pcs four-pad board
identity_evidence: Seller title identifies adjustable MT3608 boost and selected image
  shows the compact four-pad layout.
listing_review:
  checked: '2026-12-22'
  item: '1005008598209388'
  store: Cityking Store
  selected_variant: 1 pcs
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Blue PCB has a trimmer, inductor and two pads at each short end labeled input
    and output.
  - Seller claims 2–24 V input, output above 5 V up to 28 V and 2 A peak; these claims
    require verification.
  conflicts:
  - Expanded description specifies 37 x 16 x 5 mm and mentions micro-USB input, while
    selected photo shows four end pads and no USB socket; applicability of dimensions
    and ratings to selected option is unclear.
open_questions:
- Verify PCB dimensions, pad pitch and polarity, chip marking and usable electrical
  limits.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1 pcs
    images: 'Exact configured listing selected option image and seller specification text.'
    observations: 'Selected image is a no-USB four-pad converter, with VOUT+ and VOUT- at one end and VIN+ and VIN- at the other. Seller description claims product size 37 x 16 x 5 mm and immediately mentions micro-USB input, which is absent from the selected photo.'
    limits: 'The description cannot be reliably matched to the selected no-USB carrier and no selected-specific dimension image establishes pad positions or scale.'
    needed: 'Measured selected no-USB PCB, four pad centres and drill/copper sizes, chip marking and trimmer envelope.'
  - checked: '2026-12-26'
    option: 1 pcs
    images: Gallery 1 through 13 and the embedded Picture section. Saved description panels 8, 14 and 16 at 1001 by 1001.
    observations: >-
      The last panel explicitly pictures the four-pad board with 37, 16 and 5 mm annotations.
      Two face-on images resolve all four contacts. Reverse reads MT3608 and MH and shows three filled joints.
    limits: Only the 16 mm line clearly spans the board in its plane. The 37 mm extent includes the visible laminate sidewall. No USB socket in any seller photo.
    needed: Check both bare dimensions, board thickness, corner finish, contact sizes and adjustment clearance on a specimen.
study_review:
  checked: '2026-12-26'
  option: 1 pcs
  evidence:
  - Cityking Store. Confirmed 1 pcs under a title advertising ten. Gallery 1 is a montage, 2 to 5 are angled views and 6 to 13 are quantity illustrations. The selected photo is gallery 6. No other connector variant pictured.
  - Expanded specifications list 2 to 24 V. Description claims over 93 percent efficiency, output above 5 V to 28 V and 2 A peak. The micro-USB paragraph does not match any pictured input. No manual displayed.
  - The visible embedded seller table has two banners followed by fourteen photos. Panels 3 to 7 show the board against backgrounds, 8 is face-on, 9 to 13 angled, 14 rear, 15 handheld, 16 dimensioned. Input and output legends and trimmer match the selected option.
  - Partial local capture 20261226T225031488314Z. Original panels 8, 14 and 16 and gallery 2 to 5 saved. Quantity thumbnails establish selection only. Other panels checked on screen.
  uncertainty: Seller ratings untested. Verify operating limits, polarity, actual components and wiring before use.
breakout_pcb_width: 35.44
breakout_pcb_height: 16
thickness_mm: 1.6
corner_radius_mm: 0.9
mounting_holes: []
coordinate_system: Component face with VOUT+ upper left, VIN+ upper right. Origin upper left, X right, Y down in mm. Reflect rear X once.
geometry_evidence:
  note: >-
    Panel 16 puts a 16 mm line across the bare short end excluding the screw. The long 37 mm line
    starts at the far top surface and ends at the bottom of the exposed near sidewall, roughly 35 pixels
    beyond the upper face. The detached 5 mm line does not isolate laminate thickness.
    Do not treat this angled image as a scale drawing. The generic 1 to 2 cm disclaimer is unusable as a PCB tolerance.
    Both front and rear fail a 37 by 16 mm bare aspect check with four pixels of picking error.
  scale: >-
    Apply only the seller short edge to two square-pixel, near-normal views. Straight sides and near-circular holes
    support this estimate. Four pixels cover fuzzy cut edges and small side drift. Front spans 951 by 431 px
    and rear 954 by 429 px, giving 35.304 and 35.580 mm. Use mean 35.44 mm. Endpoint propagation gives
    about 1 mm length reading error plus unknown systematic and seller errors. Using 37 mm instead would imply
    16.77 and 16.64 mm short edges and shift the front VIN- centre about 1.7 mm. Check actual size before fitting.
  edges: >-
    Small rounded transitions about 20 to 27 px give a provisional common radius of 0.9 mm. No dedicated
    mounting holes on either face. Laminate thickness 1.6 mm is illustrative. Actual material and tolerances unknown.
  contacts: >-
    Average front and reflected rear centres. The input pair sits about 0.37 mm lower than the output pair.
    Keep the offset. Shared centres differ by at most 0.23 mm. Bright openings about 51 px across suggest
    1.9 mm diameter. Visible rectangles about 130 by 80 px suggest 4.8 by 3 mm. Edge gaps at the input
    may approach zero. Plating, drills, copper bounds and polarity require verification.
  access: >-
    Three filled rear joints below the trimmer form a triangle. Mark visible solder extents around 50 px.
    No terminal numbering or wiper assignment proven. The screw projects below the long edge, with
    roughly 16 px visible beyond the edge in panel 8. Verify tool access, height, heat clearance and projection.
photo_metrology:
  views:
  - image: Seller panel 8 front, 1001 x 1001
    option: 1 pcs
    source: Panel 16 short 16 mm dimension between bare edges. Exclude the projecting brass adjuster.
    face: front
    straight_on: true
    axis: y
    span_mm: 16
    reference_px: [[505,277],[505,708]]
    error_px: 4
    bounds_px: [23,277,974,708]
    points_px: {J1.1: [99,390], J2.1: [99,592], J3.1: [904,400], J4.1: [904,602]}
  - image: Seller panel 14 rear, 1001 x 1001
    option: 1 pcs
    source: Same short dimension from panel 16. MT3608 upright with positive terminals at top.
    face: rear
    straight_on: true
    axis: y
    span_mm: 16
    reference_px: [[505,287],[505,716]]
    error_px: 4
    bounds_px: [22,287,976,716]
    points_px:
      J1.1: [902,399]
      J2.1: [900,601]
      J3.1: [93,409]
      J4.1: [94,611]
      J5.1: [749,571]
      J6.1: [683,636]
      J7.1: [618,573]
electronics:
  function: Adjustable boost converter with separate input and output solder positions.
  placement_assumption: Component side up with adjustment screw facing down. Rear joints projected to the front.
  matching_notes: >-
    Four exposed contacts have no fitted connector. Local catalogue returned no MT3608 or three-pad 3296 match.
    electronic_diode_schottky_sma_mdd_microdiode_semiconductor_ss34 has a symbol, two-pad 4 mm pattern and model.
    The faint SS34-like marking alone cannot confirm maker, package or orientation. No accepted match.
  unknowns: Check chip code, trimmer value, output limits, current, thermal performance and internal connections.
components:
- {item: Solder lands, quantity: 7, marking: Four open contacts and three rear joints, status: unmatched}
- {item: Trimmer, quantity: 1, marking: Blue body with P104 apparent, status: unmatched}
- {item: Inductor, quantity: 1, marking: '220', status: unmatched}
- {item: Diode, quantity: 1, marking: Faint SS34, status: unmatched}
- {item: Converter IC, quantity: 1, marking: Six leads and apparent AMB code, status: unmatched}
- {item: Chip resistor, quantity: 1, marking: '222', status: unmatched}
- {item: Chip capacitors, quantity: 2, marking: Unreadable, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Output left, input right. Positive contacts at top.
  numbering: Output pair then input pair, each top down. Rear joints left to right as projected.
  row_order: Output, input and three trimmer joints.
  placement: Trimmer on front. Three filled joints on rear.
  mounting_note: No separate mounting holes. Check end pads and screw access.
  land_location_note: Estimated markers only. Verify copper, plating, holes and edge clearance.
  model_note: No contact drills, copper, fitted bodies or internal wiring. Verify the estimated length.
  pinout_note: Rear joints shown through board. Verify polarity, limits and bare length on a sample.
  connectors:
  - {ref: J1, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [4.8,3], pad1_mm: [2.79,4.19], pitch_mm: 3.0, angle: 0, direction: 1, pads: [1], signals: [OUT_POS]}
  - {ref: J2, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [4.8,3], pad1_mm: [2.83,11.7], pitch_mm: 3.0, angle: 0, direction: 1, pads: [1], signals: [OUT_NEG]}
  - {ref: J3, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [4.8,3], pad1_mm: [32.82,4.56], pitch_mm: 3.0, angle: 0, direction: 1, pads: [1], signals: [IN_POS]}
  - {ref: J4, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [4.8,3], pad1_mm: [32.8,12.07], pitch_mm: 3.0, angle: 0, direction: 1, pads: [1], signals: [IN_NEG]}
  - {ref: J5, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.8,1.8], pad1_mm: [8.47,10.59], pitch_mm: 1.8, angle: 0, direction: 1, pads: [1], signals: [T1], ref_side: left}
  - {ref: J6, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.8,1.8], pad1_mm: [10.93,13.02], pitch_mm: 1.8, angle: 0, direction: 1, pads: [1], signals: [T2]}
  - {ref: J7, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.8,1.8], pad1_mm: [13.35,10.67], pitch_mm: 1.8, angle: 0, direction: 1, pads: [1], signals: [T3], ref_side: right}
  pin_names: {OUT_POS: VOUT+, OUT_NEG: VOUT-, IN_POS: VIN+, IN_NEG: VIN-}
  pin_descriptions:
    OUT_POS: Positive output legend
    OUT_NEG: Output return legend
    IN_POS: Positive input legend
    IN_NEG: Input return legend
    T1: Rear joint at left in projection
    T2: Lower rear joint
    T3: Rear joint at right in projection
  survey:
  - [Output, Left pair with positive up]
  - [Input, Right pair with positive up]
  - [Adjustment, Screw faces lower edge]
  - [Length, Check 35.44 mm estimate]
study_geometry:
  contact_relief_mm: 0.04
  basis: End rectangles 4.8 by 3 mm and rear discs 1.8 mm approximate visible patches. Relief 0.04 mm for illustration only.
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
| Solder lands · Four open contacts and three rear joints | unmatched |
| Trimmer · Blue body with P104 apparent | unmatched |
| Inductor · 220 | unmatched |
| Diode · Faint SS34 | unmatched |
| Converter IC · Six leads and apparent AMB code | unmatched |
| Chip resistor · 222 | unmatched |
| Chip capacitors · Unreadable | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
