<!-- oomp:readme:start -->
# CC1101 433 MHz SMA radio module, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue CC1101 433 MHz radio board from type-1 SMA antenna option; removable antenna is a separate accessory.

15 markers only. Bodies, aerial, contact copper and pin drills omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/rf_transceiver/cc1101/433mhz/sma/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009014782065.html)

## Details

[oom.lt/ac41ce](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress) · BIP39 **proof attack plunge pupil** · MD5-6 `AC41CE`

PCB outline · 15 × 28 mm<br>
[Part folder](./) · `electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: rf_transceiver
taxonomy_5: cc1101
taxonomy_6: 433mhz
taxonomy_7: sma
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 25
webpage_aliexpress: https://www.aliexpress.com/item/1005009014782065.html
part_number_aliexpress: '1005009014782065'
sources:
  listing: https://www.aliexpress.com/item/1005009014782065.html
  manual: https://ae-pic-a1.aliexpress-media.com/kf/Sa34b1a11149040738cd628b6c4e1d964Y.pdf
title: CC1101 433 MHz SMA radio module, blue PCB
description: SPI radio transceiver board with an edge-mounted SMA connector and dual-row header.
variant: Blue CC1101 433 MHz radio board from type-1 SMA antenna option; removable antenna is a separate accessory.
identity_evidence: Selected type-1 option and gallery show blue board with edge SMA connector, two holes and dual-row
  pins; listing identifies CC1101 433 MHz.
listing_review:
  checked: '2026-12-22'
  item: '1005009014782065'
  store: HNX DIY Electronic Store
  selected_variant: type-1
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and expanded
    seller description.
  observations:
  - Selected type-1 image shows a blue PCB, edge SMA connector, removable antenna, two holes and dual-row header.
  - Seller description claims a 387 to 464 MHz module and 1.8 to 3.6 V working voltage; verify on actual hardware.
  - Other listing options show a spring antenna or alternate antenna and must not be treated as the selected option.
  conflicts:
  - Seller also lists broader 315/433/868/915 MHz family bands; do not infer all bands for this 433 MHz board.
open_questions:
- Measure PCB size, hole centres, connector overhang and antenna clearance.
- Confirm header pitch and pinout, CC1101 marking and operating voltage on the selected board.
- Verify antenna type and frequency suitability and whether it is supplied as pictured.
study_review:
  checked: '2026-12-27'
  option: type-1
  evidence:
  - HNX DIY Electronic Store, item 1005009014782065. Changed type-2 to type-1. Rechecked after manual failed to load.
  - Gallery 1 comparison, 2 short SMA, 3 and 7 spring, 4 and 8 long hinged, 5 short, 6 E07-M1101D reverse, 9 selected short antenna.
  - Description 1 compares variants, 2 shows the chosen board, 3 spring, 4 matching SMA board with different antenna. Blue mask, 433M, 1/2 and 7/8 end legends.
  - Generic voltage regulator and DIP fields conflict with radio identity. No verified supply, pin function or chip marking.
  uncertainty: Check all dimensions, pin functions and radio limits on a sample. Earlier gallery order differs.
previous_study_review:
  checked: '2026-12-23'
  option: 'Color: type-1, selected from default type-2'
  evidence:
  - Gallery 1, 2 and selected type-1 option show the blue module with SMA connector and separate short black antenna.
    Gallery 3 shows reverse and a fitted two-row, four-column header; two holes are visible.
  - Gallery 4 shows a spring-antenna variant and gallery 5 shows a longer black antenna; these cannot establish
    the selected accessory dimensions.
  - Seller description claims 387–464 MHz and 1.8–3.6 V for a module and separately lists several wider family bands.
    No board dimensions or individual header pin mapping were provided in the listing text. The linked manual did
    not produce a readable document.
  uncertainty: Measure board outline, hole positions and diameter, SMA and antenna clearances, and establish the
    selected board eight-contact mapping, pitch and operating limits.
  investigation: Current mixed recipe supports only single-row header groups. A single 2x4 fitted housing needs
    source-driven two-row connector and audit support; the images do not establish each signal or dimensions.

recovery_attempts:
- checked: '2026-12-23'
  option: 'type-1'
  images: 'Selected option, gallery showing component and reverse, and expanded description images.'
  observations: 'Blue board has SMA end connector, two mounting bores and a fitted 2-by-4 header; separate short antenna shown. Seller identifies 387-464 MHz module and 1.8-3.6 V as claims.'
  limits: 'No PCB width or length, bore diameter, documented header pitch, or dimensioned independent reference for this exact type-1 board. Oblique rear housing obscures individual PCB-plane tails, so no credible checked transform is available.'
  needed: 'Measure board and two bore centres, header row spacing and all eight tails, plus SMA overhang; provide scaled face-on photos of both sides.'
- checked: '2026-12-27'
  option: type-1
  images: Local primary receipt 20261227T130807889850Z, gallery 1, 6 and 9 and description panels 3 and 4.
  observations: Front solder feet establish all eight posts. The header obscures a rear corner. Used three rear corners and H2 with two via checks for the SMA joints.
  limits: An initial rear affine trial using H1 failed the triangle support limit. H1 is measured on front only. Both adjacent vias at H2 are inside the supported region.
  needed: Check the two bore diameters, plating, post spacing and SMA clearance physically.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005009014782065.html
  option: type-1
  question: What is the bare board size and how are the eight posts numbered?
  sources:
  - url: https://www.aliexpress.com/item/1005009014782065.html
    status: matched
    match: Description 4 has the same 433M blue SMA board, V2.0 area, crystal, RF passives, round gold spot, paired bores, launch, and 1/2 and 7/8 ends as type-1. Different antenna.
    finding: Bare board arrows give 15 by 28 mm. The 108.4 mm arrow is on the hinged aerial.
    use: Bare dimensions only, checked on type-1. Exclude the accessory, spring board and connector overhang.
  - url: https://www.ebyte.com/product/57.html
    status: matched
    match: E07-M1101D rear legend, SMA edge and CC1101 433 MHz agree with the SMA model row.
    finding: E07-M1101D-SMA is 15 by 28 mm. TH row gives 15 by 30 mm.
    use: Cross-check only the primary board size. Maker authenticity unknown.
  - url: https://techfun.sk/wp-content/uploads/2020/10/E07-M1101D-SMA_Usermanual_EN_v1.30.pdf#page=4
    status: conflict
    match: Same family title but inconsistent length.
    finding: Extracted drawing includes 30 mm. Revision correspondence unresolved.
    use: Reject 30 mm and its tolerance for this carrier.
  - url: https://www.tinytronics.nl/en/communication-and-signals/wireless/rf/modules/cc1101-rf-transceiver-module-433mhz-sma-connector
    status: candidate
    match: SKU 005401, matching 433 MHz SMA outline and male header. Revision and images unconfirmed.
    finding: 15 by 28 mm excluding SMA, 39 mm including SMA, 2.54 mm pitch and 3.1 mm holes.
    use: Test pitch and opening scale against primary images. No transfer of mechanical fits or overall length.
  - url: https://epartners.co.nz/collections/wireless-rf-bluetooth-module/products/433mhz-rf-transceiver-module-with-antenna
    status: candidate
    match: Similar size and 2 by 4 header. Revision unknown.
    finding: Lists GND, VCC, GDO0, CSN, SCK, MOSI, MISO/GDO1 and GDO2.
    use: Signal names for later checks only.
  - url: https://olerast.com/en/tools/pinout/ebyte-e07-m1101d
    status: candidate
    match: Same model code and 2 by 4 arrangement. Underlying v1.4 drawing unavailable for direct inspection.
    finding: Candidate 1 GND, 2 VCC, 3 GDO0, 4 CSN, 5 SCK, 6 MOSI, 7 MISO/GDO1, 8 GDO2.
    use: Check against a sample first. Never power from this proposed order.
  - url: https://github.com/LSatan/SmartRC-CC1101-Driver-Lib/issues/104
    status: candidate
    match: Reports for E07-M1101D-SMA V2.0.
    finding: The report distinguishes D-Sun wiring from this version.
    use: Keep physical numbering separate from all electrical assignments.
  next_check: Confirm revision, continuity to the IC, polarity and limits before connection. Measure bare board and fittings.
geometry_evidence:
  scale: >-
    Seller panel 4 and SMA family size give 15 x 28 mm. Gallery 9 corners exclude board thickness.
    The control-free horizontal solder spans are 7.70 and 7.84 mm for three inferred 2.54 mm intervals.
    Column spacing down the board is about 2.5 to 2.6 mm. Both axes agree within the 3 px reads.
    Front plane residual 0.084 mm. Rear H2 transfer checks two exposed vias on its edge side
    at 0.23 and 0.21 mm and four edge segments within 0.24 mm. Mirror rear X once.
    Tolerances, material and lens error unknown. Square corners and 1.6 mm thickness for display only.
  holes: >-
    Front H1 (2.48,20.22) and H2 (12.42,20.27) mm give centre offsets (-5.02,-6.22) and
    (4.92,-6.27) mm. Use tenths. The near inner rim of H1 spans 3.24 mm from innerL to innerR.
    Use 3.2 mm for the two visually equal openings provisionally. The outer plated rings are larger.
    About 0.9 and 1.0 mm nominal edge webs. Check both bores, purpose, isolation, head space and actual edge gaps.
    H1 front reading allowance 0.92 mm and H2 rear allowance 1.77 mm each exceed the respective web.
    These estimates cannot establish clearance. Measure both edges on a sample before drilling.
  connectors: >-
    Rear header housing with two banks of front solder feet. J1 is 7,5,3,1 and J2 is 8,6,4,2.
    Interior numbers inferred from end legends. Use a provisional 2.54 mm grid starting at (3.5,1.5).
    J3 represents three front SMA joints at about 3 mm intervals. J4 represents two rear tabs
    at 5.4 mm spacing. J5 is the round gold spot near the crystal. J6 is a rear solder spot
    between the tabs, possibly the centre termination. Preserve each separately pending continuity tests.
    Nominal 1.2 to 2 mm symbols indicate locations only. Threaded jack exits downwards.
    Check barrel projection, board thickness, pin length and detachable antenna sweep on hardware.
electronics:
  function: CC1101 SPI radio with rear header and SMA antenna connection.
  placement_assumption: Chip side up, header at top and SMA at bottom.
  matching_notes: >-
    The local OOMP four and eight pin straight symbols and machine footprints use single rows,
    2.54 mm pitch, 1 mm drills and vertical 1x04 or 1x08 bodies. Neither matches one 2x4 housing.
    The edge SMA machine folder has no verified master. Preserve all locations as drawing markers.
  unknowns: Verify chip code, polarity, pin map, crystal frequency, supply and antenna match.
components:
- {item: Dual header, quantity: 1, marking: Two rows of four pins, status: unmatched}
- {item: SMA jack, quantity: 1, marking: Three front and two rear joints, status: unmatched}
- {item: Solder lands, quantity: 2, marking: Gold circle and central back spot, status: unmatched}
- {item: Radio IC, quantity: 1, marking: Seller CC1101, status: unmatched}
- {item: Crystal, quantity: 1, marking: Metal can, status: unmatched}
- {item: Passives, marking: Surface mount network, status: unmatched}
- {item: Detachable antenna, quantity: 1, marking: Straight black stub, status: unmatched}
breakout_pcb_width: 15
breakout_pcb_height: 28
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-5,-6.2],[4.9,-6.3]]
hole_diameter_mm: 3.2
coordinate_system: Component view, header up. Contacts from upper left right and down. Bores from centre right and up in mm.
interface:
  kind: mixed
  mask: Blue
  guide_layout: indexed_rows
  split_faces: true
  orientation: Chip side, header at top, SMA at bottom.
  numbering: Guide numbers are local. P labels follow the PCB numbering.
  row_order: Outer header, inner header, front SMA, rear tabs and two spots.
  placement: Rear posts shown through front. The P1 corner is upper right.
  mounting_note: Two estimated bores. Check diameter and edge gaps.
  land_location_note: Two isolated spot locations. Copper and continuity unknown.
  model_note: 15 markers only. Bodies, aerial, contact copper and pin drills omitted.
  pinout_note: P1 to P8 indicate positions. Verify signals and polarity before use.
  survey:
  - [Header, Rear 2 by 4. Confirm P1 and P2.]
  - [Antenna, SMA at bottom. Measure overhang.]
  - [Bores, Estimated. Check plating and size.]
  - [Radio, Verify supply and pin functions.]
  pin_descriptions:
    P7: Header 7, signal unknown.
    P5: Header 5, signal unknown.
    P3: Header 3, signal unknown.
    P1: Header 1, check polarity.
    P8: Header 8, signal unknown.
    P6: Header 6, signal unknown.
    P4: Header 4, signal unknown.
    P2: Header 2, check polarity.
    FL: Front SMA left tab.
    FC: SMA centre joint.
    FR: Front SMA right tab.
    BL: Rear SMA left tab.
    BR: Rear SMA right tab.
    DOT: Gold spot, role unknown.
    MID: Rear spot, verify net.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Dual header, location_only: true, location_basis: Outer solder feet in gallery 9. Rear posts and unknown drills., face: rear, pad1_mm: [3.5,1.5], pitch_mm: 2.54, marker_mm: 1.3, angle: 90, direction: 1, pads: [1,2,3,4], signals: [P7,P5,P3,P1]}
  - {ref: J2, family: contact_row, id: study_contact_row_4, inventory_item: Dual header, location_only: true, location_basis: Inner solder feet in gallery 9. Same housing as J1., face: rear, pad1_mm: [3.5,4.04], pitch_mm: 2.54, marker_mm: 1.3, angle: 90, direction: 1, pads: [1,2,3,4], signals: [P8,P6,P4,P2]}
  - {ref: J3, family: contact_row, id: study_contact_row_3, inventory_item: SMA jack, location_only: true, location_basis: Three launch joints in gallery 9. Land construction unknown., pad1_mm: [4.2,24.8], pitch_mm: 3, marker_mm: 1.5, angle: 90, direction: 1, pads: [1,2,3], signals: [FL,FC,FR]}
  - {ref: J4, family: contact_row, id: study_contact_row_2, inventory_item: SMA jack, location_only: true, location_basis: Two rear tabs in gallery 6. Land extent unknown., face: rear, pad1_mm: [4.1,24.5], pitch_mm: 5.4, marker_mm: 1.5, angle: 90, direction: 1, pads: [1,2], signals: [BL,BR]}
  - {ref: J5, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [2,2], pitch_mm: 2, angle: 0, direction: 1, pad1_mm: [1.7,16.4], pads: [1], signals: [DOT]}
  - {ref: J6, family: solder_land, id: study_solder_land, location_only: true, outline: circle, face: rear, size_mm: [1.2,1.2], pitch_mm: 1.2, angle: 0, direction: 1, pad1_mm: [7.4,24.1], pads: [1], signals: [MID]}
study_geometry:
  basis: Thin contact markers for location only. No known mating bodies or verified land dimensions.
  contact_relief_mm: 0.05
photo_metrology:
  views:
  - image: gallery-09.avif, 1000 px square
    source: Selected short SMA option. Chip side. Use solder feet and inner opening centres.
    option: type-1
    face: front
    error_px: 3
    plane:
      px: [[646,416],[812,513],[539,718],[376,618]]
      mm: [[0,0],[15,0],[15,28],[0,28]]
      check_span_px: [[671,449],[756,499]]
      check_span_mm: 7.62
      max_error_mm: 0.5
    bounds_px: [[646,416],[812,513],[539,718],[376,618]]
    points_px:
      J1.1: [671,449]
      J1.2: [698,466]
      J1.3: [727,482]
      J1.4: [756,499]
      J2.1: [645,466]
      J2.2: [673,484]
      J2.3: [701,500]
      J2.4: [730,518]
      H1: [478,578]
      H2: [586,644]
      J3.1: [454,622]
      J3.2: [484,642]
      J3.3: [517,663]
      J5.1: [506,545]
      innerL: [455,578]
      innerR: [502,578]
    rows:
      J1: {axis: x, points: [J1.1, J1.2, J1.3, J1.4]}
      J2: {axis: x, points: [J2.1, J2.2, J2.3, J2.4]}
      J3: {axis: x, points: [J3.1, J3.2, J3.3]}
  - image: gallery-06.avif, 960 px square
    source: E07-M1101D back. Header up. Transfer the bore at 433M. Check both vias between that bore and the edge.
    option: type-1
    face: rear
    error_px: 3
    affine_rear:
      size_mm: [15,28]
      front:
        image: gallery-09.avif, 1000 px square
        option: type-1
        corners_px: [[646,416],[812,513],[539,718],[376,618]]
        error_px: 3
        vias_px: {outer: [637,628], inner: [620,626], other: [586,644]}
      hidden_corner: 1
      visible_corners_px: [[161,430],[739,551],[534,696]]
      edge_checks_px: {left: [331,552], top: [186,411], right: [504,388], bottom: [574,669]}
      vias_px: {outer: [398,575], inner: [417,573], other: [465,597]}
      transfer: other
      checks: [outer, inner]
      max_error_mm: 0.65
    points_px:
      H2: [465,597]
      J4.1: [636,557]
      J4.2: [563,610]
      J6.1: [585,585]
    rows:
      J4: {axis: x, points: [J4.1, J4.2]}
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
| Dual header · Two rows of four pins | unmatched |
| SMA jack · Three front and two rear joints | unmatched |
| Solder lands · Gold circle and central back spot | unmatched |
| Radio IC · Seller CC1101 | unmatched |
| Crystal · Metal can | unmatched |
| Passives · Surface mount network | unmatched |
| Detachable antenna · Straight black stub | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
