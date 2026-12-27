<!-- oomp:readme:start -->
# NEO-6M GPS receiver carrier with ceramic antenna

AI-generated CAD images and instructions. Errors possible.

## Summary

GY-NEO6MV2

Approximate bodies. Loose strip and patch omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/gps_receiver/neo_6m/gy_neo6mv2/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013551770988.html)

## Details

[oom.lt/76eeb6](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress) · BIP39 **ivory interest retire general** · MD5-6 `76EEB6`

PCB outline · 25 × 35 mm<br>
[Part folder](./) · `electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml

study_review:
  checked: '2026-12-27'
  option: GY-NEO6MV2
  evidence:
  - GUXINWAY Store 1005013551770988. Selected GY-NEO6MV2. Gallery 1 repeated in 7 shows a separate ceramic patch, lead, loose straight strip and four open contacts.
  - Gallery 2 and 4 show the rear with four exposed rectangles. Gallery 3 has GY-NEO6MV2, apparent NEO-6M-0-001, VCC RX TX GND left to right. Gallery 5 and 6 show the assembly from other angles.
  - Description panels 1 to 6 repeat gallery. Panel 7 store message. Seller calls it GY-GPS6MV2 and gives 25 by 35 mm, 3 mm mounting aperture, separate 25 mm square antenna, EEPROM, battery, LED, 9600 baud and 3 to 5 V. Generic Logic ICs fields. No manual seen.
  uncertainty: Confirm shield, connector type, power and serial levels, opening diameters, thin edges, fifth opening purpose and rear patch construction.
breakout_pcb_width: 25
breakout_pcb_height: 35
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: [[0,0],[25,0],[25,35],[0,35]]
  cutouts:
  - {center: [10.77,32.30], diameter: 4.25}
mounting_holes: [[-10.13,15.33],[10.30,15.37],[-10.23,-15.40],[10.28,-15.25]]
hole_diameter_mm: 3.5
coordinate_system: Header up on front. Millimetres right and down from upper left. Bores right and up from centre.
geometry_evidence:
  front_reference:
    image: Gallery 3 front 800 square. Hold out fifth opening.
    corners_px: [[110,305],[398,112],[705,492],[414,699]]
    corners_mm: [[0,0],[25,0],[25,35],[0,35]]
    via_px: [515,578]
    via_mm: [10.68,32.24]
    error_px: 3
  scale: >-
    Selected carrier dimensions in description. Gallery 3 and 4 match
    on corner layout, fifth hole and square VCC pad. Reflect rear X once.
    Allow 0.5 mm cross-face residual for two 3 px readings at about
    0.075 mm per pixel. Recheck with --via-reflection x. Assume 1.6 mm
    thickness and square corners. Unknown material and tolerances.
  check: >-
    Gallery 3 VCC to GND at [221,249] [250,230] [279,211] [309,191]
    span 7.59 mm. Rear span 7.50 versus 7.62 on candidate strip.
    Front bore centres [154,309] [391,151] [420,655] [660,485].
    All nine common features within 0.17 mm. Use rear centres.
  holes: >-
    Rear inner widths imply 3.41 to 3.52 mm for four corners, fifth
    opening 4.25 mm. Front widths x126 to 181 at y309, 365 to 417 at
    151, 392 to 449 at 655 and 633 to 688 at 485 suggest 3.67 to
    3.85 mm including uncertain rims. Fifth x483 to 547 at 578 gives
    4.35 mm. Model rear estimates. Neither seller 3 mm claim nor old
    item 2 mm used. Minimum web about 0.35 mm. Check before mounting.
  contacts: >-
    Four unpopulated contacts. Represent four rear rectangles as
    unidentified patches, no continuity assumed. Upper left rear
    patch in front coordinates from pixels [539,368] [611,318]
    [644,359] [565,411], roughly 3.8 by 6.9 mm. Other patches similar.
  clearance: >-
    Front shield near [412,400], antenna connector [607,513], cell
    [196,370] and eight-lead device [304,508]. Approximate envelopes.
    Verify height and allow cable and external patch clearance.
photo_metrology:
  views:
  - image: Gallery 4 rear at 800 square
    option: GY-NEO6MV2
    source: Seller carrier dimensions and gallery 3 fifth opening check. Mirror X.
    face: rear
    error_px: 3
    plane:
      px: [[507,131],[712,382],[327,652],[124,388]]
      mm: [[0,0],[25,0],[25,35],[0,35]]
      check_px: [269,516]
      check_mm: [14.32,32.24]
      max_error_mm: 0.5
    bounds_px: [[124,388],[507,131],[712,382],[327,652]]
    points_px:
      J1.1: [626,302]
      J1.2: [605,277]
      J1.3: [584,252]
      J1.4: [564,227]
      J2.1: [593,363]
      J3.1: [493,238]
      J4.1: [345,536]
      J5.1: [247,407]
      H1: [669,374]
      H2: [502,168]
      H3: [332,611]
      H4: [167,394]
      Cut: [269,516]
      H1a: [646,374]
      H1b: [693,374]
      H2a: [478,168]
      H2b: [525,168]
      H3a: [309,611]
      H3b: [357,611]
      H4a: [143,394]
      H4b: [190,394]
      Ca: [239,516]
      Cb: [298,516]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4]}
electronics:
  function: GPS receiver with serial row and external antenna.
  placement_assumption: Shield on front. Antenna socket at lower right.
  matching_notes: OOMP straight four-position 2.54 mm strip has symbol, footprint and model. Check fit. No local NEO-6M match.
  unknowns: Net assignments of rear patches, receiver suffix, antenna type and logic voltage.
components:
- {item: Header holes, quantity: 4, status: unmatched, marking: VCC RX TX GND}
- {item: Loose strip, quantity: 1, status: candidate, marking: Check length, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
- {item: Solder lands, quantity: 4, status: unmatched, marking: Exposed rear patches}
- {item: Receiver, quantity: 1, status: unmatched, marking: NEO-6M family}
- {item: Antenna socket, quantity: 1, status: unmatched, marking: Coaxial snap type}
- {item: External patch, quantity: 1, status: unmatched, marking: Wired ceramic}
- {item: Backup cell, quantity: 1, status: unmatched, marking: Near VCC}
- {item: Memory candidate, quantity: 1, status: unmatched, marking: Eight leads}
- {item: Other devices, status: unmatched, marking: LED and passives}
interface:
  kind: mixed
  mask: Blue
  orientation: Shield up. Header at top. Rear patches projected through board.
  numbering: Header left to right then rear patches across each row.
  row_order: VCC RX TX GND and four rear positions.
  placement: Rear reflected once. Square pad at left on front.
  mounting_note: Verify four thin webs. Fifth opening purpose unknown.
  land_location_note: Markers only. Verify copper and drill sizes.
  model_note: Approximate bodies. Loose strip and patch omitted.
  pinout_note: Rear marks have unknown nets. Check supply and mounting holes.
  pin_descriptions:
    VCC: Supply input. Verify level.
    RX: Receiver serial input.
    TX: Receiver serial output.
    GND: Supply and signal return.
    A1: Upper left rear patch.
    A2: Upper right rear patch.
    B1: Lower left rear patch.
    B2: Lower right rear patch.
  survey:
  - [Row, VCC at left.]
  - [Rear, Four unknown patches.]
  - [Bores, Check thin edge webs.]
  - [Antenna, Snap socket at right.]
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Header holes, location_only: true, face: front, location_basis: Open plated row. Check loose strip., pad1_mm: [8.76,1.28], pitch_mm: 2.5, marker_mm: 1.15, angle: 90, direction: 1, pads: [1,2,3,4], signals: [VCC,RX,TX,GND], label_edge: top}
  - {ref: J2, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [3.7,6.7], pad1_mm: [6.36,6.16], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [A1], label_edge: left}
  - {ref: J3, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [3.7,6.7], pad1_mm: [18.66,6.1], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [A2], label_edge: right}
  - {ref: J4, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [3.7,6.7], pad1_mm: [6.29,28.79], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [B1], label_edge: left}
  - {ref: J5, family: solder_land, id: study_solder_land, face: rear, location_only: true, outline: rect, size_mm: [3.7,6.7], pad1_mm: [18.52,28.65], pitch_mm: 2, angle: 0, direction: 1, pads: [1], signals: [B2], label_edge: right}
study_geometry:
  basis: Projected bases and approximate bodies. Heights assumed. Illustrative marker relief.
  contact_relief_mm: 0.04
  boxes:
  - [Receiver, silver, 12.75, 17.87, 0, 16, 12.2, 3]
  - [Socket, ivory, 18.62, 32.25, 0, 2.8, 2.8, 1]
  - [Memory, charcoal, 2.1, 19.8, 0, 3, 4.5, 1.4]
  cylinders:
  - [Cell, silver, 2.2, 7.4, 0, 2, 1.8]
  - [Snap, yellow, 18.62, 32.25, 1, 0.9, 0.7]
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: gps_receiver
taxonomy_5: neo_6m
taxonomy_6: gy_neo6mv2
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 59
webpage_aliexpress: https://www.aliexpress.com/item/1005013551770988.html
part_number_aliexpress: '1005013551770988'
sources:
  listing: https://www.aliexpress.com/item/1005013551770988.html
title: NEO-6M GPS receiver carrier with ceramic antenna
description: Blue GY-NEO6MV2 GPS carrier with separate ceramic antenna and miniature coaxial connection.
variant: GY-NEO6MV2
identity_evidence: Blue GY-NEO6MV2, VCC RX TX GND, separate wired patch, four corner holes and a
  fifth opening opposite the row. Rejected black five-pin alternative 1005013110344503.
listing_review:
  checked: '2026-12-27'
  item: '1005013551770988'
  store: GUXINWAY Store
  selected_variant: GY-NEO6MV2
  source: Visible AliExpress item and selected option.
  observations:
  - Gallery 1 and 7 selected kit, 2 rear, 3 close front, 4 underside, 5 and 6 angled fronts. Seller
    says 25 by 35 mm and 3 mm mounting aperture.
  conflicts:
  - Description names GY-GPS6MV2. Use selected marking GY-NEO6MV2. Earlier item claimed 2 mm mounting
    holes. Do not transfer.
open_questions:
- Confirm the additional circular feature and its diameter, location and whether it is a through
  hole; confirm all four corner hole centres and board dimensions against a measured specimen.
- Verify antenna connector family and clearance, and receiver marking before CAD modelling.
recovery_attempts:
- checked: '2026-12-23'
  option: 1 PCS NEO-6M
  images: Exact configured AliExpress item opened in visible in-app browser.
  observations: The item page reports the requested page cannot be found; selected-option photographs
    are unavailable for this retry.
  limits: Earlier noted fifth circular feature, PCB dimensions and physical contacts cannot be rechecked
    from the configured source.
  needed: Restore access to the exact item or obtain an approved measured specimen and clear both-face
    evidence.
- checked: '2026-12-26'
  option: 1 PCS NEO-6M (requested, unavailable)
  images: No gallery or option on the configured item in the signed-in in-app browser.
  observations: AliExpress reported the requested page could not be found. Only recommendations followed
    the error.
  limits: Unable to check the fifth circular feature, four corner holes or header positions.
  needed: Restore item 1005010581779247 or supply scaled views of both faces of that exact option.
- checked: '2026-12-27'
  option: 1 PCS NEO-6M (requested, unavailable)
  images: No product gallery or selectable variant on the exact item in the visible in-app browser.
  observations: AliExpress item 1005010581779247 returned its page not found message again during
    the catalogue retry.
  limits: Item 1005010581779247 still reports page not found. No 1 PCS NEO-6M gallery to confirm
    the fifth feature or resolve 2 versus 3 mm bores.
  needed: Restore the exact item or supply scaled photos of both faces of this receiver with all
    openings and header positions.
supplementary_reviews:
- checked: '2026-12-27'
  primary: '1005010581779247'
  option: 1 PCS NEO-6M
  primary_status: page_not_found
  question: Is the larger fifth circle an opening on comparable GY-NEO6MV2 boards?
  sources:
  - url: https://www.plusivo.ph/gps/136-gy-neo6mv2-gps-module.html
    front: https://static.plusivo.ph/525-large_default/gy-neo6mv2-gps-module.jpg
    rear: https://static.plusivo.ph/524-large_default/gy-neo6mv2-gps-module.jpg
    status: candidate
    match: The configured page again reported that it could not be found. The earlier notes match
      Plusivo's blue GY-NEO6MV2, four corner holes, separate antenna and four positions labelled
      VCC RX TX GND across the top. The comparison photo shows NEO-6M-0-001.
    finding: A larger circular opening appears on both faces opposite the four-pin row, left of the
      antenna socket with the row at top in front view. The comparison listing states 25 x 35 mm
      and a 3 mm mounting diameter, conflicting with the original 2 mm.
    use: Evidence for a fifth through-opening on the comparison board only. Do not assign a fifth
      mounting position or copy its bore sizes.
  - url: https://www.openimpulse.com/blog/products-page/product-category/gy-neo6mv2-gps-module/
    status: conflict
    match: Named GY-NEO6MV2. Same module and antenna size claims as Plusivo.
    finding: Repeats 25 x 35 mm and 3 mm mounting hole. No distinct diameter or purpose for the fifth
      feature established.
    use: Repeated specification cannot resolve the original discrepancy or establish the exact revision.
  next_check: Restore the original listing or obtain both faces of the original option with a scale.
    Measure all five openings separately.
registration_history:
- title: NEO-6M GPS receiver carrier with ceramic antenna
  description: Blue GY-NEO6MV2 GPS carrier with separate ceramic antenna and miniature coaxial connection.
  variant: 1 PCS NEO-6M option
  identity_evidence: Seller identifies NEO-6M; close-up photo shows blue PCB marked GY-NEO6MV2, a
    shielded GPS module and a small antenna socket.
  listing_review:
    checked: '2026-12-22'
    item: '1005010581779247'
    store: Shop1105002259 Store
    selected_variant: 1 PCS NEO-6M
    source: Exact AliExpress listing in visible in-app browser and selected option photographs.
    observations:
    - Separate ceramic patch antenna and coaxial lead are shown with the board; small snap connector
      is near a board corner.
    - Photograph shows four signal pads on one edge and four corner mounting holes.
    - Expanded seller description states module dimensions 25 x 35 mm, four 2.0 mm mounting holes,
      UART interface, AT24C32 EEPROM, and loose unsoldered header.
    - Straight-on seller photo labels the four contacts VCC, RX, TX, GND in order, and shows an additional
      large circular feature near the opposite edge.
    conflicts:
    - Seller description claims four mounting holes, but the selected board photo shows a fifth,
      larger circular feature; its function and whether it passes through the PCB are unclear.
    - Description calls the antenna integrated while selected product photographs show a separate
      wired antenna.
  sources:
    listing: https://www.aliexpress.com/item/1005010581779247.html
  webpage_aliexpress: https://www.aliexpress.com/item/1005010581779247.html
  part_number_aliexpress: '1005010581779247'
  id: electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress
  changed: '2026-12-27'
  reason: Original item still returned page not found. Re-registered against a live selected kit.
  comparison: Blue GY-NEO6MV2, VCC RX TX GND, separate wired patch, four corner holes and a fifth
    opening opposite the row. Rejected black five-pin alternative 1005013110344503.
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
| Header holes · VCC RX TX GND | unmatched |
| [Loose strip · Check length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| Solder lands · Exposed rear patches | unmatched |
| Receiver · NEO-6M family | unmatched |
| Antenna socket · Coaxial snap type | unmatched |
| External patch · Wired ceramic | unmatched |
| Backup cell · Near VCC | unmatched |
| Memory candidate · Eight leads | unmatched |
| Other devices · LED and passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
