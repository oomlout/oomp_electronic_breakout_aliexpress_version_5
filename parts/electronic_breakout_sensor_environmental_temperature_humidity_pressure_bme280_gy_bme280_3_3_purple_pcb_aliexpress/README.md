<!-- oomp:readme:start -->
# GY-BME280-3.3 environmental sensor breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

BME280-3.3V option, purple PCB

Six markers only. Loose header, bodies, contact copper and drills omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity_pressure/bme280/gy_bme280_3_3/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008728942141.html)

## Details

[oom.lt/35c94b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress) · BIP39 **cupboard engage suggest opinion** · MD5-6 `35C94B`

PCB outline · 15.0 × 11.5 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: temperature_humidity_pressure
taxonomy_6: bme280
taxonomy_7: gy_bme280_3_3
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 39
webpage_aliexpress: https://www.aliexpress.com/item/1005008728942141.html
part_number_aliexpress: '1005008728942141'
sources:
  listing: https://www.aliexpress.com/item/1005008728942141.html
title: GY-BME280-3.3 environmental sensor breakout
description: Purple BME280 environmental sensor breakout for temperature, humidity
  and pressure.
variant: BME280-3.3V option, purple PCB
identity_evidence: Selected BME280-3.3v option is distinct from BMP280 options; seller
  describes BME280 as measuring pressure, humidity and temperature. Chip marking on
  photographed module is not independently legible.
listing_review:
  checked: '2026-12-22'
  item: '1005008728942141'
  store: AEAK Store
  selected_variant: BME280-3.3v
  source: Exact AliExpress listing in visible in-app browser, option image and expanded
    seller description.
  observations:
  - Purple board with mounting holes and loose header shown.
  - Seller distinguishes BME280 humidity-capable option from BMP280 options.
  conflicts:
  - Reviews include reports of incorrect models; seller selection alone does not verify
    the delivered chip.
open_questions:
- Confirm fitted chip identity and humidity response on a physical sample; verify
  dimensions, mounting holes, pin labels, pitch and supply limits.
study_review:
  checked: '2026-12-27'
  option: BME280-3.3v
  cache: web_aliexpress/20261227T141830917192Z
  evidence:
  - AEAK Store item 1005008728942141. Changed GY-BMP280-3.3v to BME280-3.3v and confirmed before and after inspection.
  - Video cover 1 repeats still 2. Gallery 3 and 4 show fitted posts, 5 loose strip beside purple face, 6 and 7 matching reverse views.
  - Expanded description has 11 pictures. Panels 1 and 2 cover and bare front, 3 and 4 fitted, 5 loose, 6 reverse, 7 and 8 fitted, 9 reverse, 10 and 11 loose. No board size.
  - Seller differentiates BME and BMP. The 2.5 by 2.5 by 0.93 mm text concerns the chip package. Generic Hall and vacuum specification fields are inconsistent.
  - Enlarged reverse resolves the pin order. This supersedes the previous unreadable-label finding. Both faces support a provisional study only.
  uncertainty: Confirm fitted sensor, voltage, pitch, plated openings, edge webs and assembly height.
previous_study_review:
  checked: '2026-12-23'
  option: BME280-3.3v
  evidence:
  - Selected option is distinct from GY-BMP280-3.3v and 5 V options. Gallery shows
    purple board with six exposed positions and two mounting bores; header pictured
    loose.
  - No readable pin labels, pin-function mapping or PCB dimensions appear in selected
    photographs or product description. Sensor marking is not legible, and reviews
    include mixed reports of incorrect model.
  - Listing-linked user manual PDF is a generic conformity notice rather than a board-specific
    pinout or dimensions. Seller describes BME280 pressure, humidity and temperature,
    but a physical chip identity test remains open.
  blocker: Measure the selected bare board and hole/position centers, copper and drills;
    obtain its physical six-contact pin order and confirm actual BME280 identity and
    supply limits.
recovery_attempts:
  - checked: '2026-12-23'
    option: BME280-3.3v
    images: 'Exact configured listing and selected option gallery.'
    observations: 'The purple six-position PCB and two mounting bores are visible; another oblique gallery view shows the six contacts populated. The loose header and round holes carry no stated dimensions or labelled pitch.'
    limits: 'No variant-specific board dimensions, hole span or independently verified pitch, legible complete pin order, or readable chip marking was found. Metric geometry cannot be derived from appearance alone.'
    needed: 'Measured board dimensions and hole/pad centres, physical six-position labels, and a confirmed BME280 chip identity.'

