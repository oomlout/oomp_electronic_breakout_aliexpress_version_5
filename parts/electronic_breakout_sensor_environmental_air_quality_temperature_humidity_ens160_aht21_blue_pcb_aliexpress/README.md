<!-- oomp:readme:start -->
# ENS160 air quality sensor sold as AHT21 pair

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

ENS160+AHT21 blue PCB

Eight markers and package envelopes. No contact drills, copper, vents or small passives.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/air_quality_temperature_humidity/ens160_aht21/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007487109675.html)

## Details

[oom.lt/e16d2e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress) · BIP39 **thumb harvest near cry** · MD5-6 `E16D2E`

PCB outline · 23.64 × 18.65 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: air_quality_temperature_humidity
taxonomy_6: ens160_aht21
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 67
webpage_aliexpress: https://www.aliexpress.com/item/1005007487109675.html
part_number_aliexpress: '1005007487109675'
sources:
  listing: https://www.aliexpress.com/item/1005007487109675.html
title: ENS160 air quality sensor sold as AHT21 pair
description: Blue combined air quality, temperature and humidity breakout with estimated
  CO2 output. Advertised as ENS160+AHT21. The pictured humidity sensor reads AHT30.
variant: ENS160+AHT21 blue PCB
identity_evidence: Seller title identifies ENS160 and AHT21; product photo shows blue
  board with two sensor packages and a sensor on a U-shaped isolated PCB tongue.
listing_review:
  checked: '2026-12-22'
  item: '1005007487109675'
  store: HZWDONE Store
  selected_variant: Sole pictured ENS160+AHT21 board
  source: Exact AliExpress listing in visible in-app browser and product images.
  observations:
  - Reverse image labels INT, CS, ADD/MISO, SDA/MOSI, SCL/SCK, GND, 3V3 and VIN.
  - The reported eCO2 is estimated CO2 equivalent, not a direct CO2 concentration
    measurement.
  - Selected listing photo shows a substantial U-shaped through-board slot around
    one sensor; the existing rectangular study generator cannot represent this cutout.
  - Seller text describes I2C/SPI and eCO2 output; a buyer reports sensor self-heating
    can bias temperature.
  conflicts:
  - Platform AI overview claims direct CCS811 replacement; electrical and software
    compatibility are unverified.
open_questions:
- Measure board and U-shaped slot, mounting hole and sensor positions; implement slot-capable
  board geometry.
- Verify sensor markings, interface mode and board input voltage; assess temperature
  bias.
recovery_attempts:
  - checked: '2026-12-23'
    option: Sole pictured ENS160+AHT21 board
    images: 'Exact configured listing front and reverse product images.'
    observations: 'Front and reverse artwork expose the U-shaped through-slot and its inner tongue, one mounting bore and eight interface pads. Reverse labels are INT, CS, ADD/MISO, SDA/MOSI, SCL/SCK, GND, 3V3 and VIN; separate header is shown.'
    limits: 'No verified board dimension, pad pitch or independent metric reference is stated to scale the slot and remaining web. The loose header supplies no documented calibration.'
    needed: 'Measured outer PCB, U-slot inner and outer edges and web, bore and eight contact centres, with verified sensor identity.'
study_review:
  checked: '2026-12-27'
  option: Sole pictured ENS160+AHT21 board
  evidence: >-
    HZWDONE Store item 1005007487109675. Sole blue board, no selector.
    Gallery 1 paired faces and loose eight-way strip. 2 and 3 angled
    front show 160 and AHT30. 4 includes a loose strip and less distinct
    markings. 5 front and reverse show one row from opposite sides.
    6 rotated rear. Same hole, U-slot, square VIN and eight positions.
    Important conflict. Title advertises AHT21 but photographed can in
    2, 3 and 5 reads AHT30. This study documents the pictured interface
    only. Neither installed IC confirmed. Expanded Specifications say
    analog output while Description and silk indicate digital I2C and
    SPI. Seller VDD 1.71 to 1.98 V is not a verified VIN rating. Three
    broken seller-local image references after the text, zero usable
    description panels. All six gallery images captured. No manual shown.
  uncertainty: >-
    Provisional 2.54 mm pitch. Check actual sensor revision, slot and neck,
    temperature bias, bore and plating, VIN and 3V3 directions and limits,
    mode straps, interrupt and pull-ups. No verified CCS811 compatibility.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005007487109675.html
  option: Sole pictured ENS160+AHT21 board
  question: Can the blue single-bore board size and slot be cross-checked?
  sources:
  - url: https://sklep.msalamon.pl/produkt/ens160-aht21-czujnik-jakosci-powietrza-wilgotnosci-i-temperatury/
    status: candidate
    match: >-
      MOD_1 and MOD_14 face photos agree after rotation on eight labels,
      square VIN, two 822 networks, regulator pair, single bore, asymmetric
      rear tracks and rounded inverted U. Sensor lid differs from AHT30.
    finding: Module stated as 24 x 19 mm. No edge arrows or tolerance.
    use: Compare nominal envelope to provisional estimate. Whole millimetre rounding allowance 0.5. No independent revision, dimensions or component transfer.
  - url: https://ifuturetech.org/product/ens160aht21-air-quality-environmental-measurement-sensor-module/
    status: conflict
    match: Same chip pair advertised but four connections and two mounting holes described.
    finding: Different geometry and count.
    use: Reject bore and pitch transfer.
  next_check: Verify 17.78 mm end span, exact metal lids and bare outline on delivery.
