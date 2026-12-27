<!-- oomp:readme:start -->
# INMP441 I2S MEMS microphone module, black PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

MH-ET LIVE INMP441 I2S microphone module, black round PCB with loose header.

Six relief markers only. Microphone, passives and loose strip omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/sound/microphone/inmp441/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005004862555297.html)

## Details

[oom.lt/8142ac](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress) · BIP39 **life betray derive afford** · MD5-6 `8142AC`

PCB outline · 13.56 × 13.66 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: sound
taxonomy_5: microphone
taxonomy_6: inmp441
taxonomy_7: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 18
webpage_aliexpress: https://www.aliexpress.com/item/1005004862555297.html
part_number_aliexpress: '1005004862555297'
sources:
  listing: https://www.aliexpress.com/item/1005004862555297.html
  manual: https://ae-pic-a1.aliexpress-media.com/kf/Sab816d3d113c4cdfa6320df1885d1327G.pdf
title: INMP441 I2S MEMS microphone module, black PCB
description: Round digital MEMS microphone breakout with six through holes in two groups of three and a bottom acoustic
  port.
variant: MH-ET LIVE INMP441 I2S microphone module, black round PCB with loose header.
identity_evidence: Exact seller listing identifies INMP441 and I2S; images show a circular black PCB with a central
  acoustic opening on the reverse.
listing_review:
  checked: '2026-12-22'
  item: '1005004862555297'
  store: Liludin Electronics Store
  selected_variant: Single listed module; no variant selector shown.
  source: Exact AliExpress item in visible in-app browser, gallery, specifications and seller description.
  observations:
  - Gallery shows microphone package, round board, six holes and loose straight header.
  - Reverse image shows central acoustic port and labels GND, VDD, SD, L/R, WS and SCK.
  - Seller describes a bottom-port microphone and claims 1.8 to 3.3 V input.
  conflicts:
  - Generic AI overview package dimensions are not credible PCB dimensions; do not use for geometry.
open_questions:
- Measure board diameter, edge notches, thickness, hole pitch and acoustic port position.
- Confirm microphone identity, pinout, electrical limits and whether the pictured header is included.
- Confirm acoustic-port clearance and usable mounting arrangement on a physical module.
study_review:
  checked: '2026-12-27'
  option: Single item, no selector
  evidence:
  - Fresh inspection confirms gallery and seller panels. Use 441 upright and reflect Y from the rear for this drawing.
  - The older X reflection below used a frame rotated 180 degrees. Arc and cutout support now exists.
  - Gallery 1, 2 and 4 show a black round module, microphone package, two opposing edge notches, two rows of three
    contacts and a separate straight header strip.
  - 'Gallery 3 shows the reverse: with notch at top, top row reads GND VDD SD left to right and bottom row reads
    L/R WS SCK. Mirror horizontally once when referring to the microphone face with the same top edge. A central
    acoustic opening is visible.'
  - Expanded description describes SCK, WS, L/R and SD and claims 1.8 to 3.3 V input; the listing does not supply
    a board diameter, notch dimensions or acoustic opening dimensions. The linked manual opens as a 100 by 100 placeholder
    and supplied no readable geometry.
  uncertainty: Measure diameter, notches, central acoustic bore and clearance, header locations and copper/drill
    pattern; verify legends, wiring and safe voltage on the selected unit.
  investigation_2026_12_23: The mixed PCB generator emits only a rectangular Edge.Cuts; its pin guide and dimension views also
    render rectangular outlines. Circle references in the code are limited to individual contacts and mounting holes.
    A round PCB with two edge notches and an acoustic opening requires coordinated, tested outline, drawing and
    audit support; a rectangle would misrepresent the part.

recovery_attempts:
- checked: '2026-12-23'
  option: 'Single item; no selector'
  images: 'Gallery 1-4 and enlarged front and reverse photographs in expanded seller description.'
  observations: 'Round black PCB has opposed semicircular edge notches, two three-hole rows and a central acoustic opening; reverse legends include GND, VDD, SD, L/R, WS and SCK. Loose header is shown separately.'
  limits: 'No board diameter, notch dimensions, hole pitch or other independently established PCB-plane scale is stated. Loose header appearance is not a calibrated reference. Acoustic opening is not a mounting bore.'
  needed: 'Measure disk diameter and notch profile, plus contact spacing and acoustic aperture on this exact module, or provide a straight-on photo with a ruler.'
