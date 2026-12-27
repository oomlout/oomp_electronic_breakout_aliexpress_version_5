<!-- oomp:readme:start -->
# PAM8403 stereo amplifier with volume control

AI-generated CAD images and instructions. Errors possible.

## Summary

PAM8403 potentiometer version, green PCB

Nine markers and illustrative bodies. No copper, drills, panel hardware or small passives.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/amplifier/stereo/pam8403/volume_control/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008741597709.html)

## Details

[oom.lt/4c9ad3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_stereo_pam8403_volume_control_green_pcb_aliexpress) · BIP39 **erode story twelve field** · MD5-6 `4C9AD3`

PCB outline · 29.07 × 19.84 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_amplifier_stereo_pam8403_volume_control_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: amplifier
taxonomy_6: stereo
taxonomy_7: pam8403
taxonomy_8: volume_control
taxonomy_9: green_pcb
taxonomy_14: aliexpress
shortlist_rank: 49
webpage_aliexpress: https://www.aliexpress.com/item/1005008741597709.html
part_number_aliexpress: '1005008741597709'
sources:
  listing: https://www.aliexpress.com/item/1005008741597709.html
title: PAM8403 stereo amplifier with volume control
description: Green stereo audio amplifier board with a panel-mountable rotary volume-control
  shaft.
variant: PAM8403 potentiometer version, green PCB
identity_evidence: Seller title and image identify PAM8403 stereo amplifier with volume
  potentiometer; image shows green PCB and projecting threaded shaft, nut and washer.
listing_review:
  checked: '2026-12-22'
  item: '1005008741597709'
  store: HONGWEIWEI Factory Store
  selected_variant: Sole pictured potentiometer board
  source: Exact AliExpress listing in visible in-app browser and product photographs.
  observations:
  - Shaft projects from the side of the board; nut and washer are shown separately.
  - Seller claims 5 V supply and two channels of 3 W; operating conditions require
    verification.
  - Seller description claims product size 30 x 20 x 15 mm excluding protruding potentiometer
    rod, 1.6 mm glass-fiber PCB, supply range 2.5 to 5.5 V and 3 W x 2 at 4 ohms;
    size is not explicitly identified as bare PCB.
  - Front photo shows three audio-input contacts, two power contacts and four speaker-output
    contacts along one edge, with a projecting switch potentiometer shaft.
  conflicts:
  - Platform AI overview claims direct USB audio input, but visible board image does
    not establish that feature.
  - Nine contact positions are visible but the speaker-output polarity markings and
    physical mounting geometry are not reliably legible; seller size includes height
    and may include potentiometer body.
open_questions:
- Measure board, shaft, thread, nut clearance and connector positions; confirm input
  and speaker pin labels and amplifier marking.
- Obtain a legible contact map including both speaker polarities, bare PCB measurements
  and shaft/thread position and dimensions.
recovery_attempts:
  - checked: '2026-12-23'
    option: Sole pictured potentiometer board
    images: 'Exact configured listing, front and rear gallery images and seller description.'
    observations: 'Reverse image shows edge contacts independently of the rotary shaft and separate washer and nut; the front has three input, two power and four speaker positions. The seller 30 x 20 x 15 mm product size excludes the shaft but does not state bare PCB extents or exclude the potentiometer body.'
    limits: 'No independently measured coplanar span establishes the bare PCB scale, and the speaker polarity labels remain too unclear to assign.'
    needed: 'Bare PCB width and height, contact centres and speaker polarities, plus potentiometer shaft and thread measurements.'
  - checked: '2026-12-27'
    option: Sole pictured potentiometer board
    images: Expanded description panel 1 supplies dimensioned HW-012 layout. Gallery 1 to 6 confirm component and joint patterns.
    observations: Bare PCB endpoints and output signs visible. Rear upper right corner clipped in front orientation.
    limits: Edge offsets differ slightly from layout and shaft dimensions remain estimates.
    needed: Check revision, clip, thread, wire clearance, output signs and termination geometry on a sample.
