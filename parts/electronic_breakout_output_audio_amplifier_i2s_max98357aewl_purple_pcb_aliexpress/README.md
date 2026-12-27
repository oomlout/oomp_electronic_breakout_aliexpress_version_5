<!-- oomp:readme:start -->
# MAX98357AEWL I2S audio amplifier module

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

MAX98357AEWL BGA, unsoldered terminal and header.

Contact relief markers only; amplifier, passives and loose hardware omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/amplifier/i2s/max98357aewl/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009759175798.html)

## Details

[oom.lt/2aa0dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress) · BIP39 **click alone fever govern** · MD5-6 `2AA0DD`

PCB outline · 17.2 × 18.5 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: amplifier
taxonomy_6: i2s
taxonomy_7: max98357aewl
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 86
webpage_aliexpress: https://www.aliexpress.com/item/1005009759175798.html
part_number_aliexpress: '1005009759175798'
sources:
  listing: https://www.aliexpress.com/item/1005009759175798.html
title: MAX98357AEWL I2S audio amplifier module
description: Purple I2S class D speaker amplifier breakout with two-pole output terminal
  footprint.
variant: MAX98357AEWL BGA, unsoldered terminal and header.
identity_evidence: Seller selected MAX98357AEWL and pictures the purple I2S amplifier
  board.
listing_review:
  checked: '2026-12-22'
  item: '1005009759175798'
  store: Jessinie
  selected_variant: MAX98357AEWL, 1pc, unsoldered
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Purple PCB with two speaker output pads and supplied two-pole screw terminal.
  - Listing also offers a distinct MAX98357AETE package and soldered variants.
  - Dimension image shows selected unsoldered BGA board next to assembled alternative
    dimensioned 18 x 19 mm; visual outlines appear alike.
  - Visible row LRC BCLK DIN GAIN SD GND Vin and output -/+; seller describes I2S.
  conflicts: []
open_questions:
- Verify PCB dimensions, pin labels, chip marking, terminal dimensions and footprint.
- Confirm whether output terminal and pin header are supplied loose for the selected
  variant.
geometry_evidence:
  scale: >-
    Provisional geometry for the unsoldered AEWL only. Six intervals across seven observed holes
    correspond to a candidate OOMP straight header at an assumed 2.54 mm pitch. The loose header
    does not set the photo scale by its apparent size. No dimension transferred from the TQFN.
  comparison: >-
    Gallery 7 left and gallery 8 rear yield 17.14 x 18.48 and 17.26 x 18.54 mm.
    Use 17.2 x 18.5 mm as a working outline. Reading bounds are about 0.74 x 0.77 and
    1.09 x 1.13 mm respectively. Maximum difference among eleven projected centres is
    0.174 mm at Vin. The two speaker holes span 3.53 and 3.54 mm, plausible for a
    separate 3.5 mm terminal candidate. Neither footprint confirms the true scale.
  outline: >-
    Front upper clips run about 15 px along each edge. Lower corners turn over about
    16 to 19 px with softened transitions. Approximate all four with 0.9 mm chamfers.
    Model the two upper openings at about 3 mm from roughly 52 px front and 36 px rear.
    Verify plating, local edge webs, drill sizes and clip shape before use.
  contacts: >-
    Use rounded centres from both projections. Seven signal markers at 2.54 mm intervals
    span the observed row. Apparent rings about 31 px and 36 px suggest marker diameters
    1.75 and 2.0 mm for signals and speaker. Individual guide spans use those diameters.
    Check the outer two signals against the edges. Rear reading error exceeds their margins.
    No contact copper, drills, hardware or internal connections. Assume 1.6 mm thickness
    for display. Material, tolerance, clearance and physical fit unknown.
  history: >-
    The older comparison below remains withdrawn. See withdrawn_geometry for its original values.
  review: >-
    The following older estimates used a different package. Withdrawn from the build on 26 December pending a
    scale for AEWL. All 11 centres agree between the two photos to within 0.009 of the width and 0.008
    of the height. The endpoint span of the seven signal holes is about 89 percent of board width.
    These ratios from photo_alignment cannot establish millimetres.
  withdrawn_estimate: Seller dimension image labels adjacent assembled variant 18 x 19 mm; selected
    unsoldered BGA board has visually matching outline. Estimated positions scaled
    from image, assuming matching 18 x 19 mm outline; bores approx x2.2/15.8 y2.4,
    diameter 3.2 mm. Contact centres x1.1 to 16.9 y17.0 at assumed 2.54 mm pitch;
    outputs approx x7.1/10.8 y3.4 mm.
  withdrawn_limits: Dimensions are stated for adjacent assembled variant; confirm selected BGA
    board, clipped corners, hole centres, diameter, copper and drill. 1.6 mm thickness
    and square outline are assumptions; markers are illustrative.