- checked: '2026-12-27'
  option: Single item, no selector
  images: >-
    Exact Liludin listing in visible in-app browser. Capture 20261227T002011589382Z.
    Four gallery images and both expanded description panels. PDF returned invalid response.
  observations: >-
    Gallery 2 and 3 show opposite faces. The description repeats the front and rear.
    Three small via-like dots align after reflecting Y. The component face with 441 upright
    therefore has L/R WS SCK at the top, GND VDD SD below. No mounting bores seen.
  limits: >-
    Assume two equal parallel rows accepting halves of the pictured loose six-pin strip.
    Neither the seller nor the generic specifications give a verified board scale.
  needed: Confirm header pitch, contact order, rim, notches and acoustic opening on this revision.
geometry_evidence:
  scale: >-
    Provisional 2.54 mm pitch. Both faces fit separately using four end holes, circular
    rim samples and two interior holes as checks. Reading bounds exclude pitch error,
    departures from circularity, lens distortion and board thickness. Front 13.41 x 13.77
    and rear 13.68 x 13.68 mm with about 0.8 mm reading allowance in each axis.
    Largest disagreement across 17 points is 0.329 mm at the bottom notch depth point.
    Both middle holes are within 0.03 mm of the predicted centres on each face.
  outline: >-
    Parent radii 6.90 and 6.92 mm. Use a symmetric 13.56 x 13.66 mm profile with short
    side flats, notch lips 2.1 mm apart and depths about 0.8 mm. Ignore panel tabs
    and laminate shadows. Approximated arc joins and flat lengths require measurement.
    Rear port outer gold ring spans 41 px. Inner rim about 31 px at 24 px/mm suggests
    a 1.25 mm opening near the centre. Keep the sound path clear. Bore and clearance unknown.
  contacts: >-
    Row spacing 7.71 and 7.75 mm. Use 7.74 mm with a small common right and upper offset.
    Ring widths 34 to 37 px suggest 1.45 mm illustration diameters. Contact locations only.
    Copper, drills, tolerances, actual thickness, material and hardware fit remain unknown.
    Display thickness assumed 1.6 mm. No component height envelope.
  orientation: >-
    The older review mirrored X with the rear top edge held fixed. Here the 441 mark
    is upright with the metal can on the right. Match the triangular pattern of dots by
    reflecting Y once. Rear left dot above L/R matches the lower left front dot,
    inner left dot matches the upper one, and the right dot stays right.
    Check registration and each signal on a sample before use.
electronics:
  function: Bottom-port digital MEMS microphone with I2S output per seller.
  placement_assumption: Component face with 441 upright, passives to left.
  matching_notes: Six location markers only. Loose strip and fitted parts omitted.
  unknowns: Confirm actual microphone, supply limits, L/R behaviour, pin order and acoustic clearance.
components:
- {item: Solder lands, quantity: 6, status: unmatched, marking: Rear legends on six contact rings}
- {item: Possible header sections, quantity: 2, status: candidate, marking: Single loose six-pin strip pictured, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin}
- {item: Microphone, quantity: 1, marking: 441 visible and INMP441 per seller, status: unmatched}
- {item: Small passives, quantity: 2, status: unmatched, marking: One tan and one dark body. Values unverified.}
breakout_pcb_width: 13.56
breakout_pcb_height: 13.66
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer:
  - [5.73, 0]
  - {via: [6.78, 0.8], to: [7.83, 0]}
  - {via: [11.666, 1.944], to: [13.56, 5.496]}
  - [13.56, 8.164]
  - {via: [11.666, 11.716], to: [7.83, 13.66]}
  - {via: [6.78, 12.86], to: [5.73, 13.66]}
  - {via: [1.894, 11.716], to: [0, 8.164]}
  - [0, 5.496]
  - {via: [1.894, 1.944], to: [5.73, 0]}
  cutouts:
  - {center: [6.83, 6.85], diameter: 1.25}