breakout_pcb_width: 23.64
breakout_pcb_height: 18.65
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: [[-9.30,6.665]]
hole_diameter_mm: 3.2
coordinate_system: Sensor face, square VIN bottom left. Millimetres right and down from top left. Hole offset right and up from centre.
breakout_outline:
  outer: [[0,0],[23.64,0],[23.64,18.65],[0,18.65]]
  cutouts:
  - - [14.15,7.35]
    - [14.15,3.65]
    - {via: [14.84,1.99], to: [16.5,1.33]}
    - [19.35,1.33]
    - {via: [21.01,1.99], to: [21.7,3.65]}
    - [21.7,7.35]
    - {via: [21.48,8.32], to: [20.72,8.95]}
    - {via: [19.87,8.78], to: [19.95,8.02]}
    - {via: [20.25,7.68], to: [20.34,7.25]}
    - [20.34,3.65]
    - {via: [20.03,2.89], to: [19.27,2.58]}
    - [16.56,2.58]
    - {via: [15.81,2.89], to: [15.48,3.65]}
    - [15.48,7.25]
    - {via: [15.58,7.68], to: [15.88,8.02]}
    - {via: [15.96,8.78], to: [15.11,8.95]}
    - {via: [14.37,8.32], to: [14.15,7.35]}
geometry_evidence:
  outline: >-
    Gallery 5 front and rear surfaces each 488 x 385 px. Ratio 1.268
    versus 1.263 from comparison. Assume square corners and nominal
    1.6 mm stock. Material and tolerances unknown. Relative scale only.
    Seven gaps span 367 px on each face. Front steps 52 52 53 53 52 53
    52, rear in VIN order 52 52 53 52 53 53 52. Drift under two pixels.
    Reflected rear centres agree within 0.11 mm. At the assumed pitch
    both views predict 23.64 x 18.65 mm, about 0.36 and 0.35 below
    comparison. Reading errors 0.46 and 0.40 exclude pitch uncertainty.
  slot: >-
    White aperture measured on gallery 5 upper at Y 206, edges X 528,
    556, 656 and 684. Rear at Y 612 X 276, 305, 405 and 432.
    Upper run Y 113 to 139 vs 520 to 545 on rear. Front outer turn
    starts about [528,161] and ends near [577,113]. Outer right turn
    near [636,113] to [684,161]. Inner turn Y 139 to 161. At Y 252
    front spans X 531 to 567 and 645 to 679, at 261 X 537 to 570
    and 644 to 673, rounded ends near [558,274] and [656,272].
    Smooth symmetric arc estimates. About 1.3 mm top web and slot,
    1.94 mm right web, 4.85 mm tongue, 3.6 mm neck between rounded
    ends. Inspect actual cutter radii and neck before mounting.
  opening: >-
    Front horizontal inner rim X 255 to 320 at Y 140. Rear X 638 to
    703 at Y 546. Allow roughly 66 px or 3.2 mm. Metal ring excluded.
    Top and left webs 1.06 and 0.92 mm estimated. Check head clearance,
    fastener and edge web on sample. No mechanical rating.
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
    pitch_mm: 2.54
    basis: One eight-hole header bank, square VIN, seven round contacts and separate straight eight-pin strip. Estimate on PCB only. Ratio supported by comparison carrier dimensions.
    limits: A 2 mm grid would imply a 18.6 mm long board versus approximately 24 mm comparison. Multiply estimates by measured pitch divided by 2.54. Verify on a sample.
  corroboration:
  - {source: MSalamon nominal module length rounded to whole mm, option: Sole pictured ENS160+AHT21 board, independent: false, span: width, mm: 24, error_mm: 0.5}
  - {source: MSalamon nominal module depth rounded to whole mm, option: Sole pictured ENS160+AHT21 board, independent: false, span: height, mm: 19, error_mm: 0.5}
  views:
  - image: Gallery 5 upper face in 960 x 960
    option: Sole pictured ENS160+AHT21 board
    source: Bare blue edges with eight holes at bottom. Exclude strip.
    face: front
    straight_on: true
    axis: x
    error_px: 2
    bounds_px: [236,86,724,471]
    pitch_points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]
    points_px:
      H1: [288,141]
      J1.1: [298,450]
      J1.2: [350,450]
      J1.3: [402,450]
      J1.4: [455,450]
      J1.5: [508,450]
      J1.6: [560,450]
      J1.7: [613,450]
      J1.8: [665,450]
      SLOT_L: [528,206]
      SLOT_R: [684,206]
      SLOT_IL: [556,206]
      SLOT_IR: [656,206]
      BEGIN: [558,262]
      END: [656,261]
      OUTER: [606,113]
      INNER: [606,139]
      ENS: [414,176]
      HUM: [606,209]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]}
  - image: Gallery 5 lower face in 960 x 960
    option: Sole pictured ENS160+AHT21 board
    source: Same top. Reverse has VIN at right. Mirror X once.
    face: rear
    straight_on: true
    axis: x
    error_px: 2
    bounds_px: [236,492,724,877]
    pitch_points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]
    points_px:
      H1: [672,547]
      J1.1: [663,855]
      J1.2: [611,855]
      J1.3: [559,855]
      J1.4: [506,855]
      J1.5: [454,855]
      J1.6: [401,855]
      J1.7: [348,855]
      J1.8: [296,855]
      SLOT_L: [432,612]
      SLOT_R: [276,612]
      SLOT_IL: [405,612]
      SLOT_IR: [305,612]
      BEGIN: [403,668]
      END: [305,666]
      OUTER: [354,520]
      INNER: [354,545]
    rows:
      J1: {axis: x, points: [J1.1,J1.2,J1.3,J1.4,J1.5,J1.6,J1.7,J1.8]}