supplementary_reviews:
- checked: '2026-12-27'
  primary: '1005008728942141'
  option: BME280-3.3v
  question: What six-pin sequence and pitch should be checked on the purple board?
  sources:
  - url: https://agelectronica.lat/pdfs/textos/O/OKY3259-2.PDF
    status: candidate
    match: >-
      OKYSTAR GY-BME280 page 1 shows two large holes, six pads, four parallel resistors,
      two capacitors and a loose header on a purple PCB. AliExpress opened on GY-BMP280-3.3v.
      Selected and read back BME280-3.3v. Shared imagery and illegible chip do not prove a revision.
    finding: >-
      With the labelled back facing the reader and the row at top, left to right VCC, GND,
      SCL, SDA, CSB, SDO. Header pitch 2.54 mm. Reversing X for the component side with row
      still at top would put SDO on the left. The chip package size is not the board size.
    use: Candidate order only. Check the actual rear lettering and the physical pin 1 before mapping.
  - url: https://jumperly.dev/parts/bme280/
    status: candidate
    match: Six-pin GY-BME280 simulation reference describes a board also used for BMP280.
    finding: Same six names and 2.54 mm pitch. Approximately 15.5 x 11.5 mm from seller descriptions.
    use: Family-level comparison only. No independent measurement of this option.
  next_check: Obtain a readable rear photo with the selected chip and both bores. Verify the chip identity and humidity response on a sample.
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008728942141.html
  option: BME280-3.3v
  question: Are the previously proposed labels visible on this carrier?
  sources:
  - url: https://www.aliexpress.com/item/1005008728942141.html
    status: matched
    match: >-
      Six positions, two plated openings, four parallel resistors and asymmetric via
      between the SDO and CSB ends on both sides of the selected gallery.
    finding: Rear photos 6 and 7 and panels 6 and 9 show VCC GND SCL SDA CSB SDO with the row up.
    use: Mirror once for front. This resolves previous label uncertainty only. The silk is shared by BM variants.
  - url: https://ae-pic-a1.aliexpress-media.com/kf/S659ecf05e0ca44b68810dc7ff125644a8.pdf
    status: candidate
    match: Listing manual. Three generic pages without a carrier identifier.
    finding: Conformity, storage, soldering and disposal information only.
    use: No pin or dimension evidence.
  next_check: Verify BME280 identity, humidity response, header pitch and bare dimensions on the actual variant.
geometry_evidence:
  scale: >-
    Provisional 2.54 mm row spacing between successive pins. Header is loose.
    Use 12.70 mm over five intervals on each photographed PCB, never the loose strip.
    Fit four edges on the visible surface and estimate height relative to width from
    the presumed circular outer rim at H1. H2 and an asymmetric via are held out.
    Front 14.76 by 11.31 mm, rear 15.01 by 11.52 mm. Use the clearer labelled rear
    rounded to 15.0 by 11.5 mm. A 2 mm strip would scale estimates by 2/2.54.
    Rear reading allowances approximately 1.05 by 4.04 mm exclude pitch error.
    Thickness 1.6 mm and square corners for display. Actual thickness, slight corner
    rounding, substrate and tolerances unmeasured. Purple solder mask.
  registration: >-
    Header at top. Gallery 5 component side and gallery 6 reverse. V1 is a small
    via between the first two positions toward the board interior. Reflect rear X once.
    V1 agrees within 0.15 mm, all six pads and two bore centres within 0.24 mm.
    Check rim H2 is round to within the nominated reading error on both faces.
    Alignment supports carrier correspondence, not an independent metric scale.
  openings: >-
    Two large plated openings opposite the header appear to be mounting holes.
    Read the near inner rim in the board plane, excluding the bright far opening
    and copper annulus. Project each endpoint below with the same four-edge transform.
    Orthogonal image chords give H1 3.07 and 3.04 mm, H2 3.04 and 3.10 mm on front.
    Rear H1 3.16 and 3.05 mm, H2 3.16 and 3.01 mm. Use estimated 3.1 mm openings.
    Rear centres (2.31,9.01) and (12.54,8.92) mm from front top left.
    Approximate minimum remaining web 0.75 mm is below reading uncertainty.
    Verify webs, plating connections, mounting use and fastener clearance on sample.
  inner_rims_px:
    convention: Left, top, right and bottom on each original image before rectification.
    gallery_05: {H1: [[434,608],[471,579],[508,608],[471,639]], H2: [[620,485],[656,457],[691,485],[656,515]]}
    gallery_06: {H1: [[634,392],[667,366],[699,392],[667,420]], H2: [[521,551],[555,523],[589,551],[555,580]]}
  connectors: >-
    Rear legends run from VCC to SDO, with GY-BM, E/P and 280 markings.
    Front starts at SDO, with a capacitor at the VCC end. The common artwork
    cannot distinguish the sensor die. No verified electrical ratings or address.
electronics:
  function: Seller describes pressure, temperature and humidity over a serial interface.
  placement_assumption: Sensor face, six holes at top, large openings below.
  matching_notes: >-
    Local straight 1x06 has six pads and the assumed pitch. Photographed kit
    has a loose straight strip. Bent candidates lack support and pin length,
    hole size and copper are unmeasured. Leave all six as locations only.
  unknowns: Verify chip, humidity response, address straps, supply, pull-ups and mounting clearances.
