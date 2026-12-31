<!-- oomp:readme:start -->
# PAM8302A mono Class D amplifier

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/amplifier/mono/pam8302a/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012652875661.html)

## Details

[oom.lt/09fc84](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress) · BIP39 **antique tomorrow digital lucky** · MD5-6 `09FC84`

PCB outline · 15.1 × 23.8 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: amplifier
taxonomy_6: mono
taxonomy_7: pam8302a
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N190
webpage_aliexpress: https://www.aliexpress.com/item/1005012652875661.html
part_number_aliexpress: '1005012652875661'
sources:
  listing: https://www.aliexpress.com/item/1005012652875661.html
title: PAM8302A mono Class D amplifier
description: Mono analogue-input amplifier with volume trimmer, shutdown input and paired speaker output pads.
variant: Single pictured module
identity_evidence: Only board offered. Purple PCB marked PAM8302A and 2.5W ClassD Amp, with five loose header
  pins, two mounting bores flanking speaker pads and a trim control. Distinct from the stereo PAM8403, LM386
  and I²S MAX98357A carriers.
listing_review:
  checked: '2026-12-29'
  item: '1005012652875661'
  store: JIE XIN Co.,LTD
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G1, G3 and G5 show the 8-lead package and Vol trimmer. G2 rear reads 8302, Adafruit and Mono Class D Amp.
    These markings do not verify manufacturer.
  - Gallery 4 and description 1 give dimensions. Rear labels identify differential input, shutdown and supply.
    Seller describes bridge output, volume adjustment and nominal 24 dB gain.
  conflicts:
  - G2 supply silk reads 2–5VDC while seller text states 2.0–5.5 V and quotes performance at 5.5 V. Limits
    unverified.
open_questions:
- Verify chip marking, terminal pitch, mounting centres and bore sizes, SD polarity, input and output limits,
  board thickness and corner radii.
breakout_pcb_width: 15.1
breakout_pcb_height: 23.8
geometry_evidence: G4 and D1 seller arrows 15.1 mm across output edge and 23.8 mm along board. Nominal, no
  tolerances. G1 tangent intersections, about 54 to 58 px bore at approximately 20 px/mm. Estimate 2.8, G3
  supports larger openings than 2.2 reference. Rounded corners about 1.2 mm. Thickness assumed 1.6. Dots at
  394,269 and 222,537 consistent with reference fiducials.
observed_interface:
  orientation: G1 component face rotated with speaker end up. Read both rows left to right.
  speaker:
  - +
  - '-'
  input:
  - A+
  - A-
  - SD
  - Vin
  - Gnd
  note: Gnd pad square. Loose five-pin strip, output block not fitted.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sa37378981a9f4b2bac74aff414cb7ce5T.pdf
  status: Generic EU electronic component manual. No model-specific support used.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - JIE XIN Co.,LTD single pictured PAM8302A. G1 S37e43328883 and G2 S3710e75fa72, G4 S11523dadecf, all seven
    description IDs and manual match. G2 square ground, SD shutdown. Description 1 uF differential input, bridged
    output 4 to 8 ohm, 24 dB nominal. Rear 2-5 V vs seller 2.0-5.5 V, limits unverified.
  - G3 both faces corroborate paired holes and two unfilled speaker positions. Vol trimmer, IC suffix unclear,
    two 101, one 103 and two series chips.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012652875661.html
  option: Single pictured module
  question: Pitch, two small dots and layout
  sources:
  - url: https://github.com/adafruit/Adafruit-PAM8302-Mono-Amplifier-PCB/blob/master/Adafruit%20PAM8302.brd
    status: matched
    match: Same A+ to square Gnd row, trimmer, bead pair, output polarity, two fiducials and mounting arrangement.
    finding: EAGLE JP1 pitch 2.54 mm, X1 3.5, both drills 1. FID1 and FID2 1 mm. SD has R3 10k to VCC. Reference
      15.24 x 24.13, R2.54 and 2.2 plated holes differ from seller.
    use: Use pitch, component families and fiducial interpretation. Use G4 size and G1 estimated holes instead
      of transferring machining details.
  next_check: Measure bore, edge fillets and check shutdown logic.
components:
- item: Header
  marking: Straight 5P loose
  quantity: 1
  status: unmatched
- item: Speaker pads
  marking: Unstuffed 2P
  quantity: 1
  status: unmatched
- item: Amplifier
  marking: PAM8302A per silk, eight leads
  quantity: 1
  status: unmatched
- item: Trimmer
  marking: Vol
  quantity: 1
  status: unmatched
- item: Resistors
  marking: 101 x2 and 103
  quantity: 3
  status: unmatched
- item: Ferrites
  marking: Likely series beads
  quantity: 2
  status: unmatched
