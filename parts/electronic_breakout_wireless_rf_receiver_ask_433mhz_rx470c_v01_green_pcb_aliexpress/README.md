<!-- oomp:readme:start -->
# RX470C-V01 433 MHz ASK receiver, green PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Green RX470C-V01 receiver PCB from selected 1 set option; transmitter is a separate board.

Fitted host header and two antenna contacts represented as six drawing-only positions. Crystal and IC are approximate clearance boxes; loose antenna, solder and small passives omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/rf_receiver/ask/433mhz/rx470c_v01/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007239689710.html)

## Details

[oom.lt/efc9b5](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress) · BIP39 **used ethics improve cable** · MD5-6 `EFC9B5`

PCB outline · 30 × 9.5 mm<br>
[Part folder](./) · `electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: rf_receiver
taxonomy_5: ask
taxonomy_6: 433mhz
taxonomy_7: rx470c_v01
taxonomy_8: green_pcb
taxonomy_14: aliexpress
shortlist_rank: 20
webpage_aliexpress: https://www.aliexpress.com/item/1005007239689710.html
part_number_aliexpress: '1005007239689710'
sources:
  listing: https://www.aliexpress.com/item/1005007239689710.html
  manual: https://ae-pic-a1.aliexpress-media.com/kf/S4583226ce68a4a9ab584aaf40d4097a7q.pdf
title: RX470C-V01 433 MHz ASK receiver, green PCB
description: Receiver board from a 433 MHz transmitter and receiver kit, with four-pin
  header and antenna pads.
variant: Green RX470C-V01 receiver PCB from selected 1 set option; transmitter is
  a separate board.
identity_evidence: Seller gallery shows the long green receiver board with RX470C-V01
  marking, four header pins and antenna pads.
listing_review:
  checked: '2026-12-22'
  item: '1005007239689710'
  store: AOKIN DIY TOY PARTS Store
  selected_variant: 1 set
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and seller description.
  observations:
  - Long green receiver board is shown with four header pins and separate antenna
    pads; kit also contains a distinct transmitter and two loose spring antennas.
  - Seller diagram labels the receiver 30 by 9.5 mm; dimensions require physical verification.
  - Seller claims 433.92 MHz and ASK/OOK operation; verify electrical limits for the
    actual board.
  conflicts:
  - Seller receiver pin-function table lists six numbered functions while the illustrated
    receiver has four fitted pins and separate antenna pads; confirm mapping physically.
open_questions:
- Measure PCB, header pitch, component heights, antenna-pad location and antenna clearance.
- Confirm receiver signal pin order, duplicate data or ground pads and supply limits
  against the exact PCB.
- Confirm whether the loose antenna is supplied and which antenna belongs to the receiver.
breakout_pcb_width: 30
breakout_pcb_height: 9.5
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Receiver component side up, antenna contacts at left, four-pin
  host row at lower right. Coordinates from upper left, +Y down, mm.
geometry_evidence:
  note: Gallery 3 claims receiver outline 30 x 9.5 mm; treat as provisional PCB size.
    Thickness 1.6 mm and square corners assumed. No mounting holes evident.
  estimate: Gallery 4 front photo spans approximately x224..480 and y190..267 pixels.
    Separate axis scales 30/256 and 9.5/77 mm per pixel give antenna contact centres
    about [1.1,8.3] and [2.9,8.3], host first centre about [21.3,8.3]. Use candidate
    header 2.54 mm pitch; front photo positions approach the right and lower board
    edges. Contact extents are illustrative only.
  limits: Measure bare outline, host pad centres, copper and drills, antenna contacts
    and crystal height on selected receiver; antenna spring and mating path are omitted.
  recovery_estimate: From gallery 4 component image, approximately 67 pixels spans
    three host intervals on a roughly 258-pixel, seller-stated 30 mm board; pitch
    estimate 67/258*30/3 = 2.60 mm, subject to low-resolution image and board-edge
    uncertainty. Do not treat as measured pitch.
study_review:
  checked: '2026-12-23'
  option: 'Color: 1 set'
  evidence:
  - Gallery 1, 2 and 6 show the long receiver, separate small transmitter and two
    loose springs. Gallery 3 labels receiver 30 x 9.5 mm.
  - Gallery 4 shows both receiver faces. On component face with host row at lower
    right, seller numbers the two left contacts 1 ANT and 2 GND, and host pins 3 VIN,
    4 DO, 5 DO, 6 GND left to right. The six-entry table refers to all six contacts,
    not six fitted host pins.
  - The rear picture marks ANT at the left pair after mirroring; host markings read
    GND, DATA, DATA, VCC before mirroring. Description claims 433.92 MHz, ASK/OOK
    and 2.2 to 5 V; actual limits and continuity are untested.
  - Listing-linked one-page PDF is a generic notice and supplies no board geometry.
  - 'Geometry recovery: exact 1 set listing gallery 4 again distinguishes long RX470C-V01
    receiver from transmitter. The receiver image numbers ANT, GND, VIN, DO, DO, GND;
    two DO contacts remain separate. Its fitted four-pin row is visible, but solder
    land size and drills remain unknown.'
  uncertainty: Verify both antenna contacts, host row pitch and edge distances, actual
    solder construction, internal continuity of duplicate labels and the claimed supply
    range.
  build_failure: '2026-12-23: four fitted-header candidate pads fail copper_edge_clearance
    with actual 0.35 mm versus 0.50 mm required. Photo-estimated y is 8.3 mm against
    9.5 mm seller height. Actual copper, drills and pad centres are not measured.
    Drawing-only treatment applies only to the two separate antenna contacts, not
    the fitted header.'
electronics:
  function: ASK/OOK receiver with a four-pin host header and two antenna-end contacts.
  placement_assumption: Component face, long edge horizontal, antenna contacts left,
    four-pin row lower right. Identically labelled signals are independent until continuity
    is tested.
  matching_notes: Four-pin OOMP header is an alternative candidate only; its footprint
    at photo-estimated centres failed 0.35 mm versus required 0.50 mm edge clearance.
    Actual copper and drills remain unknown. Both antenna contacts and four host positions
    are drawing-only.
  unknowns: Physical pin centres, edge clearance, spring fit, contact construction,
    output equivalence, part markings and supply limits.
components:
- item: Fitted four-pin host header
  quantity: 1
  marking: VCC DATA DATA GND per rear view; actual copper and drill geometry unknown
  status: unmatched
- item: Alternative candidate for fitted host header
  marking: Candidate for fitted header above; copper and drill geometry unverified
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
- item: Solder lands
  quantity: 2
  marking: ANT and GND per numbered seller image
  status: unmatched
- item: Receiver IC
  quantity: 1
  marking: Not legible
  status: unmatched
- item: Crystal and chip passives
  marking: Metal can and small devices
  status: unmatched
- item: Antenna spring
  quantity: 1
  marking: Loose spring; exact assignment unverified
  status: unmatched
interface:
  kind: mixed
  mask: Green
  orientation: Receiver component face up, antenna contacts left and header at lower
    right.
  numbering: Host local pad 1 at left VCC. Antenna contacts assigned individual references;
    seller numbering differs.
  row_order: Antenna ANT then GNDA; host VCC D1 D2 GND from left to right.
  placement: All centres estimated from seller photo; host pitch approximately 2.60
    mm from image scaling, unverified.
  mounting_note: No separate mounting bores visible.
  land_location_note: Two antenna contact positions are visible, but copper and drills
    are not established; markers are drawings only with no fabrication pads.
  model_note: Fitted host header and two antenna contacts represented as six drawing-only
    positions. Crystal and IC are approximate clearance boxes; loose antenna, solder
    and small passives omitted.
  pinout_note: All six positions drawing only; verify host labels, copper and drill
    construction, antenna polarity and duplicate DATA/GND continuity on sample.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    pitch_mm: 2.6
    angle: 90
    direction: 1
    pad1_mm:
    - 21.3
    - 8.3
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VCC
    - D1
    - D2
    - GND
    label_edge: bottom
    inventory_item: Fitted four-pin host header
    location_only: true
    location_basis: Four fitted host centres visible in component photo; actual solder
      copper and drills unknown.
    marker_mm: 0.8
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.1
    - 1.1
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 1.1
    - 8.3
    pads:
    - 1
    signals:
    - ANT
    label_edge: bottom
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.1
    - 1.1
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pad1_mm:
    - 2.9
    - 8.3
    pads:
    - 1
    signals:
    - GNDA
    label_edge: bottom
  pin_names:
    D1: DATA1
    D2: DATA2
    GNDA: GND A
  pin_descriptions:
    VCC: Receiver supply per seller; claimed voltage range unverified.
    D1: First data output position; continuity to D2 unverified.
    D2: Second data output position; continuity to D1 unverified.
    GND: Host ground per seller; continuity to GNDA unverified.
    ANT: Antenna contact per seller, drawing location only.
    GNDA: Antenna-end ground per seller, drawing location only.
  survey:
  - - Host row
    - VCC DATA DATA GND left to right
  - - Antenna end
    - ANT and GND locations only
  - - Outline
    - Seller 30 x 9.5 mm; verify
  - - Radio
    - Loose spring omitted; verify fit
study_geometry:
  contact_relief_mm: 0.04
  basis: Crystal and IC boxes estimated from listing; spring antenna, joints and small
    passives omitted. Contact relief 0.04 mm is a display marker, not copper thickness.
    Host row marker circles and contact relief indicate positions only, not actual
    copper or drill sizes.
  boxes:
  - - ReceiverIC
    - charcoal
    - 10.8
    - 4.7
    - 0
    - 9
    - 4
    - 1.8
  - - Crystal
    - silver
    - 23.6
    - 2.4
    - 0
    - 9.5
    - 3.5
    - 3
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
| Fitted four-pin host header · VCC DATA DATA GND per rear view; actual copper and drill geometry unknown | unmatched |
| [Alternative candidate for fitted host header · Candidate for fitted header above; copper and drill geometry unverified](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| Solder lands · ANT and GND per numbered seller image | unmatched |
| Receiver IC · Not legible | unmatched |
| Crystal and chip passives · Metal can and small devices | unmatched |
| Antenna spring · Loose spring; exact assignment unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
