<!-- oomp:readme:start -->
# MAX6675 K-type thermocouple amplifier

AI-generated CAD images and instructions. Errors possible.

## Summary

MAX6675 board-only option with screw terminal

Seven drawing markers and estimated bodies. No contact drills or wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/temperature/thermocouple/spi/max6675/terminal_block/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008743977083.html)

## Details

[oom.lt/539c98](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress) · BIP39 **fatal tooth abstract trophy** · MD5-6 `539C98`

PCB outline · 15.5 × 32 mm<br>
[Part folder](./) · `electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: temperature
taxonomy_5: thermocouple
taxonomy_6: spi
taxonomy_7: max6675
taxonomy_8: terminal_block
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 89
webpage_aliexpress: https://www.aliexpress.com/item/1005008743977083.html
part_number_aliexpress: '1005008743977083'
sources:
  listing: https://www.aliexpress.com/item/1005008743977083.html
title: MAX6675 K-type thermocouple amplifier
description: Blue thermocouple interface board with two-position screw terminal and
  five-pin header.
variant: MAX6675 board-only option with screw terminal
identity_evidence: Seller selected MAX6675 option and images show the terminal-block
  board.
listing_review:
  checked: '2026-12-22'
  item: '1005008743977083'
  store: Realpoy Module Wholesale Store
  selected_variant: MAX6675
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Blue PCB has a green two-position screw terminal at one end and five-pin header
    at the other.
  - Seller separately offers a cable and a complete set.
  conflicts: []
open_questions:
- Verify PCB and terminal dimensions, polarity, five-pin signal labels and MAX6675
  package marking.
recovery_attempts:
  - checked: '2026-12-23'
    option: MAX6675 board only
    images: 'Exact configured listing selected board-only option and underside photograph.'
    observations: 'The blue board carries five fitted header contacts, a two-pole screw terminal and one central bore. The rear photograph shows the header tails and terminal joints, with perspective and solder obscuring precise centres; the separate probe is not included in this option.'
    limits: 'No board-specific dimensional scale or independently verified pitch is given, and thermocouple polarity and complete physical host labels remain unreadable.'
    needed: 'Measured PCB, bore, five header and two terminal joint centres, complete physical labels and thermocouple polarity.'
study_review:
  checked: '2026-12-27'
  option: MAX6675
  evidence: >-
    Realpoy Module Wholesale Store 1005008743977083. Changed Color from
    Cable to MAX6675 and read back. Gallery 9 is the selected board,
    repeated in 2. Gallery 1 and 8 include accessories, 7 is the probe.
    Gallery 3 to 5 show the terminal, central plated-looking opening,
    eight leads, one chip passive, bent pins and both polarity marks.
    With terminal up and pins down, gallery 9 reads GND VCC SCK CS SO
    from left. Plus at left by screw block, minus at right. Rear 6 has
    MAX6675 K type text, plus on GND side and square pad at SO.
    Case appears to read MAX6675 ISA, suffix uncertain.
    One expanded description image repeats the module and claims SPI,
    DC 5 V, 50 mA, 4 g, 0.25 degree C steps, accuracy +/-1.5 degrees C
    and -200 to 1300 degrees C versus test range 0 to 1023 degrees C.
    Storage claim -50 to 150 degrees C. No use of these as limits.
    Specifications list Voltage Regulator and replace values with
    Temperature sensor. Generic two-page manual lacks a model number.
  uncertainty: >-
    Check actual PCB size, centre opening, connector spacing, polarity,
    ground paths and drive levels on a sample. No cable in selected option.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008743977083.html
  option: MAX6675
  question: Which carrier size and header order agree with the blue single-hole version?
  sources:
  - url: https://jin-hua.com.tw/page/product/show.aspx?lang=TW&num=35136
    status: matched
    match: >-
      Jin Hua 35136 images 2430000014239_DATA2 and 2430000014239-902.
      Same single ring, black bent row, green barrier block, plus at
      passive end, eight leads, traces and passive by GND.
    finding: >-
      Bare PCB text 32 by 15.5 mm. Diagram marks length 32 beside PCB,
      width 16 at pin tips and 14 by the terminal. GND VCC SCK CS SO
      diagram and terminal markings agree with primary.
    use: >-
      Use explicit PCB text and test both axes against rear. Width in
      diagram may be rounded or refer to assembly. Retain 0.5 mm ambiguity.
      Use 14 mm as approximate overall terminal clearance only.
  - url: https://protosupplies.com/product/max6675-thermocouple-temperature-module/
    status: candidate
    match: Similar green block and PCB hole but HW-550 legend differs.
    finding: PCB listed at 32 by 16 mm.
    use: Length comparison only. No width or circuit transfer.
  - url: https://www.electrodragon.com/product/max6675-breakout-board-for-thermocouple-genius-ic/
    status: conflict
    match: Loose narrow terminal, smaller opening, different chip position and silk.
    finding: 15 by 28 mm with 3 mm screw hole and 2.54 mm header.
    use: Reject this board pattern.
  - url: https://www.bastelgarage.ch/k-type-thermocouple-set-with-max6675-0-800-c
    status: candidate
    match: Photo 420242-9767 has similar bent row, green block, single hole and passive by plus.
    finding: Module listed as 40 by 16 by 16 mm.
    use: Overall reach comparison only. Do not set board length from assembly.
  next_check: Measure bare edges, opening, terminal spacing, height and bent header reach. Confirm all legends on delivered option.
breakout_pcb_width: 15.5
breakout_pcb_height: 32
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: [[-0.14,-0.87]]
hole_diameter_mm: 4.0
coordinate_system: Terminal above header, plus left. Millimetres right and down from top left. Opening right and up from centre.
geometry_evidence:
  scale: >-
    Primary 6 rear, bare plane excluding pale wall. Start at minus corner
    and reflect X once. Apply Jin Hua PCB dimensions. Four pixels for
    edges and joint bases, roughly 0.30 mm per end plus corner uncertainty
    for a 0.75 mm span test. Conservative calculator allowance 1.18 mm
    excludes source uncertainty and distortion. No verified tolerances,
    material or thickness. Assume square corners and 1.6 mm laminate.
  aspect: >-
    Trace near edge of opening A to L in gallery 6. Projected extents
    3.91 by 3.89 mm, radii 1.93 to 2.10 mm around H1. Estimate 4 mm
    diameter. Outer ring spans about 6.5 mm. No plating assumption.
    Allow room for fastener head and isolation from nearby circuitry.
  contacts: >-
    Header intervals about 2.51, 2.63, 2.60 and 2.43 mm. Outer span
    10.17 vs 10.16 candidate, Y 30.57 to 30.74. Straighten at 30.65
    with rounded 2.54 pitch. Terminal span 7.57 with 0.10 Y drift.
    Use mean Y 2.08. Confirm spacing, 1.35 mm header edge clearance,
    pad shape and drill centres. Do not take the raised tail tips as holes.
  clearance: >-
    Estimate bent lead extension about 6 mm beyond header edge. Assume
    block height 12.4 above board from comparison 14 overall. Check the
    larger assembly claim, wire access, tool clearance and overhang.
photo_metrology:
  views:
  - image: Primary gallery 6 rear at 800 square
    option: MAX6675
    source: Jin Hua 35136 explicit PCB size. Cross-check four estimated bent header intervals and aperture circularity. Mirror X.
    face: rear
    error_px: 4
    plane:
      px: [[271,484],[131,309],[551,189],[695,340]]
      mm: [[0,0],[15.5,0],[15.5,32],[0,32]]
      check_span_px: [[556,217],[652,316]]
      check_span_mm: 10.16
      max_error_mm: 0.75
    bounds_px: [[271,484],[131,309],[551,189],[695,340]]
    points_px:
      J1.1: [556,217]
      J1.2: [579,241]
      J1.3: [605,266]
      J1.4: [628,292]
      J1.5: [652,316]
      J2.1: [194,342]
      J2.2: [264,426]
      H1: [432,320]
      A: [401,316]
      B: [405,304]
      C: [419,298]
      D: [433,298]
      E: [450,304]
      F: [461,316]
      G: [463,329]
      H: [457,338]
      I: [443,342]
      J: [427,340]
      K: [415,335]
      L: [405,326]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5]}
      J2: {axis: x, points: [J2.1,J2.2]}
electronics:
  function: K-type thermocouple interface with serial output per listing. Check fitted IC and ratings.
  placement_assumption: Cable entry toward top, screw access from above. Header projects beyond lower edge.
  matching_notes: >-
    Short and long OOMP five-pin bent header models both have 2.54 mm
    grid, symbol and STEP. Exact reach and drills unknown. Two-pole
    OOMP terminals at 3.5 and 5 mm conflict with 7.57 mm estimate.
    No local 7.5 or 7.62 mm two-pole candidate or exact MAX6675 found.
  unknowns: Thermocouple continuity, polarity, logic levels, IC suffix, range, passive value and connector ratings.
components:
- {item: Bent header, quantity: 1, marking: GND to SO, status: unmatched}
- {item: Short candidate, marking: Pitch only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin}
- {item: Long candidate, marking: Verify reach, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_5_pin}
- {item: Screw block, quantity: 1, marking: Plus and minus, status: unmatched}
- {item: Converter, quantity: 1, marking: MAX6675 apparent, status: unmatched}
- {item: Chip passive, quantity: 1, marking: No value seen, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Terminal up, plus left, header down.
  numbering: Left to right on header then left to right at terminal.
  row_order: GND VCC SCK CS SO then TC_P TC_N.
  placement: Rear solder bases projected to front. SO has square pad.
  mounting_note: One estimated opening. Confirm diameter and head clearance.
  model_note: Seven drawing markers and estimated bodies. No contact drills or wiring.
  pinout_note: Confirm polarity and logic levels. Probe excluded. No verified copper or drills.
  survey:
  - [Header, GND beside passive.]
  - [Output, SO on square pad.]
  - [Terminal, Plus at left.]
  - [Check, Wire and screw access.]
  pin_names: {TC_P: 'TC+', TC_N: 'TC-'}
  pin_descriptions:
    GND: Ground mark. Verify return.
    VCC: Supply mark. Check voltage.
    SCK: Serial clock input.
    CS: Chip select input.
    SO: Serial data output.
    TC_P: Thermocouple plus mark.
    TC_N: Thermocouple minus mark.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_5, inventory_item: Bent header, location_only: true, face: rear, location_basis: Gallery 6 rear joints. Check bend and pitch., pad1_mm: [2.45,30.65], pitch_mm: 2.54, marker_mm: 1.25, angle: 90, direction: 1, pads: [1,2,3,4,5], signals: [GND,VCC,SCK,CS,SO], label_edge: bottom}
  - {ref: J2, family: contact_row, id: study_contact_row_2, inventory_item: Screw block, location_only: true, face: rear, location_basis: Gallery 6 solder bases below the two barrier screws., pad1_mm: [3.84,2.08], pitch_mm: 7.57, marker_mm: 1.65, angle: 90, direction: 1, pads: [1,2], signals: [TC_P,TC_N], label_edge: top}
study_geometry:
  basis: >-
    Illustrative terminal with barriers and two screw heads. Approximate
    height from assembly diagram. Front gallery 3 to 5 and 9 indicate
    body locations. Other heights assumed. No wire entry, bends, legs,
    threads or copper. Thin relief for location markers.
  contact_relief_mm: 0.05
  boxes:
  - [Housing, charcoal, 7.53, 30.65, 0, 12.7, 2.54, 2.5]
  - [Pin1, silver, 2.45, 34.92, 1, 0.6, 6, 0.6]
  - [Pin2, silver, 4.99, 34.92, 1, 0.6, 6, 0.6]
  - [Pin3, silver, 7.53, 34.92, 1, 0.6, 6, 0.6]
  - [Pin4, silver, 10.07, 34.92, 1, 0.6, 6, 0.6]
  - [Pin5, silver, 12.61, 34.92, 1, 0.6, 6, 0.6]
  - [Block, green, 7.625, 5.55, 0, 15.15, 11.1, 7]
  - [Left, green, 0.55, 5.55, 7, 1, 11.1, 5.4]
  - [Centre, green, 7.625, 5.55, 7, 1, 11.1, 5.4]
  - [Right, green, 14.7, 5.55, 7, 1, 11.1, 5.4]
  - [Converter, charcoal, 7.7, 24.1, 0, 5, 4, 1.6]
  - [Passive, ivory, 2.05, 26.75, 0, 1.6, 3, 1.2]
  cylinders:
  - [ScrewA, silver, 3.84, 5.55, 7, 2.65, 3.4]
  - [ScrewB, silver, 11.41, 5.55, 7, 2.65, 3.4]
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
| Bent header · GND to SO | unmatched |
| [Short candidate · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin) | Candidate — unverified |
| [Long candidate · Verify reach](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_5_pin) | Candidate — unverified |
| Screw block · Plus and minus | unmatched |
| Converter · MAX6675 apparent | unmatched |
| Chip passive · No value seen | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
