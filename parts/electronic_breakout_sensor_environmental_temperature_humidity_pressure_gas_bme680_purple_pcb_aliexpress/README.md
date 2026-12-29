<!-- oomp:readme:start -->
# BME680 temperature, humidity, pressure and gas module

AI-generated CAD images and instructions. Errors possible.

## Summary

BME680 Board

Six positions only, no copper or header drills.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity_pressure_gas/bme680/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010502150748.html)

## Details

[oom.lt/6526f1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress) · BIP39 **gown daring fantasy want** · MD5-6 `6526F1`

PCB outline · 18.5 × 16 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: temperature_humidity_pressure_gas
taxonomy_6: bme680
taxonomy_7: purple_pcb
taxonomy_14: aliexpress
intake_queue_id: N018
webpage_aliexpress: https://www.aliexpress.com/item/1005010502150748.html
part_number_aliexpress: '1005010502150748'
sources: {listing: 'https://www.aliexpress.com/item/1005010502150748.html'}
title: BME680 temperature, humidity, pressure and gas module
description: Purple I2C and SPI breakout with a vented sensor on a narrow projection and a loose six-way header.
variant: BME680 Board
identity_evidence: Selected BME680 Board. Gallery 2 and 6 rear read BME680, matching the two-hole carrier with
  a sensor tongue in gallery 1. Different outline and model from GY-BME280-3.3.
listing_review:
  checked: '2026-12-29'
  item: '1005010502150748'
  store: Goodsinzone Store
  selected_variant: BME680 Board
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Gallery 3 and panel 3 show two larger holes flanking the tongue, a three-lead package near
      VCC, two small packages and 103 markings. Galleries 4-5 show the loose strip. Sensor mark unreadable.',
    'Seller claims 3.3-5 V supply, I2C up to 3.4 MHz and three or four wire SPI up to 10 MHz with -40 to +85
      degrees C operation. Not verified.']
  conflicts: []