study_review:
  checked: '2026-12-26'
  option: MAX98357AEWL, 1pc, unsoldered
  evidence:
  - Reselected MAX98357AEWL and 1pc on the exact Jessinie item. Gallery 8 shows loose hardware and the BGA-9 rear inset.
  - Gallery 7 left matches the BGA face. Description panel 3 repeats gallery 7. The manual and earlier inspection supply no AEWL pitch.
  - Conditional scale from a plausible seven-pin strip. Check actual pitch, speaker spacing and both bare edges before fitting.
  - Selected BGA board image shows two mounting holes, speaker -/+ pads and seven
    signal holes LRC BCLK DIN GAIN SD GND Vin.
  - Adjacent assembled variant dimensioned 18 x 19 mm; selected outline appears visually
    similar.
  uncertainty: Confirm outline including clipped corners, dimensions, contacts, bores,
    pin functions, actual device and loose hardware.
electronics:
  function: I2S input class D speaker amplifier breakout.
  placement_assumption: Component face up, seven signal holes along lower edge and
    speaker pads at top.
  matching_notes: Loose hardware omitted; nine individual locations, not actual copper
    or drills.
  unknowns: Verify selected BGA device marking, actual supply and output limits, assembly
    and contact positions.
components:
- item: Solder lands
  quantity: 9
  marking: LRC BCLK DIN GAIN SD GND VIN and speaker - +
  status: unmatched
- item: Loose seven-pin header
  quantity: 1
  marking: 2.54 mm pitch assumed
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin
- item: Loose two-pole screw terminal
  quantity: 1
  marking: Green two-position block, candidate 3.5 mm spacing
  status: candidate
  oomp: electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_green_screw_terminal_1x02_p3_5_mm_green
- item: Amplifier
  quantity: 1
  marking: MAX98357AEWL per seller
  status: unmatched
- item: Passive components
  status: unmatched
breakout_pcb_width: 17.2
breakout_pcb_height: 18.5
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: [[0.9, 0], [16.3, 0], [17.2, 0.9], [17.2, 17.6], [16.3, 18.5], [0.9, 18.5], [0, 17.6], [0, 0.9]]
hole_diameter_mm: 3.0
mounting_holes: [[-6.4, 7.03], [6.27, 7.06]]
coordinate_system: Component side, speaker pads up. Bores relative to centre with Y up. Contacts from top left with Y down. All lengths in mm.
interface:
  kind: mixed
  mask: Purple
  orientation: Component face up; signal row at bottom, speaker pads at top.
  numbering: Independent contact locations; physical pad numbers unverified.
  row_order: Signal row LRC BCLK DIN GAIN SD GND Vin left to right; speaker - then
    + left to right.
  placement: Provisional 2.54 mm signal pitch. Both views checked against every centre.
  land_location_note: Nine locations, no copper or drills; copper and drills unverified; hardware
    loose.
  mounting_note: Two photo-estimated bores; verify diameter and centres.
  model_note: Contact relief markers only; amplifier, passives and loose hardware
    omitted.
  pin_names: {VIN: Vin, SPK_MINUS: "SPK-", SPK_PLUS: "SPK+"}
  pinout_note: Contact locations only. Neither speaker terminal is a ground reference.
  pin_descriptions:
    LRC: I2S left/right word select input.
    BCLK: I2S bit clock input.
    DIN: I2S serial audio input.
    GAIN: Gain selection input; configuration to verify.
    SD: Shutdown or channel selection input; configuration to verify.
    GND: Supply ground.
    VIN: Supply input; range to verify.
    SPK_MINUS: Negative differential speaker output; not supply ground.
    SPK_PLUS: Positive differential speaker output.
  survey:
  - - Contacts
    - Nine locations, no copper or drills
  - - Mounting
    - Two bores, about 3 mm each
  - - Outline
    - Provisional, 2.54 mm pitch assumed
  - - Amplifier
    - MAX98357AEWL per seller
  connectors:
  - {ref: J1, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.75, 1.75], pitch_mm: 1.75, angle: 0, direction: 1, pad1_mm: [0.95, 16.25], pads: [1], signals: [LRC]}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.75, 1.75], pitch_mm: 1.75, angle: 0, direction: 1, pad1_mm: [3.49, 16.25], pads: [1], signals: [BCLK]}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.75, 1.75], pitch_mm: 1.75, angle: 0, direction: 1, pad1_mm: [6.03, 16.25], pads: [1], signals: [DIN]}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.75, 1.75], pitch_mm: 1.75, angle: 0, direction: 1, pad1_mm: [8.57, 16.25], pads: [1], signals: [GAIN]}
  - {ref: J5, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.75, 1.75], pitch_mm: 1.75, angle: 0, direction: 1, pad1_mm: [11.11, 16.25], pads: [1], signals: [SD]}
  - {ref: J6, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.75, 1.75], pitch_mm: 1.75, angle: 0, direction: 1, pad1_mm: [13.65, 16.25], pads: [1], signals: [GND]}
  - {ref: J7, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.75, 1.75], pitch_mm: 1.75, angle: 0, direction: 1, pad1_mm: [16.19, 16.25], pads: [1], signals: [VIN]}
  - {ref: J8, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [2.0, 2.0], pitch_mm: 2.0, angle: 0, direction: 1, pad1_mm: [6.72, 3.25], pads: [1], signals: [SPK_MINUS]}
  - {ref: J9, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [2.0, 2.0], pitch_mm: 2.0, angle: 0, direction: 1, pad1_mm: [10.26, 3.22], pads: [1], signals: [SPK_PLUS]}
