<!-- oomp:readme:start -->
# MAX4466 adjustable gain microphone amplifier

AI-generated CAD images and instructions. Errors possible.

## Summary

GY-MAX4466 adjustable gain

Location study only. No bodies, contact drills, copper or internal wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/sound/microphone_amplifier/adjustable_gain/max4466/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010728064894.html)

## Details

[oom.lt/95d8ea](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress) · BIP39 **noise shrug pattern daring** · MD5-6 `95D8EA`

PCB outline · 13.8 × 20.8 mm<br>
[Part folder](./) · `electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: sound
taxonomy_5: microphone_amplifier
taxonomy_6: adjustable_gain
taxonomy_7: max4466
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 99
webpage_aliexpress: https://www.aliexpress.com/item/1005010728064894.html
part_number_aliexpress: '1005010728064894'
sources:
  listing: https://www.aliexpress.com/item/1005010728064894.html
title: MAX4466 adjustable gain microphone amplifier
description: Purple electret microphone amplifier breakout with gain trimmer and three-pin
  connection.
variant: GY-MAX4466 adjustable gain
identity_evidence: Seller title and PCB silkscreen identify MAX4466 adjustable-gain
  microphone module.
listing_review:
  checked: '2026-12-22'
  item: '1005010728064894'
  store: Aitver Electronics Store
  selected_variant: Single pictured module
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Purple board has microphone on one face and a small gain trimmer on the reverse
    near the three pads.
  - Existing MAX9814 AGC microphone board is a different device and circuit.
  - Seller diagram labels contacts OUT GND VCC and describes 2.4–5.5 V supply; pin
    orientation, mechanical dimensions and component identity must be checked on the
    selected specimen.
  conflicts: []
open_questions:
- Verify PCB size, hole spacing, microphone envelope, pin numbering and trimmer access on a sample.
recovery_attempts:
  - checked: '2026-12-23'
    option: Single pictured module
    images: 'Exact configured listing front and reverse product image.'
    observations: 'Purple carrier has microphone on one face, adjustable gain trimmer on reverse, two large mounting bores and three labelled contacts OUT, GND, VCC. The loose header is separate.'
    limits: 'No independently verified PCB or microphone dimension or row pitch calibrates the board and trimmer clearance. Header order must be referenced to the specified face when measured.'
    needed: 'Measured PCB, both mounting holes and three contacts, microphone envelope and reverse trimmer clearance.'
  - checked: '2026-12-26'
    option: Single pictured module
    images: Five 800 by 800 gallery images. Description panels repeat gallery 1 and 5.
    observations: Gallery 4 dimensions the PCB at 13.8 by 20.8 mm. Gallery 1 shows the rear bore pair, two filled joints, an unlabelled gold disc and the reversed contact order. Loose three-pin strip.
    limits: Both angles use one seller size. Cross-face agreement checks positions only. No clearance envelope or verified footprint.
    needed: Check bore webs, holes, pitch, thickness, microphone and trimmer on the physical module.
study_review:
  checked: '2026-12-26'
  option: Single pictured module
  evidence:
  - Aitver Electronics Store, no option selector. Checked all five gallery panels, expanded specifications and description. Local capture 20261226T213954464511Z. No manual displayed.
  - Galleries 1 to 3 show a straight loose header and purple PCB. Gallery 2 explicitly identifies front and back. Front silk OUT GND VCC, VCC 2.4-5.5V and adjustable gain. GY MAX4466 on the back with VCC GND OUT.
  - Gallery 4 has arrows extending along both PCB axes. The can obscures most of the front left hole. Use the reverse for that centre. Gallery 5 shows OUT to A0, GND to GND and VCC to 5V on an Uno. Its JP1 drawing puts supply at 1 and output at 3. Local numbering follows the front silk instead.
  - Seller text describes an electret microphone, adjustable gain, analogue audio output and DC 2.4 to 5.5 V. Specifications identify a module without dimensions. The circuit diagram and illustrated connections do not prove actual parts or wiring.
  uncertainty: No tested supply range, gain, microphone polarity, ADC limits, auxiliary pad function or clearance.
breakout_pcb_width: 13.8
breakout_pcb_height: 20.8
thickness_mm: 1.6
corner_radius_mm: 2.0
mounting_holes: [[-4.75,8.30],[4.8,8.4]]
hole_diameter_mm: 3.3
coordinate_system: Microphone at top on front. Origin upper left, X right, Y down in mm. Mount offsets from board centre with Y up.
geometry_evidence:
  note: >-
    Gallery 4 is the sole size source. Intersect four straight sections on the near surface in each photo.
    Four pixels allow for blur, cutout and solder glare. Mirror rear X once. H2 projects to 11.73,1.98 mm
    from the rear and OUT to 4.31,19.64 mm from the front (9.49,19.64 in the raw rear frame).
    Use those predictions as cross-checks independent of the edge samples. All four shared centres agree
    within 0.17 mm. This does not bound distortion or seller dimension error. Material and tolerances
    unknown. Thickness 1.6 mm for illustration only.
  edges: >-
    Rounded transitions about 2 mm from the virtual corners, modelled uniformly. Rear opening chords
    [528,386] to [582,411] and [679,469] to [734,499] project to about 3.33 and 3.34 mm.
    Front H2 chord [537,318] to [614,364] gives about 3.37 mm. Rims uncertain. Only about 0.35 mm
    estimated web at top right. Check actual holes and screw clearance next to the can before mounting.
  row: >-
    Front and rear outer centres span about 5.12 and 5.26 mm. Use 2.59 mm estimated mean interval
    and y 19.6 mm. Do not infer a nominal pitch or a drill from the supplied strip or the bright centres.
  rear: >-
    Two solder mounds below MAX4466 are consistent with microphone leads. The unlabelled round land
    near the right rear edge repeats in gallery 2. Visible diameters roughly 1.6 to 1.8 mm.
    Check polarity, connections, apertures, plating and land sizes on a sample.
  access: >-
    Can faces forward and occupies much of the upper width. Rear adjuster faces out above the header,
    near [505,645] in gallery 1. Both are raised. Do not use their projected tops for plane measurements.
    Leave access on both sides. Heights, can diameter, tool access and fitted header clearance unknown.
photo_metrology:
  views:
  - image: Gallery 4 front, 800 x 800
    option: Single pictured module
    face: front
    source: Bare dimensions on gallery 4. H2 predicted by gallery 1 rear edges after reflecting X.
    error_px: 4
    plane:
      mm: [[0,0],[13.8,0],[13.8,20.8],[0,20.8]]
      edge_samples_px:
        top: [[390,162],[411,176],[522,249],[587,289],[613,306]]
        right: [[610,387],[526,499],[447,601],[379,691]]
        bottom: [[61,552],[102,579],[167,625],[237,677],[303,721]]
        left: [[82,478],[166,372],[238,279],[312,188]]
      check_px: [575,340]
      check_mm: [11.73,1.98]
      max_error_mm: 0.3
    points_px: {H2: [575,340], J1.1: [147,576], J1.2: [204,614], J1.3: [260,652]}
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3]}
  - image: Gallery 1 lower right rear, 800 x 800
    option: Single pictured module
    face: rear
    source: Same board as gallery 4. OUT predicted by front edges, reflected to raw rear coordinates.
    error_px: 4
    plane:
      mm: [[0,0],[13.8,0],[13.8,20.8],[0,20.8]]
      edge_samples_px:
        top: [[586,376],[645,407],[701,437],[743,460]]
        right: [[737,508],[683,581],[606,680],[550,750]]
        bottom: [[338,663],[393,696],[448,730],[507,768]]
        left: [[341,619],[401,539],[465,457],[517,388]]
      check_px: [473,721]
      check_mm: [9.49,19.64]
      max_error_mm: 0.3
    points_px:
      H1: [706,484]
      H2: [554,399]
      J1.1: [473,721]
      J1.2: [433,697]
      J1.3: [393,671]
      J2.1: [615,503]
      J3.1: [573,478]
      J4.1: [678,548]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3]}
electronics:
  function: Adjustable electret microphone amplifier with analogue output.
  placement_assumption: Microphone on front. Amplifier, passives and gain trimmer on back. Header loose.
  matching_notes: >-
    Local electronic_connector_header_2_54_mm_pitch_through_hole_3_pin and electronic_connector_header_long_2_54_mm_pitch_through_hole_3_pin
    are plausible straight strips. Reject socket and right-angle options. Pitch, length and land pattern
    unconfirmed. No supported fitted OOMP match.
  unknowns: Seller drawing names MAX4466EXK+T and a 100k trimmer. Verify actual markings, wiring, gain and supply limits.
components:
- {item: Loose header, quantity: 1, marking: Straight three-pin strip, status: unmatched}
- {item: Solder lands, quantity: 3, marking: Two filled joints and a gold disc, status: unmatched}
- {item: Electret microphone, quantity: 1, marking: Silver can, status: unmatched}
- {item: Gain trimmer, quantity: 1, marking: Rear adjuster, status: unmatched}
- {item: Amplifier, quantity: 1, marking: Seller identifies MAX4466, status: unmatched}
interface:
  kind: mixed
  mask: Purple
  orientation: Microphone uppermost. OUT at lower left on front.
  numbering: Local order from front. Seller JP1 reverses 1 and 3.
  row_order: OUT to VCC, two filled joints, unlabelled rear disc.
  placement: Header loose. Rear features projected onto front.
  mounting_note: Check thin webs, screw heads and microphone clearance.
  land_location_note: Rear markers show visible joints and disc. Verify copper and drills.
  model_note: Location study only. No bodies, contact drills, copper or internal wiring.
  pinout_note: Rear joints and disc have unknown functions. Verify wiring and supply before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Loose header
    location_only: true
    location_basis: Three labelled holes in gallery 1 and 4. Header shown separately.
    face: front
    pad1_mm: [4.32,19.6]
    pitch_mm: 2.59
    marker_mm: 1.0
    angle: 90
    direction: 1
    pads: [1,2,3]
    signals: [OUT,GND,VCC]
  - {ref: J2, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.6,1.6], pad1_mm: [5.45,5.39], pitch_mm: 1.6, angle: 0, direction: 1, pads: [1], signals: [M1]}
  - {ref: J3, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.6,1.6], pad1_mm: [8.15,5.31], pitch_mm: 1.6, angle: 0, direction: 1, pads: [1], signals: [M2]}
  - {ref: J4, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: circle, size_mm: [1.6,1.6], pad1_mm: [1.24,5.86], pitch_mm: 1.6, angle: 0, direction: 1, pads: [1], signals: [P1]}
  pin_descriptions:
    OUT: Analogue audio output
    GND: Supply return
    VCC: Supply, verify range
    M1: Rear joint, polarity unknown
    M2: Rear joint, polarity unknown
    P1: Rear disc, function unknown
  survey:
  - [Signal, OUT at front left]
  - [Gain, Rear trimmer above header]
  - [Header, Three loose pins]
  - [Model, Six locations only]
study_geometry:
  contact_relief_mm: 0.04
  basis: Front 1 mm dots and rear 1.6 mm discs with 0.04 mm relief for illustration only.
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
| Loose header · Straight three-pin strip | unmatched |
| Solder lands · Two filled joints and a gold disc | unmatched |
| Electret microphone · Silver can | unmatched |
| Gain trimmer · Rear adjuster | unmatched |
| Amplifier · Seller identifies MAX4466 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