mounting_holes: []
coordinate_system: Component face, 441 upright. All coordinates in mm from top left with Y down.
interface:
  kind: mixed
  mask: Black
  orientation: Component face, 441 upright and metal can at right.
  numbering: Independent contact markers. Pad numbers unknown.
  row_order: Top L/R WS SCK and bottom GND VDD SD from left to right.
  placement: Provisional 2.54 mm pitch from a straight header candidate. Rear reflected vertically.
  land_location_note: Six locations, no copper or drills. Verify on sample.
  mounting_note: No mounting holes visible. Central opening is the sound port.
  model_note: Six relief markers only. Microphone, passives and loose strip omitted.
  pin_names: {LR: L/R}
  pinout_note: Keep the rear sound port clear. Confirm orientation and supply before use.
  pin_descriptions:
    LR: Left or right I2S channel select input.
    WS: I2S word select input.
    SCK: I2S serial bit clock input.
    GND: Supply ground.
    VDD: Supply input. Verify limits on sample.
    SD: I2S serial audio data output.
  survey:
  - [Contacts, Six locations only. Copper and drills unknown.]
  - [Mounting, No mounting holes seen. Keep port clear.]
  - [Outline, Provisional. Assumes 2.54 mm pitch.]
  - [Microphone, INMP441 per seller. Confirm package.]
  connectors:
  - {ref: J1, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.45, 1.45], pitch_mm: 1.45, angle: 0, direction: 1, pad1_mm: [4.3, 2.89], pads: [1], signals: [LR]}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.45, 1.45], pitch_mm: 1.45, angle: 0, direction: 1, pad1_mm: [6.84, 2.89], pads: [1], signals: [WS]}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.45, 1.45], pitch_mm: 1.45, angle: 0, direction: 1, pad1_mm: [9.38, 2.89], pads: [1], signals: [SCK]}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.45, 1.45], pitch_mm: 1.45, angle: 0, direction: 1, pad1_mm: [4.3, 10.63], pads: [1], signals: [GND]}
  - {ref: J5, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.45, 1.45], pitch_mm: 1.45, angle: 0, direction: 1, pad1_mm: [6.84, 10.63], pads: [1], signals: [VDD]}
  - {ref: J6, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.45, 1.45], pitch_mm: 1.45, angle: 0, direction: 1, pad1_mm: [9.38, 10.63], pads: [1], signals: [SD]}
study_geometry:
  basis: Six illustrative contact markers, hardware omitted.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    pitch_mm: 2.54
    basis: Two three-hole rows with a loose six-pin straight breakaway strip pictured. Test two three-pin sections.
    limits: Pitch unconfirmed. A 2 mm alternative scales all lengths by 2/2.54. Measure both rows before fit.
  views:
  - image: Gallery 2 front 800px
    source: Exact INMP441 seller image, black surface boundary and gold ring centres.
    option: Single item, no selector
    face: front
    error_px: 2
    disk:
      rows: [[J1.1, J2.1, J3.1], [J4.1, J5.1, J6.1]]
      extrema: [left, top_left, right, bottom_right]
      rim_px: [[737,463],[717,481],[693,495],[669,505],[643,511],[521,485],[500,470],[481,450],[465,428],[454,403],[485,271],[506,254],[529,241],[554,233],[579,228],[695,255],[716,269],[735,287],[750,308],[761,333]]
    points_px:
      J1.1: [569,277]
      J2.1: [627,289]
      J3.1: [685,302]
      J4.1: [535,431.5]
      J5.1: [594,444.5]
      J6.1: [653,457]
      dot_a: [554,317]
      dot_b: [508,378]
      dot_c: [721,397]
      left: [453,333]
      right: [762,399]
      top_left: [614,227]
      top_right: [661,237]
      top_depth: [636,248]
      bottom_left: [555,502]
      bottom_right: [603,514]
      bottom_depth: [579,490]
  - image: Gallery 3 rear 800px
    source: Exact INMP441 rear seller image with gold arcs and all six labels.
    option: Single item, no selector
    face: rear
    error_px: 2
    disk:
      reflect: y
      rows: [[J1.1, J2.1, J3.1], [J4.1, J5.1, J6.1]]
      extrema: [left, bottom_left, right, top_right]
      rim_px: [[687,576],[667,596],[644,611],[619,622],[594,629],[467,615],[443,602],[422,583],[403,561],[389,535],[415,397],[436,378],[459,363],[484,352],[509,345],[634,361],[658,374],[679,392],[697,414],[712,439]]
    points_px:
      J4.1: [506,397]
      J5.1: [567.5,406.5]
      J6.1: [628.5,415]
      J1.1: [472.5,558]
      J2.1: [535,568]
      J3.1: [598,577]
      dot_a: [476,510]
      dot_b: [458,436]
      dot_c: [671,494]
      left: [383,462]
      right: [717,511]
      bottom_left: [552,342]
      bottom_right: [603,349]
      bottom_depth: [577,361]
      top_left: [495,626]
      top_right: [548,635]
      top_depth: [521,614]
      port: [551.5,484]
      port_left: [536,482]
      port_right: [567,487]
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
| Solder lands · Rear legends on six contact rings | unmatched |
| [Possible header sections · Single loose six-pin strip pictured](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Candidate — unverified |
| Microphone · 441 visible and INMP441 per seller | unmatched |
| Small passives · One tan and one dark body. Values unverified. | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