study_review:
  checked: '2026-12-27'
  option: Sole pictured potentiometer board
  cache: web_aliexpress/20261227T153110860933Z
  evidence:
  - HONGWEIWEI Factory Store item 1005008741597709. No option selector. Green board with projecting control and separate washer and nut.
  - Expanded Specifications say PAM8403 Amplifier Board. Description also uses generic Voltage Regulator wording. USB power mentioned, no USB data port visible.
  - Gallery 1 to 3 show HW-012, 16 leads, 470 6V can, switch control and nine bare contacts. Images 4 and 5 are rear, 6 both sides. IC face unreadable.
  - Description has six panels. First is the PCB drawing with HW-012 and edge arrows. Others repeat gallery 1, 3, 2, 5 and 6. No manual seen.
  - With shaft up the drawing and enlarged gallery 1 show rout minus plus, lout plus minus, power minus plus, input L G R. These supersede the earlier visibility gap. Keep each return distinct.
  - Seller claims 2.5 to 5.5 V, 3 W per channel at 4 ohms and a 470 uF filter. No electrical verification.
  uncertainty: Verify physical polarity and continuity, pitch, the clipped corner, shaft height and thread, nut, washer, enclosure and cooling clearance. No panel template.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008741597709.html
  option: Sole pictured potentiometer board
  question: Can the projecting control dimensions and shaft axis be verified independently?
  sources:
  - url: https://stacktronics.com/producto/modulo-amplificador-de-audio-3w-pam8403-con-potenciometro/
    status: candidate
    match: HW-012 identifier, switched style to verify. Same amplifier family with rotary volume.
    finding: 29 x 20 x 13 mm without clear reference surfaces or thread callout.
    use: Similar plan dimensions only. Do not take height or panel size from this.
  - url: https://www.phippselectronics.com/wp-content/uploads/2025/01/PAM8403-with-switch-potentiometer-module-1.pdf
    status: candidate
    match: Green PAM8403 with switch control and similar external connections. Exact revision and dimensions unconfirmed.
    finding: Text includes 29.5 x 20.2 x 15 mm excluding shaft and a separate 35.2 mm with control. PDF graphic unavailable for inspection.
    use: No transfer. Height and projected length need measurement.
  next_check: Measure threaded boss, shaft, centre height above laminate, required panel cutout and installed envelope.
board_revision: HW-012
breakout_pcb_width: 29.07
breakout_pcb_height: 19.84
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: [[0,0],[27.87,0],[29.07,1.2],[29.07,19.84],[0,19.84]]
mounting_holes: []
coordinate_system: Millimetres from component-side upper left, shaft up, contacts below. X right and Y down.
geometry_evidence:
  scale: >-
    Description 1 shows HW-012 alone with bare edge arrows 29.07 by 19.84 mm.
    Green face 617 x 427 px, about 1.4 percent aspect difference. Read X and Y
    separately. Allow 2 px per edge and ring for stroke width, around 0.19 mm
    per axis before artwork or manufacturing errors. Seller claims 1.6 mm
    glass fibre. Product size 30 x 20 x 15 mm excludes rod. Generic 1 to 2 cm
    measurement disclaimer gives no useful PCB tolerance.
  registration: >-
    Rear views have small chamfer, unlike the drawing. Fit straight sides
    outside clip using exposed laminate. Rotate contacts down, mirror X once.
    Hold out the complete 25.35 mm contact span from panel 1. Limit 0.7 mm
    from two 3 px endpoint readings at about 12 px/mm and 0.2 mm drawing
    uncertainty. Gallery 4 and 5 residuals 0.471 and 0.470 mm. This tests
    relative placement, not absolute scale. Compare outer potentiometer joints
    VRL and VRR and lower pair SWL and SWR to the drawing. Their functions
    are not assigned. Central reverse openings correspond to C2 footprint,
    not mounting bores. Two tiny vias below U1 also excluded.
  layout: >-
    Panel 1 gives 2.55 to 2.59 mm output intervals, 2.54 power and 2.50 to
    2.59 input. Use straight fits preserving endpoints from dimensioned art.
    J1.1 X is 2.12 mm in drawing but about 1.53 to 1.62 from photos. Keep
    drawing nominal with discrepancy recorded. Rear interval checks project
    near 2.6 mm. Reading allowances about 1.65 mm cover all nine Y edge
    margins and J1.1 and J3.3 side margins in both rear views. Confirm termination,
    plating, drill and edge clearance.
  outline: >-
    In gallery 4 CUT1 and CUT2 project to X 27.78 and Y 1.23 on adjacent
    edges. Gallery 5 gives X 27.92 and Y 1.27. Use approximate 1.2 mm clip at
    upper right and three nominal square corners. Check before fitting.
