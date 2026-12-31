<!-- oomp:readme:start -->
# Ebyte E32-433T20D V8 UART LoRa radio

AI-generated CAD images and instructions. Errors possible.

## Summary

Single E32-433T20D 433 MHz with pictured antenna

Drawing only. Copper, drills and strip fit unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/rf_transceiver/lora/uart/e32_433t20d/v8/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005003527231688.html)

## Details

[oom.lt/f316b0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress) · BIP39 **vessel remain bomb enlist** · MD5-6 `F316B0`

PCB outline · 21 × 36 mm<br>
[Part folder](./) · `electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: rf_transceiver
taxonomy_5: lora
taxonomy_6: uart
taxonomy_7: e32_433t20d
taxonomy_8: v8
taxonomy_9: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N148
webpage_aliexpress: https://www.aliexpress.com/item/1005003527231688.html
part_number_aliexpress: '1005003527231688'
sources:
  listing: https://www.aliexpress.com/item/1005003527231688.html
title: Ebyte E32-433T20D V8 UART LoRa radio
description: Shielded 433 MHz UART radio with seven-pin interface and edge SMA-K antenna connector.
variant: Single E32-433T20D 433 MHz with pictured antenna
identity_evidence: Single selection. Both gallery pictures read E32-433T20D, Version V8, EBYTE. Separate TX433-JKD-20P
  antenna in gallery 1. Distinct from RA-02, HC-12 and Heltec layouts.
listing_review:
  checked: '2026-12-29'
  item: '1005003527231688'
  store: CDSENET Official Store
  selected_variant: Single E32-433T20D 433 MHz with pictured antenna
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller specifies 410 to 441 MHz, 433 MHz default, 20 dBm, UART at 9600 by default. Supply 2.3 to 5.5 V and
    logic level 3.0 to 3.6 V per seller.
  - Shield side has pins 7 to 1 from left to right with SMA down. Three vacant numbered positions shown alongside
    antenna.
  conflicts:
  - Title says 3 km, seller table gives a 5 km test under stated conditions. Neither is a guaranteed range.
breakout_pcb_width: 21
breakout_pcb_height: 36
geometry_evidence:
  drawing:
    source: Description panel 7 product drawing. Outline excludes SMA. Coordinates in mm on reverse as drawn with
      SMA down, origin top left, x right y down.
    outline_tolerance_mm: 0.1
    pin_1_mm:
    - 2.88
    - 1.5
    pin_10_mm:
    - 3.5
    - 33
    pitch_mm: 2.54
    sma_axis_x_mm: 15.6
    sma_extension_mm: 12.5
    sma_threaded_length_mm: 11.1
    sma_diameter_mm: 6.2
    side_view: 4.2, 11.0 and 12.8 mm assembly dimensions each ±0.1 mm. Do not treat as board thickness.
  study: D7 explicit dimension arrows take precedence over schematic spacing. Shield up, SMA down. Mirror reverse
    X once. Pin 7 at 21 - 2.88 - 6 x 2.54 = 2.88. Fixing holes 8-10 at X 12.42, 14.96, 17.50 and Y 33. G1 800
    px view shows roughly 9 px clear openings against 22 px pitch, hence about 1 mm diameter with several tenths
    uncertainty. Do not assume a screw fit. Thickness 1.2 mm and corner radius 0 mm are study assumptions. Verify
    on sample.
observed_interface:
  reference: Panels 7 and 8, underside, main row left to right starting at 1
  pins:
  - M0
  - M1
  - RXD
  - TXD
  - AUX
  - VCC
  - GND
  auxiliary_left_to_right:
  - 10
  - 9
  - 8
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S175389c539de4543a2109cfae9dea9adJ.pdf
  status: Unverified listing link.
open_questions:
- Verify V8 fixing diameters, stack, mode configuration, logic levels and SMA clearance.
study_review:
  checked: '2026-12-31'
  option: Single E32-433T20D 433 MHz with pictured antenna
  evidence:
  - CDSENET Official Store. Single listing without option selector. G1 radio plus TX433-JKD-20P, G2 EBYTE Version
    V8. Live gallery and eight unlinked panel IDs match capture. Specifications identify 21 x 36 mm, UART and
    SMA-K.
  - D7 drawing gives physical numbering and pin offsets, D8 UART circuit gives signal order. Two tiny rings near
    the G1 corner are separate from the three fixing holes, purpose unknown.
thickness_mm: 1.2
corner_radius_mm: 0
mounting_holes:
- - 1.92
  - -15
- - 4.46
  - -15
- - 7
  - -15
coordinate_system: Component view, mm from upper left, +Y down. Mounting centres from board centre, +Y up.
electronics:
  function: Shielded UART LoRa transceiver.
  placement_assumption: Shield up, SMA pointing down, host pins underneath.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_7_pin agrees in spacing, but fitted
    rear post length and drill pattern unknown. electronic_connector_sma_edge_mount tab pattern unverified.
  unknowns: Check logic levels, fixing holes and RF connector fit.
components:
- item: UART header
  marking: Seven rear posts, D7
  status: unmatched
  quantity: 1
- item: RF module shield
  marking: E32-433T20D Version V8. Internal parts hidden.
  status: unmatched
  quantity: 1
- item: Antenna connector
  marking: SMA-K
  status: unmatched
  quantity: 1
- item: Separate antenna
  marking: TX433-JKD-20P
  status: unmatched
  quantity: 1
interface:
  kind: mixed
  mask: Green
  orientation: Shield up, SMA pointing down, host pins underneath.
  numbering: Local positions in physical order.
  row_order: Top left to right is module 7 through 1.
  placement: Shield up, SMA pointing down, host pins underneath.
  mounting_note: H1 to H3 are module 8 to 10. Estimated clear bores.
  model_note: Drawing only. Copper, drills and strip fit unverified.
  pinout_note: Check logic levels, fixing holes and RF connector fit.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_7
    inventory_item: UART header
    location_only: true
    location_basis: D7 pin 1 inset and pitch. Rear header projected to front.
    face: front
    pad1_mm:
    - 2.88
    - 1.5
    pitch_mm: 2.54
    marker_mm: 1.3
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    signals:
    - GND
    - VCC
    - AUX
    - TXD
    - RXD
    - M1
    - M0
    label_edge: top
  pin_descriptions:
    GND: 7 Ground
    VCC: 6 Supply
    AUX: 5 Module status output
    TXD: 4 UART output
    RXD: 3 UART input
    M1: 2 Mode input 1
    M0: 1 Mode input 0
  survey:
  - - Interface
    - UART and mode pins
  - - Antenna
    - SMA-K down
  - - Host
    - 7 at upper left
  - - Fixings
    - 8 to 10 estimated
  port_label: SMA-K
study_geometry:
  contact_relief_mm: 0.04
  basis: D7 shield approx 139/155 of width and 209/280 of length. Height from 4.2 stack less assumed PCB. SMA
    barrel diameter and extension per D7. Flange and Z illustrative. Rear header envelope estimated from side
    view. Marker relief display only. Antenna omitted.
  boxes:
  - - RFShield
    - silver
    - 10.5
    - 17.1
    - 0
    - 18.8
    - 26.85
    - 3
  - - RearStrip
    - charcoal
    - 10.5
    - 1.5
    - -3.7
    - 17.78
    - 2.5
    - 2.5
  - - Post7
    - silver
    - 2.88
    - 1.5
    - -9.9
    - 0.64
    - 0.64
    - 6.2
  - - Post6
    - silver
    - 5.42
    - 1.5
    - -9.9
    - 0.64
    - 0.64
    - 6.2
  - - Post5
    - silver
    - 7.96
    - 1.5
    - -9.9
    - 0.64
    - 0.64
    - 6.2
  - - Post4
    - silver
    - 10.5
    - 1.5
    - -9.9
    - 0.64
    - 0.64
    - 6.2
  - - Post3
    - silver
    - 13.04
    - 1.5
    - -9.9
    - 0.64
    - 0.64
    - 6.2
  - - Post2
    - silver
    - 15.579999999999998
    - 1.5
    - -9.9
    - 0.64
    - 0.64
    - 6.2
  - - Post1
    - silver
    - 18.12
    - 1.5
    - -9.9
    - 0.64
    - 0.64
    - 6.2
  - - Flange
    - amber
    - 5.4
    - 36.7
    - -3.85
    - 7
    - 1.4
    - 6.5
  shafts:
  - - SMA
    - amber
    - 5.4
    - 48.5
    - -0.6
    - 3.1
    - 11.1
supplementary_reviews:
- checked: '2026-12-31'
  primary: https://www.aliexpress.com/item/1005003527231688.html
  option: Single E32-433T20D 433 MHz with pictured antenna
  question: Are 8 to 10 electrical?
  sources:
  - url: https://www.blizzcartz.com/files/Data%20Sheets/IoT%20and%20Wireless/LoRa_Module/E32-433T20D_Ebyte.pdf#page=8
    status: matched
    match: E32-433T20D 7+3 numbering and UART circuit agree with D7 and D8. V8 suffix not confirmed.
    finding: Ebyte pin table lists 8 to 10 as fixing holes. M0 and M1 select mode. AUX indicates status.
    use: Pin roles only. No inferred drill size or electrical connection to fixings.
  next_check: Confirm holes on V8 sample.
hole_diameter_mm: 1.0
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
| UART header · Seven rear posts, D7 | unmatched |
| RF module shield · E32-433T20D Version V8. Internal parts hidden. | unmatched |
| Antenna connector · SMA-K | unmatched |
| Separate antenna · TX433-JKD-20P | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