components:
- {item: Signal row, quantity: 1, marking: Six open positions, status: unmatched}
- {item: Loose header, quantity: 1, marking: Six straight posts, status: unmatched}
- {item: Sensor, quantity: 1, marking: Vented metal lid with unreadable code, status: unmatched}
- {item: Resistors, quantity: 4, marking: Apparent 103 markings, status: unmatched}
- {item: Capacitors, quantity: 2, marking: Unmarked ceramic appearance, status: unmatched}
- {item: Pitch candidate, marking: Grid comparison only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin}
breakout_pcb_width: 15.0
breakout_pcb_height: 11.5
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-5.2,-3.25],[5.0,-3.15]]
hole_diameter_mm: 3.1
coordinate_system: Sensor face with row up. Millimetres from top left for contacts, centred with Y up for bores.
interface:
  kind: mixed
  mask: Purple
  orientation: Sensor face. Six contacts at top and two openings below.
  numbering: Left to right from SDO to VCC.
  row_order: Single upper row. Check physical order against the rear silk.
  placement: Supplied strip shown loose. No fitted header assumed.
  mounting_note: Two estimated openings. Verify webs and fastener clearance.
  model_note: Six markers only. Loose header, bodies, contact copper and drills omitted.
  pinout_note: Confirm chip, supply and serial mode on a physical board.
  survey:
  - [Header, Loose six-way strip.]
  - [Order, SDO at left and VCC at right.]
  - [Sensor, Verify humidity response.]
  - [Openings, Check both plated bores.]
  pin_descriptions:
    SDO: Data out or address select.
    CSB: Chip select. Check mode.
    SDA: Serial data or SPI input.
    SCL: Serial clock.
    GND: Ground marking.
    VCC: Supply. Verify limits.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Signal row
    location_only: true
    location_basis: Six open positions on both faces. Copper and contact drills unknown.
    pad1_mm: [1.0, 1.25]
    pitch_mm: 2.54
    marker_mm: 1.1
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6]
    signals: [SDO, CSB, SDA, SCL, GND, VCC]
    label_edge: top
study_geometry:
  basis: Six 1.1 mm contact markers with display relief only. Header is loose.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
    pitch_mm: 2.54
    basis: Six-hole row with loose six-way header and separate fitted example. Test all five intervals independently on each face.
    limits: Absolute scale unknown. A 2 mm strip would scale linear estimates by 2/2.54. Measure before use.
  views:
  - image: Gallery 5 front 800 px
    source: Exposed laminate edges and holes. Front loose header image. SDO end at lower left.
    option: BME280-3.3v
    face: front
    error_px: 3
    axis: x
    pitch_points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]
    edge_samples_px:
      top: [[307,494],[422,421],[553,339]]
      right: [[573,341],[646,410],[722,481]]
      bottom: [[475,669],[594,589],[722,503]]
      left: [[306,506],[375,579],[461,664]]
    ring_aspect:
      fit: H1
      check: H2
      via: V1
      rims_px:
        H1: [[424,608],[437,580],[471,569],[504,581],[518,608],[504,636],[472,647],[438,636]]
        H2: [[611,485],[624,460],[655,449],[687,460],[701,485],[689,512],[657,522],[625,511]]
    points_px:
      J1.1: [336,506]
      J1.2: [382,477]
      J1.3: [429,447]
      J1.4: [474,418]
      J1.5: [520,389]
      J1.6: [564,361]
      H1: [471,608]
      H2: [656,486]
      V1: [378,508]
    rows:
      J1: {axis: x, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]}
  - image: Gallery 6 rear 800 px
    source: Exposed laminate edges and holes. Rear VCC at lower left before reflection.
    option: BME280-3.3v
    face: rear
    error_px: 3
    axis: x
    pitch_points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]
    edge_samples_px:
      top: [[374,488],[450,388],[530,281]]
      right: [[542,279],[636,329],[730,379]]
      bottom: [[583,605],[656,501],[729,392]]
      left: [[379,510],[471,561],[554,606]]
    ring_aspect:
      fit: H1
      check: H2
      via: V1
      rims_px:
        H1: [[628,392],[639,368],[667,358],[695,369],[708,392],[696,417],[668,427],[640,417]]
        H2: [[513,551],[525,525],[555,513],[586,525],[597,551],[585,578],[555,589],[525,577]]
    points_px:
      J1.1: [546,301]
      J1.2: [518,338]
      J1.3: [490,376]
      J1.4: [461,414]
      J1.5: [432,453]
      J1.6: [402,493]
      H1: [668,393]
      H2: [555,551]
      V1: [555,332]
    rows:
      J1: {axis: x, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]}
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
| Signal row · Six open positions | unmatched |
| Loose header · Six straight posts | unmatched |
| Sensor · Vented metal lid with unreadable code | unmatched |
| Resistors · Apparent 103 markings | unmatched |
| Capacitors · Unmarked ceramic appearance | unmatched |
| [Pitch candidate · Grid comparison only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
