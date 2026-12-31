<!-- oomp:readme:start -->
# Waveshare 2.9 inch monochrome e-Paper Module Rev2.1

AI-generated CAD images and instructions. Errors possible.

## Summary

2.9inch e-Paper Module, black and white

Listing only. Board dimensions, pin assignments and component matches are still open.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/e_paper/spi/waveshare/module/296x128/monochrome/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007907871888.html)

## Details

[oom.lt/6bf5b8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_e_paper_spi_waveshare_module_296x128_monochrome_blue_pcb_aliexpress) · BIP39 **hip punch almost avoid** · MD5-6 `6BF5B8`

PCB outline · 89.5 × 38 mm<br>
[Part folder](./) · `electronic_breakout_output_display_e_paper_spi_waveshare_module_296x128_monochrome_blue_pcb_aliexpress`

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
taxonomy_8: module
taxonomy_9: 296x128
taxonomy_10: monochrome
taxonomy_11: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N046
webpage_aliexpress: https://www.aliexpress.com/item/1005007907871888.html
part_number_aliexpress: '1005007907871888'
sources:
  listing: https://www.aliexpress.com/item/1005007907871888.html
title: Waveshare 2.9 inch monochrome e-Paper Module Rev2.1
description: Blue 296×128 display module with a cable connection and selectable three-wire or four-wire
  SPI.
variant: 2.9inch e-Paper Module, black and white
identity_evidence: Single black and white module. Zoomed gallery 2 reads Waveshare, Rev2.1, 296×128 Pixel.
  Eight-position cable connector and no GPIO socket, unlike the registered 250×122 HAT.
listing_review:
  checked: '2026-12-29'
  item: '1005007907871888'
  store: Raspberry Pi Store
  selected_variant: 2.9inch e-Paper Module, black and white
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - BS table maps 1 to 3-line SPI and 0 to 4-line SPI. Seller supplies a PH2.0 8-pin 20 cm cable and lists
    3.3 or 5 V with translator.
  - Seller wiki reference www.waveshare.com/wiki/2.9inch_e-Paper_Module. Check version before use.
  conflicts:
  - Brand field cbhioarpd conflicts with board logo. Claimed 0.138 mm pitch does not reproduce stated
    66.89 × 29.05 mm display area at 296 × 128.
breakout_pcb_width: 89.5
breakout_pcb_height: 38
geometry_evidence:
  registration: Seller text and dimensioned panel 1, display face with flex recess at left. Millimetres,
    tolerances unspecified.
  reference: Waveshare manual corroborates nominal 89.5 by 38 mm driver board. Rear connector row position
    estimated from seller gallery 2 and mirrored to the front view; pitch 2 mm from manufacturer connector
    description. Rectangular outline omits the flex recess. 1.6 mm thickness and square corners are illustrative.
    Verify holes, recess, actual connector positions and thickness.
outline_observations:
  reference: Panel 1 using top left origin, +x right, +y down.
  top_right_hole_centre_mm:
  - 87
  - 2.5
  top_right_radius_mm: 1
  left_recess_start_mm: 10.5
  left_recess_length_mm: 16.5
  hole_count: 4
observed_interface:
  reference: Gallery 2 reverse, white plug left. Functions from seller table.
  top_down: BUSY RST DC CS CLK DIN GND VCC
  signals:
    BUSY: Active-high busy output
    RST: Active-low external reset
    DC: High for data, low for command
    CS: Active-low select
    CLK: SPI clock
    DIN: SPI MOSI
    GND: Ground
    VCC: Module supply
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S333e9ffd73b649e0b007ed91f687e476Q.pdf
  status: Unverified listing link.
open_questions:
- Verify drill diameter and all offsets, bottom radii, recess depth and fillets, thickness, flex and cable
  envelopes, panel generation and manual.
study_review:
  checked: '2026-12-29'
  option: 2.9inch e-Paper Module, black and white
  evidence: Live Raspberry Pi Store listing shows the blue Waveshare 296 by 128 black-and-white module,
    with display flex at left and four visible corner fasteners. The single product has no variant selector.
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005007907871888.html
  option: 2.9inch e-Paper Module, black and white
  question: Check outline, connector and pixel pitch against the manufacturer.
  sources:
  - url: https://www.waveshare.com/wiki/2.9inch_e-Paper_Module_Manual
    status: matched
    match: 2.9 inch 296 by 128 monochrome module, 89.5 by 38 mm driver board and eight-pin cable. The
      selected listing shows Rev2.1.
    finding: Manufacturer gives 89.5 by 38 mm board, 66.89 by 29.05 mm active area, pixel pitch 0.227
      by 0.226 mm and a 2 mm pitch eight-pin cable socket. Screen and driver board revisions are separate.
    use: Outline, cable connector pitch and display geometry corroboration. Retain seller conflict about
      0.138 mm pixel pitch.
  next_check: Check selected board revision and physical connector joints and mounting holes against a
    sample.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Display face up, flex recess left; +X right, +Y down. Rear image mirrored to this view.
electronics:
  function: Monochrome 296 by 128 e-paper display with SPI driver board.
  placement_assumption: Display on front and cable connector on rear.
  matching_notes: Seller rear photograph shows Rev2.1; manufacturer documents multiple panel generations.
  unknowns: Actual panel generation, cable pin polarity, mounting bores and exact connector position require
    verification.
components:
- item: Cable contacts
  quantity: 8
  marking: BUSY RST DC CS CLK DIN GND VCC
  status: unmatched
- item: Display
  quantity: 1
  marking: Waveshare 2.9 inch 296x128
  status: unmatched
- item: Driver board
  quantity: 1
  marking: Rev2.1 in seller photograph
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Display face up, flex recess left; connector is on rear near right edge.
  numbering: Rear connector top to bottom, projected to front.
  row_order: BUSY RST DC CS CLK DIN GND VCC
  placement: Contact markers only, no cable or socket body.
  mounting_note: Four corner fasteners are visible. Bore sizes and all centre offsets remain unverified,
    so holes are omitted.
  model_note: Nominal rectangular outline and approximate connector positions. Flex recess and mounting
    details omitted.
  pinout_note: Check connector orientation and panel generation before wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    inventory_item: Cable contacts
    location_only: true
    location_basis: Rear gallery photo and nominal 2 mm connector pitch. Projected into display-face coordinates,
      actual joint centres require verification.
    face: back
    pad1_mm:
    - 87.5
    - 11.4
    pitch_mm: 2
    marker_mm: 0.8
    angle: 0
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
    signals:
    - BUSY
    - RST
    - DC
    - CS
    - CLK
    - DIN
    - GND
    - VCC
    label_edge: right
  pin_descriptions:
    BUSY: Busy status output. Confirm polarity for the screen revision.
    RST: External reset input, active low according to seller.
    DC: Data or command select.
    CS: SPI chip select, active low.
    CLK: SPI clock input.
    DIN: SPI data input, MOSI.
    GND: Ground return.
    VCC: Module supply; verify board revision and supply compatibility.
  survey:
  - - Orientation
    - Flex at left
  - - Screen
    - 296 x 128
  - - Rear cable
    - Eight positions
  - - Scope
    - Approximate connector
```
</details>

## Parts

No component survey is available yet.

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. No assembly instructions have been verified.
<!-- oomp:readme:end -->
