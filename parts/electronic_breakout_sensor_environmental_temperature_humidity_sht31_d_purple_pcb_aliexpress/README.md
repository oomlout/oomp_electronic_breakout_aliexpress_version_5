<!-- oomp:readme:start -->
# SHT31-D temperature and humidity breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

SHT31-D option, purple PCB

Seven markers and sensor envelope. No wiring, vent, rear parts or contact drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/sht31_d/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006939280040.html)

## Details

[oom.lt/d84728](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress) · BIP39 **success deer damp defy** · MD5-6 `D84728`

PCB outline · 9.95 × 12 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: temperature_humidity
taxonomy_6: sht31_d
taxonomy_7: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 65
webpage_aliexpress: https://www.aliexpress.com/item/1005006939280040.html
part_number_aliexpress: '1005006939280040'
sources:
  listing: https://www.aliexpress.com/item/1005006939280040.html
title: SHT31-D temperature and humidity breakout
description: Purple SHT3x temperature and humidity sensor board with four interface
  pads.
variant: SHT31-D option, purple PCB
identity_evidence: Seller offers distinct SHT30-D, SHT31-D, SHT35-D and SHT4x options;
  selected option says SHT31-D and image shows SHT3X-labelled purple board. Fitted
  chip marking is not legible.
listing_review:
  checked: '2026-12-22'
  item: '1005006939280040'
  store: YX Electronic Components Store
  selected_variant: SHT31-D
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Purple board has one large mounting hole and a four-pad row labelled VIN, GND,
    SCL and SDA.
  - Seller option identifies SHT31-D, but common SHT3X board artwork alone cannot
    distinguish the sensor variant.
  - Selected image also shows two additional exposed contacts beside the sensor, with
    no readable labels or mapping.
  - Seller description lists ADR, RST and ALR functions and claims a 2.5-5 V power
    range, but does not map them to the two visible extra contacts.
  conflicts:
  - Seller describes three auxiliary pins (ADR/RST/ALR), while selected image shows
    two unlabeled extra pads; their physical mapping is unresolved.
open_questions:
- Identify the two extra contact functions and board-specific connections, and measure
  board outline, hole and pad positions.
- Verify actual fitted sensor chip identity and safe board supply range.
recovery_attempts:
  - checked: '2026-12-23'
    option: SHT31-D
    images: 'Exact configured listing enlarged selected-option panel.'
    observations: 'Purple SHT3X artwork has a main row VIN, GND, SCL, SDA, two additional unlabelled pads by the sensor and one large mounting bore. The separately pictured six-pin strip does not establish their pitch. Seller describes ADR, RST and ALR without mapping those three functions to the two visible pads.'
    limits: 'No independent metric scale or auxiliary pad identity is documented, and common SHT3X artwork does not confirm fitted SHT31-D chip identity.'
    needed: 'Measured selected PCB, four main and two auxiliary contact centres and bore, traceable auxiliary mappings and chip identification.'
study_review:
  checked: '2026-12-27'
  option: SHT31-D
  evidence: >-
    YX Electronic Components Store item 1005006939280040. Changed Color
    from SHT30-D to SHT31-D and verified gallery 8 caption SHT31.
    Eleven gallery positions. 1 and 2 compare two distinct layouts, 3 is
    the four-hole SHT4x, 4 is the SHT3X face, 5 and 6 show SHT40 and 41.
    Options 7 to 11 show SHT30, 31, 41, 35 and 40 respectively. Expanded
    seller panels 1 to 5 show SHT30, 41, 31, 40 and 35. Same SHT3X image
    reused, no reverse or dimensions. The separate strip has six pins.
    Specifications give SZYTF and N/A supply. Seller describes 2.5 to 5 V
    and ADR, RST and ALR without positions. Four lower holes read VIN GND
    SCL SDA. Above the sensor are two holes. Separate solid gold disc
    below the large rim could be a fiducial. No signal assigned.
  uncertainty: >-
    Provisional 2.54 mm pitch, seven drawing-only positions. Measure the
    assembly, board, contacts and opening. Verify actual sensor variant,
    auxiliary functions, rear components, supply, pull-ups and address.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006939280040.html
  option: SHT31-D
  question: Is there a transferable pin map or size check for the purple board?
  sources:
  - url: https://learn.adafruit.com/adafruit-sht31-d-temperature-and-humidity-sensor-breakout?view=all
    status: conflict
    match: Same auxiliary names but different Adafruit carrier family.
    finding: ADR, RST and ALR described separately. No support for assigning them to two upper holes on the purple carrier.
    use: Do not transfer wiring, voltage, layout or board size.
  - url: https://admin.sensirion.com/media/documents/213E6A3B/63A5A569/Datasheet_SHT3x_DIS.pdf
    status: candidate
    match: SHT3X silk and vented square body with eight terminals. Exact part unconfirmed.
    finding: Sensirion SHT3x-DIS family specifies 2.5 mm square by 0.9 mm package.
    use: Plausibility and body envelope only. No independent carrier measurement or pin assignment.
  next_check: Measure VIN to SDA, top spacing and bore. Trace both auxiliary pads and identify the gold disc.
