<!-- oomp:readme:start -->
# RAMPS horizontal mechanical endstop

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Six joint centres. No copper or contact drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/switch/mechanical_endstop/ramps/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007505331720.html)

## Details

[oom.lt/cd434c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress) · BIP39 **snap bounce chief wild** · MD5-6 `CD434C`

PCB outline · 27 × 13 mm<br>
[Part folder](./) · `electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: switch
taxonomy_5: mechanical_endstop
taxonomy_6: ramps
taxonomy_7: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N011
webpage_aliexpress: https://www.aliexpress.com/item/1005007505331720.html
part_number_aliexpress: '1005007505331720'
sources: {listing: 'https://www.aliexpress.com/item/1005007505331720.html'}
title: RAMPS horizontal mechanical endstop
description: Black T-shaped board with a lever microswitch, two rounded mounting ears and a three-contact cable
  socket.
variant: Single pictured module
identity_evidence: Single listing. Gallery 1, 2 and 4 show the S1 lever switch fitted to the black board. Gallery
  5 matches description panel 3 with J2 and two ears.
listing_review:
  checked: '2026-12-29'
  item: '1005007505331720'
  store: SANMaker 3DFactory Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations: ['Gallery 3 is the cable. Title claims one metre. Panel 4 shows three soldered switch leads,
      a metal lever and red actuator. Switch legend appears 1A 125V AC, not a verified board rating.', 'Panel
      3 identifies R4, D2, R5 and C2. Panel 4 appears to show 0 on R4 and 101 on R5. J2 has three right-angle
      pins.']
  conflicts: ['Description names a Lerdge Optical Endstop, but title, limit switch specification, photos and
      mechanical drawing show a lever-operated switch. Cable end colours differ.']
breakout_pcb_width: 27
breakout_pcb_height: 13
geometry_evidence:
  registration: Gallery 5 and panel 3, switch up and J2 down. Overall 27 x 13 mm, 20 mm bore spacing, central
    tongue 13 mm wide and 6 mm long. Assuming centred ears, bar height 13 - 6 = 7 mm and radius 3.5 mm give
    tentative hole centres (-10,3) and (10,3) mm from outline centre with Y up. Large drawn rings appear to
    be annuli, not drill diameters. Tolerance unknown.
  outline: D3 bar height 13−6=7. Equal semicircular ends R3.5 inferred from 27−20 and symmetry. Tongue from
    X7 to 20. Width scale 27/606 and height scale 13/291 agree within 0.3 percent. Lower corners appear square.
    Thickness 1.6 illustrative. Substrate, plating, tolerances and underside unknown.
  mounting: D3 grey circles about 135 px = 6.02 mm represent rings. D4 near-rim transects suggest 3.25 to 3.49
    mm openings. G1 about 48 to 49 pixels across opening vs 89 across metal, about 3.3. Use provisional 3.3
    ±0.4 reading allowance, not an inferred tolerance or fastener guarantee. Web about 1.85 nominal, ring to
    edge about 0.5.
  contact_review: D3 observed centred J2 pad boxes about 1.8 × 3.0 with square on S at right. J2 V to S span
    4.99. Measured mean 2.495. Cannot rule out 2.54. electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a
    has 0.95 drill, 1.7 × 1.95 lands, first roundrect on left, then two ovals when shroud points down. Does
    not match the right hand square on D3. Candidate pad bottom gap about 1.43 mm vs drawn 0.87. No copper or
    drilling. S1 appears oblong, no slot sizes known. Small circle at D3 (263,295) also seen G1 near C. Possible
    via, no indication of terminal or mount.
  switch: G1 and D4 C, NO, NC on body left to right with actuator above. Three joints line up with S1. Roles
    inferred at switch only, not cable output logic or voltage. Black package marking appears 1A 125V AC. No
    verified switch identity or module rating. Local switch search found no verified lever model.
  D4_comparison:
    image: description-04.avif 800 square
    controls_px:
    - [536, 556]
    - [262, 348]
    - [414, 274]
    - [590, 407]
    controls_mm:
    - [3.5, 3.5]
    - [23.5, 3.5]
    - [20, 13]
    - [7, 13]
    method: plane_projector using metal ring centres and two lower tongue corners. Error about 4 px for solder
      and edge readings. Held out S1 span within 0.65 mm (two reading errors plus extrapolation). Not independent
      of D3 scale.
    S1: 455,508 to 320,405 gives 9.87 vs 10.0.
    J2: 510,398 to 441,346 gives 5.07 vs 5.0.
    H1: X504–565 at Y556 and Y530–583 at X536 gives 3.49 and 3.33.
    H2: X232–292 at Y348 and Y324–375 at X262 gives 3.41 and 3.26. Dark rim to exposed upper bore, ignore displaced
      white background.
observed_interface: {reference: Panel 3 J2 left to right from component side with switch up., row: V G S, functions: 'Apparent
    supply, ground and switch signal. Verify voltage and active state.'}
open_questions: ['Verify actual hole diameters, ear profile, J2 pitch and key, switch travel envelope and normally
    open or closed wiring. Do not infer polarity from cable colours.']
study_review: {checked: '2026-12-29', option: Single pictured module, evidence: 'SANMaker 3DFactory Store, item
    1005007505331720, no selector. G1 enlarged, G1–5 and expanded specifications and D1–6 rechecked against
    20261229T011855391751Z. No manual. G1 enlarged body C, NO, NC consistent with D4. G5 repeats D3. D4 S1 and
    J2 match G1. G3 black cable ends differ from G1. Optical wording in registration conflicts with the physical
    actuator.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005007505331720.html
  option: Single pictured module
  question: What size are the mounting bores, and does J2 match an XH side-entry connector?
  sources:
  - {url: 'https://www.hta3d.com/en/horizontal-mini-mechanical-endstop-with-1-m-cable-and-xh2-54-connector',
    status: candidate, match: 'Horizontal mini lever module, two reinforced holes and matching nominal 27 mm
      width and 20 mm centres.', finding: Sold as XH2.54. No confirmed common production or bore diameter.,
    use: Corroborating dimensions only. Retain primary socket drawing and do not transfer wiring.}
  - {url: 'https://www.jst-mfg.com/product/pdf/eng/eXH.pdf?6af9ad0786834=#page=5', status: candidate, match: XH
      side entry drawing for three or more circuits. Same pin count and similar shroud., finding: 2.5 mm spacing
      and 0.64 posts. S3B comparison only. No part legend in listing., use: Compare post spacing and approximate
      clearance. No drill or pad transfer.}
  next_check: Measure ear openings, J2 pitch and key, free and operated lever limits. Trace S1 to J2 and check
    cable pin order and voltage separately.
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: Component face as D3. Lever up. X right and Y down in mm from projected top left corner.
  Bore offsets centre based with Y up.
photo_metrology:
  views:
  - image: D3 description-03.avif 800 square, same drawing as G5
    option: Single pictured module
    face: front
    straight_on: true
    bounds_px: [28, 228, 634, 519]
    size_mm: [27, 13]
    source: Seller drawing D3, 27 × 13 overall bare dimensions. Independent dimension on same artwork is 20
      between ear centres.
    error_px: 2
    points_px:
      J2.1: [275, 466]
      J2.2: [331, 466]
      J2.3: [387, 466]
      J1.1: [219, 295]
      J1.2: [331, 295]
      J1.3: [444, 295]
      H1: [107, 306]
      H2: [556, 306]
    rows:
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3]
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3]
  corroboration:
  - source: D3 bore spacing arrow, separate endpoints but same drawing
    option: Single pictured module
    independent: false
    span: [H1, H2]
    mm: 20
    error_mm: 0.1
mounting_holes:
- [-10, 3]
- [10, 3]
hole_diameter_mm: 3.3
breakout_outline:
  outer:
  - [3.5, 0]
  - [23.5, 0]
  - via: [27, 3.5]
    to: [23.5, 7]
  - [20, 7]
  - [20, 13]
  - [7, 13]
  - [7, 7]
  - [3.5, 7]
  - via: [0, 3.5]
    to: [3.5, 0]
electronics: {function: Lever switch carrier with three-way supply and output row., placement_assumption: 'S1
    over upper edge, J2 mouth points down and projects off tongue.', matching_notes: JST S3B-XH-A lead only.
    J2 drawing disagrees with OOMP pads. Lever type unknown., unknowns: 'Pin logic, supply, wiring, passives,
    diode type, action, lead slot sizes and shroud fit.'}
components:
- {item: Lever switch S1, marking: 'C, NO, NC on casing', status: unmatched, quantity: 1}
- {item: Right-angle J2, marking: Three-way V G S, status: unmatched, quantity: 1}
- {item: Resistor R4, marking: '0, possible link', status: unmatched, quantity: 1}
- {item: Diode D2, marking: Likely LED, status: unmatched, quantity: 1}
- {item: Resistor R5, marking: '101, likely 100 ohm', status: unmatched, quantity: 1}
- {item: Capacitor C2, marking: Value unknown, status: unmatched, quantity: 1}
- {item: Cable, marking: 'Separate, ends vary', status: unmatched, quantity: 1}
interface:
  kind: mixed
  mask: Black
  orientation: Lever above, cable exits below. Front view.
  numbering: Left to right across S1 then J2.
  row_order: J1 denotes S1 body leads. J2 is the cable connector.
  placement: Front. Raised bodies extend past both PCB edges.
  mounting_note: Estimated 3.3 mm bores. Confirm actual holes and lever travel.
  model_note: Six joint centres. No copper or contact drills.
  pinout_note: J1 shows S1 switch leads. Verify J2 voltage, pin order and signal state before connection.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_3
    inventory_item: Lever switch S1
    location_only: true
    location_basis: D3 joints and switch body on G1 and D4, slots unverified.
    face: front
    pad1_mm: [8.5, 3]
    pitch_mm: 5
    marker_mm: 1.5
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [C, 'NO', NC]
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Right-angle J2
    location_only: true
    location_basis: D3 drawing, confirmed J2 orientation in D4. No pin 1 assumption.
    face: front
    pad1_mm: [11, 10.6]
    pitch_mm: 2.5
    marker_mm: 1.25
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [V, G, S]
    label_edge: bottom
  pin_descriptions: {C: Switch common, 'NO': Normally open, NC: Normally closed, V: 'Supply, verify level',
    G: Ground return, S: Switch output}
  survey:
  - [Switch, J1 shows S1 leads]
  - [Socket, J2 faces down]
  - [Spacing, 20 mm centres]
  - [Scope, Joint positions only]
study_geometry:
  contact_relief_mm: 0.04
  basis: G1 and D4 approximate static envelopes. S1 width near 2.5 times lead pitch and J2 width near twice
    contact span. Mating opening and missing underside illustrative. Silver discs indicate XY only. Lever tip
    travel and cable omitted. Confirm heights, fastener head and wire clearances manually.
  boxes:
  - [S1, charcoal, 13.5, -3.8, 0, 12.8, 4.6, 5.7]
  - [Base, ivory, 13.5, -0.45, 0, 12.8, 2.1, 5.7]
  - [Trigger, red, 10.4, -6.424, 2, 1.2, 0.648, 1.65]
  - [J2, charcoal, 13.5, 16.7, 0, 9.9, 7, 6.6]
  - [Opening, graphite, 13.5, 20.23, 3.3, 8.55, 0.06, 5.3]
  - [S1Leg0, silver, 8.5, 1.8, 0.1, 0.65, 2.4, 1.25]
  - [J2Leg0, silver, 11.0, 10.6, 0.1, 0.64, 0.64, 3.25]
  - [J2Bend0, silver, 11.0, 12.06, 2.71, 0.64, 2.28, 0.64]
  - [J2Post0, silver, 11.0, 20.31, 3.03, 0.64, 0.1, 0.64]
  - [S1Leg1, silver, 13.5, 1.8, 0.1, 0.65, 2.4, 1.25]
  - [J2Leg1, silver, 13.5, 10.6, 0.1, 0.64, 0.64, 3.25]
  - [J2Bend1, silver, 13.5, 12.06, 2.71, 0.64, 2.28, 0.64]
  - [J2Post1, silver, 13.5, 20.31, 3.03, 0.64, 0.1, 0.64]
  - [S1Leg2, silver, 18.5, 1.8, 0.1, 0.65, 2.4, 1.25]
  - [J2Leg2, silver, 16.0, 10.6, 0.1, 0.64, 0.64, 3.25]
  - [J2Bend2, silver, 16.0, 12.06, 2.71, 0.64, 2.28, 0.64]
  - [J2Post2, silver, 16.0, 20.31, 3.03, 0.64, 0.1, 0.64]
  - [R4, charcoal, 8.8, 7.25, 0, 1.58, 1.02, 0.7]
  - [R4-1, silver, 7.86, 7.25, 0, 0.3, 1.02, 0.7]
  - [R41, silver, 9.74, 7.25, 0, 0.3, 1.02, 0.7]
  - [D2, ivory, 11.9, 7.25, 0, 1.58, 1.02, 0.7]
  - [D2-1, silver, 10.96, 7.25, 0, 0.3, 1.02, 0.7]
  - [D21, silver, 12.84, 7.25, 0, 0.3, 1.02, 0.7]
  - [R5, charcoal, 15.0, 7.25, 0, 1.58, 1.02, 0.7]
  - [R5-1, silver, 14.06, 7.25, 0, 0.3, 1.02, 0.7]
  - [R51, silver, 15.94, 7.25, 0, 0.3, 1.02, 0.7]
  - [C2, amber, 18.1, 7.25, 0, 1.58, 1.02, 0.7]
  - [C2-1, silver, 17.16, 7.25, 0, 0.3, 1.02, 0.7]
  - [C21, silver, 19.04, 7.25, 0, 0.3, 1.02, 0.7]
  rotated_boxes:
  - [Arm, silver, 13.7, -7.725, 1.5, 13.4, 0.24, 2.7, -13]
  - [Tip, silver, 20.987, -8.818, 1.5, 1.6, 0.24, 2.7, 33]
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
| Lever switch S1 · C, NO, NC on casing | unmatched |
| Right-angle J2 · Three-way V G S | unmatched |
| Resistor R4 · 0, possible link | unmatched |
| Diode D2 · Likely LED | unmatched |
| Resistor R5 · 101, likely 100 ohm | unmatched |
| Capacitor C2 · Value unknown | unmatched |
| Cable · Separate, ends vary | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
