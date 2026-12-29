<!-- oomp:readme:start -->
# Voltage Sensor 0-25 V divider

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

1PCS

Five position markers only. No connector copper or drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/power_monitor/voltage_divider/25_volt/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010450692318.html)

## Details

[oom.lt/268c6f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_voltage_divider_25_volt_blue_pcb_aliexpress) · BIP39 **charge gloom unable reason** · MD5-6 `268C6F`

PCB outline · 27 × 13.2 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_power_monitor_voltage_divider_25_volt_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: power_monitor
taxonomy_5: voltage_divider
taxonomy_6: 25_volt
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N024
webpage_aliexpress: https://www.aliexpress.com/item/1005010450692318.html
part_number_aliexpress: '1005010450692318'
sources: {listing: 'https://www.aliexpress.com/item/1005010450692318.html'}
title: Voltage Sensor 0-25 V divider
description: Passive two-resistor divider on a blue rectangular board with a two-way terminal and three-pin
  header.
variant: 1PCS
identity_evidence: 1PCS in gallery 7. Gallery 5 reads Voltage Sensor and VCC<25V, with a large central hole
  surrounded by eight smaller features. Rear gallery 6 reads MH-Electron.
listing_review:
  checked: '2026-12-29'
  item: '1005010450692318'
  store: STEM Hub Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: [Gallery 3 and 5 top view with terminal left. Upper resistor 3002 and lower 7501 imply nominal
      30 kOhm and 7.5 kOhm. Ratio 7.5/(30+7.5) = 0.2 matches seller claim. Confirm connections and tolerances.,
    Galleries 1-2 and 8-10 are multipacks. Gallery 4 perspective shows the fitted terminal and straight pins.
      Panel 4 reverse reads 10123W150075.]
  conflicts: ['Description claims 25 V range for a 5 V ADC and 16.5 V for 3.3 V ADC, while PCB reads VCC<25V.
      No verified limit. Seller calls + a supply and uses ambiguous input polarity language. Confirm continuity.']
observed_interface: {reference: 'Gallery 5 component side terminal at left, both read top down.', terminal: GND
    VCC, header: S + -, functions: Seller identifies S as analogue output and - as ground. Check + and terminal
    relationship.}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/S5ddfe7f0704d451eac69e4cf3508f290H.pdf', status: 'Universal
    safety sheet only. No revision, connector or board geometry.'}
open_questions: ['Measure board, central bore and surrounding small features separately. Verify terminal and
    header pitches, polarity, + connection and resistor power limits.']
study_review: {checked: '2026-12-29', option: 1PCS, evidence: 'STEM Hub Store 1005010450692318, 1PCS. G1 video
    sampled every two seconds, supplier montage. G2–10 verified. G7 zoom GND VCC opening to left after rotating
    to G5 orientation, three straight pins, only part of centre ring visible. G5 zoom and D3 show eight open
    smaller features, D6 six. G6 also D4 rear MH-Electron, code 10123W150075, horizontal two side features appear
    filled. G8–10 pack comparisons. D5 partially obscured centre, D1 multipack, D2 angled. Archive 20261229T160437916624Z
    plus direct 1600 square D3. Full description and universal manual checked.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005010450692318.html
  option: 1PCS
  question: Can dimensions and the disputed middle header function be independently resolved?
  sources:
  - {url: 'https://sparklablb.com/product-dc-voltage-sensor-906', status: candidate, match: 'Similar passive
      5 to 1 divider and resistor pair, no confirmed MH code.', finding: '28 × 14 × 13 mm, boundaries unspecified.',
    use: 'Order of magnitude check only, retain rear scale.'}
  - {url: 'https://spark-e-shop.com/product/voltage-sensor-module-dc-0-25v-hd-version-2/', status: conflict,
    match: 'Similar module, revision unconfirmed.', finding: 25 × 13 × 13 and one contact NC. Seller calls plus
      a supply., use: 'Do not infer NC, supply or safe rating. No transfer of dimensions.'}
  next_check: Check actual module code, measure pitches, H1 plating, annulus side positions, board thickness
    and terminal body. Verify connections, plus pad and resistor ratings with board unpowered before assessing
    allowable voltage.
breakout_pcb_width: 27
breakout_pcb_height: 13.2
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: G5 top, terminal left. mm from upper left, Y down. Rear G6 mirrored horizontally. H1 offsets
  from centre Y up.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    pitch_mm: 2.54
    basis: Selected G7 shows straight three pin breakaway strip. G6 has three square solder joints. A separate
      blue twin screw terminal gives independent candidate interval.
    limits: A 2 mm header would rescale all inferred values by 2/2.54 and suggest a 4.07 mm terminal. 5.08 instead
      of 5 also possible. Measure all before fit.
    cross_check:
      oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_blue_4ucon_technology_19866
      pitch_mm: 5
      points: [J1.1, J1.2]
  views:
  - image: G6 gallery-06.avif also D4 original 1600 square
    source: Rear board plane only. Header at left. Terminal to right. No rotation. Use joint centres, not pin
      tips. Blue edges.
    option: 1PCS
    face: rear
    straight_on: true
    axis: y
    error_px: 3
    bounds_px: [339, 583, 1265, 1035]
    pitch_points: [J2.1, J2.2, J2.3]
    points_px:
      J1.1: [1074, 718]
      J1.2: [1075, 895]
      J2.1: [395, 717]
      J2.2: [395, 804]
      J2.3: [395, 891]
      H1: [785, 805]
      C1: [785, 712]
      C2: [719, 741]
      C3: [720, 872]
      C4: [784, 900]
      C5: [850, 872]
      C6: [852, 741]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2]
      J2:
        axis: y
        points: [J2.1, J2.2, J2.3]
geometry_evidence: {registration: null, scale: 'G6 1600 square. Header 174 px for 2 intervals. 27.035 × 13.196
    conditional on 2.54. Terminal repeat 5.168 mm under same scale, within image uncertainty for 5.00 or 5.08.
    Candidate centred within 0.09 each. Front D3 PCB x280–1300 y536–1035 gives aspect 2.044 vs G6 2.049. Square
    corners. Thickness 1.6 illustrative, no material or tolerance specified.', holes: 'G6 H1 at 785,805 projects
    14.01,6.48. White opening at RGB channels above 227 gives 115 × 102 px, 3.36 × 2.98. D3 114 × 111 px conditional
    about 3.0 mm. Assume 3.1. Peripheral openings 33–34 × 31–33 in G6. Use 0.95 cutouts, not extra fixes. D6
    and G6 show six, D3 eight. Omit disputed left and right pair. G7 cannot establish these. Thin webs and finish
    unconfirmed. Avoid assuming insulation, plating or hardware clearance.', parts: 'D3 reads 3002 above and
    7501 below. Nominal 30 kΩ and 7.5 kΩ. If lower resistor to ground and no load, 0.2. No circuit confirmation.
    VCC<25V on board, conflicting description, not a rated input. Confirm polarity and divider output range.
    G6 solder bases. G5 screws and post tops are above the measuring plane.'}
mounting_holes:
- [0.51, 0.12]
hole_diameter_mm: 3.1
breakout_outline:
  outer:
  - [0, 0]
  - [27, 0]
  - [27, 13.2]
  - [0, 13.2]
  - [0, 0]
  cutouts:
  - center: [14.01, 3.77]
    diameter: 0.95
  - center: [15.94, 4.61]
    diameter: 0.95
  - center: [15.91, 8.44]
    diameter: 0.95
  - center: [14.04, 9.26]
    diameter: 0.95
  - center: [12.12, 8.44]
    diameter: 0.95
  - center: [12.06, 4.61]
    diameter: 0.95
electronics: {function: 'Passive divider, ratio and loading to verify.', placement_assumption: Screw access
    upwards. Wire entry left. S at top of header., matching_notes: 'Local OOMP terminal and 3-pin header candidates
    only. Terminal uses Phoenix PT library shape, same two-way grid but exact screw top, body outline and height
    unconfirmed. G6 square lands on header differ from round 2 and 3. Candidate drills 1.3 and 1 mm not measured.',
  unknowns: 'Check middle pin circuit, supply limits, contact numbers, terminal reach and PCB apertures.'}
components:
- {item: Screw terminal, marking: GND VCC, status: unmatched, quantity: 1}
- {item: Vertical header, marking: S + -, status: unmatched, quantity: 1}
- {item: Upper resistor, marking: '3002', status: unmatched, quantity: 1}
- {item: Lower resistor, marking: '7501', status: unmatched, quantity: 1}
interface:
  kind: mixed
  mask: Blue
  orientation: Components up. Wire openings to the left.
  numbering: Left then right, both top down.
  row_order: Two screw inputs then three posts.
  placement: J1 wire entry left. J2 upright.
  mounting_note: H1 central. Six smaller openings provisional. Check webs.
  model_note: Five position markers only. No connector copper or drills.
  pinout_note: Check polarity and + continuity. The printed voltage is not a verified rating.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Screw terminal
    location_only: true
    location_basis: G6 two solder bases, pitch conditional on J2.
    face: front
    pad1_mm: [5.56, 3.94]
    pitch_mm: 5.17
    marker_mm: 1.78
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [GND, VCC]
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_3
    inventory_item: Vertical header
    location_only: true
    location_basis: G6 three square joints, provisional grid.
    face: front
    pad1_mm: [25.4, 3.91]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [S, PLUS, MINUS]
    label_edge: right
  pin_descriptions: {GND: Input return label, VCC: 'Sense input, verify', S: Analogue output, PLUS: Unverified
      function, MINUS: Ground per seller}
  survey:
  - [Divider, 3002 and 7501]
  - [Header, Check centre pin]
  - [Terminal, 5 mm candidate]
  - [H1, Verify surrounding ring]
  pin_names: {PLUS: +, MINUS: '-'}
  body_rgb: [0.09, 0.39, 0.78]
study_geometry:
  contact_relief_mm: 0.04
  cylinders:
  - [Black0, charcoal, 4.58, 3.94, 8.5, 1.96, 0.15]
  - [Screw0, silver, 4.58, 3.94, 8.65, 1.32, 0.28]
  - [Black1, charcoal, 4.58, 9.11, 8.5, 1.96, 0.15]
  - [Screw1, silver, 4.58, 9.11, 8.65, 1.32, 0.28]
  basis: G7 and D3 illustrative two-screw block and rear ends. Raised screw and jaw shapes only. D3 approximate
    chip resistor bodies including silver ends. Unverified package, height, land size, resistance tolerance
    and power. No annulus or trace copper.
  boxes:
  - [Block, blue, 5.32, 6.53, 0, 8.98, 10.56, 8.5]
  - [Lip, blue, 8.4, 6.53, 8.5, 2.82, 10.45, 1.38]
  - [Ridge, blue, 1.53, 6.53, 8.5, 1.39, 10.45, 0.57]
  - [Divider, charcoal, 4.58, 6.53, 8.5, 4.38, 0.63, 0.1]
  - [Strip, charcoal, 25.4, 6.45, 0, 2.5, 7.6, 2.5]
  - [Port0, graphite, 0.78, 3.94, 1.26, 0.1, 3.82, 4.74]
  - [Jaw0, silver, 0.67, 3.94, 4.53, 0.12, 3.39, 1.24]
  - [Slot0, charcoal, 4.58, 3.94, 8.93, 2.31, 0.32, 0.07]
  - [Port1, graphite, 0.78, 9.11, 1.26, 0.1, 3.82, 4.74]
  - [Jaw1, silver, 0.67, 9.11, 4.53, 0.12, 3.39, 1.24]
  - [Slot1, charcoal, 4.58, 9.11, 8.93, 2.31, 0.32, 0.07]
  - [Pin0, silver, 25.4, 3.91, 2.5, 0.64, 0.64, 6]
  - [Heel0, silver, 25.4, 3.91, -2.4, 0.68, 0.68, 0.8]
  - [Pin1, silver, 25.4, 6.45, 2.5, 0.64, 0.64, 6]
  - [Heel1, silver, 25.4, 6.45, -2.4, 0.68, 0.68, 0.8]
  - [Pin2, silver, 25.4, 8.99, 2.5, 0.64, 0.64, 6]
  - [Heel2, silver, 25.4, 8.99, -2.4, 0.68, 0.68, 0.8]
  - [Joint0, silver, 5.56, 3.94, -2.6, 1, 1, 1]
  - [Joint1, silver, 5.56, 9.11, -2.6, 1, 1, 1]
  - [R0, charcoal, 19.1, 3.87, 0, 1.5, 3.08, 0.65]
  - [End0_-1, silver, 19.1, 2.59, 0, 1.54, 0.59, 0.68]
  - [End0_1, silver, 19.1, 5.15, 0, 1.54, 0.59, 0.68]
  - [R1, charcoal, 19.1, 9.3, 0, 1.5, 3.08, 0.65]
  - [End1_-1, silver, 19.1, 8.02, 0, 1.54, 0.59, 0.68]
  - [End1_1, silver, 19.1, 10.58, 0, 1.54, 0.59, 0.68]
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
| Screw terminal · GND VCC | unmatched |
| Vertical header · S + - | unmatched |
| Upper resistor · 3002 | unmatched |
| Lower resistor · 7501 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
