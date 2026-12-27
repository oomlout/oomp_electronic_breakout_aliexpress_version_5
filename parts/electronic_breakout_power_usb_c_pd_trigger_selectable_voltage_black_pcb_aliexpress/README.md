<!-- oomp:readme:start -->
# USB-C PD trigger board with voltage selection

AI-generated CAD images and instructions. Errors possible.

## Summary

Five-piece 12 V-capable board option

26 positions with socket and IC envelopes. No verified copper, drills, internal contacts or wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/usb_c_pd_trigger/selectable_voltage/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008115495704.html)

## Details

[oom.lt/811014](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress) · BIP39 **library level bonus short** · MD5-6 `811014`

PCB outline · 23 × 11.5 mm<br>
[Part folder](./) · `electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: usb_c_pd_trigger
taxonomy_5: selectable_voltage
taxonomy_6: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 81
webpage_aliexpress: https://www.aliexpress.com/item/1005008115495704.html
part_number_aliexpress: '1005008115495704'
sources:
  listing: https://www.aliexpress.com/item/1005008115495704.html
title: USB-C PD trigger board with voltage selection
description: Black USB-C power-delivery trigger board with selectable voltage markings
  including 12 V.
variant: Five-piece 12 V-capable board option
identity_evidence: Seller title identifies a 12 V USB-C PD/QC trigger; board image
  shows 9 V, 12 V, 15 V and 20 V selection markings by small solder pads.
breakout_pcb_width: 23
breakout_pcb_height: 11.5
initial_geometry_note: Seller image labels 1.2 by 2.3 cm overall. Initial dimensions were 12 wide and 23 high. Confirm socket projection and bare dimensions.
listing_review:
  checked: '2026-12-22'
  item: '1005008115495704'
  store: Ba Ga Ya Lu Store
  selected_variant: Sole pictured five-piece trigger board
  source: Exact AliExpress listing in visible in-app browser and dimension image.
  observations:
  - Photo shows voltage-labelled solder selection pads and USB-C receptacle at one
    end.
  - Seller calls the board a boost converter; voltage is requested from a compatible
    source and actual behaviour must be tested.
  - Seller description gives overall module dimensions 23 x 11.5 x 4 mm; image says
    23 x 12 mm. Bare PCB versus socket overhang is not independently established.
  - Seller describes shorting the 9/12/15/20 V pads, claims fallback to a supported
    lower voltage and a maximum of 5 A; operation and ratings are unverified.
  - Photograph shows USB-C input and two large output lands marked plus and minus.
  conflicts:
  - Selector default and behaviour if a source lacks the requested profile are not
    established by the listing.
  - Seller text gives 11.5 mm width while dimensioned image gives 12 mm.
open_questions:
- Confirm 12 V selector wiring, default configuration, supported PD and QC profiles,
  fallback voltage, output limits and board dimensions.
recovery_attempts:
  - checked: '2026-12-23'
    option: Sole pictured five-piece trigger board
    images: 'Exact configured listing front gallery and seller description.'
    observations: 'Front image shows two large plus/minus output lands at the end opposite USB-C and four separate 9/12/15/20 V solder selection positions. Seller image claims 23 x 12 mm across the module; text claims 23 x 11.5 x 4 mm overall.'
    limits: 'The USB receptacle covers the lower bare PCB edge and its contacts; neither width claim establishes a checked PCB plane or output-land dimensions. Selector pads are configuration contacts, not interchangeable with output lands.'
    needed: 'Measured bare PCB including socket overhang, output and selection pad centres and USB solder contacts; verify voltage configuration and fallback behavior.'
study_review:
  checked: '2026-12-27'
  option: Sole pictured five-piece trigger board
  evidence: >-
    Ba Ga Ya Lu Store 1005008115495704, no variant control.
    Specifications LOTHYE. Gallery 1 five pieces, 2 dimensioned face,
    3 USB joints, 4 angled face, 5 same face as 2, 6 opposite angle.
    Expanded panels 1 to 3 repeat gallery 2 to 4. No underside.
    Linked S47d019993ad346dea54110d3b0f1dc29u.pdf generic, no footprint.
    Black board with two output lands, four selector pairs and one
    USB-C socket. Dot beside ten-lead IC at lower left, 473 upper left
    by glass package, chip capacitor below, possible indicator by mouth.
    Four fitted resistor positions beside four small selection lands.
    Thin line at 12V could be a link. No default or connectivity inferred.
  uncertainty: >-
    Check actual rear, bare length and width, shell projection, tab slots,
    joints, output perforations and selector state. Verify polarity, voltage,
    charger negotiation and current on hardware before use.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008115495704.html
  option: Sole pictured five-piece trigger board
  question: Is the USB mouth flush and does the shorter dimension describe a bare board edge?
  sources:
  - url: https://the78mole.de/blog/2026/hw-398-usb-c-pd-trigger-board/
    status: candidate
    match: >-
      Both photographs labelled front and back actually show the components.
      Black HW-398 close-up has matching ten IC leads, four selector pairs,
      top glass package, twelve solder toes, two diagonal vias and paired
      output dimples. HW-398 absent in primary and socket slots differ.
    finding: >-
      States 23 x 11.5 x 4 mm. End of board visible under socket,
      four side tabs and link at 12V on example.
    use: Compare layout only. Do not transfer fitted link, IC, revision, drills or overhang.
  - url: https://keszoox.com/products/usb-pd-qc-decoy-board-fast-charging-boost-module-type-c-adapter-for-testing
    status: candidate
    match: >-
      Five images of HW-398. Same output, selector, glass package and
      indicator arrangement. Extra silk in gap beside socket.
    finding: PCB size stated as 23 x 11.5 x 4 mm. Height includes components. No bare dimension arrows.
    use: Corroborates size family only. Use selected listing edges for scale and positions.
  - url: https://manuals.plus/asin/B0BY8H5MS1.pdf
    status: conflict
    match: Similar black DWEII five-pack with four voltage options.
    finding: Same discrepancy between 11.5 mm text and 12 mm diagram. Module dimensions.
    use: No independent measurement.
  next_check: Measure output-edge width and board length with calipers, then check socket nose relative to front edge and photograph rear.
thickness_mm: 1
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, USB opens left, plus upper right. X right and Y down from top left in mm.
geometry_evidence:
  scale: >-
    Recheck supersedes the Dec 23 visibility assessment. Gallery 2 at 800 px
    shows exposed black board corners flanking the socket at y644, grey wall
    to y651. Long arrow tips about y186 and 642 agree with the board top
    plane y183 to 644. No measurable extra length from shell. Width arrow
    spans bare board but only states 1.2 cm. Both seller sources give 23 mm
    length. Bare aspect predicts 11.63 mm in 2 and 11.38 in 3 vs text
    11.5 and rounded diagram 12. Use 11.5. At 12 the minus centre in 3
    would move 0.46 mm down. Reading allowances about 0.41 and 0.29 mm
    exclude lens, rounding and production error. Both photos share seller.
    No independent calibration. Stock 1 mm assumed in 4 mm assembly, square
    corners assumed. Material and tolerances unknown.
  check: >-
    Unused output centre span 206 px in 3 and 196 px in 2 gives 9.67 mm
    in both. Selector row spacing and lower via agree after rotation.
    Gallery 3 shows 12 individual toes at x311. From top the outer two
    gaps are 18 and 19 px, steps to inner bank 14 px and inner gaps about
    11 px each. Use three separate groups. Gallery 2 shows both pairs of
    flank tabs. Gallery 6 confirms the upper pair partly hidden in 3.
    Verify metal edges, actual toe pitch and joints on underside.
  contact_limits: >-
    Each output is one continuous visible silver rectangle about 58 x 26
    px in 3 with two bright dimples. Centres about x580 and 611 on each.
    Use 2.70 x 1.22 mm display outlines. Nominal right gap 0.37 and lower
    gap 0.28 mm are near reading uncertainty. No board mounting bore
    identified. Check dimples, clearances, continuity and selector links.
photo_metrology:
  views:
  - image: Gallery 3 USB left, 800 x 800
    option: Sole pictured five-piece trigger board
    source: Bare top surface. Description length and width, gallery 2 length arrow. Compare width from aspect. Visible solder toes, no assumptions about hidden pins.
    face: front
    straight_on: true
    size_mm: [23,11.5]
    bounds_px: [136,268,631,513]
    error_px: 3
    points_px:
      J1.1: [311,321]
      J1.2: [311,339]
      J2.1: [311,353]
      J2.2: [311,364]
      J2.3: [311,375]
      J2.4: [311,386]
      J2.5: [311,397]
      J2.6: [311,408]
      J2.7: [311,419]
      J2.8: [311,430]
      J3.1: [311,444]
      J3.2: [311,463]
      J4.2: [302,298]
      J5.1: [201,490]
      J5.2: [293,488]
      J6.1: [518,347]
      J6.2: [545,347]
      J7.1: [518,377]
      J7.2: [545,377]
      J8.1: [518,407]
      J8.2: [545,407]
      J9.1: [518,438]
      J9.2: [545,438]
      J10.1: [594,288]
      J11.1: [594,494]
      IC: [409,392]
      LED: [161,498]
      VIA: [490,503]
    rows:
      J1: {axis: y, points: [J1.1,J1.2]}
      J2: {axis: y, points: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6,J2.7,J2.8]}
      J3: {axis: y, points: [J3.1,J3.2]}
  - image: Gallery 2 dimension overlay, 800 x 800
    option: Sole pictured five-piece trigger board
    source: Align USB left. Upper left pad positive after turn. Exposed board corners beside socket. Adjacent flank metal gives shell tab locations. Exclude sidewall.
    face: front
    straight_on: true
    size_mm: [23,11.5]
    rotate_cw: 90
    bounds_px: [273,183,506,644]
    error_px: 4
    points_px:
      J4.1: [295,580]
      J4.2: [296,492]
      J5.1: [487,580]
      J5.2: [486,494]
      J6.1: [350,284]
      J6.2: [350,260]
      J7.1: [377,284]
      J7.2: [377,260]
      J8.1: [406,284]
      J8.2: [406,260]
      J9.1: [435,284]
      J9.2: [435,260]
      J10.1: [292,214]
      J11.1: [488,214]
      IC: [392,384]
      LED: [492,619]
      VIA: [495,316]
    rows:
      J4: {axis: x, points: [J4.1,J4.2]}
      J5: {axis: x, points: [J5.1,J5.2]}
electronics:
  function: USB-C voltage request board. Check source support and measured output before connection.
  placement_assumption: Plug approaches from left. Output plus upper right, minus lower right. No wiring inferred.
  matching_notes: >-
    Local OOMP USB-C generic 12, TYPEC31M12 and Shou Han 16pin 2MD 073
    lack local machine footprints. No tab or pin mapping accepted. T1 to
    T12 are exposed solder ends only. S1 to S4 are shell attachment sites.
    Selector R marks resistor end and P the adjacent pad. Check continuity.
  unknowns: IC marking, default link, output dimples, actual profiles, thermal and current limits, via functions and underside.
components:
- {item: USB-C socket, marking: Twelve tails and four tabs, status: unmatched}
- {item: Selector pairs, quantity: 4, marking: 9V 12V 15V 20V, status: unmatched}
- {item: Solder lands, quantity: 2, marking: Plus and minus, status: unmatched}
- {item: Controller, marking: Ten leads, status: unmatched}
- {item: Resistors, quantity: 5, marking: Four selectors and 473, status: unmatched}
- {item: Glass device, marking: Red and blue, status: unmatched}
- {item: Capacitor, marking: Below IC, status: unmatched}
- {item: Possible LED, marking: Beside USB, status: unmatched}
interface:
  kind: mixed
  mask: Black
  guide_layout: indexed_rows
  wide_outline: true
  orientation: Components up. USB opens left. Plus upper right.
  numbering: USB tails down, tabs and selectors across, outputs down.
  row_order: Three groups of USB joints, two pairs of shell tabs, four selector pairs and two output lands.
  placement: Read from front only. T1 nearest upper edge. R at resistor end and P by voltage text.
  mounting_note: No fixing holes evident. Check rear and output lands.
  land_location_note: Silver rectangles with two dimples each. Copper limits and perforations unknown.
  model_note: 26 positions with socket and IC envelopes. No verified copper, drills, internal contacts or wiring.
  pinout_note: Estimated centres only. T numbers are solder tails. Verify links, polarity and voltage before use.
  survey:
  - [Socket, Twelve toes and four tabs.]
  - [Links, Check 12V bridge.]
  - [Outputs, Verify polarity and limits.]
  - [Outline, Verify 11.5 vs 12 mm.]
  pin_descriptions:
    T1: USB tail 1. Unverified.
    T2: USB tail 2. Unverified.
    T3: USB tail 3. Unverified.
    T4: USB tail 4. Unverified.
    T5: USB tail 5. Unverified.
    T6: USB tail 6. Unverified.
    T7: USB tail 7. Unverified.
    T8: USB tail 8. Unverified.
    T9: USB tail 9. Unverified.
    T10: USB tail 10. Unverified.
    T11: USB tail 11. Unverified.
    T12: USB tail 12. Unverified.
    S1: Upper tab by mouth.
    S2: Upper tab by IC.
    S3: Lower tab by mouth.
    S4: Lower tab by IC.
    R9: 9V resistor end.
    P9: 9V selector pad.
    R12: 12V resistor end.
    P12: 12V selector pad.
    R15: 15V resistor end.
    P15: 15V selector pad.
    R20: 20V resistor end.
    P20: 20V selector pad.
    OUT_P: Positive output mark.
    OUT_N: Negative output mark.
  pin_names: {OUT_P: '+', OUT_N: '-'}
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_2, inventory_item: USB-C socket, location_only: true, face: front, location_basis: Gallery 3 exposed solder toes. Functions unknown., pad1_mm: [8.13,2.49], pitch_mm: 0.84, marker_mm: 0.32, angle: 0, direction: 1, pads: [1,2], signals: [T1,T2], label_edge: left}
  - {ref: J2, family: contact_row, id: study_contact_row_8, inventory_item: USB-C socket, location_only: true, face: front, location_basis: Gallery 3 exposed solder toes. Functions unknown., pad1_mm: [8.13,3.99], pitch_mm: 0.516, marker_mm: 0.32, angle: 0, direction: 1, pads: [1,2,3,4,5,6,7,8], signals: [T3,T4,T5,T6,T7,T8,T9,T10], label_edge: left}
  - {ref: J3, family: contact_row, id: study_contact_row_2, inventory_item: USB-C socket, location_only: true, face: front, location_basis: Gallery 3 exposed solder toes. Functions unknown., pad1_mm: [8.13,8.26], pitch_mm: 0.89, marker_mm: 0.32, angle: 0, direction: 1, pads: [1,2], signals: [T11,T12], label_edge: left}
  - {ref: J4, family: contact_row, id: study_contact_row_2, inventory_item: USB-C socket, location_only: true, face: front, location_basis: Gallery 2 shell flanks. Slot geometry unknown., pad1_mm: [3.19,1.11], pitch_mm: 4.39, marker_mm: 0.46, angle: 90, direction: 1, pads: [1,2], signals: [S1,S2], label_edge: top}
  - {ref: J5, family: contact_row, id: study_contact_row_2, inventory_item: USB-C socket, location_only: true, face: front, location_basis: Gallery 2 shell flanks. Slot geometry unknown., pad1_mm: [3.19,10.54], pitch_mm: 4.29, marker_mm: 0.46, angle: 90, direction: 1, pads: [1,2], signals: [S3,S4], label_edge: bottom}
  - {ref: J6, family: contact_row, id: study_contact_row_2, inventory_item: Selector pairs, location_only: true, face: front, location_basis: Gallery 3 resistor end to adjacent selector. Verify bridge., pad1_mm: [17.75,3.71], pitch_mm: 1.25, marker_mm: 0.62, angle: 90, direction: 1, pads: [1,2], signals: [R9,P9], label_edge: top}
  - {ref: J7, family: contact_row, id: study_contact_row_2, inventory_item: Selector pairs, location_only: true, face: front, location_basis: Gallery 3 resistor end to adjacent selector. Verify bridge., pad1_mm: [17.75,5.12], pitch_mm: 1.25, marker_mm: 0.62, angle: 90, direction: 1, pads: [1,2], signals: [R12,P12], label_edge: top}
  - {ref: J8, family: contact_row, id: study_contact_row_2, inventory_item: Selector pairs, location_only: true, face: front, location_basis: Gallery 3 resistor end to adjacent selector. Verify bridge., pad1_mm: [17.75,6.52], pitch_mm: 1.25, marker_mm: 0.62, angle: 90, direction: 1, pads: [1,2], signals: [R15,P15], label_edge: top}
  - {ref: J9, family: contact_row, id: study_contact_row_2, inventory_item: Selector pairs, location_only: true, face: front, location_basis: Gallery 3 resistor end to adjacent selector. Verify bridge., pad1_mm: [17.75,7.98], pitch_mm: 1.25, marker_mm: 0.62, angle: 90, direction: 1, pads: [1,2], signals: [R20,P20], label_edge: top}
  - {ref: J10, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [2.70,1.22], pad1_mm: [21.28,0.94], pitch_mm: 1.22, angle: 0, direction: 1, pads: [1], signals: [OUT_P]}
  - {ref: J11, family: solder_land, id: study_solder_land, face: front, location_only: true, outline: rect, size_mm: [2.70,1.22], pad1_mm: [21.28,10.61], pitch_mm: 1.22, angle: 0, direction: 1, pads: [1], signals: [OUT_N]}
study_geometry:
  basis: >-
    Gallery 3 metal cover and controller body extents with assumed heights.
    Socket box represents roof clearance and omits insertion geometry.
    Verify plug overhang. Relief and marker diameters illustrative only.
    Omit passives and rear. No slot or output perforation modelled.
  contact_relief_mm: 0.05
  boxes:
  - [Socket, silver, 3.93, 5.8, 0.1, 7.6, 9.2, 2.9]
  - [Controller, charcoal, 12.68, 5.82, 0, 5.05, 4.1, 1.25]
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
| USB-C socket · Twelve tails and four tabs | unmatched |
| Selector pairs · 9V 12V 15V 20V | unmatched |
| Solder lands · Plus and minus | unmatched |
| Controller · Ten leads | unmatched |
| Resistors · Four selectors and 473 | unmatched |
| Glass device · Red and blue | unmatched |
| Capacitor · Below IC | unmatched |
| Possible LED · Beside USB | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
