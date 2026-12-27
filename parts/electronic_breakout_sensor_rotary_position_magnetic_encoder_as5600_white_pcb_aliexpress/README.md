<!-- oomp:readme:start -->
# AS5600 magnetic angle encoder breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS option, white PCB

Seven thin markers show locations, not copper or drills. Sensor body approximate; magnet and passives omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/rotary_position/magnetic_encoder/as5600/white_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009599844485.html)

## Details

[oom.lt/999558](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress) · BIP39 **office print cigar fame** · MD5-6 `999558`

PCB outline · 23.5 × 23.1 mm<br>
[Part folder](./) · `electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: rotary_position
taxonomy_5: magnetic_encoder
taxonomy_6: as5600
taxonomy_7: white_pcb
taxonomy_14: aliexpress
shortlist_rank: 58
webpage_aliexpress: https://www.aliexpress.com/item/1005009599844485.html
part_number_aliexpress: '1005009599844485'
sources:
  listing: https://www.aliexpress.com/item/1005009599844485.html
title: AS5600 magnetic angle encoder breakout
description: White magnetic angle sensor board with four corner mounting holes and
  two signal pad groups.
variant: 1PCS option, white PCB
identity_evidence: Seller title identifies AS5600 12-bit magnetic encoder; selected
  images show white square board with centrally mounted sensor and four corner holes.
listing_review:
  checked: '2026-12-22'
  item: '1005009599844485'
  store: SAILBOT Choice Store
  selected_variant: 1PCS
  source: Exact AliExpress listing in visible in-app browser, selected option and
    front and back images.
  observations:
  - Image labels VCC, OUT and GND on one side and DIR, SCL, SDA and GPO on the other.
  - The sensor lies near the board centre; the centre-to-hole geometry is not dimensioned.
  conflicts:
  - Seller title states 3.3 V while specification field says 5 V; confirm board supply
    and logic limits.
open_questions:
- Measure sensor centre relative to all mounting holes, board outline, header pitch
  and magnet spacing; verify fitted device and safe supply voltage.
- Verify seller's 3.3 V and 5 V conflict, GPO function, hole centres relative to sensor,
  board outline and magnet stand-off.
breakout_pcb_width: 23.5
breakout_pcb_height: 23.1
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.6
mounting_holes:
- - -8.05
  - 8.13
- - 8.15
  - 8.13
- - -8.05
  - -8.07
- - 8.15
  - -8.07
coordinate_system: Component face up, VCC OUT GND at left, DIR SCL SDA GPO at right.
  Contacts from upper left (+Y down); holes from centre (+Y up), mm.
geometry_evidence:
  estimate: Straight-on seller image shows right contact centres y421,467,512,557
    px, span 136 px over three intervals. Assuming 2.54 mm pitch gives 17.85 px/mm.
    Image outline approximately x112..531 and y298..710 px gives 23.5 x 23.1 mm; four
    bore centres about (176,359), (465,359), (176,648), (465,648), corresponding to
    x3.6/19.8 and y3.4/19.6 mm. Left row x201 y454,500,547; right x441 y421,467,512,557;
    rounded positions listed.
  limits: Pitch, outline and bore diameter 3.6 mm are image-derived estimates, not
    measured. Rounded corners approximated square; 1.6 mm thickness assumed. Contact
    marker diameter 1.2 mm is illustrative, not a drill or copper specification.
study_review:
  checked: '2026-12-23'
  option: 1PCS white board
  evidence:
  - Straight-on gallery and expanded description picture show four corner holes, central
    sensor, loose header and small magnet. Left row reads VCC OUT GND; right row DIR
    SCL SDA GPO top to bottom.
  - Seller describes 3.3 V VCC, OUT as PWM/analog, DIR as direction selection, SCL
    and SDA as I2C; listing specification field says 5 V.
  - Board size and hole locations are derived solely from photo assuming 2.54 mm contact
    pitch.
  uncertainty: Measure board and all hole centres relative to sensor, contact and
    drill geometry, actual IC marking, magnet spacing, and resolve operating voltage.
electronics:
  function: Magnetic angle sensor carrier with analog/PWM and I2C contacts.
  placement_assumption: Component face up, three-contact row left, four-contact row
    right.
  matching_notes: Loose header is an accessory; individual contact locations only,
    no assumed copper or installed header.
  unknowns: GPO function, supply range, magnetic alignment, copper geometry and fitted
    components require verification.
components:
- item: Solder lands
  quantity: 7
  marking: VCC OUT GND; DIR SCL SDA GPO
  status: unmatched
- item: Loose seven-pin header strip
  quantity: 1
  marking: Pitch assumed 2.54 mm
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_7_pin
- item: Magnetic angle sensor
  quantity: 1
  marking: AS5600 per seller
  status: unmatched
- item: Magnet accessory
  quantity: 1
  marking: Dimensions and polarity unverified
  status: unmatched
- item: Passive components
  status: unmatched
interface:
  kind: mixed
  mask: White
  orientation: Component face up; VCC OUT GND left, DIR SCL SDA GPO right, top to
    bottom.
  numbering: Each displayed contact is independent; physical pad numbering unverified.
  row_order: Left VCC OUT GND; right DIR SCL SDA GPO.
  placement: Outline and positions estimated by scaling image against assumed 2.54
    mm pitch.
  land_location_note: Seven drawing-only contact locations; copper extents and drill
    dimensions are unverified, header is loose.
  mounting_note: Four mounting holes estimated from photo; verify their location relative
    to sensor centre.
  model_note: Seven thin markers show locations, not copper or drills. Sensor body
    approximate; magnet and passives omitted.
  pinout_note: Verify supply, physical positions, sensor alignment, GPO and magnet
    spacing on sample.
  connectors:
  - ref: J1
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 5.0
    - 8.75
    pads:
    - 1
    signals:
    - VCC
    label_edge: left
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 5.0
    - 11.29
    pads:
    - 1
    signals:
    - OUT
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 5.0
    - 13.83
    pads:
    - 1
    signals:
    - GND
    label_edge: left
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 18.45
    - 6.9
    pads:
    - 1
    signals:
    - DIR
    label_edge: right
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 18.45
    - 9.44
    pads:
    - 1
    signals:
    - SCL
    label_edge: right
  - ref: J6
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 18.45
    - 11.98
    pads:
    - 1
    signals:
    - SDA
    label_edge: right
  - ref: J7
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.2
    - 1.2
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 18.45
    - 14.52
    pads:
    - 1
    signals:
    - GPO
    label_edge: right
  pin_descriptions:
    VCC: Power supply; description says 3.3 V, specification field says 5 V.
    OUT: Analog or PWM output per seller.
    GND: Power return.
    DIR: Direction select; seller describes ground or VCC selection.
    SCL: I2C clock.
    SDA: I2C data.
    GPO: Board label GPO; function and direction unverified.
  survey:
  - - Contacts
    - Seven drawing-only locations
  - - Mounting
    - Four estimated corner bores
  - - Outline
    - Photo estimate; assumed pitch
  - - Supply
    - 3.3 V / 5 V claims conflict
study_geometry:
  basis: Estimated central sensor clearance box; seven contact relief markers are
    illustrative, not copper. Magnet, passives and loose header omitted.
  contact_relief_mm: 0.05
  boxes:
  - - Sensor
    - charcoal
    - 11.75
    - 11.55
    - 0
    - 4
    - 4
    - 1.5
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
| Solder lands · VCC OUT GND; DIR SCL SDA GPO | unmatched |
| [Loose seven-pin header strip · Pitch assumed 2.54 mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| Magnetic angle sensor · AS5600 per seller | unmatched |
| Magnet accessory · Dimensions and polarity unverified | unmatched |
| Passive components | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
