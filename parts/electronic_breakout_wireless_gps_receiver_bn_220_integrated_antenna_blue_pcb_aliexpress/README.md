<!-- oomp:readme:start -->
# BN-220 GNSS receiver

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS BN-220 GPS

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/gps_receiver/bn_220/integrated_antenna/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012053037416.html)

## Details

[oom.lt/50a912](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_gps_receiver_bn_220_integrated_antenna_blue_pcb_aliexpress) · BIP39 **expose embrace once isolate** · MD5-6 `50A912`

PCB outline · 22 × 20 mm<br>
[Part folder](./) · `electronic_breakout_wireless_gps_receiver_bn_220_integrated_antenna_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: gps_receiver
taxonomy_5: bn_220
taxonomy_6: integrated_antenna
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N226
webpage_aliexpress: https://www.aliexpress.com/item/1005012053037416.html
part_number_aliexpress: '1005012053037416'
sources:
  listing: https://www.aliexpress.com/item/1005012053037416.html
title: BN-220 GNSS receiver
description: Compact blue satellite receiver with a ceramic patch antenna, shield and four-wire cable.
variant: 1PCS BN-220 GPS
identity_evidence: Selected 1PCS BN-220 GPS. G5, G6 and G7 read BN-220 GPS. Four contacts distinguish it from
  BN-880 with six and the NEO-6M with separate antenna.
listing_review:
  checked: '2026-12-29'
  item: '1005012053037416'
  store: Shop1526490 Store
  selected_variant: 1PCS BN-220 GPS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G6 resolves PPS and TX indicators, four solder tails and a small circular part beside the socket. D3 shows
    antenna marked 18-A BT. No clear mounting bores.
  - BN-220 text gives 22 x 20 x 6 mm assembly, 1.00 mm four-contact socket, GND, TX output, RX input and VCC.
    No physical order confirmed.
  conflicts:
  - G3 G4 and D5 to D8 show the BN-880. Its 28 mm square outline and six-way connector do not apply. Chipset
    under shield unconfirmed.
open_questions:
- Confirm board edges versus antenna and shield overhang, connector type, contact orientation, cable colours
  and signal levels.
geometry_evidence: Seller module size used as estimated bare outline because G6 outermost PCB edges surround
  shield and patch lies inside in D3. G6 3 mm span projects to 2.96. About 6 overall per seller. Assume 1 mm
  laminate. No tolerance.
observed_interface:
  reference: G6 four tails, seller BN-220 text specifies pitch. Signal list not a pad map.
  pitch_mm: 1
  contacts: 4
  signals:
  - GND
  - TX
  - RX
  - VCC
study_review:
  checked: '2026-12-31'
  option: 1PCS BN-220 GPS
  evidence:
  - Shop1526490 Store 1PCS BN-220 GPS selected G5 S7614e46db99. G6 Sf9b3d4fb1ae indicators, round device, four
    tails and BN-220 GPS shield. D3 S7dc4f41e4f5 patch and lead. BN220 BN880 mixed specifications. Use only
    four-way BN-220 paragraph.
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005012053037416.html
  option: 1PCS BN-220 GPS
  question: Wiring order
  sources:
  - url: https://m.media-amazon.com/images/I/91Esa9lD%2B5L.pdf
    status: matched
    match: Beitian p3 shows same shield, PPS and TX end, four solder tails and round part.
    finding: Pin 1 GND at LED end, 2 TX, 3 RX, 4 VCC near round device. Datasheet supply minimum differs from
      seller.
    use: Use provisional mapping by endpoint landmarks.
  next_check: Confirm polarity and cable continuity before use.
components:
- item: Socket
  marking: Four way 1 mm side entry
  quantity: 1
  status: unmatched
- item: Shield
  marking: BN-220 GPS
  quantity: 1
  status: unmatched
- item: Antenna
  marking: 18-A BT
  quantity: 1
  status: unmatched
- item: Indicators
  marking: PPS TX
  quantity: 2
  status: unmatched
- item: Backup
  marking: Round tabbed device
  quantity: 1
  status: unmatched
- item: Harness
  marking: Loose four wires
  quantity: 1
  status: unmatched
breakout_pcb_width: 22
breakout_pcb_height: 20
corner_radius_mm: 0
thickness_mm: 1
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
electronics:
  function: Compact blue satellite receiver with a ceramic patch antenna, shield and four-wire cable.
  placement_assumption: Shield facing up. Cable exits left, LEDs above it.
  matching_notes: Socket tails only. Confirm retention tabs, series and cable routing. Chipset obscured.
  unknowns: Check harness polarity, levels and assembly size.
interface:
  kind: mixed
  mask: Blue
  orientation: Shield facing up. Cable exits left, LEDs above it.
  numbering: Local positions in physical order.
  row_order: Down from PPS and TX end.
  placement: Shield facing up. Cable exits left, LEDs above it.
  mounting_note: No visible mounting bores. Check hidden areas.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check harness polarity, levels and assembly size.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Socket
    location_only: true
    location_basis: G6 tails. BN-220 p3 pin order.
    face: front
    pad1_mm:
    - 5.02
    - 8.45
    pitch_mm: 1
    marker_mm: 0.65
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - GND
    - TX
    - RX
    - VCC
    label_edge: left
  pin_descriptions:
    GND: Supply return
    TX: Serial output
    RX: Serial input
    VCC: Supply input
  survey:
  - - Receiver
    - BN-220
  - - Lead
    - Four wires
  - - Pitch
    - 1 mm
  - - Output
    - Serial
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Shield
    - silver
    - 13.9
    - 10
    - 0
    - 15.4
    - 19
    - 2.3
  - - Socket
    - ivory
    - 2.35
    - 9.95
    - 0
    - 4.5
    - 7.5
    - 2.7
  - - PPS
    - ivory
    - 2.3
    - 1.9
    - 0
    - 1
    - 1.8
    - 0.8
  - - TX
    - ivory
    - 2.3
    - 4.1
    - 0
    - 1
    - 1.7
    - 0.8
  - - Patch
    - ivory
    - 11
    - 10
    - -3.6
    - 18
    - 18
    - 2.6
  cylinders:
  - - Backup
    - silver
    - 2.65
    - 16.4
    - 0
    - 2.4
    - 2
photo_metrology:
  views:
  - image: G6 scaled 650
    source: Seller dimensions tested at outer tails.
    face: front
    option: 1PCS BN-220 GPS
    error_px: 3
    bounds_px: &id001
    - - 127
      - 210
    - - 476
      - 206
    - - 495
      - 496
    - - 112
      - 502
    plane:
      px: *id001
      mm:
      - - 0
        - 0
      - - 22
        - 0
      - - 22
        - 20
      - - 0
        - 20
      check_span_px:
      - - 204
        - 326
      - - 203
        - 369
      check_span_mm: 3
      max_error_mm: 0.55
    points_px:
      J1.1:
      - 204
      - 326
      J1.2:
      - 204
      - 340
      J1.3:
      - 203
      - 355
      J1.4:
      - 203
      - 369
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
| Socket · Four way 1 mm side entry | unmatched |
| Shield · BN-220 GPS | unmatched |
| Antenna · 18-A BT | unmatched |
| Indicators · PPS TX | unmatched |
| Backup · Round tabbed device | unmatched |
| Harness · Loose four wires | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