breakout_pcb_width: 18.5
breakout_pcb_height: 16
geometry_evidence: {registration: 'Gallery 3 and identical panel 3. Sensor face up, header left, projection
    right. Overall 18.50 x 16.0 mm, main body extends 14.0 mm to shoulder and projection is 5.0 mm across. Seller
    nominal, no tolerance given.', shape: 'G3 arrows nominal, tolerances and laminate unspecified. Thickness
    assumed. G2 400 px wide and 345 high after rotation, projection about 106 px across. Main shoulder near
    pixel y 289 implies 13.74 mm versus 14.0 arrow. Retain G3. Side clips estimated 1.50 and inner radii 1.05.
    Thickness shadow excluded.', holes: 'G2 front white interior x 67 to 112 at y343 and x316 to 361 at y342
    about 46 pixels or 2.13 mm. Rear openings about 45 to 48 px. Tentative 2.15 mm. Ring outer diameter about
    3.1. Plating, ground connection and fastener head clearance unverified. Average front and mirrored rear
    centres. Check tip, airflow and mounting strain.', header: 'G2 five gaps average 2.579 front, 2.586 rear.
    About 0.19 mm reading error on extents per face. Use 2.58 estimated for drawing only. 2.54 remains plausible.
    VCC interior 20–22 px about 1 mm and round outer near 1.6 mm. Local straight 6-way 2.54 has first square
    and 1.70 lands, would leave about 0.31 mm to edge at x1.16 against 0.50 target. Reject copper. Strip shown
    loose.', parts: 'G2 silver square about 66 px at (211,227). Vent near (197,242) in G2 and toward top left
    in G3. Unreadable code. Three tan parts, three-terminal near VCC, six-terminal package and eight-terminal
    103 plus two separate 103. 10 k interpretation provisional. Do not infer level shifter or pull-up nets.'}
observed_interface: {reference: 'Panel 3 left edge top to bottom, mirrored rear corroboration gallery 6.', row: VCC
    GND SCL SDA SDO CS}
seller_manual: {url: 'https://ae-pic-a1.aliexpress-media.com/kf/Saa9e90f635e04cdb88ea68ed429c7ed12.pdf', status: 'Eight
    pages checked. BME680 name and both protocols, G2 and G3 repeated on pages 3 and 4. Page 7 lists 3.3 to
    5 V supply and interface speed claims, no circuit or tolerance.'}
open_questions: ['Confirm bore pattern, chamfers, header pitch, gas port clearance, sensor ID, voltage translation
    and I2C address straps.']
study_review: {checked: '2026-12-29', option: BME680 Board, evidence: 'Goodsinzone Store 1005010502150748 BME680
    Board only. Rechecked selected G1 zoom, all seven gallery views, specifications and eight description panels.
    Capture 20261229T151916328444Z. G7 repeats G1, D1–6 repeat corresponding gallery and D7–8 store information.
    Manual repeats same photographs. Vented metal can with dark hole and faint code, tongue right, mounting
    rings yellow-white in glare. G2 and G6 BME680 rear silk. G3 apparent 662K or similar, unreadable six-terminal
    part.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005010502150748.html
  option: BME680 Board
  question: What bus roles and mounting dimensions can be established for this six-pin carrier?
  sources:
  - {url: 'https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme680-ds001.pdf',
    status: matched, match: BME680 sensor family per rear silk and manual. No carrier schematic., finding: 'Pages
      38 and 44. CSB high selects I2C, SDO selects address 0x76 low or 0x77 high. Four wire SPI uses SDO as
      data out, three wire uses SDI bidirectionally. Sensor VDD and VDDIO maximum operating voltage 3.6 V.',
    use: Reference only. Check actual regulator and level conversion before applying power. Seller supply wording
      cannot establish 5 V logic compatibility.}
  - {url: 'https://www.mouser.com/catalog/specsheets/Soldered_333035.pdf', status: conflict, match: 'Also purple
      with two holes, different carrier.', finding: Central sensor and two white easyC sockets., use: 'Reject
      mounting pattern, voltage and pinout transfer.'}
  next_check: Check bore and ring diameters, row pitch, sensor identification, level translation, supply limits
    and CS and SDO resistor connections. Keep port exposed.
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: G3 component face up. Header left, tongue right. Millimetres from upper left X right Y down.
  Mounting offsets from centre Y up.
photo_metrology:
  views:
  - image: G2 gallery-02.avif 800 square, front
    option: BME680 Board
    face: front
    source: G3 18.50 overall including sensor projection by 16 mm along the header. Manual pages 3 and 4 repeat
      views.
    bounds_px: [40.5, 186, 385.5, 586]
    straight_on: true
    rotate_cw: 90
    size_mm: [18.5, 16]
    error_px: 2
    points_px:
      J1.1: [76, 561]
      J1.2: [132, 561]
      J1.3: [187, 561]
      J1.4: [243, 561]
      J1.5: [298, 561]
      J1.6: [354, 561]
      H1: [90, 343]
      H2: [339, 342]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]
  - image: G2 gallery-02.avif 800 square, rear
    option: BME680 Board
    face: rear
    source: G3 18.50 overall including sensor projection by 16 mm along the header. Manual pages 3 and 4 repeat
      views.
    bounds_px: [415.5, 46.5, 759.5, 445]
    straight_on: true
    rotate_cw: 270
    size_mm: [18.5, 16]
    error_px: 2
    points_px:
      J1.1: [724, 420]
      J1.2: [668, 420]
      J1.3: [613, 420]
      J1.4: [557, 420]
      J1.5: [502, 420]
      J1.6: [446, 420]
      H1: [708, 201]
      H2: [461, 199]
    rows:
      J1:
        axis: y
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]
  corroboration:
  - span: [J1.1, J1.6]
    source: OOMP straight six-position candidate at 2.54 mm, G2 loose strip. Comparison only.
    option: BME680 Board
    independent: false
    mm: 12.7
    error_mm: 0.01
mounting_holes:
- [2.03, 5.65]
- [2.1, -5.86]
hole_diameter_mm: 2.15
breakout_outline:
  outer:
  - [0, 0]
  - [12.5, 0]
  - [14, 1.5]
  - [14, 4.45]
  - via: [14.307538, 5.192462]
    to: [15.05, 5.5]
  - [18.5, 5.5]
  - [18.5, 10.5]
  - [15.05, 10.5]
  - via: [14.307538, 10.807538]
    to: [14, 11.55]
  - [14, 14.5]
  - [12.5, 16]
  - [0, 16]
  - [0, 0]
electronics: {function: 'Environmental sensor for temperature, humidity, pressure and gas response.', placement_assumption: 'Sensor
    side up, six bare holes, loose header omitted.', matching_notes: 'OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
    conflicts with first pad and edge web. OOMP BME680 LGA8 consistent with carrier label. No exposed underside.
    Three-lead body could match XC6206, code inconclusive.', unknowns: 'Bore fit, package codes, address, voltage
    and translation, passives and signal routing.'}
components:
- {item: Header, marking: Six loose pins, status: unmatched, quantity: 1}
- {item: Sensor, marking: BME680 rear silk, status: candidate, quantity: 1, oomp: electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme680}
- {item: Regulator candidate, marking: Possible 662K, status: unmatched, quantity: 1}
- {item: Small IC, marking: Six terminals, status: unmatched, quantity: 1}
- {item: Resistor network, marking: '103', status: unmatched, quantity: 1}
- {item: Resistors, marking: '103', status: unmatched, quantity: 2}
- {item: Capacitors, marking: 'Tan, value unknown', status: unmatched, quantity: 3}
interface:
  kind: mixed
  mask: Purple
  orientation: Sensor at right. Component side.
  numbering: Read down the left edge from VCC.
  row_order: VCC to CS. Local numbers.
  placement: Loose strip omitted.
  mounting_note: Two estimated 2.15 mm holes. Leave the gas port clear.
  model_note: Six positions only, no copper or header drills.
  pinout_note: Verify supply and logic levels. Check SDO address strap and CS state before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G2 front and reflected rear. Bare row, round VCC. Strip separate.
    face: front
    pad1_mm: [1.16, 1.65]
    pitch_mm: 2.58
    marker_mm: 1.3
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6]
    signals: [VCC, GND, SCL, SDA, SDO, CS]
    label_edge: left
  pin_descriptions: {VCC: 'Supply, verify level', GND: Ground return, SCL: I2C or SPI clock, SDA: I2C data or
      SPI SDI, SDO: SPI out or address, CS: 'SPI select, low'}
  survey:
  - [Sensor, Air port on tongue]
  - [I2C, SDO sets address]
  - [SPI, CS active low]
  - [Scope, Header positions only]
study_geometry:
  contact_relief_mm: 0.04
  basis: G2 front projected package centres. Heights illustrative. Port shown as a dark surface mark per G3,
    no airflow simulation. No rear packages visible. Confirm adhesive, screws and enclosure clearance.
  boxes:
  - [Carrier, graphite, 16.6, 7.92, 0, 3, 3, 0.21]
  - [Can, silver, 16.6, 7.92, 0.21, 2.86, 2.86, 0.72]
  - [Reg, charcoal, 7.3, 4.37, 0.11, 2.93, 1.28, 1.02]
  - [Six, charcoal, 10.03, 7.98, 0.11, 2.06, 1.35, 0.78]
  - [Network, charcoal, 6.74, 8.67, 0.06, 0.94, 3.16, 0.55]
  - [Leg0, silver, 6.35, 5.51, 0, 0.46, 1, 0.28]
  - [Leg1, silver, 8.25, 5.51, 0, 0.46, 1, 0.28]
  - [Leg2, silver, 7.3, 3.23, 0, 0.46, 1, 0.28]
  - [Pin-1_0, silver, 9.23, 6.95, 0, 0.34, 0.72, 0.28]
  - [Pin-1_1, silver, 10.03, 6.95, 0, 0.34, 0.72, 0.28]
  - [Pin-1_2, silver, 10.83, 6.95, 0, 0.34, 0.72, 0.28]
  - [R-1_0, silver, 5.87, 7.47, 0, 0.8, 0.4, 0.2]
  - [R-1_1, silver, 5.87, 8.27, 0, 0.8, 0.4, 0.2]
  - [R-1_2, silver, 5.87, 9.07, 0, 0.8, 0.4, 0.2]
  - [R-1_3, silver, 5.87, 9.87, 0, 0.8, 0.4, 0.2]
  - [Pin1_0, silver, 9.23, 9.01, 0, 0.34, 0.72, 0.28]
  - [Pin1_1, silver, 10.03, 9.01, 0, 0.34, 0.72, 0.28]
  - [Pin1_2, silver, 10.83, 9.01, 0, 0.34, 0.72, 0.28]
  - [R1_0, silver, 7.61, 7.47, 0, 0.8, 0.4, 0.2]
  - [R1_1, silver, 7.61, 8.27, 0, 0.8, 0.4, 0.2]
  - [R1_2, silver, 7.61, 9.07, 0, 0.8, 0.4, 0.2]
  - [R1_3, silver, 7.61, 9.87, 0, 0.8, 0.4, 0.2]
  - [Chip0, ivory, 6.9, 1.5, 0, 1.58, 0.87, 0.58]
  - [End0_-1, silver, 5.91, 1.5, 0, 0.4, 0.87, 0.58]
  - [End0_1, silver, 7.89, 1.5, 0, 0.4, 0.87, 0.58]
  - [Chip1, charcoal, 6.9, 11.94, 0, 1.58, 0.87, 0.58]
  - [End1_-1, silver, 5.91, 11.94, 0, 0.4, 0.87, 0.58]
  - [End1_1, silver, 7.89, 11.94, 0, 0.4, 0.87, 0.58]
  - [Chip2, charcoal, 6.9, 14.54, 0, 1.58, 0.87, 0.58]
  - [End2_-1, silver, 5.91, 14.54, 0, 0.4, 0.87, 0.58]
  - [End2_1, silver, 7.89, 14.54, 0, 0.4, 0.87, 0.58]
  - [Chip3, ivory, 12.07, 7.9, 0, 0.87, 1.58, 0.58]
  - [End3_-1, silver, 12.07, 6.91, 0, 0.87, 0.4, 0.58]
  - [End3_1, silver, 12.07, 8.89, 0, 0.87, 0.4, 0.58]
  - [Chip4, ivory, 13.69, 7.9, 0, 0.87, 1.58, 0.58]
  - [End4_-1, silver, 13.69, 6.91, 0, 0.87, 0.4, 0.58]
  - [End4_1, silver, 13.69, 8.89, 0, 0.87, 0.4, 0.58]
  cylinders:
  - [Vent, charcoal, 15.92, 7.27, 0.93, 0.18, 0.02]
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
| Header · Six loose pins | unmatched |
| [Sensor · BME680 rear silk](https://oom.lt/electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme680) | Candidate — unverified |
| Regulator candidate · Possible 662K | unmatched |
| Small IC · Six terminals | unmatched |
| Resistor network · 103 | unmatched |
| Resistors · 103 | unmatched |
| Capacitors · Tan, value unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