breakout_pcb_width: 9.95
breakout_pcb_height: 12
thickness_mm: 1.6
corner_radius_mm: 0.2
mounting_holes: [[-2.375,3.65]]
hole_diameter_mm: 3.1
coordinate_system: Sensor side up, VIN lower left. Positions right and down from top left. Bore offset right and up from centre, mm.
geometry_evidence:
  outline: >-
    Use purple surface only. 355 x 429 px gives 9.95 x 12.02 mm with
    reading errors 0.53 and 0.60 excluding pitch uncertainty. Allow
    about 7 px rounding at corners. Assumed 1.6 mm stock. Material
    and tolerances unknown. Do not derive height from grey edge.
  spacing: >-
    Selected front VIN to SDA 272 px. Gaps 91, 90, 91 with 1 px vertical
    drift. Upper pair 90 px projects to 2.521 vs 2.54 mm. Corroborates
    relative spacing only. IC body about 90 px square at X 308 to 398,
    Y 406 to 496 projects to 2.52 vs expected 2.5. A 2 mm header hypothesis
    gives 1.99. Elevated moulding excluded from calibration. No independent
    dimensions for this carrier.
  opening: >-
    White core X 127 to 237 at Y 395 and Y 341 to 450 at X 182, about
    3.1 mm. Exclude surrounding ring. Top and left webs about 0.8 and
    1.05. Check plating, fastener function and head clearance to gold disc
    at [4.57,4.29]. Front disc about 43 px. No rear view to resolve it.
  contacts: >-
    Lower annuli about 64 px across at about 32 to 33 px from bottom
    edge. Copper clearance unresolved. Two upper annuli about 54 px across.
    Gold dot near bore has no visible opening. Ignore tiny masked vias as
    connector evidence. No continuity inferred.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    basis: Four labelled unsoldered positions in a regular row and a similar interval across the upper pair. Compare a four-way portion of the separate six-way strip. Scale from the PCB only.
    limits: Assume 2.54 rather than 2 mm because the resulting sensor body fits the SHT3x family drawing. Multiply estimates by true pitch divided by 2.54. Measure VIN to SDA and the bare PCB before fitting.
    cross_check:
      oomp: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin
      pitch_mm: 2.54
      points: [J2.1, J2.2]
  views:
  - image: Selected gallery 8, 960 x 960
    option: SHT31-D
    source: YX SHT31 face. Exclude grey laminate edge and separate strip. One observation including repeats.
    face: front
    straight_on: true
    axis: x
    error_px: 4
    bounds_px: [89,311,444,740]
    pitch_points: [J1.1,J1.2,J1.3,J1.4]
    points_px:
      J1.1: [134,707]
      J1.2: [225,707]
      J1.3: [315,708]
      J1.4: [406,708]
      J2.1: [317,347]
      J2.2: [407,347]
      J3.1: [252,464]
      H1: [182,395]
      IC: [353,452]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4]}
      J2: {axis: x, points: [J2.1,J2.2]}
