<!-- oomp:readme:start -->
# Mini ENC28J60 Ethernet module

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Listing only. Board dimensions, pin assignments and component matches are still open.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/ethernet/spi/enc28j60/mini/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009295453103.html)

## Details

[oom.lt/e9a96a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_ethernet_spi_enc28j60_mini_blue_pcb_aliexpress) · BIP39 **trust ensure sadness action** · MD5-6 `E9A96A`

PCB outline · 48.8 × 18.5 mm<br>
[Part folder](./) · `electronic_breakout_interface_ethernet_spi_enc28j60_mini_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: ethernet
taxonomy_5: spi
taxonomy_6: enc28j60
taxonomy_7: mini
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N218
webpage_aliexpress: https://www.aliexpress.com/item/1005009295453103.html
part_number_aliexpress: '1005009295453103'
sources:
  listing: https://www.aliexpress.com/item/1005009295453103.html
title: Mini ENC28J60 Ethernet module
description: Narrow blue SPI Ethernet module with a shielded RJ45 socket and a 2 by 5 male header.
variant: Single pictured module
identity_evidence: Single pictured mini module. G4 MINI ENC28J60 rear and G2 ENC28J60-I/SS package identify
  the compact design. Different from W5100 Uno shield, W5500 and LAN8720.
listing_review:
  checked: '2026-12-29'
  item: '1005009295453103'
  store: ShenZhen IC Core City Store Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Linked
    PDF saved separately through the listing.
  observations:
  - G2 shows HR911105A, 25.000 crystal and J1. G3 exposes the header legends. G4 shows two jack locating features,
    shell tabs and ten header joints.
  - D1 through D4 repeat the gallery views. Seller mini section specifies 48.8 by 18.5 mm.
  conflicts:
  - Ignore 59 by 35 mm and I/SO in the separate standard module description. Generic TQFP and 3–5 V fields
    conflict with photographed package and 3.3 V mini text.
open_questions:
- Determine whether 48.8 mm includes jack overhang. Confirm bare dimensions, locating post centres, header
  pin order and voltage limits.
observed_interface:
  reference: G2 rotated 180 degrees, header at left, jack at right. Printed pairs top to bottom.
  rows:
  - - CLK
    - INT
  - - WOL
    - SO
  - - SI
    - SCK
  - - CS
    - RST
  - - VCC
    - GND
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sed865bb1e95d4b1982b3f60a8fc7b27b3.pdf
  status: Generic components document, no mini-specific data used.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - ShenZhen IC Core City Store Store single mini. G2 S2fb8f65ed20 HR911105A and SS controller. G3 S39a3355c2bc
    legends. G4 S4c6bd4aefef MINI ENC28J60 rear, D1-D4 repeats. Mini text explicitly 25 MHz, 3.3 V and 48.8
    x 18.5. Reject separate standard version and generic TQFP supply fields.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005009295453103.html
  option: Single pictured module
  question: Jack tails and housing
  sources:
  - url: https://xonstorage.z8.web.core.windows.net/pdf/hanrun_hr911105a_apr22_xonlink.pdf
    status: matched
    match: G2 HR911105A and G4 staggered tails, four lamp legs and two posts.
    finding: HanRun A/2 pp1-3. Case 21.30 by 16.04 by 13.50. Post centres 11.43 apart, shell 16.10.
    use: Nominal jack geometry and winding roles only.
  next_check: Confirm fitted version, LED routing and edge setback.
components:
- item: Header
  marking: J1 2 by 5
  quantity: 1
  status: unmatched
- item: Jack
  marking: HR911105A
  quantity: 1
  status: unmatched
- item: Controller
  marking: ENC28J60-I/SS
  quantity: 1
  status: unmatched
- item: Crystal
  marking: '25.000'
  quantity: 1
  status: unmatched
- item: Passives
  marking: Two sided chip R C and ferrite
  quantity: 1
  status: unmatched
breakout_pcb_width: 48.8
breakout_pcb_height: 18.5
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
geometry_evidence: Mini size taken as bare PCB. G4 rear mapped to front coordinates using opposite winding.
  Two header spans about 10.4 vs 10.16. Posts near x40.07 imply nose at 50.97 or 2.17 overhang. Shell width
  check about 16.24. No board tolerance. 1.6 thickness assumed.
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Narrow blue SPI Ethernet module with a shielded RJ45 socket and a 2 by 5 male header.
  placement_assumption: Jack right and crystal above controller. J1 at left on front.
  matching_notes: Jack board tails P1 to P8, not cable contacts. G4 agrees with nominal pattern within photo
    uncertainty.
  unknowns: Check jack setback, supply limits and wake direction.
interface:
  kind: mixed
  mask: Blue
  orientation: Jack right and crystal above controller. J1 at left on front.
  numbering: Local positions in physical order.
  row_order: J1 columns down. Jack solder rows and tabs down.
  placement: Jack right and crystal above controller. J1 at left on front.
  mounting_note: No free bores. Two occupied locating posts.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check jack setback, supply limits and wake direction.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G4 rear solder and G2 legends
    face: front
    pad1_mm:
    - 1.3
    - 4.15
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - CLK
    - WOL
    - SI
    - CS
    - VCC
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_5
    inventory_item: Header
    location_only: true
    location_basis: G4 rear solder and G2 legends
    face: front
    pad1_mm:
    - 3.84
    - 4.15
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - INT
    - SO
    - SCK
    - RST
    - GND
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_4
    inventory_item: Jack
    location_only: true
    location_basis: HanRun page 3 viewed with port to right, centred about G4 posts
    face: front
    pad1_mm:
    - 31.18
    - 4.81
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - P8
    - P6
    - P4
    - P2
    label_edge: right
  - ref: J4
    family: contact_row
    id: study_contact_row_4
    inventory_item: Jack
    location_only: true
    location_basis: HanRun page 3 viewed with port to right, centred about G4 posts
    face: front
    pad1_mm:
    - 33.72
    - 6.08
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - P7
    - P5
    - P3
    - P1
    label_edge: right
  - ref: J5
    family: contact_row
    id: study_contact_row_2
    inventory_item: Jack
    location_only: true
    location_basis: HanRun page 3 viewed with port to right, centred about G4 posts
    face: front
    pad1_mm:
    - 44.97
    - 2.9
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - L12
    - L11
    label_edge: right
  - ref: J6
    family: contact_row
    id: study_contact_row_2
    inventory_item: Jack
    location_only: true
    location_basis: HanRun page 3 viewed with port to right, centred about G4 posts
    face: front
    pad1_mm:
    - 44.97
    - 13.06
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - L10
    - L9
    label_edge: right
  - ref: J7
    family: contact_row
    id: study_contact_row_1
    inventory_item: Jack
    location_only: true
    location_basis: HanRun page 3 viewed with port to right, centred about G4 posts
    face: front
    pad1_mm:
    - 37.02
    - 1.2
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - SH1
    label_edge: top
  - ref: J8
    family: contact_row
    id: study_contact_row_1
    inventory_item: Jack
    location_only: true
    location_basis: HanRun page 3 viewed with port to right, centred about G4 posts
    face: front
    pad1_mm:
    - 37.02
    - 17.3
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads:
    - 1
    signals:
    - SH2
    label_edge: bottom
  pin_descriptions:
    CLK: Clock output
    WOL: Wake on LAN
    SI: SPI data input
    CS: Chip select
    VCC: 3.3 V supply
    INT: Interrupt output
    SO: SPI data output
    SCK: SPI clock input
    RST: Reset input
    GND: Ground
    P1: Transmit positive
    P2: Transmit negative
    P3: Receive positive
    P4: Transmit centre tap
    P5: Receive centre tap
    P6: Receive negative
    P7: No connection
    P8: Chassis reference
    L9: Green anode
    L10: Green cathode
    L11: Yellow cathode
    L12: Yellow anode
    SH1: Upper shield tab
    SH2: Lower shield tab
  survey:
  - - Ethernet
    - ENC28J60
  - - Bus
    - SPI
  - - Crystal
    - 25 MHz
  - - Supply
    - 3.3 V stated
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Jack
    - silver
    - 40.32
    - 9.25
    - 0
    - 21.3
    - 16.04
    - 13.5
  - - U1
    - charcoal
    - 17.8
    - 11.1
    - 0
    - 5.5
    - 10.2
    - 2
  - - Y1
    - silver
    - 17.6
    - 2.8
    - 0
    - 10.7
    - 4.5
    - 3.7
  - - C5
    - amber
    - 11.9
    - 14.4
    - -3.1
    - 3.3
    - 1.7
    - 1.5
jack_locators:
  centres_mm:
  - - 40.07
    - 3.535
  - - 40.07
    - 14.965
  diameter_mm: 3.25
  basis: HanRun p3 recommended holes, occupied. Confirm sample.
photo_metrology:
  views:
  - image: G4 native 914
    source: Rear solder image corners in rear orientation, reflect X. Independent shell tab spacing.
    face: rear
    option: Single pictured module
    error_px: 4
    bounds_px: &id001
    - - 320
      - 193
    - - 746
      - 527
    - - 586
      - 674
    - - 162
      - 309
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 48.8
        - 0
      - - 48.8
        - 18.5
      - - 0
        - 18.5
      check_span_px:
      - - 266
        - 383
      - - 405
        - 275
      check_span_mm: 16.1
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 699
      - 548
      J1.2:
      - 678
      - 567
      J1.3:
      - 656
      - 588
      J1.4:
      - 634
      - 610
      J1.5:
      - 611
      - 631
      J2.1:
      - 676
      - 528
      J2.2:
      - 654
      - 548
      J2.3:
      - 632
      - 568
      J2.4:
      - 609
      - 588
      J2.5:
      - 585
      - 610
      J3.1:
      - 425
      - 338
      J3.2:
      - 403
      - 355
      J3.3:
      - 381
      - 372
      J3.4:
      - 359
      - 391
      J4.1:
      - 391
      - 329
      J4.2:
      - 369
      - 345
      J4.3:
      - 347
      - 364
      J4.4:
      - 324
      - 383
      J5.1:
      - 330
      - 232
      J5.2:
      - 309
      - 246
      J6.1:
      - 238
      - 300
      J6.2:
      - 213
      - 320
      J7.1:
      - 405
      - 275
      J8.1:
      - 266
      - 383
```
</details>

## Parts

No component survey is available yet.

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. No assembly instructions have been verified.
<!-- oomp:readme:end -->
