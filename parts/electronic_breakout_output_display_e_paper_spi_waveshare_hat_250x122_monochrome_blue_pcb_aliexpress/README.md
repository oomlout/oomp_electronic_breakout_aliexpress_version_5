<!-- oomp:readme:start -->
# Waveshare 2.13 inch monochrome e-Paper HAT

AI-generated CAD images and instructions. Errors possible.

## Summary

2.13 e-paper Hat

75 location markers. No copper, drills or flex routing.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/e_paper/spi/waveshare/hat/250x122/monochrome/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009775360157.html)

## Details

[oom.lt/21a2eb](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress) · BIP39 **canvas blanket setup case** · MD5-6 `21A2EB`

PCB outline · 65 × 30.2 mm<br>
[Part folder](./) · `electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: e_paper
taxonomy_6: spi
taxonomy_7: waveshare
taxonomy_8: hat
taxonomy_9: 250x122
taxonomy_10: monochrome
taxonomy_11: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N023
webpage_aliexpress: https://www.aliexpress.com/item/1005009775360157.html
part_number_aliexpress: '1005009775360157'
sources: {listing: 'https://www.aliexpress.com/item/1005009775360157.html'}
title: Waveshare 2.13 inch monochrome e-Paper HAT
description: Blue SPI carrier for a black and white 250 by 122 display with Raspberry Pi socket, flex connection
  and cable port.
variant: 2.13 e-paper Hat
identity_evidence: Selected 2.13 e-paper Hat in gallery 14, marked black and white 250 x 122 with cable and
  hardware. Gallery 3 shows it stacked, 7 shows the rear. Exclude case, raw displays and B variants.
listing_review:
  checked: '2026-12-29'
  item: '1005009775360157'
  store: Raspberry Pi Discount Store
  selected_variant: 2.13 e-paper Hat
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Panels 38-39 show 2.13inch e-Paper HAT Rev2.1, 2x20 socket, eight-pin cable connector, flex
      and voltage translator. BS resistor at 0 selects four-line SPI, 1 selects three-line. No independent mounting
      bores apparent.', 'Panel 45 black and white HAT row lists 48.55 x 23.70 mm display, two greys, partial
      refresh and 2 s full. Specification claims partial in 0.3 s and 3.3 V or 5 V.']
  conflicts: [Opening description refers to raw panel without PCB. Gallery 14 explicitly selects the HAT. Rev2.1
      is the pictured carrier marking and does not identify the glass or firmware revision.]
breakout_pcb_width: 65
breakout_pcb_height: 30.2
geometry_evidence: {registration: 'Panel 45 outline for black and white HAT, two greys 250 x 122. Landscape
    rear from panel 38, flex left, Pi socket down. Confirm bare edges and tolerances before use.', scale: 'D41
    x102 to 833 and y100 to 437 arrows at laminate ends. Exclude gold flex beyond x833. D38 x135 to 826 y76
    to 398 about 10.64 px/mm. D38 to D41 approximate 3 mm rounded corners, tangent 32 to 34 px. Board material,
    1.6 thickness and tolerances unverified. No independent holes in D38, stack hardware in G14 not evidence
    of holes.', sockets: 'D38 sockets measured at mating apertures not solder feet. Mean 2.570, cross 2.533.
    A centred 2.54 grid fits within about 0.30 mm per end. D16 display up Pi ports left, red posts at lower
    right. Reflect horizontally for D38, estimate Pi1 at inner left and Pi2 at outer left. Confirm keying physically.
    D38 8 tails 2.016 mean. G7 side opening at top edge. BS option resistor joins centre to 0 near 1.69 spacing.',
  flex: 'D38 24 fingers through translucent fold, y173–297 mean 0.506 mm. x161 is the exposed finger line at
    insertion edge, not the solder row on the opposite side of the latch. Count corroborated by G7 rear joints
    and Waveshare schematic. Model the 0.50 mm contact series about midpoint. G7 shows flex tails on right of
    housing after rotation. Cable exits left. Omit shell tabs as electrical positions. No flex pin 1 assignment.',
  parts: 'D38 rotated counterclockwise reads TI YE08 06K CKV9, consistent with TXB0108. D39 indistinct. TXS0108E
    per reference only. Three B3 or B8 body marks, 680, J3Y and 0 link visible. 103 and 472 resistor readings
    tentative. 8050, AO3401, Si1308EDL, RT9193-33, 3 × MBR0530 are schematic candidates. Confirm controller
    and actual fitted values.'}
observed_interface: {reference: Panel 38 rear upper connector from left to right., row: VCC GND DIN CLK CS DC
    RST BUSY}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S84b26973f8174af5a505a759b2e2d97a4.pdf', status: 'General
    development board manual only, no HAT-specific geometry or pin evidence.'}
open_questions: ['Check rear revision on shipped option, panel controller, connector positions, header offset,
    flex, standoff fit and mounting method.']
study_review: {checked: '2026-12-29', option: 2.13 e-paper Hat, evidence: 'Raspberry Pi Discount Store 1005009775360157.
    Changed Only Case to 2.13 e-paper Hat. G14 zoom black and white 250 × 122. Verified G2–15, G3 stack, G7
    reverse, expanded specs, description, D1–48, six-page general PDF and 43.6 s G1 video sampled every 3 s.
    Capture 20261229T155521910960Z. D18,19,35–37 small panel, cable and hardware icons, D43 store banner checked
    separately. D16 stacked on Pi, D38 and D39 marked Rev2.1. D41 dimensions, D45 table. Exclude B, raw, plus,
    case, touch, D variants. Carrier revision is not the display revision.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005009775360157.html
  option: 2.13 e-paper Hat
  question: What pin assignments and dimensions are specific to this HAT with 8-wire port?
  sources:
  - {url: 'https://files.waveshare.com/upload/5/57/2.13inch_e-Paper_HAT_Schematic.pdf', status: candidate, match: 'Waveshare
      2.13inch e-Paper HAT with P1 Pi, P3 8-pin, 3-way BS, TXS0108E, 68 uH inductor and 24-way flex. No confirmed
      Rev2.1 date or flex end index.', finding: 'P3 from VCC_INT to BUSY, J1 VCC selects three-line and GND
      four-line, J2 labelled PFC24/0.5MM. U2 RT9193-33. Schematic BOM candidates only.', use: 'Compare functions
      of visible connectors. Retain J2 contact list independently of photograph numbering. Do not infer shared
      supply path, fitted SKU or display revision.'}
  - {url: 'https://agelectronica.lat/pdfs/textos/S/SKU12915.PDF', status: matched, match: 'SKU12915 shows same
      Rev2.1 rear, blue board and identical BS and port. May share supplier artwork.', finding: '65 × 30.20
      mm. BUSY described high, as seller states.', use: Corroborate target family only. Not an independent dimension
      or polarity check.}
  - {url: 'https://www.ti.com/ods/sysadd/oa/symlink/txb0108_oa.pdf#page=1', status: candidate, match: 'D38 rotated
      90 counterclockwise reads YE08, 20 leads, TI logo.', finding: TI package addendum lists YE08 for TXB0108PWR
      and other options. Different from TXS0108E in reference circuit., use: 'Retain TXB0108 family candidate
      with no suffix, rating or interchangeability assumption.'}
  - {url: 'https://wiki.diustou.com/en/2.13inch_e-Paper_HAT', status: conflict, match: 'Monochrome 250 × 122
      HAT, 8-way connection. Version may differ.', finding: 'DIN 19 CLK 23 CS 24 DC 22 RST 11 BUSY 18, busy
      low unlike seller.', use: Use connector names and compare BCM functions against schematic. Leave BUSY
      polarity open.}
  next_check: Confirm carrier to Pi P1 physical 1 with continuity, socket axes, switch setting, voltage selection,
    reset and BUSY polarity, glass revision and flex orientation before connection. Measure stack and clearances.
thickness_mm: 1.6
corner_radius_mm: 3
coordinate_system: D38 electronics facing viewer used as front. Flex left, Pi socket below. X right and Y down
  in mm. D41 display horizontally reflected.
photo_metrology:
  views:
  - image: D38 Rev2.1 960 × 469, component view
    option: 2.13 e-paper Hat
    face: front
    straight_on: true
    size_mm: [65, 30.2]
    source: D41 bare outline arrows and HAT text. Pi apertures, SPI tails, BS lands and visible flex fingers
      projected.
    bounds_px: [135, 76, 826, 398]
    error_px: 2
    points_px:
      J1.1: [224, 340]
      J1.2: [252, 340]
      J1.3: [279, 340]
      J1.4: [307, 340]
      J1.5: [334, 340]
      J1.6: [361, 340]
      J1.7: [388, 340]
      J1.8: [415, 340]
      J1.9: [443, 340]
      J1.10: [470, 340]
      J1.11: [497, 340]
      J1.12: [524, 340]
      J1.13: [551, 340]
      J1.14: [579, 340]
      J1.15: [606, 340]
      J1.16: [633, 340]
      J1.17: [660, 340]
      J1.18: [687, 340]
      J1.19: [715, 340]
      J1.20: [743, 340]
      J2.1: [224, 367]
      J2.2: [252, 367]
      J2.3: [279, 367]
      J2.4: [307, 367]
      J2.5: [334, 367]
      J2.6: [361, 367]
      J2.7: [388, 367]
      J2.8: [415, 367]
      J2.9: [443, 367]
      J2.10: [470, 367]
      J2.11: [497, 367]
      J2.12: [524, 367]
      J2.13: [551, 367]
      J2.14: [579, 367]
      J2.15: [606, 367]
      J2.16: [633, 367]
      J2.17: [660, 367]
      J2.18: [687, 367]
      J2.19: [715, 367]
      J2.20: [743, 367]
      J3.1: [408, 162]
      J3.2: [429, 162]
      J3.3: [451, 162]
      J3.4: [472, 162]
      J3.5: [494, 162]
      J3.6: [515, 162]
      J3.7: [536, 162]
      J3.8: [558, 162]
      J4.1: [269, 117]
      J4.2: [287, 117]
      J4.3: [305, 117]
      J5.1: [161, 173]
      J5.2: [161, 178.5]
      J5.3: [161, 184]
      J5.4: [161, 189]
      J5.5: [161, 195]
      J5.6: [161, 200]
      J5.7: [161, 205.5]
      J5.8: [161, 211]
      J5.9: [161, 216]
      J5.10: [161, 222]
      J5.11: [161, 227]
      J5.12: [161, 232.5]
      J5.13: [161, 238]
      J5.14: [161, 243.5]
      J5.15: [161, 249]
      J5.16: [161, 254]
      J5.17: [161, 259.5]
      J5.18: [161, 265]
      J5.19: [161, 270]
      J5.20: [161, 275.5]
      J5.21: [161, 281]
      J5.22: [161, 286]
      J5.23: [161, 291.5]
      J5.24: [161, 297]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16, J1.17, J1.18, J1.19, J1.20]
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16, J2.17, J2.18, J2.19, J2.20]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4, J3.5, J3.6, J3.7, J3.8]
      J4:
        axis: x
        points: [J4.1, J4.2, J4.3]
      J5:
        axis: y
        points: [J5.1, J5.2, J5.3, J5.4, J5.5, J5.6, J5.7, J5.8, J5.9, J5.10, J5.11, J5.12, J5.13, J5.14, J5.15,
          J5.16, J5.17, J5.18, J5.19, J5.20, J5.21, J5.22, J5.23, J5.24]
  corroboration:
  - span: [J5.1, J5.24]
    mm: 11.5
    error_mm: 0.25
    option: 2.13 e-paper Hat
    source: Waveshare schematic J2 FPC24/0.5. Visible lead bank only, orientation tentative.
    independent: true
mounting_holes: []
reference_flex_order:
  source: Waveshare schematic J2 pin 1 through 24. No established correspondence to physical F01 through F24
    in the photo.
  signals: [HLT_CTL, GDR, RESE, VGL, VGH, TSCL, TSDA, BS, BUSY, RST, D/C, CS, SCLK, SDI, VDDIO, VCI, VSS, VDD,
    VPP, VSH, PREVGH, VSL, PREVGL, VCOM]
electronics: {function: Monochrome e-paper display carrier with SPI host interface., placement_assumption: 'Use
    Pi socket apertures and cable exits, looking into component side.', matching_notes: 'No TXB0108, TXS0108E,
    2 × 20 or 24-way 0.5 mm FPC local match in filtered search. electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_8_pin_jst_s8b_ph_sm4_tb
    symbol and footprint but no model, retention and series unverified. No drill or pad geometry assigned.',
  unknowns: 'Verify revision, height, keying, flex folding, BUSY, voltage and switch state.'}
components:
- {item: Pi socket, marking: 2 × 20 SMT, status: unmatched, quantity: 1}
- {item: SPI cable port, marking: 8 pins, status: unmatched, quantity: 1}
- {item: Mode selector, marking: BS 1 / 0, status: unmatched, quantity: 1}
- {item: Display flex, marking: 24 fingers, status: unmatched, quantity: 1}
- {item: Panel, marking: 2.13 inch monochrome, status: unmatched, quantity: 1}
- {item: Translator, marking: 'YE08, TXB0108 candidate', status: unmatched, quantity: 1}
- {item: Regulator, marking: 5 leads, status: unmatched, quantity: 1}
- {item: Transistors, marking: J3Y and small packages, status: unmatched, quantity: 3}
- {item: Diodes, marking: B series marks, status: unmatched, quantity: 3}
- {item: Inductor, marking: '680', status: unmatched, quantity: 1}
- {item: Link resistor, marking: '0', status: unmatched, quantity: 1}
- {item: Capacitors and resistors, marking: Refer to D38, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Electronics up. Flex left. Pi socket along lower edge.
  numbering: Physical rows left to right. Flex top down.
  row_order: Pi inner odds, outer evens, cable, BS, then flex.
  placement: Pi numbering inferred, verify pin one.
  mounting_note: No fixing holes visible. Pi hardware is separate.
  model_note: 75 location markers. No copper, drills or flex routing.
  pinout_note: Pi numbering inferred. Flex indexed from top, not electrical numbering. Check revision and BUSY
    polarity.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_20
    inventory_item: Pi socket
    location_only: true
    location_basis: D38 aperture positions. Pi function reference via P1 and D16 rotated host. Pin one inferred.
      No paddle geometry.
    face: front
    pad1_mm: [8.65, 24.76]
    pitch_mm: 2.54
    marker_mm: 1.1
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    signals: [P1, P3, P5, P7, P9, P11, P13, P15, P17, P19, P21, P23, P25, P27, P29, P31, P33, P35, P37, P39]
    label_edge: bottom
  - ref: J2
    family: contact_row
    id: study_contact_row_20
    inventory_item: Pi socket
    location_only: true
    location_basis: D38 aperture positions. Pi function reference via P1 and D16 rotated host. Pin one inferred.
      No paddle geometry.
    face: front
    pad1_mm: [8.65, 27.3]
    pitch_mm: 2.54
    marker_mm: 1.1
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    signals: [P2, P4, P6, P8, P10, P12, P14, P16, P18, P20, P22, P24, P26, P28, P30, P32, P34, P36, P38, P40]
    label_edge: bottom
  - ref: J3
    family: contact_row
    id: study_contact_row_8
    inventory_item: SPI cable port
    location_only: true
    location_basis: D38 soldered ends. D39 cable body.
    face: front
    pad1_mm: [25.73, 8.07]
    pitch_mm: 2
    marker_mm: 1
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [VCC, GND, DIN, CLK, CS, DC, RST, BUSY]
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_3
    inventory_item: Mode selector
    location_only: true
    location_basis: D38 link left, common and right.
    face: front
    pad1_mm: [12.61, 3.85]
    pitch_mm: 1.69
    marker_mm: 0.9
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [BS1, BS, BS0]
    label_edge: top
  - ref: J5
    family: contact_row
    id: study_contact_row_24
    inventory_item: Display flex
    location_only: true
    location_basis: D38 mating fingers, top down. Physical index only.
    face: front
    pad1_mm: [2.45, 9.16]
    pitch_mm: 0.5
    marker_mm: 0.31
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    signals: [F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11, F12, F13, F14, F15, F16, F17, F18, F19,
      F20, F21, F22, F23, F24]
    label_edge: left
  pin_descriptions: {P1: Pi 1 3V3, P2: Pi 2 5 V, P3: Pi 3 GPIO2 SDA, P4: Pi 4 5 V, P5: Pi 5 GPIO3 SCL, P6: Pi
      6 ground, P7: Pi 7 GPIO4, P8: Pi 8 GPIO14 TX, P9: Pi 9 ground, P10: Pi 10 GPIO15 RX, P11: Pi 11 GPIO17
      reset, P12: Pi 12 GPIO18, P13: Pi 13 GPIO27, P14: Pi 14 ground, P15: Pi 15 GPIO22, P16: Pi 16 GPIO23,
    P17: Pi 17 3V3, P18: Pi 18 GPIO24 busy, P19: Pi 19 GPIO10 MOSI, P20: Pi 20 ground, P21: Pi 21 GPIO9 MISO,
    P22: Pi 22 GPIO25 D/C, P23: Pi 23 GPIO11 SCK, P24: Pi 24 GPIO8 CE0, P25: Pi 25 ground, P26: Pi 26 GPIO7
      CE1, P27: Pi 27 ID data, P28: Pi 28 ID clock, P29: Pi 29 GPIO5, P30: Pi 30 ground, P31: Pi 31 GPIO6, P32: Pi
      32 GPIO12, P33: Pi 33 GPIO13, P34: Pi 34 ground, P35: Pi 35 GPIO19, P36: Pi 36 GPIO16, P37: Pi 37 GPIO26,
    P38: Pi 38 GPIO20, P39: Pi 39 ground, P40: Pi 40 GPIO21, VCC: 'Cable supply, verify', GND: Cable ground,
    DIN: SPI data in, CLK: SPI clock, CS: 'Chip select, low', DC: Data high / cmd low, RST: 'Reset, low', BUSY: 'Busy,
      check polarity', BS1: Three-line option, BS: Mode common, BS0: 'Four-line, fitted', F01: Flex contact
      1 of 24, F02: Flex contact 2 of 24, F03: Flex contact 3 of 24, F04: Flex contact 4 of 24, F05: Flex contact
      5 of 24, F06: Flex contact 6 of 24, F07: Flex contact 7 of 24, F08: Flex contact 8 of 24, F09: Flex contact
      9 of 24, F10: Flex contact 10 of 24, F11: Flex contact 11 of 24, F12: Flex contact 12 of 24, F13: Flex
      contact 13 of 24, F14: Flex contact 14 of 24, F15: Flex contact 15 of 24, F16: Flex contact 16 of 24,
    F17: Flex contact 17 of 24, F18: Flex contact 18 of 24, F19: Flex contact 19 of 24, F20: Flex contact 20
      of 24, F21: Flex contact 21 of 24, F22: Flex contact 22 of 24, F23: Flex contact 23 of 24, F24: Flex contact
      24 of 24}
  survey:
  - [Host, Pi orientation inferred]
  - [Flex, Physical order only]
  - [Link, Four-line pictured]
  - [Check, BUSY and panel ID]
  pin_names: {P1: 3V3, P2: 5V, P3: SDA, P4: 5V, P5: SCL, P6: GND, P7: IO4, P8: TX, P9: GND, P10: RX, P11: RST,
    P12: IO18, P13: IO27, P14: GND, P15: IO22, P16: IO23, P17: 3V3, P18: BUSY, P19: DIN, P20: GND, P21: MISO,
    P22: DC, P23: CLK, P24: CS, P25: GND, P26: CE1, P27: IDSD, P28: IDSC, P29: IO5, P30: GND, P31: IO6, P32: IO12,
    P33: IO13, P34: GND, P35: IO19, P36: IO16, P37: IO26, P38: IO20, P39: GND, P40: IO21}
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  detail_refs: [J5]
  detail_title: Flex
  side_detail: true
study_geometry:
  contact_relief_mm: 0.04
  basis: D38 envelopes from board bounds and D39, G7. Pi contact centres shown under illustrative socket apertures.
    D41 and HAT text projected window. Blank display. Flex path and raised fingers approximated as straight
    sections. No tab slots or moving latch. Verify stack, fold radius, component heights, connector engagement
    and cable space.
  boxes:
  - [Panel, silver, 32.65, 15.08, -2.86, 59.35, 29.45, 1.26]
  - [Window, ivory, 35, 15.01, -3, 48.55, 23.71, 0.14]
  - [FlexTop, amber, 0.32, 15.01, 1.06, 4.69, 12.7, 0.21]
  - [Fold, amber, -2.12, 15.01, -2.36, 0.23, 12.7, 3.63]
  - [FlexBack, amber, 0.52, 15.01, -2.36, 5.1, 12.7, 0.2]
  - [FPC, ivory, 5.87, 15.01, 0, 5.9, 15.87, 2.22]
  - [Latch, charcoal, 7.76, 15.01, 2.22, 2.17, 13.37, 0.47]
  - [Cable, ivory, 32.73, 3.22, 0, 20.73, 6.86, 5.13]
  - [Entry, graphite, 32.73, -0.25, 2.12, 16.87, 0.08, 2.43]
  - [Socket, charcoal, 32.78, 26.03, 0, 50.8, 5.08, 4.53]
  - [PiMid, graphite, 32.78, 26.03, 4.53, 50.8, 1.34, 0.74]
  - [Level, charcoal, 30.1, 16.61, 0.13, 4.52, 6.48, 1.09]
  - [Coil, graphite, 21.44, 20.12, 0, 3.91, 3.78, 2.11]
  - [Zero, charcoal, 15.14, 3.85, 0.25, 1.68, 0.84, 0.49]
  - [BS0, silver, 12.61, 3.85, 0, 0.97, 1.04, 0.25]
  - [D0, charcoal, 21.42, 9.26, 0, 3.41, 1.5, 1.21]
  - [BS1, silver, 14.3, 3.85, 0, 0.97, 1.04, 0.25]
  - [D1, charcoal, 21.42, 12.44, 0, 3.41, 1.5, 1.21]
  - [BS2, silver, 15.99, 3.85, 0, 0.97, 1.04, 0.25]
  - [D2, charcoal, 21.42, 15.62, 0, 3.41, 1.5, 1.21]
  - [Body0, charcoal, 37.7, 16.74, 0, 1.66, 2.86, 1.04]
  - [Body1, charcoal, 42.64, 13.86, 0, 1.65, 2.98, 1.04]
  - [Body2, charcoal, 42.6, 18.77, 0, 2.93, 1.41, 1.04]
  - [Body3, charcoal, 16.42, 20.15, 0, 2.97, 1.43, 1.04]
  - [SpiLeg0, silver, 25.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [SpiLeg1, silver, 27.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [SpiLeg2, silver, 29.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [SpiLeg3, silver, 31.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [SpiLeg4, silver, 33.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [SpiLeg5, silver, 35.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [SpiLeg6, silver, 37.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [SpiLeg7, silver, 39.73, 7.6, 0, 0.74, 2.11, 0.36]
  - [PiRim-1, graphite, 32.78, 23.82, 4.53, 50.8, 0.66, 0.74]
  - [PiCell-1_0, graphite, 7.38, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_1, graphite, 9.92, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_2, graphite, 12.46, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_3, graphite, 15.0, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_4, graphite, 17.54, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_5, graphite, 20.08, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_6, graphite, 22.62, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_7, graphite, 25.16, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_8, graphite, 27.7, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_9, graphite, 30.24, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_10, graphite, 32.78, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_11, graphite, 35.32, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_12, graphite, 37.86, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_13, graphite, 40.4, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_14, graphite, 42.94, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_15, graphite, 45.48, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_16, graphite, 48.02, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_17, graphite, 50.56, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_18, graphite, 53.1, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_19, graphite, 55.64, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiCell-1_20, graphite, 58.18, 24.76, 4.53, 1.36, 1.21, 0.74]
  - [PiLeg-1_0, silver, 8.65, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_1, silver, 11.19, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_2, silver, 13.73, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_3, silver, 16.27, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_4, silver, 18.81, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_5, silver, 21.35, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_6, silver, 23.89, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_7, silver, 26.43, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_8, silver, 28.97, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_9, silver, 31.51, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_10, silver, 34.05, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_11, silver, 36.59, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_12, silver, 39.13, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_13, silver, 41.67, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_14, silver, 44.21, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_15, silver, 46.75, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_16, silver, 49.29, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_17, silver, 51.83, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_18, silver, 54.37, 22.91, 0, 0.88, 1.39, 0.29]
  - [PiLeg-1_19, silver, 56.91, 22.91, 0, 0.88, 1.39, 0.29]
  - [TranslatorLeg-1_0, silver, 27.26, 13.68, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_1, silver, 27.26, 14.33, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_2, silver, 27.26, 14.98, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_3, silver, 27.26, 15.63, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_4, silver, 27.26, 16.28, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_5, silver, 27.26, 16.93, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_6, silver, 27.26, 17.58, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_7, silver, 27.26, 18.23, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_8, silver, 27.26, 18.88, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg-1_9, silver, 27.26, 19.53, 0, 1.37, 0.27, 0.3]
  - [PiRim1, graphite, 32.78, 28.24, 4.53, 50.8, 0.66, 0.74]
  - [PiCell1_0, graphite, 7.38, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_1, graphite, 9.92, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_2, graphite, 12.46, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_3, graphite, 15.0, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_4, graphite, 17.54, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_5, graphite, 20.08, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_6, graphite, 22.62, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_7, graphite, 25.16, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_8, graphite, 27.7, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_9, graphite, 30.24, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_10, graphite, 32.78, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_11, graphite, 35.32, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_12, graphite, 37.86, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_13, graphite, 40.4, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_14, graphite, 42.94, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_15, graphite, 45.48, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_16, graphite, 48.02, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_17, graphite, 50.56, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_18, graphite, 53.1, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_19, graphite, 55.64, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiCell1_20, graphite, 58.18, 27.3, 4.53, 1.36, 1.21, 0.74]
  - [PiLeg1_0, silver, 8.65, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_1, silver, 11.19, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_2, silver, 13.73, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_3, silver, 16.27, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_4, silver, 18.81, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_5, silver, 21.35, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_6, silver, 23.89, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_7, silver, 26.43, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_8, silver, 28.97, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_9, silver, 31.51, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_10, silver, 34.05, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_11, silver, 36.59, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_12, silver, 39.13, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_13, silver, 41.67, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_14, silver, 44.21, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_15, silver, 46.75, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_16, silver, 49.29, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_17, silver, 51.83, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_18, silver, 54.37, 29.15, 0, 0.88, 1.39, 0.29]
  - [PiLeg1_19, silver, 56.91, 29.15, 0, 0.88, 1.39, 0.29]
  - [TranslatorLeg1_0, silver, 32.94, 13.68, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_1, silver, 32.94, 14.33, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_2, silver, 32.94, 14.98, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_3, silver, 32.94, 15.63, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_4, silver, 32.94, 16.28, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_5, silver, 32.94, 16.93, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_6, silver, 32.94, 17.58, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_7, silver, 32.94, 18.23, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_8, silver, 32.94, 18.88, 0, 1.37, 0.27, 0.3]
  - [TranslatorLeg1_9, silver, 32.94, 19.53, 0, 1.37, 0.27, 0.3]
  - [Flex0, yellow, 0.37, 9.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail0, silver, 8.91, 9.16, 0, 1.08, 0.21, 0.2]
  - [Flex1, yellow, 0.37, 9.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail1, silver, 8.91, 9.66, 0, 1.08, 0.21, 0.2]
  - [Flex2, yellow, 0.37, 10.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail2, silver, 8.91, 10.16, 0, 1.08, 0.21, 0.2]
  - [Flex3, yellow, 0.37, 10.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail3, silver, 8.91, 10.66, 0, 1.08, 0.21, 0.2]
  - [Flex4, yellow, 0.37, 11.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail4, silver, 8.91, 11.16, 0, 1.08, 0.21, 0.2]
  - [Flex5, yellow, 0.37, 11.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail5, silver, 8.91, 11.66, 0, 1.08, 0.21, 0.2]
  - [Flex6, yellow, 0.37, 12.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail6, silver, 8.91, 12.16, 0, 1.08, 0.21, 0.2]
  - [Flex7, yellow, 0.37, 12.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail7, silver, 8.91, 12.66, 0, 1.08, 0.21, 0.2]
  - [Flex8, yellow, 0.37, 13.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail8, silver, 8.91, 13.16, 0, 1.08, 0.21, 0.2]
  - [Flex9, yellow, 0.37, 13.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail9, silver, 8.91, 13.66, 0, 1.08, 0.21, 0.2]
  - [Flex10, yellow, 0.37, 14.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail10, silver, 8.91, 14.16, 0, 1.08, 0.21, 0.2]
  - [Flex11, yellow, 0.37, 14.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail11, silver, 8.91, 14.66, 0, 1.08, 0.21, 0.2]
  - [Flex12, yellow, 0.37, 15.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail12, silver, 8.91, 15.16, 0, 1.08, 0.21, 0.2]
  - [Flex13, yellow, 0.37, 15.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail13, silver, 8.91, 15.66, 0, 1.08, 0.21, 0.2]
  - [Flex14, yellow, 0.37, 16.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail14, silver, 8.91, 16.16, 0, 1.08, 0.21, 0.2]
  - [Flex15, yellow, 0.37, 16.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail15, silver, 8.91, 16.66, 0, 1.08, 0.21, 0.2]
  - [Flex16, yellow, 0.37, 17.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail16, silver, 8.91, 17.16, 0, 1.08, 0.21, 0.2]
  - [Flex17, yellow, 0.37, 17.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail17, silver, 8.91, 17.66, 0, 1.08, 0.21, 0.2]
  - [Flex18, yellow, 0.37, 18.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail18, silver, 8.91, 18.16, 0, 1.08, 0.21, 0.2]
  - [Flex19, yellow, 0.37, 18.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail19, silver, 8.91, 18.66, 0, 1.08, 0.21, 0.2]
  - [Flex20, yellow, 0.37, 19.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail20, silver, 8.91, 19.16, 0, 1.08, 0.21, 0.2]
  - [Flex21, yellow, 0.37, 19.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail21, silver, 8.91, 19.66, 0, 1.08, 0.21, 0.2]
  - [Flex22, yellow, 0.37, 20.16, 1.27, 4.54, 0.18, 0.027]
  - [Tail22, silver, 8.91, 20.16, 0, 1.08, 0.21, 0.2]
  - [Flex23, yellow, 0.37, 20.66, 1.27, 4.54, 0.18, 0.027]
  - [Tail23, silver, 8.91, 20.66, 0, 1.08, 0.21, 0.2]
  - [Passive0_0, ivory, 12.27, 7.68, 0, 2.09, 0.93, 0.68]
  - [Passive0_1, ivory, 12.27, 9.54, 0, 2.09, 0.93, 0.68]
  - [Passive0_2, ivory, 12.27, 11.4, 0, 2.09, 0.93, 0.68]
  - [Passive0_3, ivory, 12.27, 13.26, 0, 2.09, 0.93, 0.68]
  - [Passive0_4, ivory, 12.27, 15.12, 0, 2.09, 0.93, 0.68]
  - [Passive0_5, ivory, 12.27, 16.98, 0, 2.09, 0.93, 0.68]
  - [Passive0_6, charcoal, 12.27, 18.84, 0, 2.09, 0.93, 0.68]
  - [Passive0_7, charcoal, 12.27, 20.7, 0, 2.09, 0.93, 0.68]
  - [Passive1_0, ivory, 16.35, 7.68, 0, 2.09, 0.93, 0.68]
  - [Passive1_1, ivory, 16.35, 9.54, 0, 2.09, 0.93, 0.68]
  - [Passive1_2, ivory, 16.35, 11.4, 0, 2.09, 0.93, 0.68]
  - [Passive1_3, ivory, 16.35, 13.26, 0, 2.09, 0.93, 0.68]
  - [Passive1_4, ivory, 16.35, 15.12, 0, 2.09, 0.93, 0.68]
  - [Passive1_5, ivory, 16.35, 16.98, 0, 2.09, 0.93, 0.68]
  - [Passive2_0, charcoal, 46.56, 11.45, 0, 2.09, 0.93, 0.68]
  - [Passive2_1, charcoal, 46.56, 13.31, 0, 2.09, 0.93, 0.68]
  - [Passive2_2, charcoal, 46.56, 15.17, 0, 2.09, 0.93, 0.68]
  - [Passive2_3, charcoal, 46.56, 17.03, 0, 2.09, 0.93, 0.68]
  - [Passive2_4, charcoal, 46.56, 18.89, 0, 2.09, 0.93, 0.68]
  - [Passive2_5, charcoal, 46.56, 20.75, 0, 2.09, 0.93, 0.68]
  - [Passive3_0, ivory, 37.71, 13.92, 0, 2.09, 0.93, 0.68]
  - [Passive4_0, ivory, 37.71, 19.52, 0, 2.09, 0.93, 0.68]
  - [Passive4_1, ivory, 37.71, 21.38, 0, 2.09, 0.93, 0.68]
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
| Pi socket · 2 × 20 SMT | unmatched |
| SPI cable port · 8 pins | unmatched |
| Mode selector · BS 1 / 0 | unmatched |
| Display flex · 24 fingers | unmatched |
| Panel · 2.13 inch monochrome | unmatched |
| Translator · YE08, TXB0108 candidate | unmatched |
| Regulator · 5 leads | unmatched |
| Transistors · J3Y and small packages | unmatched |
| Diodes · B series marks | unmatched |
| Inductor · 680 | unmatched |
| Link resistor · 0 | unmatched |
| Capacitors and resistors · Refer to D38 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
