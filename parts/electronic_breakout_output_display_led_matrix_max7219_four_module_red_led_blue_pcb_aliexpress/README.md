<!-- oomp:readme:start -->
# MAX7219 four-module red LED matrix, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

MAX7219 4 in 1-Red option; one long four-tile PCB, with cable and loose header pictured separately.

Approximate tiles. No internal wiring or header reach.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/led_matrix/max7219/four_module/red_led/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009517965382.html)

## Details

[oom.lt/34429a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress) · BIP39 **crowd below marble zoo** · MD5-6 `34429A`

PCB outline · 128 × 32 mm<br>
[Part folder](./) · `electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: led_matrix
taxonomy_6: max7219
taxonomy_7: four_module
taxonomy_8: red_led
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 26
webpage_aliexpress: https://www.aliexpress.com/item/1005009517965382.html
part_number_aliexpress: '1005009517965382'
sources:
  listing: https://www.aliexpress.com/item/1005009517965382.html
title: MAX7219 four-module red LED matrix, blue PCB
description: Four 8-by-8 red LED matrix tiles on a long cascaded display board with five-pin interconnects.
variant: MAX7219 4 in 1-Red option; one long four-tile PCB, with cable and loose header pictured separately.
identity_evidence: Selected MAX7219 4 in 1-Red option shows four matrix tiles on a long blue PCB and separate five-wire
  cable.
listing_review:
  checked: '2026-12-22'
  item: '1005009517965382'
  store: KaiHang Electron Store
  selected_variant: MAX7219 4 in 1-Red
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and expanded
    seller description.
  observations:
  - Gallery shows four 8-by-8 tiles, blue PCB, end connector and a tile removed to expose a driver and sockets.
  - Seller description claims 5 V operation and input and output interfaces for cascading.
  - Seller images show a five-wire cable and loose header; installed state needs confirmation.
  conflicts:
  - Seller description gives 12.8 by 12.8 cm, inconsistent with the long four-tile photograph; dimensions left unset.
  - Generic specification gives supply voltage 1, while the seller description says 5 V; verify on hardware.
open_questions:
- Measure PCB outline, mounting centres, tile height and end connector overhangs.
- Confirm physical input and output connector orientations, pitch, pin order and component markings.
- Verify supply range and which headers are supplied fitted or loose.
study_review:
  checked: '2026-12-27'
  option: MAX7219 4 in 1-Red
  evidence:
  - KaiHang Electron Store, item 1005009517965382. Changed from 1 bit-Red and read back the four-tile option.
  - Gallery 1 mixed comparison, 2 and 8 selected kit, 3 fitted angled pins and loose strip, 4 tiled face, 5 and 6 removed tile, 7 single variant excluded.
  - Panels 1 to 5 repeat the kit, five pins, assembled and removed tile views. Panel 4 resolves the DIN sequence. Earlier gallery numbering differs.
  - Seller specifies 1 in supply field and 5 V in description. Describes left input without orientation. Square dimensions and 64 screw holes are inconsistent with four inline tiles.
  uncertainty: Verify supply, board perimeter, output and intermediate lands, hole count, diameters, post pitch and tile height on the selected board.
previous_study_review:
  checked: '2026-12-23'
  option: 'Color: MAX7219 4 in 1-Red, selected from single-tile default'
  evidence:
  - Gallery 1 shows a corner with a five-pin header, cable and a separate header strip. Gallery 2 shows the four-tile
    front, gallery 3 and 4 show one tile removed exposing a driver and socket rows. Gallery 5 is the distinct single-tile
    option and gallery 6 the selected four-tile kit.
  - Description states input and output cascade interfaces, 5 V operation, and VCC GND DIN CS CLK in a wiring list,
    but does not show reliable physical end-to-end pin order. Generic specification says supply voltage 1.
  - Description claims 12.8 x 12.8 x 1.3 cm, inconsistent with the photographed long board, and mentions 64 fixing
    holes. Angled gallery images do not show the bare perimeter, all mounting bores or both external connector pads
    clearly.
  uncertainty: Measure the selected bare PCB, mounting hole positions, tile and socket heights, both end connector
    centres and overhangs. Obtain clear both-face images identifying the input and output pin order and verify the
    actual supply range.
  investigation: Description images repeat oblique photographs; removing the tile reveals socket rows but the opposite
    end and complete bare-board boundaries remain obscured. No valid scale or pin assignment is provided for the
    selected long board.

recovery_attempts:
- checked: '2026-12-23'
  option: 'MAX7219 4 in 1-Red'
  images: 'Selected four-tile option, gallery 1-6 and expanded product photos.'
  observations: 'Long board has four LED tiles, one removable in gallery, exposing a driver and two socket rows. Five-wire lead and separate header are pictured. Text claims 12.8 x 12.8 x 1.3 cm without relating the dimensions to a tile or long carrier.'
  limits: 'Square 12.8 x 12.8 cm is inconsistent with the elongated four-tile assembly and cannot be assigned to the board or a tile; neither full bare outline nor both end contacts are visible in a calibrated frame. Seller 64 fixing holes statement is not established by the images.'
  needed: 'Measure actual four-tile bare PCB, hole positions, both five-position end rows and tile clearance; supply scaled front and reverse images.'
- checked: '2026-12-27'
  option: MAX7219 4 in 1-Red
  images: Primary receipt 20261227T132348300962Z. All eight gallery entries, selected picture and five expanded description images.
  observations: >-
    Description panel 4 shows CLK CS DIN GND VCC from top to bottom with LED side facing us and
    fitted angled header to the right. Driver appears MAX7219EWG. Two eight-position tile sockets.
    Panel 5 shows 1088AS and two five-pad rows at the exposed tile boundary, plus large outlined
    openings beside the connector and smaller corner dots. Contacts and holes under the other tiles
    are obscured. No full rear view. Do not extend the exposed tile pattern under all four.
  limits: Seller allows up to 2 cm manual error. No reliable plane registration or independent far-end data.
  needed: Full rear with scale and legible output end, including inter-tile holes and solder pads.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005009517965382.html
  option: MAX7219 4 in 1-Red
  question: Can the bare carrier size, end rows and mounting pattern be established?
  sources:
  - url: https://www.robofactory.co.za/display-modules/997-max7219-led-dot-matrix-module-4-in-1-display.html
    status: candidate
    match: Same four photographs including the angled header, jumper lead and tile removed.
    finding: Claims 128 by 32 by 13 mm and sixteen 3 mm mounting holes.
    use: Plausible module size only. Reused views give no new PCB endpoints.
  - url: https://storage.freshwork.dev/pinout-datasheets/elec-527-manual-ingles.pdf
    status: candidate
    match: Four red tiles, five-pin bent header and lead. Pin diagram has DIN at right as seen on panel 4.
    finding: Lists 128 by 32 by 13 mm, 16 holes at 3 mm and a separate 2.54 mm strip. Diagram places DOUT opposite DIN.
    use: Compare labels only. The extracted diagram cannot establish hidden land positions.
  - url: https://keszoox.com/products/max7219-4-in-1-dot-matrix-display-module-with-5-pin-interface-for-arduino-microcontroller-projects
    status: candidate
    match: Mixed one and four tile product photos in multiple colours. Rear views show single modules.
    finding: About 128 by 32 mm for four panels.
    use: No transfer from separate single tile artwork.
  - url: https://www.handsontec.com/dataspecs/module/MAX7219-4-In-1.pdf
    status: conflict
    match: Four modules, same chip family but unverified carrier.
    finding: 128 by 33 by 15 mm assembly and M3 mounting.
    use: Different envelope. No bare dimensions.
  - url: https://opengizmo.dev/blog/max7219-fc16-esp32-wiring-orientation
    status: conflict
    match: Author measured an FC-16 type with straight headers at both ends.
    finding: PCB reported as 132 by 32 mm.
    use: Different header fit and conflicting length. Do not average.
  - url: https://pcbkit.io/parts/max7219_32x8
    status: candidate
    match: FC-16 four-tile model, but the cited source is a single tile.
    finding: 128 by 32 mm model with sixteen 3.2 mm holes.
    use: No measured match to selected carrier. Reject inferred repetition.
  next_check: >-
    Obtain a calibrated underside of the selected board. Check full perimeter, exposed intermediate
    connections, end centres and bores against description panel 4 with the DIN end on the right.
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005009517965382.html
  option: MAX7219 4 in 1-Red
  question: Can a complete four-tile rear be matched to the exposed input tile and adjacent bore pair?
  sources:
  - url: https://createlabz.store/products/40-008
    status: matched
    match: >-
      Four tiles, angled five-pin input, loose strip and lead. Removed tile
      shows same dot beside arrow, two outlined sockets, U1, R1/C1 at
      upper right, diagonal traces by pin 5, four large outlined holes
      and paired five-position rows. See the separate projection check.
    finding: >-
      Dimension illustration gives assembly 128 by 32 by 13 mm.
      Near-normal rear with MH at input shows sixteen bores, both ends
      and all six intermediate rows. Some joins appear filled, others
      open. Scale agrees with observed contact and socket spans.
    use: Provisional mechanical centres and marking order only. Check actual board revision, especially the far end.
  - url: https://diyables.io/products/dot-matrix-display-fc16-4-in-1-32x4-led
    status: candidate
    match: Similar blue board, sixteen openings, five terminals at both ends and three pairs of link rows.
    finding: >-
      Rear illustration 1154 square cropped by 140 px from top. Corners
      [167,18] [1118,301] [1017,559] [1,172] give end spans 10.36
      and 10.35 mm on 128 by 32. Small marks alone cannot identify the board.
    use: Independent layout comparison only. No coordinates imported.
  next_check: Verify bare size, every bore, end header clearance, all intermediate lands and any solder bridges on a sample.
breakout_pcb_width: 128
breakout_pcb_height: 32
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3
mounting_holes:
  - [-61.28,10.23]
  - [-61.24,-10.08]
  - [-35.26,10.24]
  - [-35.09,-10.05]
  - [-29.26,10.24]
  - [-29.09,-10.04]
  - [-3.14,10.25]
  - [-3.02,-10.01]
  - [3.03,10.07]
  - [3.14,-10.18]
  - [29.25,10.08]
  - [29.14,-10.15]
  - [35.05,10.08]
  - [35.10,-10.15]
  - [61.02,10.09]
  - [61.03,-10.12]
coordinate_system: LED face up with input left. Millimetres right and down from upper left. Bores right and up from centre.
geometry_evidence:
  rear: https://createlabz.store/cdn/shop/products/71Bd8AXgXLS._SL1500_1600x.jpg?v=1631005475
  comparison_front: https://createlabz.store/cdn/shop/products/71FoqISFFhS._SL1500_1600x.jpg?v=1631005475
  scale: >-
    Assume assembly L and W approximate bare PCB. Use 128 by 32 rather
    than square seller claim. Rear spans about 10.2 mm across four
    intervals, socket extremes [605,495] [706,495] about 17.8 across
    seven. Compare 10.16 and 17.78 at candidate pitch. Round bores
    about 17 to 18 pixels across for roughly 3 to 3.2 mm. Use 3 mm
    from earlier comparison. Treat small white dots as artwork pending
    verification. Assume square corners and 1.6 mm. Unknown material,
    drill finish, revision tolerances and individual socket overhang.
  primary_check: >-
    Use primary panel 5 at 1024 square. Crop at [428,450] and enlarge
    twice. LED side with input right. Input tile bore centres [380,188]
    [674,325] [506,504] [206,352]. Register to full rear [582,484]
    [730,484] [729,371] [582,371] using the 128 by 32 projection with
    Y reversed for this comparison. Adjacent bores [315,161] [141,319]
    map to [93.21,6.25] [93.29,26.24]. Rear observations [548,484]
    and [548,371] give [93.09,5.96] [93.26,26.24]. Both within 0.32
    mm. Allow 0.65 mm for about three enlarged pixels on primary and
    two on rear. Input edge corners [746,288] [486,575] resolve to
    [127.45,-0.02] [127.85,32.03]. Independent paired row endpoints
    near [320,211] [233,303] [290,200] [206,287] within about 1 mm.
    Do not use raised header tips. For the actual model rotate primary
    180 degrees and reflect rear X once. The check_mm is the second
    adjacent bore in rear image coordinates.
  contacts: >-
    Read all eight columns independently. Centre each group from solder
    sites with nominal 2.54 mm spacing within each column only. Inter-tile
    marks at J2, J3 and J4 appear filled. J5 to J7 look open.
    They may be bridged. Preserve them separately. Do not
    infer continuity. Tile sockets are internal assembly interfaces.
  clearance: >-
    Illustrative tiles centred over four socket banks. Leave end access
    for the lead. Check tile lift, input edge margin, socket height and
    access to the mounting holes beneath removable displays.
photo_metrology:
  views:
  - image: CreateLabz 71Bd8AXgXLS zoom 850 square rear. MH at upper right.
    option: MAX7219 4 in 1-Red
    face: rear
    error_px: 2
    source: Matched carrier comparison. Reflect X to LED side with DIN at left. Check adjacent bore from primary panel 5.
    plane:
      px: [[18,339],[744,339],[746,517],[18,518]]
      mm: [[0,0],[128,0],[128,32],[0,32]]
      check_px: [548,371]
      check_mm: [93.29,5.76]
      max_error_mm: 0.65
    bounds_px: [[18,339],[744,339],[746,517],[18,518]]
    points_px:
      H1: [729,371]
      H2: [730,484]
      H3: [582,371]
      H4: [582,484]
      H5: [548,371]
      H6: [548,484]
      H7: [400,371]
      H8: [400,484]
      H9: [365,372]
      H10: [365,485]
      H11: [216,372]
      H12: [217,485]
      H13: [183,372]
      H14: [183,485]
      H15: [35,372]
      H16: [35,485]
      J1.1: [739,397]
      J1.2: [739,412]
      J1.3: [739,426]
      J1.4: [739,440]
      J1.5: [739,454]
      J2.1: [573,398]
      J2.2: [573,412]
      J2.3: [573,426]
      J2.4: [573,441]
      J2.5: [573,455]
      J3.1: [556,398]
      J3.2: [556,412]
      J3.3: [556,426]
      J3.4: [556,441]
      J3.5: [556,455]
      J4.1: [391,398]
      J4.2: [391,412]
      J4.3: [391,426]
      J4.4: [391,441]
      J4.5: [391,455]
      J5.1: [373,398]
      J5.2: [373,413]
      J5.3: [373,427]
      J5.4: [373,441]
      J5.5: [373,455]
      J6.1: [209,398]
      J6.2: [209,413]
      J6.3: [209,427]
      J6.4: [209,441]
      J6.5: [209,455]
      J7.1: [192,399]
      J7.2: [192,413]
      J7.3: [192,427]
      J7.4: [192,441]
      J7.5: [192,456]
      J8.1: [26,399]
      J8.2: [26,413]
      J8.3: [26,427]
      J8.4: [26,442]
      J8.5: [26,456]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4,J1.5]}
      J2: {axis: y, points: [J2.1,J2.2,J2.3,J2.4,J2.5]}
      J3: {axis: y, points: [J3.1,J3.2,J3.3,J3.4,J3.5]}
      J4: {axis: y, points: [J4.1,J4.2,J4.3,J4.4,J4.5]}
      J5: {axis: y, points: [J5.1,J5.2,J5.3,J5.4,J5.5]}
      J6: {axis: y, points: [J6.1,J6.2,J6.3,J6.4,J6.5]}
      J7: {axis: y, points: [J7.1,J7.2,J7.3,J7.4,J7.5]}
      J8: {axis: y, points: [J8.1,J8.2,J8.3,J8.4,J8.5]}
electronics:
  function: Four cascaded LED driver sections for a red matrix.
  placement_assumption: LED side with input on left. Output on right.
  matching_notes: Five-position strips on 2.54 mm pitch are candidates only. No specific terminal fit assigned.
  unknowns: Check continuity across joins, driver suffix, supply, loading and fitted headers.
components:
- {item: Input header, quantity: 1, status: unmatched, marking: Bent five-pin}
- {item: Output row, quantity: 1, status: unmatched, marking: Check loose header}
- {item: Cascade rows, quantity: 6, status: unmatched, marking: Paired five-site groups}
- {item: LED tiles, quantity: 4, status: unmatched, marking: 1088AS pictured}
- {item: Driver ICs, quantity: 4, status: unmatched, marking: MAX7219 family}
- {item: Tile sockets, quantity: 8, status: unmatched, marking: Check individual fit}
- {item: Other devices, status: unmatched, marking: Passives and loose lead}
interface:
  kind: mixed
  mask: Blue
  guide_layout: indexed_rows
  single_table: true
  orientation: LED side. Input at left. Read each column downward.
  numbering: Left to right by column and top to bottom in each column.
  row_order: Input then three pairs of link rows then output.
  placement: Rear reflected once. Adjacent labels do not prove continuity.
  mounting_note: Verify all sixteen openings and access beneath tiles.
  land_location_note: Positions only. Some joins may be filled.
  model_note: Approximate tiles. No internal wiring or header reach.
  pinout_note: Intermediate marks may be bridged. Confirm all pins on the actual carrier.
  pin_names:
    R1_VCC: VCC
    R1_GND: GND
    R1_DIN: DIN
    R1_CS: CS
    R1_CLK: CLK
    R2_VCC: VCC
    R2_GND: GND
    R2_DOUT: DOUT
    R2_CS: CS
    R2_CLK: CLK
    R3_VCC: VCC
    R3_GND: GND
    R3_DIN: DIN
    R3_CS: CS
    R3_CLK: CLK
    R4_VCC: VCC
    R4_GND: GND
    R4_DOUT: DOUT
    R4_CS: CS
    R4_CLK: CLK
    R5_VCC: VCC
    R5_GND: GND
    R5_DIN: DIN
    R5_CS: CS
    R5_CLK: CLK
    R6_VCC: VCC
    R6_GND: GND
    R6_DOUT: DOUT
    R6_CS: CS
    R6_CLK: CLK
    R7_VCC: VCC
    R7_GND: GND
    R7_DIN: DIN
    R7_CS: CS
    R7_CLK: CLK
    R8_VCC: VCC
    R8_GND: GND
    R8_DOUT: DOUT
    R8_CS: CS
    R8_CLK: CLK
  pin_descriptions:
    R1_VCC: Supply position at input.
    R1_GND: Return position at input.
    R1_DIN: Serial input at input.
    R1_CS: Select position at input.
    R1_CLK: Clock position at input.
    R2_VCC: Supply position at join 1.
    R2_GND: Return position at join 1.
    R2_DOUT: Serial output at join 1.
    R2_CS: Select position at join 1.
    R2_CLK: Clock position at join 1.
    R3_VCC: Supply position at join 1.
    R3_GND: Return position at join 1.
    R3_DIN: Serial input at join 1.
    R3_CS: Select position at join 1.
    R3_CLK: Clock position at join 1.
    R4_VCC: Supply position at join 2.
    R4_GND: Return position at join 2.
    R4_DOUT: Serial output at join 2.
    R4_CS: Select position at join 2.
    R4_CLK: Clock position at join 2.
    R5_VCC: Supply position at join 2.
    R5_GND: Return position at join 2.
    R5_DIN: Serial input at join 2.
    R5_CS: Select position at join 2.
    R5_CLK: Clock position at join 2.
    R6_VCC: Supply position at join 3.
    R6_GND: Return position at join 3.
    R6_DOUT: Serial output at join 3.
    R6_CS: Select position at join 3.
    R6_CLK: Clock position at join 3.
    R7_VCC: Supply position at join 3.
    R7_GND: Return position at join 3.
    R7_DIN: Serial input at join 3.
    R7_CS: Select position at join 3.
    R7_CLK: Clock position at join 3.
    R8_VCC: Supply position at output.
    R8_GND: Return position at output.
    R8_DOUT: Serial output at output.
    R8_CS: Select position at output.
    R8_CLK: Clock position at output.
  survey:
  - [Input, Fitted strip at left.]
  - [Output, Check loose strip.]
  - [Joins, Verify solder bridges.]
  - [Bores, Check beneath tiles.]
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_5, inventory_item: Input header, location_only: true, face: rear, location_basis: Rear joint column 1 from right., pad1_mm: [1.06,10.52], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R1_VCC,R1_GND,R1_DIN,R1_CS,R1_CLK], label_edge: left}
  - {ref: J2, family: contact_row, id: study_contact_row_5, inventory_item: Cascade rows, location_only: true, face: rear, location_basis: Rear joint column 2 from right., pad1_mm: [30.41,10.62], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R2_VCC,R2_GND,R2_DOUT,R2_CS,R2_CLK], label_edge: left}
  - {ref: J3, family: contact_row, id: study_contact_row_5, inventory_item: Cascade rows, location_only: true, face: rear, location_basis: Rear joint column 3 from right., pad1_mm: [33.42,10.62], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R3_VCC,R3_GND,R3_DIN,R3_CS,R3_CLK], label_edge: left}
  - {ref: J4, family: contact_row, id: study_contact_row_5, inventory_item: Cascade rows, location_only: true, face: rear, location_basis: Rear joint column 4 from right., pad1_mm: [62.51,10.62], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R4_VCC,R4_GND,R4_DOUT,R4_CS,R4_CLK], label_edge: left}
  - {ref: J5, family: contact_row, id: study_contact_row_5, inventory_item: Cascade rows, location_only: true, face: rear, location_basis: Rear joint column 5 from right., pad1_mm: [65.68,10.74], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R5_VCC,R5_GND,R5_DIN,R5_CS,R5_CLK], label_edge: right}
  - {ref: J6, family: contact_row, id: study_contact_row_5, inventory_item: Cascade rows, location_only: true, face: rear, location_basis: Rear joint column 6 from right., pad1_mm: [94.51,10.8], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R6_VCC,R6_GND,R6_DOUT,R6_CS,R6_CLK], label_edge: right}
  - {ref: J7, family: contact_row, id: study_contact_row_5, inventory_item: Cascade rows, location_only: true, face: rear, location_basis: Rear joint column 7 from right., pad1_mm: [97.49,10.8], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R7_VCC,R7_GND,R7_DIN,R7_CS,R7_CLK], label_edge: right}
  - {ref: J8, family: contact_row, id: study_contact_row_5, inventory_item: Output row, location_only: true, face: rear, location_basis: Rear joint column 8 from right., pad1_mm: [126.6,10.76], pitch_mm: 2.54, marker_mm: 1.1, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [R8_VCC,R8_GND,R8_DOUT,R8_CS,R8_CLK], label_edge: right}
study_geometry:
  basis: Four nominal tile envelopes. Assumed height split and socket clearance. Illustrative marker relief. Lens diameters and pitch estimated from eight dots across each tile.
  contact_relief_mm: 0.04
  matrix_windows:
  - {bodies: [Tile1, Tile2, Tile3, Tile4], rows: 8, columns: 8, colour: ivory, pitch_mm: 3.95, diameter_mm: 3.1, relief_mm: 0.08}
  boxes:
  - [Tile1, charcoal, 16, 16, 3, 31.7, 31.7, 8]
  - [Tile2, charcoal, 48, 16, 3, 31.7, 31.7, 8]
  - [Tile3, charcoal, 80, 16, 3, 31.7, 31.7, 8]
  - [Tile4, charcoal, 112, 16, 3, 31.7, 31.7, 8]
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
| Input header · Bent five-pin | unmatched |
| Output row · Check loose header | unmatched |
| Cascade rows · Paired five-site groups | unmatched |
| LED tiles · 1088AS pictured | unmatched |
| Driver ICs · MAX7219 family | unmatched |
| Tile sockets · Check individual fit | unmatched |
| Other devices · Passives and loose lead | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