photo_metrology:
  views:
  - image: Description 1, 800 x 519 HW-012 top copper illustration
    option: Sole pictured potentiometer board
    source: HONGWEIWEI PCB drawing. Arrows 29.07 and 19.84 mm between bare edges. Read centres of rendered rings.
    face: front
    straight_on: true
    size_mm: [29.07,19.84]
    bounds_px: [131,72,748,499]
    error_px: 2
    points_px:
      J1.1: [176,469]
      J1.2: [230,469]
      J1.3: [285,469]
      J1.4: [339,470]
      J2.1: [443,473]
      J2.2: [497,473]
      J3.1: [606,473]
      J3.2: [659,473]
      J3.3: [714,473]
      VRL: [590,181]
      VRR: [696,181]
      SWL: [590,370]
      SWR: [696,370]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4]}
      J2: {axis: x, points: [J2.1,J2.2]}
      J3: {axis: x, points: [J3.1,J3.2,J3.3]}
  - image: Gallery 4, 800 x 800 rear
    option: Sole pictured potentiometer board
    source: Use four sides of the HW-012 drawing. Reflect X after projection.
    face: rear
    error_px: 3
    plane:
      mm: [[0,0],[29.07,0],[29.07,19.84],[0,19.84]]
      edge_samples_px:
        top: [[482,226],[429,340],[349,512]]
        right: [[316,521],[210,466],[146,433]]
        bottom: [[136,407],[220,226],[269,123]]
        left: [[316,113],[377,143],[474,191]]
      check_span_px: [[149,413],[282,120]]
      check_span_mm: 25.35
      max_error_mm: 0.7
    points_px:
      J1.1: [149,413]
      J1.2: [163,384]
      J1.3: [176,354]
      J1.4: [190,325]
      J2.1: [214,268]
      J2.2: [228,238]
      J3.1: [255,179]
      J3.2: [268,149]
      J3.3: [282,120]
      VRL: [397,263]
      VRR: [425,201]
      SWL: [303,214]
      SWR: [329,156]
      CUT1: [486,215]
      CUT2: [480,195]
  - image: Gallery 5, 800 x 800 rear
    option: Sole pictured potentiometer board
    source: Use HW-012 bare edge extents. Rear HW legend beside control.
    face: rear
    error_px: 3
    plane:
      mm: [[0,0],[29.07,0],[29.07,19.84],[0,19.84]]
      edge_samples_px:
        top: [[429,536],[407,350],[392,227]]
        right: [[408,210],[551,184],[634,169]]
        bottom: [[661,192],[685,350],[707,497]]
        left: [[469,567],[580,548],[699,528]]
      check_span_px: [[644,187],[695,507]]
      check_span_mm: 25.35
      max_error_mm: 0.7
    points_px:
      J1.1: [644,187]
      J1.2: [648,219]
      J1.3: [654,250]
      J1.4: [658,283]
      J2.1: [670,343]
      J2.2: [675,375]
      J3.1: [684,440]
      J3.2: [690,474]
      J3.3: [695,507]
      VRL: [491,462]
      VRR: [498,528]
      SWL: [615,443]
      SWR: [625,506]
      CUT1: [433,558]
      CUT2: [451,569]
electronics:
  function: Stereo amplifier with rotary volume and switch per listing.
  placement_assumption: Inputs at lower right, power centre, speaker pairs lower left. Control turns about an axis pointing toward negative Y.
  matching_notes: >-
    OOMP straight two, three and four position through-hole headers have symbols,
    models and 2.54 mm pad grids near the observed spacing. No strip or mating
    part shown. Straight, long and angled alternatives cannot establish wire
    hole sizes. Keep drawing locations only. No match to the control body.
  unknowns: IC suffix, gain, channel wiring, output phase, switch circuit, input G to power return continuity and electrical ratings.
