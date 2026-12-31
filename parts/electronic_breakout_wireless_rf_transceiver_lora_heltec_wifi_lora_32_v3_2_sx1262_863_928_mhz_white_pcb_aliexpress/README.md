<!-- oomp:readme:start -->
# Heltec WiFi LoRa 32 V3.2, 863–928 MHz

AI-generated CAD images and instructions. Errors possible.

## Summary

1PC, 863-928MHz

Contact locations and board outline are illustrative. No copper or drill sizes are established.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/rf_transceiver/lora/heltec_wifi_lora_32_v3_2/sx1262/863_928_mhz/white_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012465277597.html)

## Details

[oom.lt/692ac0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_lora_heltec_wifi_lora_32_v3_2_sx1262_863_928_mhz_white_pcb_aliexpress) · BIP39 **hard figure dance chapter** · MD5-6 `692AC0`

PCB outline · 50.2 × 25.5 mm<br>
[Part folder](./) · `electronic_breakout_wireless_rf_transceiver_lora_heltec_wifi_lora_32_v3_2_sx1262_863_928_mhz_white_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: rf_transceiver
taxonomy_5: lora
taxonomy_6: heltec_wifi_lora_32_v3_2
taxonomy_7: sx1262
taxonomy_8: 863_928_mhz
taxonomy_9: white_pcb
taxonomy_14: aliexpress
intake_queue_id: N035
webpage_aliexpress: https://www.aliexpress.com/item/1005012465277597.html
part_number_aliexpress: '1005012465277597'
sources:
  listing: https://www.aliexpress.com/item/1005012465277597.html
title: Heltec WiFi LoRa 32 V3.2, 863–928 MHz
description: White LoRa development board with OLED, USB-C, PRG and RST buttons and an external antenna
  connection.
variant: 1PC, 863-928MHz
identity_evidence: 1PC, 863-928MHz. Gallery 7 and panel 11 show V3 and V3.2 on the projecting end. Distinct
  OLED and two long rows distinguish from standalone radio modules.
listing_review:
  checked: '2026-12-29'
  item: '1005012465277597'
  store: JUYOFA Store
  selected_variant: 1PC, 863-928MHz
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller names ESP32-S3FN8, SX1262, CP2102, IPEX V1, SH1.25 two-pin battery connection and 0.96 inch
    128 by 64 display.
  - Panel 10 labels 33.28 and 27.28 mm display lengths, 18.56 mm height, 10.2 mm assembly thickness and
    5 mm display projection. Two loose 18-pin strips, lead and antenna pictured.
  conflicts:
  - Title specifies 915 MHz, option covers 863–928 MHz. Shared option photo cannot establish antenna tuning.
    Panels 8 and 9 did not load.
breakout_pcb_width: 50.2
breakout_pcb_height: 25.5
geometry_evidence:
  registration: Description drawing 10, USB left OLED up, spans to projecting right edge excluding USB.
    Tolerance unstated. Verify V3.2 contour against drawing marked V3.
  estimate: Nominal 50.2 x 25.5 mm seller V3 drawing, with approximate 3.4 mm end inset and 1.2 mm edge
    inset read from the rear V3.2 photo. Row pitch 2.54 mm from loose headers. Straight rectangular outline
    omits end chamfers. Assumed 1.6 mm thickness and zero radius pending measurement. Contact markers
    do not establish copper or drilled fit.
observed_interface:
  reference: Seller drawing 10 and packing list.
  rows: 2
  positions_per_row: 18
  pitch_mm: 2.54
  span_mm: 43.18
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S519a9e9adef14ce68863634c2d6869868.pdf
  status: Unverified listing link.
open_questions:
- Check V3.2 pin map, endpoints, row spacing, drill sizes, stepped contour, underside clearances and manual
  revision. Confirm the RF variant from matching evidence.
study_review:
  checked: '2026-12-29'
  option: 1PC, 863-928MHz
  evidence: Live JUYOFA Store listing displays the 1PC and 863-928MHz options. The main image shows the
    white Heltec V3.2 board with USB-C, OLED, two long contact rows, separate headers and antenna.
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005012465277597.html
  option: 1PC, 863-928MHz
  question: Find the rear pin labels and geometry for the V3.2 board.
  sources:
  - url: https://www.rigpix.com/rfboards/heltec_wifilora32v3hf.htm
    status: candidate
    match: V3.2 white board with OLED, USB-C, two 18-contact rows and 863-928 MHz range. Compare both
      faces and connector orientation before using individual details.
    finding: Front and rear photographs, nominal overall dimensions of 50 by 26 by 10 mm and a linked
      V3.2 manual.
    use: Candidate pin-label and dimensional corroboration, subject to comparison with the selected listing.
  next_check: Compare each rear label and the board contour with the selected listing, then map the contacts
    to the source interface.
candidate_rear_labels:
  source: https://www.rigpix.com/rfboards/heltec_v3_2_back_lrg.jpg
  orientation: Rear face viewed directly, USB at right. Reverse the row directions when mapping to the
    front face with USB at left.
  top_left_to_right:
  - '7'
  - '6'
  - '5'
  - '4'
  - '3'
  - '2'
  - '1'
  - '38'
  - '39'
  - '40'
  - '41'
  - '42'
  - '45'
  - '46'
  - '37'
  - 3V3
  - 3V3
  - GND
  bottom_left_to_right:
  - '19'
  - '20'
  - '21'
  - '26'
  - '48'
  - '47'
  - '33'
  - '34'
  - '35'
  - '36'
  - '0'
  - RST
  - TX
  - RX
  - Ve
  - Ve
  - 5V
  - GND
  qualification: Read from the reference photograph. Compare against the selected listing and verify duplicated
    power labels and physical orientation before treating as a final pinout.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Front face, USB-C left, +x right and +y down. Two contact rows described left to right.
electronics:
  function: ESP32-S3 Wi-Fi and LoRa development board with OLED
  placement_assumption: Loose headers omitted. OLED shown on front, controller and USB bridge on rear.
  matching_notes: Seller identifies ESP32-S3FN8, SX1262 and CP2102. Exact component markings require a
    sample.
  unknowns: PCB thickness, contact drills, antenna tuning, power path and component packages unverified.
components:
- item: Header contacts
  quantity: 36
  marking: 18 contacts on each long edge
  status: unmatched
- item: OLED display
  quantity: 1
  marking: Heltec display
  status: unmatched
- item: Controller
  quantity: 1
  marking: ESP32-S3 claimed
  status: unmatched
- item: Radio
  quantity: 1
  marking: SX1262 claimed
  status: unmatched
- item: USB connector
  quantity: 1
  marking: USB-C
  status: unmatched
interface:
  kind: mixed
  mask: White
  orientation: Front face, USB-C left and display up.
  numbering: Each row left to right.
  row_order: J1 top, J2 bottom. Rear reference mirrored to front.
  placement: Loose headers excluded.
  mounting_note: No separate PCB mounting holes identified. Visible screw heads retain the display assembly,
    their function and hole sizes remain unverified.
  model_note: Contact locations and board outline are illustrative. No copper or drill sizes are established.
  pinout_note: Rear V3.2 candidate labels are mirrored to front; check label order, electrical functions
    and duplicated supply contacts on a sample.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_18
    inventory_item: Header contacts
    location_only: true
    location_basis: Approximate from V3.2 rear image and seller nominal outline. Loose 2.54 mm headers
      in selected listing.
    face: front
    pad1_mm:
    - 3.4
    - 1.2
    pitch_mm: 2.54
    marker_mm: 0.8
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    signals:
    - J1P1
    - J1P2
    - J1P3
    - J1P4
    - J1P5
    - J1P6
    - J1P7
    - J1P8
    - J1P9
    - J1P10
    - J1P11
    - J1P12
    - J1P13
    - J1P14
    - J1P15
    - J1P16
    - J1P17
    - J1P18
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_18
    inventory_item: Header contacts
    location_only: true
    location_basis: Approximate from V3.2 rear image and seller nominal outline. Loose 2.54 mm headers
      in selected listing.
    face: front
    pad1_mm:
    - 3.4
    - 24.3
    pitch_mm: 2.54
    marker_mm: 0.8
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
    - 8
    - 9
    - 10
    - 11
    - 12
    - 13
    - 14
    - 15
    - 16
    - 17
    - 18
    signals:
    - J2P1
    - J2P2
    - J2P3
    - J2P4
    - J2P5
    - J2P6
    - J2P7
    - J2P8
    - J2P9
    - J2P10
    - J2P11
    - J2P12
    - J2P13
    - J2P14
    - J2P15
    - J2P16
    - J2P17
    - J2P18
    label_edge: bottom
  pin_names:
    J1P1: GND
    J1P2: 5V
    J1P3: Ve
    J1P4: Ve
    J1P5: RX
    J1P6: TX
    J1P7: RST
    J1P8: '0'
    J1P9: '36'
    J1P10: '35'
    J1P11: '34'
    J1P12: '33'
    J1P13: '47'
    J1P14: '48'
    J1P15: '26'
    J1P16: '21'
    J1P17: '20'
    J1P18: '19'
    J2P1: GND
    J2P2: 3V3
    J2P3: 3V3
    J2P4: '37'
    J2P5: '46'
    J2P6: '45'
    J2P7: '42'
    J2P8: '41'
    J2P9: '40'
    J2P10: '39'
    J2P11: '38'
    J2P12: '1'
    J2P13: '2'
    J2P14: '3'
    J2P15: '4'
    J2P16: '5'
    J2P17: '6'
    J2P18: '7'
  pin_descriptions:
    J1P1: Printed GND on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P2: Printed 5V on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P3: Printed Ve on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P4: Printed Ve on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P5: Printed RX on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P6: Printed TX on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P7: Printed RST on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P8: Printed 0 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P9: Printed 36 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P10: Printed 35 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P11: Printed 34 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P12: Printed 33 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P13: Printed 47 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P14: Printed 48 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P15: Printed 26 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P16: Printed 21 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P17: Printed 20 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J1P18: Printed 19 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P1: Printed GND on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P2: Printed 3V3 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P3: Printed 3V3 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P4: Printed 37 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P5: Printed 46 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P6: Printed 45 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P7: Printed 42 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P8: Printed 41 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P9: Printed 40 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P10: Printed 39 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P11: Printed 38 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P12: Printed 1 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P13: Printed 2 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P14: Printed 3 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P15: Printed 4 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P16: Printed 5 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P17: Printed 6 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
    J2P18: Printed 7 on the candidate V3.2 rear image; verify orientation and function on the delivered
      board.
  survey:
  - - Orientation
    - USB-C left
  - - Rows
    - Two 18-position rows
  - - Display
    - OLED on front
  - - Scope
    - Provisional contacts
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
| Header contacts · 18 contacts on each long edge | unmatched |
| OLED display · Heltec display | unmatched |
| Controller · ESP32-S3 claimed | unmatched |
| Radio · SX1262 claimed | unmatched |
| USB connector · USB-C | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
