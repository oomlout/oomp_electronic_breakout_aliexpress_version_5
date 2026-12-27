<!-- oomp:readme:start -->
# USB-C female socket breakout, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

BLUE 1pcs option

24 estimated locations. No copper, lead drills, connector bodies or internal wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/usb_c/socket_breakout/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009015653966.html)

## Details

[oom.lt/af87ce](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress) · BIP39 **question dinosaur pipe rural** · MD5-6 `AF87CE`

PCB outline · 20.2 × 14 mm<br>
[Part folder](./) · `electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: usb_c
taxonomy_5: socket_breakout
taxonomy_6: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 57
webpage_aliexpress: https://www.aliexpress.com/item/1005009015653966.html
part_number_aliexpress: '1005009015653966'
sources:
  listing: https://www.aliexpress.com/item/1005009015653966.html
title: USB-C female socket breakout, blue PCB
description: Blue USB-C female socket test breakout with a single row of labelled
  pads and two mounting holes.
variant: BLUE 1pcs option
identity_evidence: Seller title describes a Type-C female test board; selected blue
  option and gallery show a blue board with USB-C receptacle, two mounting holes and
  loose header.
listing_review:
  checked: '2026-12-22'
  item: '1005009015653966'
  store: Good Luck Electronic Products Store
  selected_variant: BLUE 1pcs
  source: Exact AliExpress listing in visible in-app browser, selected option and
    enlarged product image.
  observations:
  - Image labels include CC, SBU, USB data, VBUS and GND; exact pad order and electrical
    routing need confirmation.
  - Blue, red and green options have visibly different board layouts and should not
    be merged.
  - Enlarged blue photo shows eight pads labelled left to right CC2 SBU1 D+ D- CC1
    SBU2 VBUS GND, with separate header and two mounting bores; a pair of small parts
    appears beside the receptacle.
  - Expanded seller description claims 21.6 x 14.2 mm, 2.54 mm hole spacing and 1.6
    mm FR-4, but explicitly refers to red oil finish and does not identify which of
    the differently shaped colour variants the dimensions describe.
  conflicts:
  - Seller claims USB 3.1 but visible pad labels do not establish high-speed pair
    routing or performance.
  - Dimensions in generic description may describe red variant, whereas selected blue
    board and green board have distinct layouts; no dimensioned blue view or socket
    contact routing was found.
open_questions:
- Verify exact pad labels and order, connector pin mapping, resistor population, board
  dimensions and mounting-hole geometry.
- Measure selected blue bare board, mounting holes and socket location; verify all
  receptacle-to-header connections and resistor values and USB speed claims.
recovery_attempts:
  - checked: '2026-12-23'
    option: BLUE 1pcs
    images: 'Exact configured listing selected blue option image and expanded description.'
    observations: 'The blue board has eight labelled edge pads and two bores beside the receptacle. The description lists 21.6 x 14.2 mm, 2.54 mm spacing and 1.0 mm aperture alongside red oil finish, while the listing offers visibly different red, green and blue layouts.'
    limits: 'The generic title and red-finish dimensional description do not unequivocally assign those measurements to the selected blue eight-pad layout. The USB mating contacts are not the same as the board pad row and their routing is not established.'
    needed: 'Blue-specific measured PCB and bore/pad centres, verified row pitch and USB receptacle routing.'
  - checked: '2026-12-26'
    option: BLUE 1pcs
    images: Seller description 9 to 11, 1360 x 1360 each, gallery 3 and selected image 14.
    observations: The ninth seller panel dimensions the blue eight-hole PCB at 20.2 by 14 mm. Two face-on panels resolve both bores, pad order, twelve exposed tails and four fixed shell joints.
    limits: The whole-listing prose describes a different finish. Bare edges, tab slots, copper, socket contact assignment and tolerances require a sample.
    needed: Check both bores, overhang, thickness and continuity before physical use.
study_review:
  checked: '2026-12-26'
  option: BLUE 1pcs
  evidence:
  - Good Luck Electronic Products Store. Blue single board selected and confirmed after one reload. Inspected the option, all 14 gallery entries and the expanded description and specifications. No seller manual seen.
  - Gallery 1 compares colours. Gallery 3 and 9, 10 and 14 show the blue part with a loose straight eight-pin strip and two chip parts marked 512. Remaining images show green two-row or red six-pad boards. No fitted header in the blue images.
  - Text in the nested seller panel says 21.6 by 14.2 mm, 2.54 mm spacing, 1 mm holes and 1.6 mm FR-4 with a red finish. The specification calls the part a voltage regulator. Neither establishes blue PCB geometry.
  - Description 3 compares all three layouts. Panels 4 to 7 are green, 8 to 11 blue and 12 to 15 red. Panel 9 shows arrows along the blue board. Panels 10 and 11 match by bore pair, eight pads, four shell joints and asymmetric vias. Reverse reads USB C Breakout and downstream with partly covered text.
  - Local capture 20261226T210657352446Z includes all product panels 3 to 15, gallery 3 saved directly and the option image. Decorative strips 1 and 2 were rejected. Gallery 1, 2 and 4 to 6 inspected on screen only.
  uncertainty: No electrical tests. Verify role, current, data rate, routing and resistor values before use.
breakout_pcb_width: 20.2
breakout_pcb_height: 14
thickness_mm: 1.6
corner_radius_mm: 2.3
mounting_holes: [[-7.59,4.5],[7.68,4.55]]
hole_diameter_mm: 2.6
coordinate_system: Socket on front opening upward, CC2 lower left. Millimetres from upper left, X right, Y down. Mounting offsets from centre, positive Y up.
geometry_evidence:
  note: >-
    Panel 9 dimensions apply to the blue board. The two bare outlines span about 873 by 601 and 875 by 603 pixels.
    Both agree with 20.2 by 14 mm within a six-pixel allowance for uneven cut edges and image masking.
    The generic width would shift the GND estimate right by about 1.32 mm. Do not apply it.
    The seller gives no blue-specific tolerance, material or thickness. Use 1.6 mm only for illustration.
  edges: >-
    Corners round over roughly 90 to 110 pixels. Use a common approximate 2.3 mm radius, omitting irregular edge nicks.
    The four bore openings across both images span about 111 to 114 pixels, approximately 2.6 mm.
    Centres average both faces. Estimate about 1.1 mm to the nearest straight edge outside the bore.
    Verify curved webs, screw clearance by the socket and the actual openings.
  row: >-
    The eight-hole row spans 771 pixels on the front and 775 on the rear over seven intervals.
    Average the projected endpoints and use 2.55 mm as an estimate. The 2.54 title is consistent but does not confirm drill fit.
    Bright openings about 44 to 47 pixels wide and outer rings about 80 to 85 pixels are optical estimates only.
    The loose strip, hole plating, net assignments and minimum copper clearance require inspection.
  socket: >-
    Read the twelve visible solder toes at the lower edge of the shell in panel 10. Outer pairs are wider and further apart than
    the middle eight. They are separate groups on one socket. Four shell joints are best seen on the back in panel 11,
    with visible regions approximately 48 by 96 pixels. Front mouth-end tabs are partly hidden.
    Two small dark features near rear pixels (552,649) and (804,649) may locate the socket. They are not modelled as mounting holes.
    Socket width appears near 9 mm. Projection beyond the upper edge, height, locating posts and slot sizes are unverified.
photo_metrology:
  views:
  - image: Seller description 10, 1360 x 1360
    face: front
    option: BLUE 1pcs
    source: Blue PCB arrows in seller panel 9. Socket opening uppermost on both faces.
    straight_on: true
    size_mm: [20.2,14]
    error_px: 6
    bounds_px: [243,382,1116,983]
    points_px:
      H1: [353,490]
      H2: [1012,486]
      J1.1: [298,873]
      J1.2: [409,873]
      J1.3: [519,873]
      J1.4: [629,873]
      J1.5: [739,873]
      J1.6: [848,873]
      J1.7: [958,873]
      J1.8: [1069,873]
      J2.1: [543,711]
      J2.2: [579,711]
      J3.1: [605,711]
      J3.2: [628,711]
      J3.3: [651,711]
      J3.4: [673,711]
      J3.5: [693,711]
      J3.6: [716,711]
      J3.7: [737,711]
      J3.8: [759,711]
      J4.1: [788,711]
      J4.2: [822,711]
      J7.1: [493,675]
      J8.1: [872,673]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]}
      J2: {axis: x, points: [J2.1,J2.2]}
      J3: {axis: x, points: [J3.1,J3.2,J3.3,J3.4,J3.5,J3.6,J3.7,J3.8]}
      J4: {axis: x, points: [J4.1,J4.2]}
  - image: Seller description 11, 1360 x 1360
    face: rear
    option: BLUE 1pcs
    source: Blue PCB arrows in seller panel 9. Socket opening uppermost on both faces.
    straight_on: true
    size_mm: [20.2,14]
    error_px: 6
    bounds_px: [241,379,1116,982]
    points_px:
      H1: [1009,486]
      H2: [346,486]
      J1.1: [1066,873]
      J1.2: [954,873]
      J1.3: [844,873]
      J1.4: [733,873]
      J1.5: [624,873]
      J1.6: [512,873]
      J1.7: [401,873]
      J1.8: [291,873]
      J5.1: [866,488]
      J6.1: [490,488]
      J7.1: [866,670]
      J8.1: [490,670]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]}
electronics:
  function: Eight through positions for a USB-C receptacle. Electrical configuration unverified.
  placement_assumption: Receptacle and two 512-marked parts on the front. Loose header pictured separately.
  matching_notes: >-
    Local electronic_connector_header_2_54_mm_pitch_through_hole_8_pin and electronic_connector_header_long_2_54_mm_pitch_through_hole_8_pin
    have straight eight-position models. Neither lead length, aperture, land pattern nor installed orientation is confirmed.
    The two right-angle variants do not match the loose strip. The local electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073
    lacks symbol, footprint and model here and the socket maker is unknown. No accepted match.
  unknowns: The two 512 markings suggest 5.1 kΩ each. Verify resistance, configuration and continuity to every contact. No supported USB speed or power rating.
components:
- {item: Loose header, quantity: 1, marking: Straight strip of eight, status: unmatched}
- {item: USB-C socket, quantity: 1, marking: Twelve visible tails, status: unmatched}
- {item: Solder lands, quantity: 4, marking: Shell anchors, status: unmatched}
- {item: Chip resistors, quantity: 2, marking: '512', status: unmatched}
interface:
  kind: mixed
  mask: Blue
  guide_layout: indexed_rows
  orientation: Socket opens upward. CC2 lower left. Rear tabs projected.
  numbering: J1 and socket tails read left to right. Tabs in pairs.
  row_order: Eight breakout holes, left pair of tails, centre eight, right pair, upper then lower shell anchors.
  placement: Socket front. J2 to J8 belong to one receptacle. Read projected tabs from the front.
  mounting_note: Verify both bores, corner webs and clearance to socket.
  land_location_note: Rear rectangles estimate visible solder. Verify slots and copper separately.
  model_note: 24 estimated locations. No copper, lead drills, connector bodies or internal wiring.
  pinout_note: T1 to T12 mark visible solder tails in local order. Check USB mapping, ratings and both 512 parts.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    inventory_item: Loose header
    location_only: true
    location_basis: Eight open holes in panels 10 and 11. Loose strip supplied separately.
    face: front
    pad1_mm: [1.22,11.45]
    pitch_mm: 2.55
    marker_mm: 0.98
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6,7,8]
    signals: [CC2,SBU1,DP,DM,CC1,SBU2,VBUS,GND]
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C socket
    location_only: true
    location_basis: Left pair of wide solder toes in panel 10.
    face: front
    pad1_mm: [6.94,7.66]
    pitch_mm: 0.83
    marker_mm: 0.42
    angle: 90
    direction: 1
    pads: [1,2]
    signals: [T1,T2]
  - ref: J3
    family: contact_row
    id: study_contact_row_8
    inventory_item: USB-C socket
    location_only: true
    location_basis: Eight narrow solder toes in panel 10.
    face: front
    pad1_mm: [8.39,7.66]
    pitch_mm: 0.507
    marker_mm: 0.29
    angle: 90
    direction: 1
    pads: [1,2,3,4,5,6,7,8]
    signals: [T3,T4,T5,T6,T7,T8,T9,T10]
  - ref: J4
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-C socket
    location_only: true
    location_basis: Right pair of wide solder toes in panel 10.
    face: front
    pad1_mm: [12.61,7.66]
    pitch_mm: 0.786
    marker_mm: 0.42
    angle: 90
    direction: 1
    pads: [1,2]
    signals: [T11,T12]
  - {ref: J5, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [1.1,2.2], pad1_mm: [5.77,2.53], pitch_mm: 2.2, angle: 0, direction: 1, pads: [1], signals: [SH1]}
  - {ref: J6, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [1.1,2.2], pad1_mm: [14.45,2.53], pitch_mm: 2.2, angle: 0, direction: 1, pads: [1], signals: [SH2]}
  - {ref: J7, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [1.1,2.2], pad1_mm: [5.77,6.76], pitch_mm: 2.2, angle: 0, direction: 1, pads: [1], signals: [SH3]}
  - {ref: J8, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [1.1,2.2], pad1_mm: [14.45,6.76], pitch_mm: 2.2, angle: 0, direction: 1, pads: [1], signals: [SH4]}
  pin_names: {DP: D+, DM: D-}
  pin_descriptions:
    CC2: Configuration channel 2
    SBU1: Sideband use 1
    DP: USB data positive
    DM: USB data negative
    CC1: Configuration channel 1
    SBU2: Sideband use 2
    VBUS: Bus supply, verify voltage
    GND: Ground legend
    T1: Socket solder tail 1
    T2: Socket solder tail 2
    T3: Socket solder tail 3
    T4: Socket solder tail 4
    T5: Socket solder tail 5
    T6: Socket solder tail 6
    T7: Socket solder tail 7
    T8: Socket solder tail 8
    T9: Socket solder tail 9
    T10: Socket solder tail 10
    T11: Socket solder tail 11
    T12: Socket solder tail 12
    SH1: Upper left shell tab
    SH2: Upper right shell tab
    SH3: Lower left shell tab
    SH4: Lower right shell tab
  survey:
  - [Breakout, CC2 to GND across eight holes]
  - [Socket, Twelve exposed solder tails]
  - [Shield, Four rear anchors]
  - [Model, 24 estimated locations only]
study_geometry:
  contact_relief_mm: 0.04
  basis: Drawing markers only. Diameters 0.98, 0.42 and 0.29 mm for legibility. Rear rectangles 1.1 by 2.2 mm approximate the visible solder. Relief 0.04 mm is illustrative.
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
| Loose header · Straight strip of eight | unmatched |
| USB-C socket · Twelve visible tails | unmatched |
| Solder lands · Shell anchors | unmatched |
| Chip resistors · 512 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