electronics:
  function: I2C temperature and relative humidity sensor per seller.
  placement_assumption: Sensor above SCL and SDA, loose strip omitted. Leave vent open.
  matching_notes: >-
    OOMP four and two position straight header symbols, machine-solder
    grids and STEP available. Both 2.54 mm. A single straight six-way
    strip cannot fit the split layout intact. Upright versus bent mounting
    undecided. Four-way 1.7 mm land would leave only about 0.05 mm to
    bottom edge. Actual copper, drill, pitch and edge gaps unknown. Mark
    positions only, with separate aliases for unverified auxiliary points.
  unknowns: Device suffix, voltage, address, pull-ups, rear population and function of extra gold disc.
components:
- {item: Lower row, quantity: 1, marking: VIN GND SCL SDA, status: unmatched}
- {item: Upper row, quantity: 1, marking: Two unlabelled openings, status: unmatched}
- {item: Solder lands, quantity: 1, marking: Solid disc or fiducial, status: unmatched}
- {item: Loose header, quantity: 1, marking: Six straight posts, status: unmatched}
- {item: Main grid, status: candidate, marking: Pitch only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
- {item: Auxiliary grid, status: candidate, marking: Pitch only, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin}
- {item: Sensor, quantity: 1, marking: SHT31-D option on SHT3X board, status: unmatched}
interface:
  kind: mixed
  mask: Purple
  orientation: Sensor up, large hole upper left. VIN lower left.
  numbering: Lower row left to right, upper pair left to right, then gold disc.
  row_order: VIN GND SCL SDA then A1 A2 then P.
  placement: Assumed pitch. Header loose and omitted.
  mounting_note: Estimated 3.1 mm opening. Check head clearance to disc.
  model_note: Seven markers and sensor envelope. No wiring, vent, rear parts or contact drills.
  pinout_note: Verify pitch. Upper functions unknown. P may be a fiducial.
  land_location_note: Solid gold disc near opening. Purpose and copper geometry unconfirmed.
  survey:
  - [Row, Four main positions.]
  - [Extra, Two holes and one disc.]
  - [Header, Separate six-way strip.]
  - [Check, Pitch and functions.]
  pin_descriptions:
    VIN: Supply input. Verify range.
    GND: Ground reference.
    SCL: I2C clock.
    SDA: I2C data.
    A1: Upper left. Function unknown.
    A2: Upper right. Function unknown.
    P: Gold disc. Possible fiducial.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_4, inventory_item: Lower row, location_only: true, location_basis: Main four openings visible. Unknown pitch and drills., pad1_mm: [1.26,11.1], pitch_mm: 2.54, marker_mm: 1.2, angle: 90, direction: 1, pads: [1,2,3,4], signals: [VIN,GND,SCL,SDA], label_edge: bottom}
  - {ref: J2, family: contact_row, id: study_contact_row_2, inventory_item: Upper row, location_only: true, location_basis: Two smaller openings. Function and drills unknown., pad1_mm: [6.38,1], pitch_mm: 2.54, marker_mm: 1.1, angle: 90, direction: 1, pads: [1,2], signals: [A1,A2], label_edge: top}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: circle, size_mm: [1.2,1.2], pad1_mm: [4.57,4.29], pitch_mm: 1.5, angle: 0, direction: 1, pads: [1], signals: [P], label_edge: left}
study_geometry:
  basis: >-
    One sensor body centred on visible vent, using family package size.
    Simplified solid omits vent and leads. Check actual chip height and
    rear population. Display diameters and 0.05 mm relief identify
    locations only. Header shown separately by seller, absent in model.
  contact_relief_mm: 0.05
  boxes:
  - [Sensor, charcoal, 7.4, 3.95, 0, 2.5, 2.5, 0.9]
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
| Lower row · VIN GND SCL SDA | unmatched |
| Upper row · Two unlabelled openings | unmatched |
| Solder lands · Solid disc or fiducial | unmatched |
| Loose header · Six straight posts | unmatched |
| [Main grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| [Auxiliary grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Candidate — unverified |
| Sensor · SHT31-D option on SHT3X board | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