electronics:
  function: Gas and humidity module with estimated equivalent CO2. Humidity IC pictured as AHT30.
  placement_assumption: Component face with gas package left of slotted tongue. Bare interface bank at bottom.
  matching_notes: >-
    OOMP straight eight-pin symbol, machine-solder grid and STEP available.
    Compare the unsoldered bank with 1 x 8 grid and loose straight strip.
    Bent variant differs. At Y 17.61 a 1.7 mm land would leave about
    0.19 mm to edge. Actual pitch, annuli, drills and installation unknown.
    Eight position markers only.
  unknowns: Sensor revision, power routing, VIN range, 3V3 direction, interface selection, address and heater bias.
components:
- {item: Interface bank, quantity: 1, marking: VIN through INT, status: unmatched}
- {item: Loose strip, quantity: 1, marking: Eight straight posts, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin}
- {item: Gas sensor, quantity: 1, marking: 160 visible, status: unmatched}
- {item: Humidity sensor, quantity: 1, marking: AHT30 pictured vs AHT21 title, status: unmatched}
- {item: Three-terminal packages, quantity: 3, marking: Functions unknown, status: unmatched}
- {item: Six-terminal devices, quantity: 2, marking: Unreadable, status: unmatched}
- {item: Resistor arrays, quantity: 2, marking: '822', status: unmatched}
- {item: Chip resistor, quantity: 1, marking: '103', status: unmatched}
- {item: Chip capacitors, quantity: 6, marking: Values unknown, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Sensors up. Bore upper left. Eight contacts along bottom.
  numbering: Left to right starting at square VIN. Reverse reads INT to VIN.
  row_order: VIN 3V3 GND SCL SDA ADD CS INT.
  placement: One unsoldered bank. Loose header omitted.
  mounting_note: Check estimated 3.2 mm bore, slot, neck and screw clearance.
  model_note: Eight markers and package envelopes. No contact drills, copper, vents or small passives.
  pinout_note: AHT30 pictured, AHT21 advertised. Verify power and mode.
  survey:
  - [Sensor, AHT30 shown vs AHT21 title.]
  - [Bank, Eight positions only.]
  - [Slot, Keep sensor tongue clear.]
  - [Power, Check both rails.]
  pin_descriptions:
    VIN: Board supply. Verify range.
    3V3: 3.3 V rail. Check direction.
    GND: Supply return.
    SCL: I2C clock or SPI SCLK.
    SDA: I2C data or SPI MOSI.
    ADD: Address select or SPI MISO.
    CS: SPI chip select.
    INT: Interrupt. Check polarity.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_8, inventory_item: Interface bank, location_only: true, location_basis: Unfitted row. Hole centres visible on both faces. Copper and drills unknown., pad1_mm: [2.98,17.61], pitch_mm: 2.54, marker_mm: 1.15, angle: 90, direction: 1, pads: [1,2,3,4,5,6,7,8], signals: [VIN,3V3,GND,SCL,SDA,ADD,CS,INT], label_edge: bottom}
study_geometry:
  basis: >-
    Gallery 5 lid edges about 62 px square. Approximate 3 mm envelopes
    with illustrative heights, no ports or leads. Two left packages
    approximately 50 x 60 px. Omit smaller devices, header and passives.
    Verify airflow, heating and height. Markers and relief are display only.
  contact_relief_mm: 0.05
  boxes:
  - [Gas, silver, 8.62, 4.36, 0, 3, 3, 1]
  - [Humidity, silver, 17.93, 5.96, 0, 3, 3, 0.9]
  - [Device1, charcoal, 2.3, 7.5, 0, 2.4, 3, 1.2]
  - [Device2, charcoal, 2.3, 11.3, 0, 2.4, 3, 1.2]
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
| Interface bank · VIN through INT | unmatched |
| [Loose strip · Eight straight posts](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Gas sensor · 160 visible | unmatched |
| Humidity sensor · AHT30 pictured vs AHT21 title | unmatched |
| Three-terminal packages · Functions unknown | unmatched |
| Six-terminal devices · Unreadable | unmatched |
| Resistor arrays · 822 | unmatched |
| Chip resistor · 103 | unmatched |
| Chip capacitors · Values unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
