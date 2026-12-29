<!-- oomp:readme:start -->
# IRF520 MOS driver module

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Seven access markers. Tail positions and drills unknown.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/switch/mosfet/irf520/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/4001177031942.html)

## Details

[oom.lt/d99ea8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_switch_mosfet_irf520_red_pcb_aliexpress) · BIP39 **sunset vocal always search** · MD5-6 `D99EA8`

PCB outline · 33.4 × 25.6 mm<br>
[Part folder](./) · `electronic_breakout_output_switch_mosfet_irf520_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: switch
taxonomy_5: mosfet
taxonomy_6: irf520
taxonomy_7: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N026
webpage_aliexpress: https://www.aliexpress.com/item/4001177031942.html
part_number_aliexpress: '4001177031942'
sources: {listing: 'https://www.aliexpress.com/item/4001177031942.html'}
title: IRF520 MOS driver module
description: Red switch board with an upright tabbed IRF520, two blue screw terminal pairs and a three-way right-angle
  control header.
variant: Single pictured module
identity_evidence: Gallery 1 enlarged reads IRF520 and gallery 2 shows MH and MOS Module. Two side bores and
  one tabbed transistor distinguish this board from XY-MOS V921.
listing_review:
  checked: '2026-12-29'
  item: '4001177031942'
  store: Stlxy Official Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: [Gallery 2 shows an indicator between two resistors that appear marked 102. Gallery 3 shows
      the packaged module. Panel 1 gives the terminal layout., 'Seller advertises active high PWM, 3.3 or 5
      V control, 0-24 V load and below 5 A with heatsink above 1 A. These are unverified claims, not design
      limits.']
  conflicts: ['Panel 1 omits the side bores visible on the board. Gate drive, thermal performance and VCC wiring
      need independent checks.']
breakout_pcb_width: 33.4
breakout_pcb_height: 25.6
geometry_evidence: {registration: 'Description and panel 1 arrows. Component side with terminals at top, 33.4
    mm across, 25.6 mm high. Excludes protruding control pins. Tolerances unknown.', scale: 'D1 independent
    scales 0.04507 and 0.04523 mm per px, seller outline arrows and text. G2 fitted four exposed straight sections.
    Check G2 outer IRF520 solder joints against OOMP TO-220 5.08 mm span at 0.45 limit for two four-pixel readings.
    Observed 5.19 mm. Q1 locations local only. Smaller radius than D1 schematic based on G2 roughly 22 px transitions.
    Thickness 1.6 illustrative. Verify board dimensions, laminate and tolerances.', holes: 'D1 diagram omits
    holes. G2 near rim H1 x240–296 y597–645, H2 x677–731 y416–462. Projected diameters near 3.3 mm. Estimated
    H1 at 2.24,12.66 and H2 at 31.49,12.75. Nominal webs 0.59 and 0.26 inside image uncertainty. Verify both
    positions and plating. Do not size screws from study. No third hole established.', connectors: 'D1 external
    contact zones. Terminal bodies x257–483 and 550–774, y79–259, divided into equal bays per G2 paired screws.
    G2 left base x247,y469 to 302,574 projects x5.34–5.37, y2.35–10.60 vs D1 x5.14 y2.76–10.90. Right base at
    650,432 projects 28.72,10.83 vs D1 28.44,10.90. G2 three post housing lower corners 628,678 and 737,629
    give x19.84–27.18 vs D1 19.43–27.09. No raised screw or lead tip used as a board-plane joint. D1 markers
    locate access, not drilled pins. 5.08 and 2.54 display intervals. Terminal depth, post length, overhang
    and height need measurements.'}
observed_interface: {reference: 'Description panel 1 with terminal screws along top, left to right. Gallery
    2 confirms the lower row.', top: V+ V- | VIN GND, bottom: SIG VCC GND}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S06b00808f9044a08b0a33f710b90836aO.pdf', status: Browser
    returned ERR_INVALID_RESPONSE for the linked PDF. No manual content assumed.}
open_questions: ['Check terminal pitch and orientation, bore centres and diameters, tab height, control routing,
    on resistance at actual gate drive and thermal limits.']
study_review: {checked: '2026-12-29', option: Single pictured module, evidence: 'Stlxy Official Store, 4001177031942,
    no selector. Expanded description and specifications checked. G1 composite and G2 magnifier show IRF520,
    lower lines appear 332C and BR, two 102 parts, an indicator and right angle SIG VCC GND header. G3 bag obscures
    terminals. D1 same legend order but omits side holes and MH. D2 and D3 repeat G2 and G3. Capture 20261229T013901987576Z,
    no underside. Grey arc near base of transistor obscured, no confirmed through opening there.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/4001177031942.html
  option: Single pictured module
  question: Can a similar board confirm VCC and the two bores, and does the transistor marking establish a logic
    drive rating?
  sources:
  - {url: 'https://protosupplies.com/product/irf520-n-ch-mosfet-module/', status: conflict, match: 'Same terminal
      layout and side holes. Keyes 140C07, IRF520N and different print, not MH.', finding: 'VCC described as
      open, schematic shows high-side common positive and a switched negative.', use: Position and likely function
      comparison only. Do not assume centre pin open or copy wiring.}
  - {url: 'https://manuals.plus/asin/B07DK7T997.pdf#page=4', status: candidate, match: 'DollaTek module diagram
      for similar 33.4 × 25.6 board, same labels. No proven revision.', finding: 'Calls VCC a logic supply,
      unlike Keyes.', use: Leave VCC unresolved. No rating or circuit transfer.}
  - {url: 'https://xplore-dna.net/pluginfile.php/15813/mod_folder/content/0/datenblatt_mos_modul.pdf?forcedownload=1#page=7',
    status: conflict, match: AZ Delivery MH illustration has the same two side bores and connector groupings
      after rotating counterclockwise., finding: 33 × 24 instead of 33.4 × 25.6. Fritzing graphic., use: 'Supports
      placement only. Use seller dimensions, check before fit.'}
  - {url: 'https://www.vishay.com/docs/91017/irf520.pdf', status: matched, match: 'IRF520 family, TO-220AB shape.
      Actual maker unknown.', finding: Tables pages 1–2. Maximum 0.27 ohm on resistance specified for VGS 10
      V and ID 5.5 A. Threshold 2–4 V at 250 microamps., use: 'Does not establish full enhancement at 3.3 or
      5 V, a safe module current or heat dissipation.'}
  next_check: Check VCC and both grounds for continuity, load polarity, protection, actual gate signal, fitted
    part, thermal design, wire entry, rear joints, tab clearance and hole webs before use.
thickness_mm: 1.6
corner_radius_mm: 1.4
coordinate_system: D1 component side up, terminals at top. XY mm right and down from top left. H offsets from
  centre with Y up.
photo_metrology:
  views:
  - image: D1 description-01.avif 954 by 704
    option: Single pictured module
    face: front
    straight_on: true
    error_px: 7
    source: Dimension arrows to the outline. Each screw axis estimated at the centre of its half of the two-way
      body below its legend. J3 individual header cells. External access centres only. G2 confirms both block
      boundaries and pitch class. No PCB tail positions implied.
    bounds_px: [143, 18, 884, 584]
    size_mm: [33.4, 25.6]
    points_px:
      J1.1: [313, 169]
      J1.2: [426, 169]
      J2.1: [606, 169]
      J2.2: [718, 169]
      J3.1: [603, 543]
      J3.2: [660, 543]
      J3.3: [716, 543]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2]
      J2:
        axis: x
        points: [J2.1, J2.2]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3]
  - image: G2 gallery-02.avif 960 square
    option: Single pictured module
    face: front
    source: D1 seller dimensions on G2 laminate. Use transistor solder span to test the projected plane independently
      against the TO-220 candidate.
    error_px: 4
    plane:
      mm:
      - [0, 0]
      - [33.4, 0]
      - [33.4, 25.6]
      - [0, 25.6]
      edge_samples_px:
        top:
        - [178, 462]
        - [241, 436]
        - [426, 360]
        - [440, 355]
        - [624, 281]
        right:
        - [659, 306]
        - [708, 389]
        - [749, 458]
        - [810, 557]
        bottom:
        - [354, 798]
        - [481, 742]
        - [600, 689]
        - [771, 616]
        - [800, 603]
        left:
        - [166, 500]
        - [207, 585]
        - [267, 703]
        - [303, 773]
      check_span_px:
      - [400, 663]
      - [480, 631]
      check_span_mm: 5.08
      max_error_mm: 0.45
    points_px:
      Q1.1: [400, 663]
      Q1.2: [440, 647]
      Q1.3: [480, 631]
      H1: [268, 621]
      H2: [704, 439]
    rows: {}
mounting_holes:
- [-14.46, 0.14]
- [14.79, 0.05]
hole_diameter_mm: 3.3
electronics: {function: Probable low-side MOSFET switch. Seller PWM behaviour unverified., placement_assumption: Screw
    access from above. Printed face of transistor towards bottom edge., matching_notes: 'OOMP electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_blue_4ucon_technology_19866
    is close, 5 or 5.08 unresolved. Right angle 3-pin short and long pin 2.54 candidates exist. No rear evidence
    of drills, reach or pin numbering. OOMP electronic_transistor_to_220ab_mosfet_n_channel_enhancement_mode_100_volt_9_2_amp_vishay_intertech_irf520pbf
    package candidate only. No maker match.', unknowns: 'Verify gate drive, board netlist, VCC, rated current
    and terminal markings. No protection assumed. Do not infer continuity or power capability from legends.'}
components:
- {item: Two way terminal, marking: V+ V- and VIN GND per D1, status: unmatched, quantity: 2}
- {item: Bent header, marking: SIG VCC GND, status: unmatched, quantity: 1}
- {item: Power MOSFET, marking: IRF520, status: unmatched, quantity: 1}
- {item: Resistor, marking: 102 nominal 1 kΩ, status: unmatched, quantity: 2}
- {item: Indicator, marking: 'LED-like, polarity unknown', status: unmatched, quantity: 1}
interface:
  kind: mixed
  mask: Red
  orientation: Parts up. Screw blocks at top.
  numbering: Left to right in each group.
  row_order: J1 load, J2 supply, J3 control.
  placement: Posts point down the page.
  mounting_note: Check thin hole webs and tab clearance before use.
  model_note: Seven access markers. Tail positions and drills unknown.
  pinout_note: Verify VCC, polarity and drive. Full switching at 3.3 or 5 V is unconfirmed.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Two way terminal
    location_only: true
    location_basis: D1 external bays over left housing, G2 confirms two screws.
    face: front
    pad1_mm: [7.67, 6.83]
    pitch_mm: 5.08
    marker_mm: 1.85
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [LOADP, LOADN]
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Two way terminal
    location_only: true
    location_basis: D1 external bays over right housing, G2 confirms two screws.
    face: front
    pad1_mm: [20.85, 6.83]
    pitch_mm: 5.08
    marker_mm: 1.85
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [VIN, PGND]
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Bent header
    location_only: true
    location_basis: D1 header cell centres. G2 shows three bent posts.
    face: front
    pad1_mm: [20.75, 23.75]
    pitch_mm: 2.54
    marker_mm: 1.25
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [SIG, VCC, GND]
    label_edge: bottom
  pin_descriptions: {LOADP: Load positive, LOADN: Likely switched low, VIN: Load supply input, PGND: Power return,
    SIG: 'Control, high per seller', VCC: Function disputed, GND: Control return}
  survey:
  - [Switch, IRF520 marking]
  - [VCC, Check continuity]
  - [Drive, Verify gate voltage]
  - [Mounts, Check edge webs]
  pin_names: {LOADP: V+, LOADN: V-, PGND: GND}
  body_rgb: [0.83, 0.06, 0.07]
study_geometry:
  contact_relief_mm: 0.04
  boxes:
  - [Plastic, charcoal, 10.72, 18.32, 3, 10.25, 4.44, 9.95]
  - [Tab, silver, 10.72, 16.74, 12.95, 10.25, 1.27, 5.825]
  - [Strip, charcoal, 23.29, 23.75, 0, 7.62, 2.54, 2.54]
  - [Lead0, silver, 8.13, 18.79, 0, 1, 0.53, 3]
  - [Lead1, silver, 10.72, 18.79, 0, 1, 0.53, 3]
  - [Lead2, silver, 13.32, 18.79, 0, 1, 0.53, 3]
  - [Bent0, silver, 20.75, 28.19, 0.96, 0.64, 6.34, 0.64]
  - [Bent1, silver, 23.29, 28.19, 0.96, 0.64, 6.34, 0.64]
  - [Bent2, silver, 25.83, 28.19, 0.96, 0.64, 6.34, 0.64]
  - [Block0, blue, 10.21, 6.83, 0, 10.15, 8.1, 8.25]
  - [Lip0, blue, 10.21, 10.63, 8.25, 10.15, 0.5, 1.25]
  - [Divider0, blue, 10.21, 6.58, 8.25, 0.52, 7.6, 1.25]
  - [Port0, graphite, 7.67, 2.74, 1.32, 3.68, 0.08, 4.31]
  - [Slot0, charcoal, 7.67, 6.83, 9.06, 2.7, 0.32, 0.05]
  - [Port1, graphite, 12.75, 2.74, 1.32, 3.68, 0.08, 4.31]
  - [Slot1, charcoal, 12.75, 6.83, 9.06, 2.7, 0.32, 0.05]
  - [Block1, blue, 23.39, 6.83, 0, 10.15, 8.1, 8.25]
  - [Lip1, blue, 23.39, 10.63, 8.25, 10.15, 0.5, 1.25]
  - [Divider1, blue, 23.39, 6.58, 8.25, 0.52, 7.6, 1.25]
  - [Port2, graphite, 20.85, 2.74, 1.32, 3.68, 0.08, 4.31]
  - [Slot2, charcoal, 20.85, 6.83, 9.06, 2.7, 0.32, 0.05]
  - [Port3, graphite, 25.93, 2.74, 1.32, 3.68, 0.08, 4.31]
  - [Slot3, charcoal, 25.93, 6.83, 9.06, 2.7, 0.32, 0.05]
  - [Chip0, charcoal, 19.82, 15.5, 0, 1.68, 3.2, 0.71]
  - [End0_0, silver, 19.82, 14.15, 0, 1.7, 0.49, 0.73]
  - [End0_1, silver, 19.82, 16.85, 0, 1.7, 0.49, 0.73]
  - [Chip1, ivory, 23.28, 15.5, 0, 1.68, 3.2, 0.71]
  - [End1_0, silver, 23.28, 14.15, 0, 1.7, 0.49, 0.73]
  - [End1_1, silver, 23.28, 16.85, 0, 1.7, 0.49, 0.73]
  - [Chip2, charcoal, 26.76, 15.5, 0, 1.68, 3.2, 0.71]
  - [End2_0, silver, 26.76, 14.15, 0, 1.7, 0.49, 0.73]
  - [End2_1, silver, 26.76, 16.85, 0, 1.7, 0.49, 0.73]
  cylinders:
  - [Rim0, blue, 7.67, 6.83, 8.25, 2.12, 0.47]
  - [Well0, charcoal, 7.67, 6.83, 8.72, 1.88, 0.12]
  - [Head0, silver, 7.67, 6.83, 8.84, 1.56, 0.22]
  - [Rim1, blue, 12.75, 6.83, 8.25, 2.12, 0.47]
  - [Well1, charcoal, 12.75, 6.83, 8.72, 1.88, 0.12]
  - [Head1, silver, 12.75, 6.83, 8.84, 1.56, 0.22]
  - [Rim2, blue, 20.85, 6.83, 8.25, 2.12, 0.47]
  - [Well2, charcoal, 20.85, 6.83, 8.72, 1.88, 0.12]
  - [Head2, silver, 20.85, 6.83, 8.84, 1.56, 0.22]
  - [Rim3, blue, 25.93, 6.83, 8.25, 2.12, 0.47]
  - [Well3, charcoal, 25.93, 6.83, 8.72, 1.88, 0.12]
  - [Head3, silver, 25.93, 6.83, 8.84, 1.56, 0.22]
  tab_bores:
  - [Tab, 3.735, 2.77]
  basis: J1–3 marker diameter and relief for visibility only. G2 left IRF520 envelope uses machine-solder OOMP
    candidate referencing KiCad TO-220-3_Vertical.step. Measured model 10.25 wide, top Z 18.775, 1.27 thick
    upper tab with 3.735 bore 2.77 below top. G2 projected lead locations. No tab rating implied. Blue bodies
    per D1 and G2. Wire entry away from transistor assumed. Screws represented by raised discs. Bent posts projecting
    past edge. No underside model. Passives per G2. Heights, exact housing shapes, pitch and fit unverified.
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
| Two way terminal · V+ V- and VIN GND per D1 | unmatched |
| Bent header · SIG VCC GND | unmatched |
| Power MOSFET · IRF520 | unmatched |
| Resistor · 102 nominal 1 kΩ | unmatched |
| Indicator · LED-like, polarity unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
