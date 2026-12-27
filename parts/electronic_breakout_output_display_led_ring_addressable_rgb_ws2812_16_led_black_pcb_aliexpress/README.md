<!-- oomp:readme:start -->
# WS2812 addressable RGB LED ring, 16 LEDs

AI-generated CAD images and instructions. Errors possible.

## Summary

16LED option, black PCB

Four rear markers only. LEDs and rim bores omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/led_ring/addressable_rgb/ws2812/16_led/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009175897882.html)

## Details

[oom.lt/293af2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress) · BIP39 **circle stuff must icon** · MD5-6 `293AF2`

PCB outline · 68 × 68 mm<br>
[Part folder](./) · `electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: led_ring
taxonomy_6: addressable_rgb
taxonomy_7: ws2812
taxonomy_8: 16_led
taxonomy_9: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 42
webpage_aliexpress: https://www.aliexpress.com/item/1005009175897882.html
part_number_aliexpress: '1005009175897882'
sources:
  listing: https://www.aliexpress.com/item/1005009175897882.html
title: WS2812 addressable RGB LED ring, 16 LEDs
description: Black PCB ring with 16 individually addressable RGB LEDs.
variant: 16LED option, black PCB
identity_evidence: Seller title identifies WS2812 and selected option says 16LED;
  selected image shows a black ring with sixteen LED packages.
listing_review:
  checked: '2026-12-22'
  item: '1005009175897882'
  store: Cityking Store
  selected_variant: 16LED
  source: Exact AliExpress listing in visible in-app browser, selected option and
    expanded description.
  observations:
  - Seller distinguishes 8, 12, 16 and 24 LED options.
  - Seller describes 5 V supply and data input and output for chaining.
  conflicts: []
open_questions:
- Measure outside and inside diameters, thickness, connection pad labels and LED orientation
  on the selected 16 LED ring; neither diameter was established in visible listing
  evidence.
- Confirm the exact WS2812 subvariant and electrical limits.
study_review:
  checked: '2026-12-27'
  option: 16LED
  cache: web_aliexpress/20261227T143934707301Z
  evidence:
  - Cityking Store item 1005009175897882. Selected 16LED, ten gallery images, eight description panels, specifications and two-page generic consumer manual.
  - Gallery 10 shows sixteen LEDs, four openings at alternating three and five intervals and outer passives. Gallery 2 lower right instead shows six contacts including IN and OUT. Exclude that artwork.
  - Gallery 4 and panel 3 show WCMCU-2812B-8. Panel 8 only shows part of a reverse with four pads. Neither establishes the selected rear. Description mentions 5 V and chaining.
  - Matching WCMCU-2812B-16 comparison supplies the conditional pad map and diameter estimates. Current outline generator supports annuli.
  uncertainty: Reference match by geometry only. Confirm rear revision and all sizes on the delivered ring.
previous_study_review:
  checked: '2026-12-23'
  option: 16LED
  evidence:
  - Selected option image shows a black annular ring populated with 16 LED packages,
    distinct from 8, 12 and 24 options.
  - Seller description mentions 5 V, ground, data input and chained data output; it
    does not show the selected ring reverse or identify contact locations and copper.
  - No selected-ring inner or outer diameters or contact dimensions are stated. Existing
    study generator supports rectangular boards rather than an annular outline.
  blocker: Obtain selected-ring inner/outer diameter, thickness, both faces with all
    contact labels and centers, and LED positions. Implement and test annular PCB,
    3D, pinout and dimension drawing support.
recovery_attempts:
  - checked: '2026-12-23'
    option: 16LED
    images: 'Exact configured listing selected option image and expanded seller description.'
    observations: 'The selected image shows sixteen LEDs on a black annulus. The description identifies 5 V, ground, data in and data out generally, but supplies no inner or outer diameter arrows and no selected reverse pad map.'
    limits: 'Neither metric diameter nor the number, positions and physical labels of the selected ring contacts can be inferred from equal LED spacing or another LED-count image.'
    needed: 'Measured inner and outer PCB diameters and thickness, plus clear selected-ring reverse image with all pad centres and labels.'
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005009175897882.html
  option: 16LED
  question: Which sixteen-package ring has this opening spacing and annulus, and where are its contacts?
  sources:
  - url: https://www.adrirobot.it/anello-ring-12-led-rgb-ws2812/
    status: matched
    match: >-
      Despite the URL, the tested ring has sixteen emitters. Black board, three then five
      LED intervals between successive openings, capacitors outside the LED row, and
      same narrow band. Article says WCMCU-WS2812B-16, actual rear says WCMCU-2812B-16.
    finding: Outer diameter 68 +/- 1 mm, inner diameter 54 +/- 1 mm. Listed 3.1 mm thickness is not identified as bare laminate.
    use: Nominal diameters for drawing only. Tolerances belong to reference, not a Cityking guarantee.
  - url: https://www.adrirobot.it/wp-content/uploads/2022/10/LED_RGB_ring_dettaglio-anello.jpg
    status: matched
    match: Component side with four openings, short chord vertical. Rotate one quarter turn to compare.
    finding: Sixteen LED packages with outer passives and small remnants at the rim. Opening aspect matches selected picture.
    use: Estimate four reference centres using the outside circle. No indexed LED origin inferred.
  - url: https://www.adrirobot.it/wp-content/uploads/2022/10/LED_RGB_ring_cavo.jpg
    status: matched
    match: Short chord on top, WCMCU-2812B-16 at bottom. Same four openings and relative inner diameter.
    finding: Exactly four rectangles to right of void, DI, 5V, GND and DO descending.
    use: Reflect once to component view. Pad locations and labels conditional on this revision.
  - url: https://www.adrirobot.it/wp-content/uploads/2022/10/LED_RGB_ring_dettaglio.jpg
    status: matched
    match: Right side contact detail with the same legends.
    finding: Three leads fitted with DO free on test sample.
    use: Legend check only. Do not assume cable supplied.
  - url: https://www.adrirobot.it/wp-content/uploads/2022/10/LED_RGB_ring_tipologie.jpg
    status: conflict
    match: Nested rings with inward passives and connecting tabs.
    finding: Different assembly.
    use: Exclude these photos and the article's unrelated PCB design from scaling.
  next_check: Confirm the delivered reverse legend, openings, breakaway tabs and diameters before any fit work.
geometry_evidence:
  basis: >-
    Reference photos under web_aliexpress/20261227_supplementary. In LED_RGB_ring_dettaglio-anello.jpg
    (640 by 360, +/-2 px), opening centres clockwise from top left
    [[207,104],[435,102],[444,259],[199,258]]. Treat as corners of a centred
    rectangle. Map to (+/-1,+/-1) by homography. Fit squared half-spans a,b by
    least squares on a*x*x + b*y*y = 34^2 at outer rim
    [[173,185],[320,42],[471,185],[322,333]]. Gives half-spans 27.01 and 18.22 mm.
    Independent inner rim [[203,185],[320,69],[440,185],[322,302]] yields radii
    27.00 to 27.53 mm. Rear image same calculation gives 18.11 and 27.00 mm.
    Selected front image independently gives 18.13 and 27.04 mm using apparent
    extrema [[363,630],[624,423],[889,630],[620,859]] for radial fit only.
  registration: >-
    Use rear frame half-spans 18.1 and 27 mm. Opening offsets approximately
    (+/-18.1,+/-27) mm. Four centres are controls, not independent checks.
    Compare actual rim points along rectified axes, not the extrema of a rotated
    ellipse (those underestimate spans at about 65 mm). Hold out the interior
    horizontal chord through the centre. Allow 1 mm reference tolerance and
    0.5 mm for edge reading. Primary projects 67.88 by 68.00 mm, rear 67.82 by
    67.80. Estimated positions only. Front orientation defined by seeing through
    to the rear pads. A half turn is ambiguous without the back inscription.
  limits: >-
    Rear projected row gaps 2.57, 2.57 and 2.55 mm. About 12 by 5 px per rectangle
    with local scale around 0.23 mm/px. No exact copper or drill specification.
    Four openings are close to the outer edge. Omit drilling and edge tab remnants.
    Assume 1.6 mm laminate for illustration. Confirm thickness, material, LED
    orientation, envelope, tolerances, solder and edge clearance on sample.
electronics:
  function: Addressable RGB ring with data input and onward output.
  placement_assumption: LED side up. Read through to the rear, with the rear model inscription at bottom.
  matching_notes: >-
    OOMP 5050 candidate has VDD, DOUT, VSS and DIN on four SMD pads at
    x +/-2.45 and y +/-1.65 mm. No local STEP found or proof of exact LED
    revision or orientation. These device pads do not describe the wire lands.
  unknowns: Driver revision, chain direction, power limits, bypass values and continuity.
components:
- {item: RGB LEDs, quantity: 16, marking: Seller WS2812, status: candidate, oomp: electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w}
- {item: Small passives, marking: Outboard of LED row, status: unmatched}
- {item: Solder lands, quantity: 4, marking: DI 5V GND DO on matching reverse, status: unmatched}
breakout_pcb_width: 68
breakout_pcb_height: 68
thickness_mm: 1.6
corner_radius_mm: 0
breakout_outline:
  outer: {center: [34,34], diameter: 68}
  cutouts: [{center: [34,34], diameter: 54}]
mounting_holes: []
coordinate_system: LED face, model text behind bottom. Millimetres from upper left of bounding square, right and down.
interface:
  kind: mixed
  mask: Black
  orientation: LED face. Rear model text at bottom.
  numbering: Down the rear pads as seen through the LED face.
  row_order: DI to DO on the left.
  placement: Rear lands shown through the front.
  mounting_note: Four rim openings omitted. Verify drills and edge clearance.
  land_location_note: Rear rectangles from matching WCMCU photo. Copper dimensions unknown.
  model_note: Four rear markers only. LEDs and rim bores omitted.
  pinout_note: Rear locations only. Verify pads and ring size on sample.
  survey:
  - [Ring, Estimated OD 68 and ID 54 mm.]
  - [Rear, Four markers without copper.]
  - [Check, Confirm model and supply.]
  - [Omitted, LEDs and four openings.]
  pin_descriptions:
    DI: Data input marking.
    5V: Supply marking. Verify.
    GND: Ground marking.
    DO: Data out to next ring.
  connectors:
  - {ref: J1, family: solder_land, id: study_solder_land, location_only: true, outline: rect, face: rear, label_edge: left, size_mm: [2.7,1.2], pitch_mm: 1.2, angle: 0, direction: 1, pad1_mm: [3,29.7], pads: [1], signals: [DI]}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, outline: rect, face: rear, label_edge: left, size_mm: [2.7,1.2], pitch_mm: 1.2, angle: 0, direction: 1, pad1_mm: [3,32.3], pads: [1], signals: [5V]}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: rect, face: rear, label_edge: left, size_mm: [2.7,1.2], pitch_mm: 1.2, angle: 0, direction: 1, pad1_mm: [3.1,34.9], pads: [1], signals: [GND]}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, outline: rect, face: rear, label_edge: left, size_mm: [2.7,1.2], pitch_mm: 1.2, angle: 0, direction: 1, pad1_mm: [3.2,37.4], pads: [1], signals: [DO]}
study_geometry:
  basis: Approximate rear rectangles. Relief for visibility only. No light source, wire or passive bodies.
  contact_relief_mm: 0.05
photo_metrology:
  views:
  - image: Gallery 10, selected 16LED, 960 square
    option: 16LED
    source: Cityking composite. Measure black laminate only. Upper short chord slopes down to right.
    face: front
    error_px: 3
    plane:
      px: [[553,442],[826,510],[696,839],[433,781]]
      mm: [[15.9,7],[52.1,7],[52.1,61],[15.9,61]]
      check_span_px: [[425,600],[821,693]]
      check_span_mm: 54
      max_error_mm: 1.5
    bounds_px: [[370,595],[702,430],[875,705],[550,852]]
    points_px:
      NW: [553,442]
      NE: [826,510]
      SE: [696,839]
      SW: [433,781]
  - image: LED_RGB_ring_cavo.jpg, 640 by 360
    option: 16LED
    source: Adrirobot WCMCU-2812B-16 rear with cable. Text upright, reflect X once.
    face: rear
    error_px: 2
    plane:
      px: [[99,51],[253,55],[239,287],[77,283]]
      mm: [[15.9,7],[52.1,7],[52.1,61],[15.9,61]]
      check_span_px: [[49,170],[286,169]]
      check_span_mm: 54
      max_error_mm: 1.5
    bounds_px: [[19,175],[165,25],[316,174],[165,317]]
    points_px:
      NW: [253,55]
      NE: [99,51]
      SE: [77,283]
      SW: [239,287]
      J1.1: [304,152]
      J2.1: [303.5,163]
      J3.1: [302.5,174]
      J4.1: [301.5,185]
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
| [RGB LEDs · Seller WS2812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Candidate — unverified |
| Small passives · Outboard of LED row | unmatched |
| Solder lands · DI 5V GND DO on matching reverse | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
