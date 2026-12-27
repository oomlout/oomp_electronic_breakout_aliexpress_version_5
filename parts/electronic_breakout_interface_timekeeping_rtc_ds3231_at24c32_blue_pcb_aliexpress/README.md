<!-- oomp:readme:start -->
# DS3231 AT24C32 real-time clock module, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

Blue DS3231 Module option with coin-cell holder; distinct from Mini DS3231 Module.

Header candidate uses pads only; bent tails and holder are estimated clearance solids. Auxiliary contacts are markers, not copper. Chamfers and small parts omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/timekeeping/rtc/ds3231/at24c32/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012408387206.html)

## Details

[oom.lt/0f47a1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress) · BIP39 **aunt dial fly person** · MD5-6 `0F47A1`

PCB outline · 38 × 22 mm<br>
[Part folder](./) · `electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: timekeeping
taxonomy_5: rtc
taxonomy_6: ds3231
taxonomy_7: at24c32
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 31
webpage_aliexpress: https://www.aliexpress.com/item/1005012408387206.html
part_number_aliexpress: '1005012408387206'
sources:
  listing: https://www.aliexpress.com/item/1005012408387206.html
title: DS3231 AT24C32 real-time clock module, blue PCB
description: I2C clock and memory board with coin-cell holder and end headers.
variant: Blue DS3231 Module option with coin-cell holder; distinct from Mini DS3231
  Module.
identity_evidence: Selected DS3231 Module option shows blue rectangular board with
  coin-cell holder, three visible mounting holes, fitted six-pin header and four exposed
  end contacts; seller identifies DS3231 and AT24C32.
breakout_pcb_width: 38
breakout_pcb_height: 22
geometry_evidence:
  seller: Seller description states 38 x 22 x 14 mm overall; outline taken as provisional
    38 x 22 mm.
  photo: Straight-on gallery image spans x163–409, y205–351 pixels, with visible hole
    centers approximately (190,218), (361,218), (361,340), equivalent to [4.1,2.0],
    [30.6,2.0], [30.6,20.3] mm. Approximate hole diameter 2.1 mm. No fourth hole is
    visible at lower left.
  connections: Right fitted header top to bottom 32K SQW SCL SDA VCC GND, center x
    about 36.6, y=5.2 to 17.9 mm. Left exposed contacts SCL SDA VCC GND, estimated
    x=1.7, y=7.4 to 15.02 mm. Both pitch assumed 2.54 mm.
  limits: Dimensions and placement need specimen measurement, including edge clearance,
    corner chamfers and holder size. Board thickness 1.6 mm and square corners are
    assumptions; chamfers are omitted.
listing_review:
  checked: '2026-12-22'
  item: '1005012408387206'
  store: EstarDyn Factory Store
  selected_variant: DS3231 Module
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Selected option image shows blue board, large coin-cell holder, fitted six-pin
    end header and three visible mounting holes. The earlier four-hole description
    was corrected after viewing the straight-on gallery image.
  - Seller description claims 38 by 22 mm, DS3231 clock and AT24C32 memory; component
    markings need verification.
  - Selected board image labels 32K, SQW, SCL, SDA, VCC and GND; other end has additional
    pads.
  - Specification states battery not included; listing distinguishes a mini option.
  conflicts:
  - Seller description mentions an LIR2032 rechargeable cell but also says battery
    is not included; verify charging circuit and actual compatible cell before use.
open_questions:
- Measure PCB and mounting centres, holder footprint and height and header overhang.
- Confirm DS3231 and AT24C32 component markings, both connector pin orders and bus
  connections.
- Verify charging circuitry and compatible battery chemistry on the actual board.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.1
mounting_holes:
- - -14.9
  - 9.0
- - 11.6
  - 9.0
- - 11.6
  - -9.3
coordinate_system: Component face up, auxiliary contacts at left, fitted header at
  right, 32K uppermost. Hole coordinates from board centre (+Y up); connectors and
  bodies from upper left (+Y down), mm.
study_review:
  checked: '2026-12-23'
  option: DS3231 Module
  evidence:
  - Selected gallery photo shows three visible bores, fitted six-pin right-angle host
    header and four exposed contacts at opposite end, with readable labels.
  - Right row 32K SQW SCL SDA VCC GND top to bottom. Left row SCL SDA VCC GND top
    to bottom. Separate signal names preserve unknown continuity.
  - Seller claims 38 x 22 x 14 mm and DS3231/AT24C32; listing says battery not included
    while describing an LIR2032 rechargeable cell.
  uncertainty: Measure outline, chamfers, hole positions and sizes, contact copper,
    host header and holder. Verify actual IC markings, connectivity and charging circuit/battery
    chemistry.
electronics:
  function: DS3231 real-time clock with AT24C32 memory, I2C host and auxiliary contacts.
  placement_assumption: Holder component face up; fitted host header right, auxiliary
    contacts left.
  matching_notes: Six-pin 2.54 mm OOMP header is a pitch candidate and is pads-only
    because pictured tails are bent. Auxiliary contact positions are drawing-only
    and their copper and drills are unverified; no continuity assumed.
  unknowns: Chip markings, auxiliary continuity, battery charging circuit, compatible
    chemistry, and all dimensions require physical verification.
components:
- item: Six-pin host header
  quantity: 1
  marking: 32K SQW SCL SDA VCC GND
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
- item: Solder lands
  quantity: 4
  marking: SCL SDA VCC GND auxiliary row
  status: unmatched
- item: Coin-cell holder
  quantity: 1
  marking: Battery not included per listing
  status: unmatched
- item: RTC and memory
  quantity: 2
  marking: DS3231 and AT24C32 per seller
  status: unmatched
- item: Passives
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Holder face up; fitted header at right, 32K uppermost.
  numbering: Right header top to bottom; independent left contact drawings top to
    bottom.
  row_order: 'Right: 32K SQW SCL SDA VCC GND. Left: SCL SDA VCC GND.'
  placement: Photo-estimated centers; 2.54 mm pitch candidate, edge clearance to be
    verified.
  land_location_note: Four auxiliary locations shown as drawing-only because copper
    and drilling are unknown. Shared labels do not establish continuity.
  model_note: Header candidate uses pads only; bent tails and holder are estimated
    clearance solids. Auxiliary contacts are markers, not copper. Chamfers and small
    parts omitted.
  pinout_note: Measure all locations and hole sizes; verify duplicate labels and battery
    charging circuit on a sample.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_6_pin
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 36.6
    - 5.2
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - 32K
    - SQW
    - SCL
    - SDA
    - VCC
    - GND
    pads_only: true
  - ref: J2
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 7.4
    pads:
    - 1
    signals:
    - SCL_AUX
    label_edge: left
  - ref: J3
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 9.94
    pads:
    - 1
    signals:
    - SDA_AUX
    label_edge: left
  - ref: J4
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 12.48
    pads:
    - 1
    signals:
    - VCC_AUX
    label_edge: left
  - ref: J5
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm:
    - 1.5
    - 1.5
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 1.7
    - 15.02
    pads:
    - 1
    signals:
    - GND_AUX
    label_edge: left
  pin_descriptions:
    32K: 32 kHz output per legend.
    SQW: Square-wave / interrupt output per legend.
    SCL: I2C clock per legend.
    SDA: I2C data per legend.
    VCC: Supply input; seller claims 3.3 to 5.5 V.
    GND: Supply return.
    SCL_AUX: Auxiliary clock-labelled contact; continuity unverified.
    SDA_AUX: Auxiliary data-labelled contact; continuity unverified.
    VCC_AUX: Auxiliary supply-labelled contact; continuity unverified.
    GND_AUX: Auxiliary return-labelled contact; continuity unverified.
  survey:
  - - Host
    - 32K SQW SCL SDA VCC GND
  - - Auxiliary
    - Four drawing-only contacts
  - - Mounting
    - Three visible bores, estimated
  - - Battery
    - Not included; chemistry unverified
study_geometry:
  basis: Holder and bent header approximated by solid clearance envelopes, not detailed
    construction. Four auxiliary markers are illustrative only.
  contact_relief_mm: 0.05
  cylinders:
  - - Holder
    - charcoal
    - 16.5
    - 11
    - 0
    - 10.1
    - 7
  boxes:
  - - HeaderBody
    - charcoal
    - 36.6
    - 11.55
    - 0
    - 2.54
    - 15.24
    - 2.54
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
| [Six-pin host header · 32K SQW SCL SDA VCC GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) (J1) | Candidate — unverified |
| Solder lands · SCL SDA VCC GND auxiliary row | unmatched |
| Coin-cell holder · Battery not included per listing | unmatched |
| RTC and memory · DS3231 and AT24C32 per seller | unmatched |
| Passives | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
