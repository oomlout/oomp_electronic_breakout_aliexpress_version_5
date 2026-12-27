<!-- oomp:readme:start -->
# AHT20 and BMP280 environmental sensor module

AI-generated CAD images and instructions. Errors possible.

## Summary

Module, purple two-sensor PCB with four-position header

Provisional outline and clearance shapes from listing images. Sensor identities and fitted header orientation are not confirmed.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/environmental/temperature_humidity_pressure/aht20/bmp280/i2c/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007702473893.html)

## Details

[oom.lt/a70fdf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress) · BIP39 **poem leave spider post** · MD5-6 `A70FDF`

PCB outline · 15 × 15 mm<br>
[Part folder](./) · `electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: environmental
taxonomy_5: temperature_humidity_pressure
taxonomy_6: aht20
taxonomy_7: bmp280
taxonomy_8: i2c
taxonomy_9: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 9
webpage_aliexpress: https://www.aliexpress.com/item/1005007702473893.html
part_number_aliexpress: '1005007702473893'
sources:
  listing: https://www.aliexpress.com/item/1005007702473893.html
title: AHT20 and BMP280 environmental sensor module
description: Compact I2C board advertised for temperature, humidity and air-pressure sensing using AHT20
  and BMP280 devices.
variant: Module, purple two-sensor PCB with four-position header
identity_evidence: Selected Module image shows two metal sensor packages and two mounting holes on a purple
  PCB; reverse gallery photograph is marked AHT20+BMP280.
listing_review:
  checked: '2026-12-22'
  item: '1005007702473893'
  store: HZWDONE Store
  selected_variant: 'Color: Module'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery, specifications and
    seller description.
  observations:
  - Selected image depicts two sensor packages, two mounting holes and four header pads on a purple board;
    reverse image says AHT20+BMP280.
  - Front gallery view labels the four positions VDD SDA GND SCL; seller description identifies I2C output.
  - Seller text gives size as 1.5 x 1.5 mm, which is implausible for the pictured board and requires clarification.
  conflicts:
  - Seller description states both 2.8-5 V and 2.0-5 V; a generic specification calls the output analog
    despite the I2C description.
  - Gallery 1 labels 15 mm by 15 mm whereas seller text states 1.5 x 1.5 mm; dimensions require measurement.
open_questions:
- Confirm actual sensor identities, board and hole dimensions and header order on the supplied board.
- Verify the voltage range and electrical interface independently on the physical unit.
breakout_pcb_width: 15
breakout_pcb_height: 15
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.8
mounting_holes:
- - -5.7
  - 0.35
- - 5.7
  - 0.35
coordinate_system: Component face up with sensor packages above and header row along bottom. Hole pairs
  relative to centre, +Y up; connector and clearance coordinates from upper left, +Y down, mm.
geometry_evidence:
  note: Seller gallery 1 explicitly labels both board edges 15 mm; description says 1.5 x 1.5 mm. Use
    the dimensioned image provisionally, not a silent unit conversion.
  estimate: Gallery 2 straight-on component face spans x=238..363 and y=163..289 pixels. Scaling X and
    Y separately by 15/125 and 15/126, apparent hole centres (253,223) and (348,223) are approximately
    (1.8,7.14) and (13.2,7.14) mm from upper left. Hole bores appear about 23 px across, approximately
    2.8 mm. Pad centres span about 66 px, consistent with three assumed 2.54 mm intervals. Square first
    pad is approximately [3.7,13.2]. All dimensions and photo estimates need physical verification.
  limits: Seller outline is unverified; board thickness 1.6 mm, square corners and sensor clearance heights
    are assumptions. No tolerance or material is established.
study_review:
  checked: '2026-12-22'
  option: 'Color: Module'
  evidence:
  - Gallery 1 dimensioned component face shows 15 mm by 15 mm, two bores and four pads labeled VDD SDA
    GND SCL.
  - Gallery 2 shows component face with header along bottom, sensor packages at top and a separate straight
    four-pin strip. Square pad at VDD on the left.
  - Gallery 3 oblique view and gallery 5 selected option show two metal packages, three small devices
    and unsoldered pads.
  - Gallery 4 reverse is marked AHT20+BMP280. Its header edge is at the top in the image; front and reverse
    must be mirrored with the same physical edge held fixed.
  - Seller text states 1.5*1.5mm, says I2C and 4P GROVE cable, and separately gives 2.8–5 V and 2.0–5
    V; generic specification says analog.
  uncertainty: 15 mm image and 1.5 mm text conflict; 15 mm is a provisional seller graphic, not a measurement.
    Actual sensor markings, fitted header, routing and voltage limits are unverified.
electronics:
  function: Seller identifies combined temperature, humidity and pressure sensors with I2C interface.
  placement_assumption: Use gallery 2 orientation, component face up and host row along bottom. Header
    shown loose, so no fitted body is asserted.
  matching_notes: 'Local four-pin straight header provides candidate 2.54 mm land pattern and symbol only.
    Both metal sensor packages are unmatched: labels on reverse establish board designation, not chip
    markings or package assignment.'
  unknowns: Actual sensor part codes, electrical limits, component heights, mounting geometry and any
    rear routing require a physical sample.
components:
- item: Four-position host header
  quantity: 1
  marking: Square VDD pad
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
- item: Larger vented sensor package
  quantity: 1
  marking: unreadable; AHT20 and BMP280 claimed on board
  status: unmatched
- item: Smaller vented sensor package
  quantity: 1
  marking: unreadable; AHT20 and BMP280 claimed on board
  status: unmatched
- item: Surface-mount passive devices
  quantity: 3
  marking: values unverified
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Component face up, sensors above and header at bottom.
  numbering: Board positions left to right; local pad 1 is square VDD at left.
  row_order: VDD SDA GND SCL left to right.
  placement: Four pads at assumed 2.54 mm pitch, first pad estimated at [3.7,13.2] mm. Header is supplied
    separately.
  model_note: Provisional outline and clearance shapes from listing images. Sensor identities and fitted
    header orientation are not confirmed.
  pinout_note: Silkscreen order VDD SDA GND SCL; seller voltage claims conflict and need verification.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 3.7
    - 13.2
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VDD
    - SDA
    - GND
    - SCL
    pads_only: true
  pin_descriptions:
    VDD: Supply input; verify operating voltage.
    SDA: I2C bidirectional data line.
    GND: Ground return.
    SCL: I2C clock line.
  survey:
  - - Outline
    - 15 mm square per gallery; text disagrees
  - - Contacts
    - VDD SDA GND SCL, square VDD pad
  - - Mounting
    - Two opposite bores; positions estimated
  - - Devices
    - Two packages; exact codes unverified
study_geometry:
  basis: Two package outlines estimated from component-face gallery image; heights are assumed for clearance
    only.
  boxes:
  - - SensorA
    - silver
    - 5.6
    - 2.7
    - 0
    - 2.2
    - 2.2
    - 1
  - - SensorB
    - silver
    - 10.3
    - 2.7
    - 0
    - 3
    - 3
    - 1.2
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
| [Four-position host header · Square VDD pad](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1) | Candidate — unverified |
| Larger vented sensor package · unreadable; AHT20 and BMP280 claimed on board | unmatched |
| Smaller vented sensor package · unreadable; AHT20 and BMP280 claimed on board | unmatched |
| Surface-mount passive devices · values unverified | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