study_geometry:
  basis: Nine illustrative contact relief markers; amplifier, passives and loose hardware
    omitted.
  contact_relief_mm: 0.05
recovery_attempts:
  - checked: '2026-12-23'
    option: MAX98357AEWL, 1pc, unsoldered
    images: 'Exact configured listing selected BGA-9 option and comparison gallery image.'
    observations: 'Selected board has seven signal pads, two speaker pads and two mounting bores with loose header and terminal. Comparison image places 18 x 19 mm arrows on the adjacent assembled board, with a visually similar but different device package.'
    limits: 'Existing 18 x 19 mm outline, 3.2 mm holes and 2.54 mm row positions are explicitly provisional estimates derived from an unmatched adjacent variant; no independent selected-board scale or verified copper/drill dimensions was found.'
    needed: 'Measured unsoldered AEWL PCB, two bores, seven signal and two output pad centres and drills; verify supplied loose hardware and device.'
  - checked: '2026-12-26'
    option: MAX98357AEWL, 1pc, unsoldered
    images: >-
      Jessinie Store, selected MAX98357AEWL and 1pc in the visible listing, reselected after one reload.
      Capture 20261226T213305638598Z. Gallery 5 and 7 to 11, all four description panels and both manual pages saved.
      Gallery 1 video cover and 2 to 4 and 6 inspected on screen. Gallery 7 repeats description 3.
    observations: >-
      Gallery 8 reads MAX98357AEWL BGA-9 and shows a separate green two-pole terminal and a loose straight
      seven-pin strip. Gallery 5 and the left side of gallery 7 match the selected small device, 105 mark,
      unfilled holes and LRC BCLK DIN GAIN SD GND Vin sequence. Output minus is at left, plus at right.
      The rear inset shows 4-8 ohm 3W, 2.5-5.5V, default 9dB gain and (L+R)/2. Treat ratings as untested.
    limits: >-
      Gallery 7 arrows label only the assembled right-hand TQFN board. Its larger leaded device, silk placement
      and trace pattern around DIN and GAIN differ from the BGA version. Panel 1 is promotional and 2 and 4
      repeat the same service notice. The linked manual Sa4b535d8384f47fa931a7b591e1b6e44V.pdf confirms
      1005009759175798 on page 1. Neither page establishes the selected PCB dimensions or pitch.
      Reject the previous adjacent-board scale and the assumed common pitch. No measured thickness or drill data.
    needed: >-
      Supply a calibrated perpendicular view of this unsoldered AEWL board, or measure its two bare edges.
      Check the corner clips, hole diameters and connector positions against the saved points.
  - checked: '2026-12-26'
    option: MAX98357AEWL, 1pc, unsoldered
    images: >-
      Rechecked visible gallery 7 S00fd9e9abc394a7387ee273e5e7fa6c2G and 8 Sec31ef8232a44812849c26410db01f1dm
      against saved capture 20261226T213305638598Z. Expanded specifications, four panel identifiers and manual match.
    observations: All eleven positions projected from both faces using a provisional 2.54 mm strip. Secondary terminal spacing agrees within 0.05 mm of a candidate 3.5 mm pitch.
    limits: Absolute scale remains unknown. Conditional estimates replace the withdrawn adjacent-board draft for a drawing-only study.
    needed: Measure actual pitch, two bare edges, both bores and clips. Verify device, output polarity, hardware and clearances.
