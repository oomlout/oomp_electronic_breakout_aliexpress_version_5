<!-- oomp:readme:start -->
# CJMCU-226 INA226 power monitor breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

no welding option, red PCB

Nine drawing-only contact locations; copper, drills and loose connector bodies omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina226/cjmcu_226/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010311920166.html)

## Details

[oom.lt/976406](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress) · BIP39 **number cage pair dismiss** · MD5-6 `976406`

PCB outline · 27 × 20 mm<br>
[Part folder](./) · `electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: power_monitor
taxonomy_5: current_voltage
taxonomy_6: ina226
taxonomy_7: cjmcu_226
taxonomy_8: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 71
webpage_aliexpress: https://www.aliexpress.com/item/1005010311920166.html
part_number_aliexpress: '1005010311920166'
sources:
  listing: https://www.aliexpress.com/item/1005010311920166.html
title: CJMCU-226 INA226 power monitor breakout
description: Red INA226 I2C shunt monitor with separate terminal blocks and header.
variant: no welding option, red PCB
identity_evidence: Seller identifies CJMCU-226 INA226; selected no-welding photo shows a red PCB, shunt marked R010
  and separate green and blue two-position terminals.
breakout_pcb_width: 27
breakout_pcb_height: 20
geometry_evidence:
  initial: Gallery image states 20.1 x 27 mm; description and artwork say 20 x 27 mm. The longer edge is horizontal
    in the expanded artwork; artwork R10 versus selected photo R010 requires sample verification.
  estimate: Expanded seller artwork, viewport 1253 x 705, bare bounds [125,186,626,558]; photo_measure gives 0.05389
    by 0.05376 mm/px and approximately 0.22 mm reading error. Host intervals 2.527, 2.581, 2.527, 2.527 mm; power
    intervals 5.0, 5.054, 5.0 mm. The 20.1 mm alternative moves the furthest hole about 0.088 mm.
  mounting: The 16.00 mm dimension runs from the left PCB edge to the upper bore centre. The lower
    bore aligns at the same X in the drawing. Both estimated X values round to 16.01 mm from pixels.
    Use 16.00 mm for the common axis and estimate Y from the artwork. Square corners assumed.
  limits: The artwork is illustrative. Verify actual board, shunt marking, geometry, bores,
    pitch, pads and continuity. Loose terminals and header are not represented as fitted.
listing_review:
  checked: '2026-12-22'
  item: '1005010311920166'
  store: Shop1105206713 Store
  selected_variant: no welding
  source: Exact AliExpress listing in visible in-app browser, selected option and dimension image.
  observations:
  - R010 marking appears on the centrally mounted shunt; confirm actual resistance before electrical use.
  - Two separate two-position screw terminals and a header are shown loose in the selected option.
  - Expanded description says PCB 20 x 27 mm, fixing hole 3 mm, 2.7-5.5 V supply and lists VCC GND SDA SCL ALERT
    and A0/A1, but does not unambiguously assign every physical contact.
  - A buyer reports VBUS permanently wired and only high-side measurement; seller claims high- and low-side measurement.
  conflicts:
  - Seller claims high- and low-side sensing; buyer reports fixed VBUS connection limits the board to high-side
    measurements. Seller describes one terminal in the package while option image shows two loose terminal blocks.
open_questions:
- Use continuity checks to establish both terminal pin maps, VBUS wiring and physical header order; verify actual
  shunt resistance/rating.
- Measure hole centres and verify package contents and clearance.
study_review:
  checked: '2026-12-23'
  option: no welding
  evidence:
  - 'Expanded seller description contains a straight-on dimensioned PCB artwork: 27.00 by 20.00 mm, five host holes
    and four power holes, two mounting bores; matches the selected red board layout, but artwork marks the shunt
    R10 whereas the selected photo shows R010.'
  - Host artwork reads VCC GND SDA SCL ALERT; four terminal hole locations are exposed. Seller description says
    3 mm fixing holes and 20 by 27 mm; gallery labels 20.1 by 27 mm.
  - Artwork image does not confirm electrical continuity, shunt rating, PCB material or actual supplied hardware.
  - Rechecked the no welding option at Shop1105206713 Store. Gallery 4 shows loose hardware and
    R010. Gallery 6 places the square host pad at ALERT. Gallery 5 shows the bare rear with VIN,
    GND, GND, VOUT from left to right below the header. Turn that view clockwise until the square
    host pad is at lower right, then mirror X once. The power legends run top to bottom on the
    right and agree with the expanded artwork. Gallery 2 shows the fitted variant separately.
  - The seller text also spells one terminal CND. Retain the visible GND legends independently.
    The two loose terminal pairs occupy J2 positions 1-2 and 3-4. This grouping follows the
    printed divider and does not establish current paths or ratings.
  uncertainty: Verify the artwork matches the supplied option, dimensions, shunt, hole centres, power polarity and
    continuity on a sample.
photo_metrology:
  views:
  - image: Expanded description dimensioned PCB artwork, 1253 x 705 viewport
    option: no welding
    source: Seller artwork arrows 27.00 x 20.00 mm. Alternate gallery width 20.1 mm.
    face: front
    straight_on: true
    size_mm:
    - 27
    - 20
    bounds_px:
    - 125
    - 186
    - 626
    - 558
    error_px: 2
    points_px:
      J1.1:
      - 153
      - 277
      J1.2:
      - 153
      - 324
      J1.3:
      - 153
      - 372
      J1.4:
      - 153
      - 419
      J1.5:
      - 153
      - 466
      J2.1:
      - 553
      - 232
      J2.2:
      - 553
      - 325
      J2.3:
      - 553
      - 419
      J2.4:
      - 553
      - 512
      H1:
      - 422
      - 232
      H2:
      - 422
      - 512
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
      J2:
        axis: y
        points:
        - J2.1
        - J2.2
        - J2.3
        - J2.4
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3
mounting_holes:
- - 2.5
  - 7.53
- - 2.5
  - -7.53
coordinate_system: Component-side artwork, power holes right; origin upper left, x right, y down. Hole offsets centre-origin,
  y up.
electronics:
  function: INA226 I2C current and voltage monitor per seller.
  placement_assumption: Component-side seller artwork with host holes left and power holes right; header and two
    terminals supplied loose.
  matching_notes: Five-way 2.54 mm header and 5 mm two-way terminal candidates exist, but loose hardware and land
    dimensions are not verified; nine positions shown as drawings only.
  unknowns: Artwork marks shunt R10 while selected image shows R010. Confirm board, dimensions, copper, terminal
    polarity, continuity and rating on specimen.
components:
- item: Host and power contacts
  marking: Five host and four power holes in seller artwork
  status: unmatched
  quantity: 9
- item: Loose connectors
  marking: Header and two terminal blocks in selected image
  status: unmatched
- item: Monitor IC and shunt
  marking: INA226 claimed; R010 photo, R10 artwork
  status: unmatched
- item: Configuration bridges and passives
  marking: A0/A1 artwork; state and continuity unknown
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Component-side seller artwork, power holes right, host holes left.
  numbering: Both rows top to bottom.
  row_order: Host VCC GND SDA SCL ALERT and power VIN GND GND VOUT. Both read top to bottom.
  placement: 'Seller dimensioned artwork: 27 x 20 mm, estimated positions with about 0.22 mm reading error.'
  mounting_note: Two 3 mm bores at X 16 mm. Verify Y positions on a sample.
  model_note: Nine drawing-only contact locations; copper, drills and loose connector bodies omitted.
  pinout_note: Labels follow the artwork and silk. Verify polarity, GND continuity and VBUS routing before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Host and power contacts
    location_only: true
    location_basis: Five host hole centres visible in seller artwork; hardware supplied loose and land construction
      unverified.
    pad1_mm:
    - 1.51
    - 4.89
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    signals:
    - VCC
    - HOST_GND
    - SDA
    - SCL
    - ALERT
  - ref: J2
    family: contact_row
    id: study_contact_row_4
    inventory_item: Host and power contacts
    location_only: true
    location_basis: Four power hole centres visible in seller artwork; two terminal blocks loose and land construction
      unverified.
    pad1_mm:
    - 23.07
    - 2.47
    pitch_mm: 5.02
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VIN
    - GND_2
    - GND_3
    - VOUT
  pin_names:
    HOST_GND: GND
    GND_2: GND
    GND_3: GND
  pin_descriptions:
    VCC: Logic supply. Verify voltage.
    HOST_GND: Host ground. Check continuity.
    SDA: I2C data.
    SCL: I2C clock.
    ALERT: Alert output per seller.
    VIN: Input marking. Confirm polarity.
    GND_2: Upper pair ground. Check continuity.
    GND_3: Lower pair ground. Check continuity.
    VOUT: Output marking. Confirm current path.
  survey:
  - - Host
    - Five holes, VCC through ALERT per artwork
  - - Power
    - VIN GND and GND VOUT. Verify wiring.
  - - Connectors
    - Header and terminals loose, bodies omitted
  - - Outline
    - 27 x 20 mm artwork; 20.1 mm gallery
study_geometry:
  contact_relief_mm: 0.04
  basis: 0.8 mm markers and 0.04 mm relief are illustrative, not copper or drills; 1.6 mm thickness assumed. Artwork
    requires specimen verification.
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
| Host and power contacts · Five host and four power holes in seller artwork | unmatched |
| Loose connectors · Header and two terminal blocks in selected image | unmatched |
| Monitor IC and shunt · INA226 claimed; R010 photo, R10 artwork | unmatched |
| Configuration bridges and passives · A0/A1 artwork; state and continuity unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
