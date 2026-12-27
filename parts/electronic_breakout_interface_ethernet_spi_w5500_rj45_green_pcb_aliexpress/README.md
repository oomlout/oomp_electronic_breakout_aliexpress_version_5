<!-- oomp:readme:start -->
# W5500 Ethernet module with RJ45 socket

AI-generated CAD images and instructions. Errors possible.

## Summary

W5500, 1 Pcs option

26 estimated centres only. No lead drills, copper, connector bodies or wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/ethernet/spi/w5500/rj45/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013701038947.html)

## Details

[oom.lt/669621](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress) · BIP39 **grief rain dream story** · MD5-6 `669621`

PCB outline · 25 × 23 mm<br>
[Part folder](./) · `electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: ethernet
taxonomy_5: spi
taxonomy_6: w5500
taxonomy_7: rj45
taxonomy_8: green_pcb
taxonomy_14: aliexpress
shortlist_rank: 77
webpage_aliexpress: https://www.aliexpress.com/item/1005013701038947.html
part_number_aliexpress: '1005013701038947'
sources:
  listing: https://www.aliexpress.com/item/1005013701038947.html
title: W5500 Ethernet module with RJ45 socket
description: Green self-contained W5500 Ethernet carrier with shielded RJ45 jack and
  dual header rows.
variant: W5500, 1 Pcs option
identity_evidence: Seller title identifies W5500 Ethernet module compatible with WIZ820io;
  photograph shows green carrier with large RJ45 socket and two yellow pin rows.
listing_review:
  checked: '2026-12-22'
  item: '1005013701038947'
  store: Omico Liludin Store
  selected_variant: W5500, 1 Pcs
  source: Exact AliExpress listing in visible in-app browser and selected option images.
  observations:
  - RJ45 jack is mounted directly on the compact board; two pin rows are on the component
    side.
  - Seller specifies 3.3 V; WIZ820io compatibility is a seller claim requiring verification.
  - Expanded description gives PCB size 23 x 25 mm and complete assembly 28.5 x 23
    x 24 mm; it claims 3.3 V supply with I/O 5 V tolerance.
  - Two fitted pin rows and shielded RJ45 are visible, but the physical labels and
    jack pin mapping are not readable from selected photographs.
  conflicts: []
open_questions:
- Measure two fitted header rows and establish every physical signal order, jack location
  and insertion clearance; confirm chip marking and magnetics.
- Verify seller 3.3 V supply and 5 V I/O tolerance claims on actual module.

metrology_retry_2026_12_23:
  option: W5500, 1 Pcs
  evidence: >-
    Expanded description repeats PCB 23 x 25 mm separately from assembly 28.5 x 23 x 24 mm.
    Enlarged gallery and description photographs show two fitted six-position yellow rows;
    one underside row has six visible solder joints. The RJ45 shell is marked HR961160C.
    The other row and parts of the PCB outline are obscured by the jack in the rear view.
    The top view is oblique and header bodies obscure their PCB-plane centres.
  unresolved: >-
    No straight-on unobscured bare-board view or four supported coplanar controls plus an
    independent check span are available. Cannot locate both rows or the jack footprint
    reliably. Obtain a straight-on component and rear photo beside a ruler, or measure
    all row centres and socket envelope on the selected module. Seller electrical claims
    and jack mating contacts remain unverified.
recovery_attempts:
  - checked: '2026-12-23'
    option: W5500, 1 Pcs
    images: 'Exact configured listing selected W5500 and one-piece option, top and jack-side gallery images, seller description.'
    observations: 'Seller distinguishes 23 x 25 mm PCB from 28.5 x 23 x 24 mm assembly. Top image shows two fitted six-position rows; the jack shell is marked HR961160C and extends beyond a PCB edge. The slanted image and insulators hide actual PCB-plane row centres.'
    limits: 'The stated bare size alone cannot recover both row and jack-tail centres or independently check the oblique board-plane fit; jack mating contacts must remain separate.'
    needed: 'Measured both six-way rows, unobscured PCB and rear jack tails, shell overhang and physical labels for this selected board.'
  - checked: '2026-12-26'
    option: W5500, 1 Pcs
    images: Gallery 2, 3 and 6 originals, description panels 3 to 7. Local capture 20261226T203119918951Z.
    observations: Jack hides opposite rows in different views. The vias near V455 tie both sides to the same orientation. Gallery 6 exposes all twelve jack tails. Each view also shows one shield tab.
    limits: PCB positions only. Header pitch, jack anchor openings, copper and mating pin assignments need physical checks.
study_review:
  checked: '2026-12-26'
  option: W5500, 1 Pcs
  evidence:
  - Omico Liludin Store. Selected W5500 and 1 Pcs, magnified option and confirmed both after one reload. Specifications say 3.3V, DIP and Liludin. No manual seen.
  - Gallery 1 and 4 show two faces. Gallery 2 repeats the selected jack side. Gallery 3 shows W5500 Lite, Active, Link, J1, J2, V455, two 202 markings and a controller marked W5500. Gallery 5 shows the jack mouth. Gallery 6 shows arrows, joints and HR961160C 2449.
  - J1 from mouth end reads G G MO SCK CS NT. Last marking looks like NT, possibly part of INT. J2 from mouth end reads G V V NC RST MI. The compact legends are provisional and may omit obscured characters. Square end joint nearest mouth on each.
  - Seller describes two single rows, SPI, external 3.3 V and more than 200 mA supply capacity. Five volt I/O tolerance and WIZ820io compatibility are untested claims. Description also uses USR-ES1. Do not assume equivalent pinouts.
  - Description panels 1 and 2 give feature text. Panels 3 and 4 show dimensions with an accuracy warning. Panels 5 to 7 show paired views. First two panels and some gallery images viewed on screen only. Gallery 2 and 3 saved separately at 800 pixels despite 960 in the URL.
  uncertainty: Check delivered revision, pin names, voltage and signal direction before connecting. No verified mating pin or shield connections.
breakout_pcb_width: 25
breakout_pcb_height: 23
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Controller side with socket facing left. Top left is zero, X right and Y down in mm.
geometry_evidence:
  note: >-
    Gallery 6 shows 25 mm along header rows and 23 mm across. The description separately states 23 by 25 mm PCB and
    28.5 by 23 by 24 mm assembly. About 3.5 mm extra overall length toward the jack opening if the header end
    stays flush. Do not use this as a plug clearance. Material, thickness, corner finish and tolerances unknown.
    Draw square corners and 1.6 mm thickness for illustration only.
  registration: >-
    Gallery 3 has all four controller-side corners. Transfer the small through via beside V455 to each reverse
    photo, swapping which via is held out. Gallery 6 is rotated relative to gallery 2. Three exposed corners
    and one via support a local affine fit. Test a different via, all four visible edge segments and the two
    shared jack feet. The 0.45 mm check threshold allows about six pixels at the photographed PCB scale.
    Largest edge or held-out residuals 0.129 and 0.160 mm respectively. End pair agrees to 0.21 mm.
    Gallery 2 shows only a short top edge by the first corner. No contacts inferred by the hidden corner.
    Approximate reading allowances of 1.37 and 1.32 mm exclude seller error, distortion and part variation.
    Verify J1, J2 and every jack tail against actual edges and copper. No edge clearance is established.
  aperture_observations: >-
    Gallery 3 controller side. Two dark circles beside Active and Link at pixels (222,310) and (283,507)
    project to approximately (2.35,5.23) and (2.40,18.27) mm. Possible occupied jack locator holes.
    Diameter and depth unknown. No confirmed free mounting holes. Omit from cut geometry.
  contacts: >-
    Six joints each row span 12.72 mm. J1 gaps 2.48 to 2.57 mm, J2 gaps 2.50 to 2.61 mm. Cross-axis
    spreads under 0.08 mm. Approximate row separation 20.72 mm. Twelve jack feet in one line along the far edge
    include two wider-spaced ends at each side and eight closer middle positions. Keep middle observations in
    two groups of four for printing. Tabs are broad silver rectangles estimated at about 4.5 by 2.5 mm each
    from their visible portions, partially covered by the folded shield. No confirmed copper extent or drill.
photo_metrology:
  views:
  - image: Gallery 6, jack side at J1, 800 x 800
    face: rear
    option: W5500, 1 Pcs
    source: Gallery 6 bare arrows and seller specification. Turn the jack side through 180 degrees before the X reflection.
    error_px: 3
    affine_rear:
      size_mm: [25,23]
      front: &controller
        image: Gallery 3, controller side, 800 x 800
        option: W5500, 1 Pcs
        corners_px: [[157,241],[594,150],[709,494],[262,589]]
        error_px: 3
        vias_px: {end: [669,439], inner: [659,411], opposite: [597,241]}
      hidden_corner: 2
      visible_corners_px: [[514,662],[153,498],[677,380]]
      edge_checks_px: {left: [605,506], top: [336,581], right: [181,453], bottom: [620,355]}
      vias_px: {end: [634,420], inner: [621,441], opposite: [534,580]}
      transfer: inner
      checks: [end, opposite]
      max_error_mm: 0.45
    points_px:
      J1.1: [253,524]
      J1.2: [290,541]
      J1.3: [326,557]
      J1.4: [363,573]
      J1.5: [400,590]
      J1.6: [437,607]
      J3.1: [531,594]
      J3.2: [546,571]
      J4.1: [556,555]
      J4.2: [563,542]
      J4.3: [570,530]
      J4.4: [577,518]
      J5.1: [584,505]
      J5.2: [591,493]
      J5.3: [598,481]
      J5.4: [605,468]
      J6.1: [615,451]
      J6.2: [629,428]
      J7.1: [205,490]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6]}
      J3: {axis: y, points: [J3.1,J3.2]}
      J4: {axis: y, points: [J4.1,J4.2,J4.3,J4.4]}
      J5: {axis: y, points: [J5.1,J5.2,J5.3,J5.4]}
      J6: {axis: y, points: [J6.1,J6.2]}
  - image: Gallery 2, jack side at J2, 800 x 800
    face: rear
    option: W5500, 1 Pcs
    source: Same bare PCB arrows as J1. Jack to right. Mirror X once.
    error_px: 2.5
    affine_rear:
      size_mm: [25,23]
      front: *controller
      hidden_corner: 1
      visible_corners_px: [[252,199],[522,631],[125,506]]
      edge_checks_px: {left: [189,351], top: [258,201], right: [538,586], bottom: [360,580]}
      vias_px: {end: [165,457], inner: [175,432]}
      transfer: end
      checks: [inner]
      max_error_mm: 0.45
    points_px:
      J2.1: [426,585]
      J2.2: [386,573]
      J2.3: [345,559]
      J2.4: [304,546]
      J2.5: [264,534]
      J2.6: [224,521]
      J6.1: [181,422]
      J6.2: [170,447]
      J8.1: [487,596]
    rows:
      J2: {axis: x, points: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6]}
      J6: {axis: y, points: [J6.1,J6.2]}
electronics:
  function: Ethernet module with advertised SPI host interface.
  placement_assumption: Controller and yellow posts above, HR961160C jack underneath with mouth facing left.
  matching_notes: >-
    Local electronic_connector_header_2_54_mm_pitch_through_hole_6_pin and
    electronic_connector_header_long_2_54_mm_pitch_through_hole_6_pin each provide a six-pad symbol,
    footprint and straight model. The photo pitch is compatible with both but neither length, lead drills,
    land diameters nor edge margins are established. No accepted footprint. No local RJ45 or W5500
    candidate found. Do not substitute a generic through-hole jack for the observed bent tail line.
  unknowns: Check W5500 identity, HR961160C construction, posts, LEDs, clearances and pin functions. No internal traces inferred.
components:
- {item: Yellow headers, quantity: 2, marking: J1 and J2 with six posts each, status: unmatched}
- {item: Shielded jack, quantity: 1, marking: HR961160C 2449, status: unmatched}
- {item: Solder lands, quantity: 2, marking: Broad shield tabs, status: unmatched}
- {item: Ethernet controller, quantity: 1, marking: W5500, status: unmatched}
- {item: Metal can, quantity: 1, marking: Timing part candidate by J1, status: unmatched}
- {item: Indicators, marking: Active and Link legends, status: unmatched}
- {item: Surface mount parts, marking: Includes two marked 202, status: unmatched}
interface:
  kind: mixed
  mask: Green
  guide_layout: indexed_rows
  orientation: Controller up. Jack opens left. Rear contacts projected.
  numbering: J1 and J2 left to right. Jack tails top to bottom.
  row_order: Upper header, lower header, twelve rear feet in four groups, upper and lower shield tabs.
  placement: All positions viewed from the controller side. Match the G end of each header to the jack mouth.
  mounting_note: Check two occupied openings under jack. No mounting cuts.
  land_location_note: Shield tabs estimated from visible silver regions. Actual land outline and copper unknown.
  model_note: 26 estimated centres only. No lead drills, copper, connector bodies or wiring.
  pinout_note: Check legends and voltage. T1 to T12 are rear solder tails in local order. Verify tab connections.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Yellow headers
    location_only: true
    location_basis: Six distinct through joints in gallery 6. Posts on controller face.
    face: front
    pad1_mm: [6.31,1.27]
    pitch_mm: 2.544
    marker_mm: 0.9
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6]
    signals: [G1,G2,MO,SCK,CS,NT]
  - ref: J2
    family: contact_row
    id: study_contact_row_6
    inventory_item: Yellow headers
    location_only: true
    location_basis: Six distinct through joints in gallery 2. Posts on controller face.
    face: front
    pad1_mm: [6.4,21.99]
    pitch_mm: 2.544
    marker_mm: 0.9
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6]
    signals: [G3,V1,V2,NC,RST,MI]
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Shielded jack
    location_only: true
    location_basis: Part of one rear jack. Separate tail feet in gallery 6.
    face: rear
    pad1_mm: [23.82,4.86]
    pitch_mm: 1.92
    marker_mm: 0.52
    angle: 0
    direction: 1
    pads: [1,2]
    signals: [T1,T2]
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Shielded jack
    location_only: true
    location_basis: Part of one rear jack. Separate tail feet in gallery 6.
    face: rear
    pad1_mm: [23.87,8.11]
    pitch_mm: 1
    marker_mm: 0.52
    angle: 0
    direction: 1
    pads: [1,2,3,4]
    signals: [T3,T4,T5,T6]
  - ref: J5
    family: contact_row
    id: study_contact_row_4
    inventory_item: Shielded jack
    location_only: true
    location_basis: Part of one rear jack. Separate tail feet in gallery 6.
    face: rear
    pad1_mm: [23.85,12.14]
    pitch_mm: 1
    marker_mm: 0.52
    angle: 0
    direction: 1
    pads: [1,2,3,4]
    signals: [T7,T8,T9,T10]
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: Shielded jack
    location_only: true
    location_basis: Part of one rear jack. Separate tail feet in gallery 6, also visible in gallery 2.
    face: rear
    pad1_mm: [23.85,16.54]
    pitch_mm: 1.89
    marker_mm: 0.52
    angle: 0
    direction: 1
    pads: [1,2]
    signals: [T11,T12]
  - {ref: J7, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [4.5,2.5], pad1_mm: [2.6,2.03], pitch_mm: 2.5, angle: 0, direction: 1, pads: [1], signals: [SH1]}
  - {ref: J8, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [4.5,2.5], pad1_mm: [2.75,21.42], pitch_mm: 2.5, angle: 0, direction: 1, pads: [1], signals: [SH2]}
  pin_names: {G1: G, G2: G, G3: G, V1: V, V2: V}
  pin_descriptions:
    G1: Ground candidate
    G2: Ground candidate
    MO: SPI MOSI candidate
    SCK: SPI clock candidate
    CS: Chip select candidate
    NT: Check interrupt legend
    G3: Ground candidate
    V1: Supply candidate
    V2: Supply candidate
    NC: Check unused position
    RST: Reset candidate
    MI: SPI MISO candidate
    T1: Rear jack tail 1
    T2: Rear jack tail 2
    T3: Rear jack tail 3
    T4: Rear jack tail 4
    T5: Rear jack tail 5
    T6: Rear jack tail 6
    T7: Rear jack tail 7
    T8: Rear jack tail 8
    T9: Rear jack tail 9
    T10: Rear jack tail 10
    T11: Rear jack tail 11
    T12: Rear jack tail 12
    SH1: Upper shield tab
    SH2: Lower shield tab
  survey:
  - [Headers, Two rows of six posts]
  - [Jack, Twelve rear solder tails]
  - [Shield, Two estimated tab areas]
  - [Model, 26 drawing positions only]
study_geometry:
  contact_relief_mm: 0.04
  basis: Illustrative marker diameters 0.9 and 0.52 mm with 0.04 mm relief. Rear rectangles indicate estimated visible tab area only.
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
| Yellow headers · J1 and J2 with six posts each | unmatched |
| Shielded jack · HR961160C 2449 | unmatched |
| Solder lands · Broad shield tabs | unmatched |
| Ethernet controller · W5500 | unmatched |
| Metal can · Timing part candidate by J1 | unmatched |
| Indicators · Active and Link legends | unmatched |
| Surface mount parts · Includes two marked 202 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