photo_alignment:
  rear_reflection: x
  orientation: >-
    Component face with speaker pads up. Rear has the same edge up. Identify H1 and the minus output
    on the left of the front. J1 to J7 follow the silk from LRC to Vin. J8 is minus and J9 plus.
    The rear is an inset in the selected BGA image. Contact identities on the reverse are projected
    from the front, not independent signal readings. Corners are virtual intersections of straight
    edges across the clipped ends. All observations are in original pixels with no accepted scale.
  front:
    image: Gallery 7 left half, 800 x 800
    option: MAX98357AEWL, 1pc, unsoldered
    error_px: 3
    corners_px: &amp_front_corners [[89,236],[391,234],[393,559],[92,561]]
    points_px: &amp_front
      H1: [128,275]
      H2: [351,272]
      J1.1: [108,522]
      J2.1: [153,521]
      J3.1: [197,521]
      J4.1: [242,520]
      J5.1: [287,520]
      J6.1: [332,519]
      J7.1: [376,518]
      J8.1: [208,292]
      J9.1: [270,291]
  rear:
    image: Gallery 8 selected option rear inset, 800 x 800
    option: MAX98357AEWL, 1pc, unsoldered
    error_px: 3
    corners_px: &amp_rear_corners [[95,488],[304,487],[306,712],[96,713]]
    points_px: &amp_rear
      H1: [278,514]
      H2: [124,515]
      J1.1: [294,685]
      J2.1: [264,685]
      J3.1: [233,685]
      J4.1: [202,685]
      J5.1: [171,685]
      J6.1: [140,685]
      J7.1: [109,686]
      J8.1: [223,527]
      J9.1: [180,527]
withdrawn_geometry:
  reason: The 23 December draft used a different package for scale. Do not restore without fresh evidence.
  placement: Estimated from seller image and assumed 2.54 mm header pitch.
  breakout_pcb_width: 18
  breakout_pcb_height: 19
  thickness_mm: 1.6
  corner_radius_mm: 0
  hole_diameter_mm: 3.2
  mounting_holes:
  - - -6.8
    - 7.1
  - - 6.8
    - 7.1
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.1
    - 17.0
    pads:
    - 1
    signals:
    - LRC
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 3.64
    - 17.0
    pads:
    - 1
    signals:
    - BCLK
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 6.18
    - 17.0
    pads:
    - 1
    signals:
    - DIN
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 8.72
    - 17.0
    pads:
    - 1
    signals:
    - GAIN
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 11.26
    - 17.0
    pads:
    - 1
    signals:
    - SD
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 13.8
    - 17.0
    pads:
    - 1
    signals:
    - GND
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 16.34
    - 17.0
    pads:
    - 1
    signals:
    - VIN
  - ref: J8
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 7.1
    - 3.4
    pads:
    - 1
    signals:
    - SPK_MINUS
  - ref: J9
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.0
    - 1.0
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 10.8
    - 3.4
    pads:
    - 1
    signals:
    - SPK_PLUS

photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin
    pitch_mm: 2.54
    basis: Loose straight seven-pin strip and matching row of seven holes on the unsoldered BGA board.
    limits: Both photos share this hypothesis. In-plane estimates scale with the actual pitch divided by 2.54 mm.
    cross_check:
      oomp: electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_green_screw_terminal_1x02_p3_5_mm_green
      pitch_mm: 3.5
      points: [J8.1, J9.1]
  views:
  - image: Gallery 7 left BGA face
    option: MAX98357AEWL, 1pc, unsoldered
    source: Six LRC to Vin intervals, provisional OOMP header
    face: front
    straight_on: true
    axis: x
    error_px: 3
    corners_px: *amp_front_corners
    points_px: *amp_front
    pitch_points: [J1.1, J2.1, J3.1, J4.1, J5.1, J6.1, J7.1]
  - image: Gallery 8 rear inset
    option: MAX98357AEWL, 1pc, unsoldered
    source: Same row observed from reverse, same pitch assumption
    face: rear
    straight_on: true
    axis: x
    error_px: 3
    corners_px: *amp_rear_corners
    points_px: *amp_rear
    pitch_points: [J1.1, J2.1, J3.1, J4.1, J5.1, J6.1, J7.1]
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
| Solder lands · LRC BCLK DIN GAIN SD GND VIN and speaker - + | unmatched |
| [Loose seven-pin header · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| [Loose two-pole screw terminal · Green two-position block, candidate 3.5 mm spacing](https://oom.lt/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_green_screw_terminal_1x02_p3_5_mm_green) | Candidate — unverified |
| Amplifier · MAX98357AEWL per seller | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