components:
- {item: Speaker contacts, quantity: 4, marking: rout and lout, status: unmatched}
- {item: Supply contacts, quantity: 2, marking: power, status: unmatched}
- {item: Audio contacts, quantity: 3, marking: input L G R, status: unmatched}
- {item: Volume control, quantity: 1, marking: VR1 on layout. Eight solder joints., status: unmatched}
- {item: Panel hardware, marking: Separate nut and washer, status: unmatched}
- {item: Amplifier, quantity: 1, marking: U1. PAM8403 per seller., status: unmatched}
- {item: Filter capacitor, quantity: 1, marking: C2 can 470 6V, status: unmatched}
- {item: Chip capacitors, quantity: 4, marking: C1 C3 C4 C5, status: unmatched}
- {item: Resistors, quantity: 2, marking: R1 R2, status: unmatched}
- {item: Output grid, status: candidate, marking: Pitch only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
- {item: Supply grid, status: candidate, marking: Pitch only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin}
- {item: Input grid, status: candidate, marking: Pitch only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin}
interface:
  kind: mixed
  mask: Green
  orientation: Component face. Shaft up, contacts below.
  numbering: Left to right across the lower edge.
  row_order: Speaker pairs, power, then audio input.
  placement: Speaker minus markings at outer ends. Separate supply and input returns.
  mounting_note: No mounting bores shown. Verify shaft and panel fit.
  model_note: Nine markers and illustrative bodies. No copper, drills, panel hardware or small passives.
  pinout_note: Printed signs only. Verify on hardware. Keep speaker returns separate.
  survey:
  - [Output, Right pair then left pair.]
  - [Supply, Minus then plus.]
  - [Audio, L G R at right.]
  - [Control, Check shaft and panel fit.]
  pin_names: {RO_M: R-, RO_P: R+, LO_P: L+, LO_M: L-, PWR_M: PWR-, PWR_P: PWR+, IN_L: L, IN_G: G, IN_R: R}
  pin_descriptions:
    RO_M: Right speaker minus.
    RO_P: Right speaker plus.
    LO_P: Left speaker plus.
    LO_M: Left speaker minus.
    PWR_M: Power return.
    PWR_P: Supply input. Check rating.
    IN_L: Left audio input.
    IN_G: Audio reference.
    IN_R: Right audio input.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Speaker contacts, location_only: true, location_basis: Four visible ring centres., pad1_mm: [2.12,18.46], pitch_mm: 2.56, marker_mm: 1.45, angle: 90, direction: 1, pads: [1,2,3,4], signals: [RO_M,RO_P,LO_P,LO_M], label_edge: bottom}
  - {ref: J2, family: contact_row, id: study_contact_row_2, inventory_item: Supply contacts, location_only: true, location_basis: Two visible power rings., pad1_mm: [14.7,18.63], pitch_mm: 2.54, marker_mm: 1.45, angle: 90, direction: 1, pads: [1,2], signals: [PWR_M,PWR_P], label_edge: bottom}
  - {ref: J3, family: contact_row, id: study_contact_row_3, inventory_item: Audio contacts, location_only: true, location_basis: Three input ring centres., pad1_mm: [22.38,18.63], pitch_mm: 2.545, marker_mm: 1.45, angle: 90, direction: 1, pads: [1,2,3], signals: [IN_L,IN_G,IN_R], label_edge: bottom}
study_geometry:
  basis: >-
    Illustrative envelopes only. VR1 pads centre around X 24.1 on drawing.
    Gallery 1 shows body across about 190 px and shaft diameter about 82 px,
    bushing diameter 96 px. Board length about 375 px across 29.07 mm.
    Threaded and plain lengths about 72 and 145 px. Allow 14 mm body width,
    15 mm depth from panel silk, slight side overhang, nominal 13 mm body
    height inside seller 15 mm including board. Shaft axis at assumed mid-height.
    Projection about 16 mm, check on hardware. Ignore thread detail, splines,
    nut and washer. Capacitor and U1 extents from layout, heights illustrative.
    Confirm all Z dimensions and service clearances. Marker sizes and relief
    for display only. No rear solder projection or thermal keepout modelled.
  contact_relief_mm: 0.05
  boxes:
  - [volume, green, 24.1, 7.5, 0, 14, 15, 13]
  - [amplifier, charcoal, 7.3, 11.5, 0, 4, 10, 1.6]
  shafts:
  - [bushing, silver, 24.1, 0, 6.5, 3.65, 5.5]
  - [shaft, silver, 24.1, -5.5, 6.5, 3.1, 11]
  cylinders:
  - [filter, silver, 13.55, 12.1, 0, 3.25, 8]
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
| Speaker contacts · rout and lout | unmatched |
| Supply contacts · power | unmatched |
| Audio contacts · input L G R | unmatched |
| Volume control · VR1 on layout. Eight solder joints. | unmatched |
| Panel hardware · Separate nut and washer | unmatched |
| Amplifier · U1. PAM8403 per seller. | unmatched |
| Filter capacitor · C2 can 470 6V | unmatched |
| Chip capacitors · C1 C3 C4 C5 | unmatched |
| Resistors · R1 R2 | unmatched |
| [Output grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| [Supply grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Candidate — unverified |
| [Input grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