- item: Capacitors
  marking: Ceramics
  quantity: 5
  status: unmatched
corner_radius_mm: 1.2
thickness_mm: 1.6
mounting_holes:
- - -5.37
  - 9.75
- - 5.06
  - 9.75
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.8
electronics:
  function: Mono analogue-input amplifier with volume trimmer, shutdown input and paired speaker output pads.
  placement_assumption: Speaker edge above, Vol left, square Gnd lower right.
  matching_notes: Loose strip and empty speaker pads surveyed only. Do not assume exact Adafruit revision.
  unknowns: Check supply and SD logic. Both speaker terminals driven.
interface:
  kind: mixed
  mask: Purple
  orientation: Speaker edge above, Vol left, square Gnd lower right.
  numbering: Local positions in physical order.
  row_order: Speaker + then - above. Five inputs and supply below.
  placement: Speaker edge above, Vol left, square Gnd lower right.
  mounting_note: Two bores flank output. Check washer clearance and drill.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check supply and SD logic. Both speaker terminals driven.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Speaker pads
    location_only: true
    location_basis: G1 speaker signs and X1 pitch
    face: front
    pad1_mm:
    - 5.82
    - 3.35
    pitch_mm: 3.5
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - SP+
    - SP-
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G1 and JP1 reference pitch
    face: front
    pad1_mm:
    - 2.47
    - 20.92
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - A+
    - A-
    - SD
    - Vin
    - Gnd
    label_edge: bottom
  pin_descriptions:
    SP+: Bridge output positive
    SP-: Bridge output negative
    A+: Audio input positive
    A-: Audio input negative
    SD: Shutdown, likely low
    Vin: DC supply input
    Gnd: Supply return
  survey:
  - - Output
    - Mono bridge
  - - Gain
    - 24 dB nominal
  - - Volume
    - Trim control
  - - Speaker
    - 4 to 8 ohm claimed
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Vol
    - silver
    - 2.5
    - 16.25
    - 0
    - 3.8
    - 3.8
    - 2.2
  - - U1
    - charcoal
    - 9.85
    - 13.15
    - 0
    - 3
    - 3
    - 1.1
  - - C1
    - amber
    - 2.4
    - 12.1
    - 0
    - 1.2
    - 2
    - 0.8
  - - C2
    - amber
    - 5.5
    - 17
    - 0
    - 1.2
    - 2
    - 0.8
  - - C3
    - amber
    - 11.1
    - 15.9
    - 0
    - 2
    - 1.2
    - 0.8
  - - C4
    - amber
    - 12.7
    - 9.3
    - 0
    - 1.2
    - 2
    - 0.8
  - - C5
    - amber
    - 6.6
    - 9.3
    - 0
    - 1.2
    - 2
    - 0.8
  - - FB1
    - charcoal
    - 8.7
    - 9.3
    - 0
    - 1.2
    - 2
    - 0.8
  - - FB2
    - charcoal
    - 10.75
    - 9.3
    - 0
    - 1.2
    - 2
    - 0.8
  - - R1
    - charcoal
    - 5.3
    - 12.9
    - 0
    - 2
    - 1.2
    - 0.8
  - - R2
    - charcoal
    - 7.45
    - 16.25
    - 0
    - 1.2
    - 2
    - 0.8
  - - R3
    - charcoal
    - 10.42
    - 17.5
    - 0
    - 2
    - 1.2
    - 0.8
photo_metrology:
  views:
  - image: G1 native 800 square
    source: G4 dimensions and G1 virtual corners. Independent JP1 pitch comparison.
    face: front
    option: Single pictured module
    error_px: 4
    bounds_px: &id001
    - - 325
      - 105
    - - 575
      - 276
    - - 306
      - 610
    - - 51
      - 441
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 15.1
        - 0
      - - 15.1
        - 23.8
      - - 0
        - 23.8
      check_span_px:
      - - 127
        - 426
      - - 297
        - 544
      check_span_mm: 10.16
      max_error_mm: 0.55
    points_px:
      H1:
      - 337
      - 160
      H2:
      - 510
      - 278
      J1.1:
      - 384
      - 218
      J1.2:
      - 442
      - 258
      J2.1:
      - 127
      - 426
      J2.2:
      - 169
      - 455
      J2.3:
      - 212
      - 485
      J2.4:
      - 255
      - 515
      J2.5:
      - 297
      - 544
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
| Header · Straight 5P loose | unmatched |
| Speaker pads · Unstuffed 2P | unmatched |
| Amplifier · PAM8302A per silk, eight leads | unmatched |
| Trimmer · Vol | unmatched |
| Resistors · 101 x2 and 103 | unmatched |
| Ferrites · Likely series beads | unmatched |
| Capacitors · Ceramics | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
