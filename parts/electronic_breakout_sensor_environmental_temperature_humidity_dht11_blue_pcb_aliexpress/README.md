<!-- oomp:readme:start -->
# DHT11 temperature and humidity module

AI-generated CAD images and instructions. Errors possible.

## Summary

DHT11 Module option with LED on blue PCB

Sensor and LED are clearance envelopes. Vents, leads and board traces are omitted; all dimensions require verification.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity/dht11/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008511434804.html)

## Details

[oom.lt/6b5fed](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress) · BIP39 **hero youth item plug** · MD5-6 `6B5FED`

PCB outline · 13.2 × 34 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: temperature_humidity
taxonomy_6: dht11
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 11
webpage_aliexpress: https://www.aliexpress.com/item/1005008511434804.html
part_number_aliexpress: '1005008511434804'
sources:
  listing: https://www.aliexpress.com/item/1005008511434804.html
title: DHT11 temperature and humidity module
description: Three-pin digital temperature and humidity sensor on a small carrier with an indicator LED.
variant: DHT11 Module option with LED on blue PCB
identity_evidence: Selected DHT11 Module image shows a blue vented sensor, red LED, three-pin header and central
  mounting hole on a blue carrier.
listing_review:
  checked: '2026-12-22'
  item: '1005008511434804'
  store: HONGWEIWEI Factory Store
  selected_variant: 'Color: DHT11 Module'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and seller description.
  observations:
  - Selected module and gallery show a blue carrier, blue vented sensor, red LED, three-pin header and a single
    mounting hole; the No-LED option is separate.
  - Seller describes a single-bus digital output and labels the connections VCC, GND and DATA; actual order must
    be checked on the unit.
  - Seller identifies the carrier as HW-036 and claims 3.3-5.5 V supply.
  conflicts: []
open_questions:
- Measure carrier outline and mounting hole and confirm header pin order on the selected module.
- Verify pull-up value and safe supply and signal levels on the supplied unit.
breakout_pcb_width: 13.2
breakout_pcb_height: 34
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.5
mounting_holes:
- - -1
  - 6.4
coordinate_system: Component face up, three-pin header at top and vented sensor below. Mounting bore coordinates
  relative to centre with +Y up; connector and solids from upper left with +Y down, mm.
geometry_evidence:
  note: No bare-board dimensions or bore diameter stated in the selected listing. Dimensions below are photo estimates
    only.
  estimate: 'Gallery image of both faces: front PCB corners roughly (271,170), (338,199), (246,367), (181,334) pixels;
    apparent header first-to-last centre span roughly 28 pixels. Assume 2.54 mm pitch, so 5.08/28 is about 0.181
    mm per pixel. Projecting onto the rotated board edges gives approximately 73 by 187 pixels, or 13.2 by 34 mm.
    Hole centre near (275,239) projects to approximately [5.6,10.6] mm from the upper left; hole opening about 19
    pixels suggests 3.5 mm. Header estimated at x 5.16, 7.7, 10.24 and y 1.5 mm.'
  limits: These are approximate screen-image proportions with perspective and low-resolution uncertainty, not measurements.
    Header pitch, PCB dimensions, bore centre and diameter, 1.6 mm thickness, square corners and sensor envelope
    require a sample.
study_review:
  checked: '2026-12-23'
  option: 'Color: DHT11 Module'
  evidence:
  - Selected option and gallery show the LED-equipped blue vented sensor, three fitted pins, one mounting hole,
    red LED and two chip passives. Reverse image shows the same bore and four sensor solder joints.
  - With the sensor facing viewer and header above it, the component-side legends read VCC DATA GND from left to
    right. Seller description calls the module HW-036 and claims 3.3 to 5.5 V and single-bus output.
  uncertainty: Confirm photo-estimated outline, pin pitch, hole centre and diameter, sensor and LED heights, pull-up
    and safe operating limits. Sensor vents, internal components, leads and traces omitted from model.
electronics:
  function: Digital temperature and relative humidity sensor, identified by seller as DHT11.
  placement_assumption: Sensor face towards viewer and header at top; VCC DATA GND left to right.
  matching_notes: Local three-pin 2.54 mm header is a candidate for the fitted strip. Its square pad is assigned
    to VCC but actual copper shape is hidden; no matching DHT11 package established.
  unknowns: Verify physical dimensions, header and bore, sensor identity, pull-up and electrical limits.
components:
- item: Three-pin header
  quantity: 1
  marking: VCC DATA GND
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
- item: Vented sensor
  quantity: 1
  marking: seller identifies DHT11
  status: unmatched
- item: Red LED
  quantity: 1
  marking: value and function unverified
  status: unmatched
- item: Chip resistors
  quantity: 2
  marking: values unverified
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component face up, header at top and sensor below.
  numbering: Board positions left to right; local pad 1 assigned to VCC, physical pad shape unverified.
  row_order: VCC DATA GND left to right.
  placement: Candidate 2.54 mm pitch and photo-estimated location; verify on sample.
  model_note: Sensor and LED are clearance envelopes. Vents, leads and board traces are omitted; all dimensions
    require verification.
  pinout_note: Row reads VCC DATA GND on the component face. Square pad location and voltage limits unverified.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 5.16
    - 1.5
    pads:
    - 1
    - 2
    - 3
    signals:
    - VCC
    - DATA
    - GND
  pin_descriptions:
    VCC: Module positive supply input; verify safe voltage.
    DATA: Digital single-bus signal to the host.
    GND: Module ground return.
  survey:
  - - Header
    - VCC DATA GND left to right
  - - Mounting
    - One photo-estimated bore
  - - Outline
    - Estimated from assumed header pitch
  - - Sensor
    - Vents and leads omitted from envelope
study_geometry:
  basis: Blue sensor and red LED envelopes estimated from gallery proportions; sensor vents, leads, solder and passives
    omitted.
  boxes:
  - - Sensor
    - blue
    - 6.6
    - 24
    - 0
    - 11.5
    - 13
    - 6
  cylinders:
  - - LED
    - red
    - 10.8
    - 9.2
    - 0
    - 1.4
    - 4.5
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
| [Three-pin header · VCC DATA GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J1) | Candidate — unverified |
| Vented sensor · seller identifies DHT11 | unmatched |
| Red LED · value and function unverified | unmatched |
| Chip resistors · values unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
