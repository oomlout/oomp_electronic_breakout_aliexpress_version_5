<!-- oomp:readme:start -->
# PCF8574 I2C character LCD backpack

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS 1602 and 2004 LCD backpack

Drawing positions and estimated envelopes only. No copper, contact drills or wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/display_adapter/i2c/pcf8574/lcd_backpack/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006087330824.html)

## Details

[oom.lt/f24d65](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress) · BIP39 **venture hen hire fossil** · MD5-6 `F24D65`

PCB outline · 42 × 19 mm<br>
[Part folder](./) · `electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: display_adapter
taxonomy_5: i2c
taxonomy_6: pcf8574
taxonomy_7: lcd_backpack
taxonomy_8: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 97
webpage_aliexpress: https://www.aliexpress.com/item/1005006087330824.html
part_number_aliexpress: '1005006087330824'
sources:
  listing: https://www.aliexpress.com/item/1005006087330824.html
title: PCF8574 I2C character LCD backpack
description: Black character LCD adapter with long display solder row, contrast trimmer
  and four-pin header.
variant: 1PCS 1602 and 2004 LCD backpack
identity_evidence: Seller title identifies PCF8574 LCD adapter and pictures the black
  backpack layout.
listing_review:
  checked: '2026-12-22'
  item: '1005006087330824'
  store: Shenzhen BaoXin Electronic Store Store
  selected_variant: 1PCS
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Black narrow PCB has long LCD solder row, blue contrast trimmer, jumper and four-pin
    header.
  - Existing blue PCF8574 GPIO expander is a different board layout.
  conflicts:
  - Seller title also says SPI; confirm actual supported interface and chip marking.
open_questions:
- Verify PCB dimensions, LCD row pitch and signal mapping, header orientation and
  trimmer position.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1PCS
    images: 'Exact configured listing selected black backpack front and reverse photographs.'
    observations: 'A long fitted LCD row runs along one edge, a four-pin host header projects at the end and a separate two-pin jumper is pictured fitted. Back view shows the long header body; front shows contrast trimmer and PCF8574 package.'
    limits: 'No PCB dimensions or explicitly documented pitch calibrate both rows. Contact-to-signal mapping and address/jumper wiring cannot be transferred from a different PCF8574 board.'
    needed: 'Measured PCB and both row centres, physical signal map, jumper positions and confirmed fitted controller.'
study_review:
  checked: '2026-12-27'
  option: 1PCS
  evidence: >-
    Shenzhen BaoXin Electronic Store Store, item 1005006087330824.
    Selected Color 1PCS and read back. Gallery 1 is the selected front,
    repeated by expanded Description 2. Gallery 2 matches panel 3 rear.
    Gallery 3 repeats panel 4 with bare dimensions. Gallery 4 and panel
    5 show an LCD and a separate red board, no readable backpack.
    Panel 1 is another angle on the black MH board. PCF8574T, 3362
    and P103 visible. Three 102 resistors, 472 markings, R10, 8050,
    C1, POWER + and LED visible across the front views. Panel 4 shows
    T1 near the transistor. Do not assume identical passive populations.
    Sixteen solder joints along lower edge with header fitted on rear.
    No complete display legend. Host at left, silk J1, SCL, SDA, partial
    VC and GND across panels 1, 2 and 4. Right angled pair near LED
    with a fitted shunt. No mounting holes seen. A2, A1 and A0 appear
    open. No manual seen. Specifications say Voltage Regulator, supply
    2.5-6V and dissipation 5v. These fields and title SPI are suspect.
  uncertainty: >-
    Verify supply, address, display order, jumper function, actual pitches,
    trim range, fitted parts and all electrical connections on a sample.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006087330824.html
  option: 1PCS
  question: Which spans can check the dimensions in Description 4?
  sources:
  - url: https://www.gotronic.fr/art-backpack-i2c-pour-lcd-me033-37949.htm
    status: candidate
    match: >-
      ME033 PCF8574T with sixteen straight LCD pins, four bent host pins,
      trimmer and opposite link. Extra I2C positions, 111330 and round
      address pads differ. Reverse also has additional markings.
    finding: Specifies 42 by 19 by 14 mm and 2.54 mm for both strips.
    use: Compare the two spans only. No transfer of layout, height or wiring.
  - url: https://core-electronics.com.au/i2c-lcd-backpack-for-1602-to-2004-lcds.html
    status: conflict
    match: >-
      Similar black carrier with sixteen joints, host, blue trim and
      opposite link. Square address pads and different silkscreen.
    finding: Seller reports 40 by 18 mm. Different from primary arrows.
    use: Reject dimensions and pin assignments for this study.
  next_check: Measure the MH laminate and all three connector spans before making a socket or cutting a holder.
breakout_pcb_width: 42
breakout_pcb_height: 19
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, LCD row at bottom and host left. Millimetres right and down from upper left. Reflect rear X once.
geometry_evidence:
  scale: >-
    Correction to previous attempt. Panel 4 arrows 42 mm (1.65 in)
    parallel to LCD row and 19 mm (0.75 in) across the ends. Offset
    arrows follow the board edges, excluding the host and shunt.
    Estimate a rectangular laminate with square corners. Front readings
    allow 5 px at obscured solder bases and edges, roughly 0.4 mm per
    end plus 0.2 mm for rounding over a long span. Limit 1.0 mm.
    Panels 1 and 4 each give 38.88 against 38.10 mm for fifteen
    nominal intervals. Both exceed nominal by 2 percent. Keep the
    seller outline and pictured spacings as estimates. A nominal
    display connector cannot establish the exact scale. Assume 1.6 mm
    laminate. Material and tolerances unknown.
  contacts: >-
    Panel 4 LCD gaps about 2.47 to 2.64, cross spread 0.23 mm.
    Show 2.592 mm average on a straight line at Y 17.52.
    Panel 1 end positions differ by up to 0.44 mm. J1 follows the printed
    host reference. J2 and J3 are local names. Power and display nets
    unknown. L1 at host end is local numbering only.
  rear: >-
    Panel 3 uses three visible corners and via near T1 in panel 4.
    Allow 4 px on rear and 5 on front, 0.8 mm combined for shared
    holes. Check two vias next to display, one near POWER and one
    near MH. Held-out differences 0.05 to 0.29 mm. Host and link
    spans 7.92 and 2.66 versus nominal 7.62 and 2.54 mm. Link just
    beyond control polygon but between the two end-edge segments.
    Reading estimates 2.60 front and 3.60 rear include accumulated
    residuals, larger than the margins and some gaps. Do not drill
    or assume a standard grid. Verify with calipers and continuity.
  address_links:
    basis: Panel 1 open-looking configuration pairs, estimated pad centres in mm. Confirm fitted state and address logic.
    A2: [[6.64,2.02],[6.63,3.56]]
    A1: [[9.11,1.94],[8.97,3.54]]
    A0: [[11.55,2.07],[11.57,3.49]]
  clearance: >-
    Rear trim triangle under blue adjuster. Keep screwdriver access
    clear. Reserve space below for display pins, left for host socket
    and right for fitted shunt. Check standoff and shunt removal travel.
photo_metrology:
  views:
  - image: Description 1 at 1000 square
    face: front
    option: 1PCS
    source: Same MH front from opposite end. Independent view of LCD ends and address bridge pairs.
    error_px: 5
    plane:
      px: [[51,582],[688,127],[965,329],[332,811]]
      mm: [[0,0],[42,0],[42,19],[0,19]]
      check_span_px: [[333,779],[918,333]]
      check_span_mm: 38.1
      max_error_mm: 1.0
    bounds_px: [[51,582],[688,127],[965,329],[332,811]]
    points_px:
      J2.1: [333,779]
      J2.16: [918,333]
      A2a: [187,529]
      A2b: [209,547]
      A1a: [225,500]
      A1b: [246,520]
      A0a: [265,474]
      A0b: [286,490]
  - image: Description 4 at 1000 square
    face: front
    option: 1PCS
    source: Seller 42 by 19 mm, compare to sixteen display positions at ME033 spacing. Read solder bases.
    error_px: 5
    plane:
      px: [[246,176],[873,466],[714,687],[70,377]]
      mm: [[0,0],[42,0],[42,19],[0,19]]
      check_span_px: [[109,371],[702,659]]
      check_span_mm: 38.1
      max_error_mm: 1.0
    bounds_px: [[246,176],[873,466],[714,687],[70,377]]
    points_px:
      J2.1: [109,371]
      J2.2: [147,390]
      J2.3: [184,407]
      J2.4: [223,426]
      J2.5: [261,445]
      J2.6: [300,464]
      J2.7: [338,482]
      J2.8: [378,501]
      J2.9: [417,521]
      J2.10: [457,540]
      J2.11: [497,560]
      J2.12: [538,579]
      J2.13: [578,599]
      J2.14: [619,619]
      J2.15: [660,639]
      J2.16: [702,659]
      TR: [873,466]
      TL: [246,176]
      BL: [70,377]
      LinkVia: [712,588]
      LCDvia1: [556,555]
      LCDvia2: [581,552]
      PowerVia: [835,468]
      AddrVia: [425,286]
      IC: [465,408]
      Light: [748,507]
      Q: [683,548]
    rows:
      J2: {axis: x, points: [J2.1,J2.2,J2.3,J2.4,J2.5,J2.6,J2.7,J2.8,J2.9,J2.10,J2.11,J2.12,J2.13,J2.14,J2.15,J2.16]}
  - image: Description 3 at 1000 square
    face: rear
    option: 1PCS
    source: Keep bare long edge up and reflect X once. Three exposed corners and via between link and transistor. Check four other vias.
    error_px: 4
    registration:
      front: Description 4 at 1000 square
      controls: [TR,TL,BL,LinkVia]
      checks: [LCDvia1,LCDvia2,PowerVia,AddrVia]
      max_error_mm: 0.8
    points_px:
      TR: [976,374]
      TL: [326,807]
      BL: [58,564]
      LinkVia: [744,262]
      LCDvia1: [584,311]
      LCDvia2: [613,312]
      PowerVia: [934,374]
      AddrVia: [524,633]
      J1.1: [275,716]
      J1.2: [238,681]
      J1.3: [201,648]
      J1.4: [164,615]
      J3.1: [823,284]
      J3.2: [784,256]
      Trim1: [294,538]
      Trim2: [288,598]
      Trim3: [372,543]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3,J1.4]}
      J3: {axis: y, points: [J3.1,J3.2]}
electronics:
  function: Advertised serial adapter for 1602 and 2004 displays. Verify exact IC and protocol.
  placement_assumption: Display posts underneath, side host and removable link on top.
  matching_notes: >-
    OOMP standard straight sixteen and long-pin right-angle four and two
    have matching counts, 2.54 mm grids, symbols and models. Straight
    host and bent LCD would conflict. Lengths, spacing and attachment
    unverified. No local 8574 search hit. Retain position markers.
  unknowns: Address links, display data order, pull-ups, supply range, shunt circuit and trim wiring.
components:
- {item: LCD strip, quantity: 1, marking: Sixteen pins underneath, status: unmatched}
- {item: Host strip, quantity: 1, marking: J1 bent, status: unmatched}
- {item: Link and shunt, quantity: 1, marking: LED, status: unmatched}
- {item: LCD candidate, marking: Check length, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_16_pin}
- {item: Host candidate, marking: Check bend, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin}
- {item: Link candidate, marking: Check pitch, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_2_pin}
- {item: Expander, quantity: 1, marking: PCF8574T, status: unmatched}
- {item: Trimmer, quantity: 1, marking: P103, status: unmatched}
- {item: Transistor, quantity: 1, marking: 8050 nearby, status: unmatched}
- {item: Passives and LED, marking: 102 / 472 / POWER, status: unmatched}
- {item: Address links, quantity: 3, marking: A2 A1 A0, status: unmatched}
interface:
  kind: mixed
  mask: Black
  orientation: Chip up, host left, LCD along bottom.
  numbering: Host down, LCD left to right, then link down.
  row_order: Four host pins then L1 to L16 and two link posts.
  placement: Display tails below board. Host and shunt on top.
  mounting_note: No mounting holes seen. Check display clearance.
  model_note: Drawing positions and estimated envelopes only. No copper, contact drills or wiring.
  pinout_note: Local numbers only. Verify display order. Check all nets before use.
  survey:
  - [LCD, Sixteen pins below.]
  - [Host, Left edge marked J1.]
  - [Link, Shunt near LED.]
  - [Check, Verify address pads.]
  pin_descriptions:
    L1: LCD by host. Net unknown.
    L2: LCD position 2. Net unknown.
    L3: LCD position 3. Net unknown.
    L4: LCD position 4. Net unknown.
    L5: LCD position 5. Net unknown.
    L6: LCD position 6. Net unknown.
    L7: LCD position 7. Net unknown.
    L8: LCD position 8. Net unknown.
    L9: LCD position 9. Net unknown.
    L10: LCD position 10. Net unknown.
    L11: LCD position 11. Net unknown.
    L12: LCD position 12. Net unknown.
    L13: LCD position 13. Net unknown.
    L14: LCD position 14. Net unknown.
    L15: LCD position 15. Net unknown.
    L16: LCD by link. Net unknown.
    SCL: Clock marking. Verify.
    SDA: Data marking. Verify.
    H3: Partial VC. Check supply.
    GND: Return mark. Verify.
    LK1: Upper shunt post.
    LK2: Lower post near LED.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Host strip, location_only: true, face: rear, location_basis: Panel 3 host joints. Printed J1., pad1_mm: [1.74,5.51], pitch_mm: 2.64, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2,3,4], signals: [SCL,SDA,H3,GND], label_edge: left}
  - {ref: J2, family: contact_row, id: study_contact_row_16, inventory_item: LCD strip, location_only: true, face: front, location_basis: Panel 4 solder bases. Check span., pad1_mm: [1.62,17.52], pitch_mm: 2.592, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16], signals: [L1,L2,L3,L4,L5,L6,L7,L8,L9,L10,L11,L12,L13,L14,L15,L16], label_edge: bottom}
  - {ref: J3, family: contact_row, id: study_contact_row_2, inventory_item: Link and shunt, location_only: true, face: rear, location_basis: Panel 3 link joints. Check shunt., pad1_mm: [40.46,9.25], pitch_mm: 2.66, marker_mm: 1.2, angle: 0, direction: 1, pads: [1,2], signals: [LK1,LK2], label_edge: right}
study_geometry:
  basis: >-
    Estimated clearance only. Assume 2.5 mm housings, 6 mm exposed
    display pins, 7 mm host projection, 9 mm shunt and 5 mm trimmer
    plus adjuster. Side pins simplified. Include major packages, omit
    small passives, solder, configuration bridges and attached LCD.
  contact_relief_mm: 0.05
  boxes:
  - [Display, charcoal, 21.06, 17.52, -4.1, 41.38, 2.5, 2.5]
  - [Post1, silver, 1.62, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post2, silver, 4.212, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post3, silver, 6.804, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post4, silver, 9.396, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post5, silver, 11.988, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post6, silver, 14.58, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post7, silver, 17.172, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post8, silver, 19.764, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post9, silver, 22.356, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post10, silver, 24.948, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post11, silver, 27.54, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post12, silver, 30.132, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post13, silver, 32.724, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post14, silver, 35.316, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post15, silver, 37.908, 17.52, -10.1, 0.64, 0.64, 6]
  - [Post16, silver, 40.5, 17.52, -10.1, 0.64, 0.64, 6]
  - [Host, charcoal, 1.74, 9.47, 0, 2.5, 10.42, 2.5]
  - [Host1, silver, -3.255, 5.51, 1.1, 7.49, 0.64, 0.64]
  - [Host2, silver, -3.255, 8.15, 1.1, 7.49, 0.64, 0.64]
  - [Host3, silver, -3.255, 10.79, 1.1, 7.49, 0.64, 0.64]
  - [Host4, silver, -3.255, 13.43, 1.1, 7.49, 0.64, 0.64]
  - [Link, charcoal, 40.46, 10.58, 0, 2.5, 5.16, 2.5]
  - [Shunt, graphite, 46.21, 10.58, 0.3, 9, 5.16, 2.5]
  - [Trim, blue, 9.4, 10.5, 0, 7, 7, 5]
  - [Expander, charcoal, 20.21, 8.8, 0, 10.2, 7.5, 2.5]
  - [Indicator, ivory, 37.43, 6.57, 0, 1.6, 3.2, 1.1]
  - [Transistor, charcoal, 35.78, 11.2, 0, 3, 1.6, 1.2]
  cylinders:
  - [Adjuster, silver, 9.4, 10.5, 5, 1.6, 0.3]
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
| LCD strip · Sixteen pins underneath | unmatched |
| Host strip · J1 bent | unmatched |
| Link and shunt · LED | unmatched |
| [LCD candidate · Check length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Candidate — unverified |
| [Host candidate · Check bend](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin) | Candidate — unverified |
| [Link candidate · Check pitch](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_2_pin) | Candidate — unverified |
| Expander · PCF8574T | unmatched |
| Trimmer · P103 | unmatched |
| Transistor · 8050 nearby | unmatched |
| Passives and LED · 102 / 472 / POWER | unmatched |
| Address links · A2 A1 A0 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
