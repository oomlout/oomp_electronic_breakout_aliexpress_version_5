<!-- oomp:readme:start -->
# VL53L0X V2 time-of-flight distance sensor breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

GY-VL53L0XV2 purple PCB

Six drawing-only centres. Copper, drills, loose header and sensor body omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/distance/time_of_flight/vl53l0x/v2/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008119148487.html)

## Details

[oom.lt/a351c4](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress) · BIP39 **person mixed crumble curious** · MD5-6 `A351C4`

PCB outline · 12.5 × 25 mm<br>
[Part folder](./) · `electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: distance
taxonomy_5: time_of_flight
taxonomy_6: vl53l0x
taxonomy_7: v2
taxonomy_8: purple_pcb
taxonomy_14: aliexpress
shortlist_rank: 37
webpage_aliexpress: https://www.aliexpress.com/item/1005008119148487.html
part_number_aliexpress: '1005008119148487'
sources:
  listing: https://www.aliexpress.com/item/1005008119148487.html
title: VL53L0X V2 time-of-flight distance sensor breakout
description: Purple VL53L0X V2 I2C ranging sensor module with six connection pads and mounting ears.
variant: GY-VL53L0XV2 purple PCB
identity_evidence: Selected VL53L0X V2 option and seller listing title identify the module; gallery shows
  purple PCB with six pads and separate header.
breakout_pcb_width: 12.5
breakout_pcb_height: 25
geometry_evidence:
  initial: Seller dimension image claims 25 by 12.5 mm; verify orientation and whether mounting ears are
    included before modelling.
  estimate: Raw FRONT and BACK in one description panel. Allow 2 px for front edges, 3 px for blur and
    slight rear slope. X scales about 0.069 and 0.070 mm per pixel, Y 0.0674. Reading errors about 0.28
    and 0.43 mm before lens and scale uncertainty. Host intervals 2.49 to 2.56 mm in both views. Bore
    spacing about 20.1 mm.
  limits: Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal
    levels and header fit on a specimen. Material, stack and tolerances unknown.
  profile: Front shoulders at image X525 and 760. Ear width about 74 px, bore about 50 px. Approximate
    semicircles R2.5 with square roots, small transition fillets unresolved. Use common X6.4 within front
    and rear uncertainty. Nominal radial web 0.8 mm.
  optics: Front package projects around image X607..681, Y439..489. Approximate centre X8.3 Y12.5 mm.
    Optical aperture, field of view, height and keepout unknown.
listing_review:
  checked: '2026-12-22'
  item: '1005008119148487'
  store: HONGWEIWEI Factory Store
  selected_variant: VL53L0X V2
  source: Exact AliExpress listing in visible in-app browser, selected option, gallery, specifications
    and seller description.
  observations:
  - Seller states IIC communication, 3.3 to 5 V supply and 2 m measuring distance.
  - Purple board has mounting ears and six pads with a loose header shown.
  conflicts:
  - Platform AI overview claims 4 m but seller description states 2 m; do not rely on AI overview.
open_questions:
- Verify board dimensions, mounting-hole geometry, connector labels, pitch, sensor marking and electrical
  characteristics against a physical sample.
- Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal levels
  and header fit on a specimen.
study_review:
  checked: '2026-12-23'
  option: 'Color: VL53L0X V2'
  evidence:
  - Exact HONGWEIWEI VL53L0X V2 selection. Gallery 1-7, option magnifier and expanded description and
    specifications. HW-843, VL53L0XV2 and six legends match FRONT panel. BACK has three small parts near
    HW and the same single row. Straight header shown loose.
  - Selected option and gallery 7 have extension lines outside both rounded ears. Face-on FRONT spans
    371 px including ears and about 235 px between main shoulders, at 181 px width. Only full span is
    close to the stated 2:1 aspect. BACK spans 371 by 179. Rotated front clockwise and back counterclockwise
    before mirroring rear once, matching corner dot.
  - Use printed VCC GND SCL SDA GPIO1 XSHUT. Adjacent generic table adds VDD and VIN and switches data
    and clock order, so do not copy its electrical claims. Seller says 2 m and 3.3 to 5 V. Ratings, logic
    and actual sensor unconfirmed.
  uncertainty: Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout,
    signal levels and header fit on a specimen.
photo_metrology:
  views:
  - image: Description front panel, 880 x 635 viewport
    option: 'Color: VL53L0X V2'
    source: Selected option image, 12.5 mm body width and 25 mm between extension lines at ear tips. Both
      faces in one seller composite.
    face: front
    straight_on: true
    rotate_cw: 90
    size_mm:
    - 12.5
    - 25
    bounds_px:
    - 458
    - 403
    - 829
    - 584
    error_px: 2
    points_px:
      J1.1:
      - 550
      - 562
      J1.2:
      - 588
      - 562
      J1.3:
      - 626
      - 562
      J1.4:
      - 664
      - 562
      J1.5:
      - 702
      - 562
      J1.6:
      - 739
      - 562
      H1:
      - 494
      - 493
      H2:
      - 792
      - 491
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
  - image: Description rear panel, 880 x 635 viewport
    option: 'Color: VL53L0X V2'
    source: Selected option image, 12.5 mm body width and 25 mm between extension lines at ear tips. Both
      faces in one seller composite.
    face: rear
    straight_on: true
    rotate_cw: 270
    size_mm:
    - 12.5
    - 25
    bounds_px:
    - 72
    - 406
    - 443
    - 585
    error_px: 3
    points_px:
      J1.1:
      - 350
      - 561
      J1.2:
      - 312
      - 561
      J1.3:
      - 274
      - 561
      J1.4:
      - 236
      - 561
      J1.5:
      - 199
      - 561
      J1.6:
      - 161
      - 561
      H1:
      - 405
      - 490
      H2:
      - 107
      - 493
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
        - J1.5
        - J1.6
previous_study_review:
  checked: '2026-12-23'
  option: VL53L0X V2
  evidence:
  - Selected gallery shows purple GY-VL53L0XV2 board with two offset protruding rounded mounting ears
    and six exposed contact positions; straight six-pin header is loose.
  - Front legends read VCC GND SCL SDA GPIO1 XSHUT in order. Seller identifies IIC and XSHUT/reset and
    GPIO/interrupt, claiming 3.3–5 V and 2 m range; AI overview says 4 m.
  - Existing source quotes 25 x 12.5 mm from a dimension image, but ear radii, offsets, hole centers and
    board body outline are not dimensioned; angled gallery prevents confident placement.
  blocker: Measure the bare body and both offset ears and bore centers, contact centers/copper/drilling
    and optical clearance. Add tested source-driven nonrectangular outline support consistently across
    KiCad, 3D and dimension/pinout drawings before completing.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - 0.15
  - 10
- - 0.15
  - -10
coordinate_system: Sensor face, VCC at upper left, XSHUT below. Origin upper left, mm, X right, Y down.
  Bore offsets from centre, Y up.
electronics:
  function: VL53L0X V2 time-of-flight distance sensor breakout per seller.
  placement_assumption: Sensor face, VCC at upper left, XSHUT below.
  matching_notes: OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin has symbol, model
    and footprint. Similar spacing cannot establish hole or plating dimensions. Header is loose. Survey
    centres only.
  unknowns: Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal
    levels and header fit on a specimen.
components:
- item: Solder lands
  marking: Six exposed circular positions
  status: unmatched
  quantity: 6
- item: Loose header
  marking: Single row
  status: unmatched
  quantity: 1
- item: Optical sensor
  marking: VL53L0X per listing
  status: unmatched
  quantity: 1
- item: Reverse electronics
  marking: IC and passives, codes uncertain
  status: unmatched
interface:
  kind: mixed
  mask: Purple
  orientation: Sensor face, VCC at upper left, XSHUT below.
  numbering: Horizontal rows left to right, vertical rows top to bottom.
  row_order: Front silk order. Check supply, logic and XSHUT before connecting.
  placement: Raw FRONT and BACK in one description panel. Allow 2 px for front edges, 3 px for blur and
    slight rear slope. X scales about 0.069 and 0.070 mm per pixel, Y 0.0674. Reading errors about 0.28
    and 0.43 mm before lens and scale uncertainty. Host intervals 2.49 to 2.56 mm in both views. Bore
    spacing about 20.1 mm.
  mounting_note: Two estimated 3.4 mm bores. Check narrow ear walls.
  model_note: Six drawing-only centres. Copper, drills, loose header and sensor body omitted.
  pinout_note: Front silk order. Check supply, logic and XSHUT before connecting.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Solder lands
    location_only: true
    location_basis: All six centres visible on both faces. Copper and drill unresolved.
    pad1_mm:
    - 1.6
    - 6.24
    pitch_mm: 2.55
    marker_mm: 0.7
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - J1_1
    - J1_2
    - J1_3
    - J1_4
    - J1_5
    - J1_6
  pin_names:
    J1_1: VCC
    J1_2: GND
    J1_3: SCL
    J1_4: SDA
    J1_5: GPIO1
    J1_6: XSHUT
  pin_descriptions:
    J1_1: Supply marking. Verify voltage.
    J1_2: Ground marking. Check continuity.
    J1_3: I2C clock marking.
    J1_4: I2C data marking.
    J1_5: Interrupt per seller. Verify levels.
    J1_6: Shutdown input. Check pullup and levels.
  survey:
  - - Contacts
    - VCC to XSHUT, 6 markers only
  - - Outline
    - 25 mm includes both ears
  - - Bores
    - Check 20 mm estimated spacing
  - - Optics
    - Measure clearance above sensor
study_geometry:
  contact_relief_mm: 0.04
  basis: Marker diameter and 0.04 mm relief are illustrative. Assume 1.6 mm thickness. Six drawing-only
    centres. Copper, drills, loose header and sensor body omitted.
hole_diameter_mm: 3.4
breakout_outline:
  outer:
  - - 0
    - 4.55
  - - 3.9
    - 4.55
  - - 3.9
    - 2.5
  - via:
    - 6.4
    - 0
    to:
    - 8.9
    - 2.5
  - - 8.9
    - 4.55
  - - 12.5
    - 4.55
  - - 12.5
    - 20.35
  - - 8.9
    - 20.35
  - - 8.9
    - 22.5
  - via:
    - 6.4
    - 25
    to:
    - 3.9
    - 22.5
  - - 3.9
    - 20.35
  - - 0
    - 20.35
  - - 0
    - 4.55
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
| Solder lands · Six exposed circular positions | unmatched |
| Loose header · Single row | unmatched |
| Optical sensor · VL53L0X per listing | unmatched |
| Reverse electronics · IC and passives, codes uncertain | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
