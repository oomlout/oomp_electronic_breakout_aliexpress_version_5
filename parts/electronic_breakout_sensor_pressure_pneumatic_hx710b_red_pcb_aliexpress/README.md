<!-- oomp:readme:start -->
# HX710B pneumatic pressure sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

Single HX710B pressure sensor module

Four locations only. Drill, copper and hose fit unverified.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/pressure/pneumatic/hx710b/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012408575051.html)

## Details

[oom.lt/c9977a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress) · BIP39 **sister rookie poverty purse** · MD5-6 `C9977A`

PCB outline · 19 × 18.37 mm<br>
[Part folder](./) · `electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: pressure
taxonomy_5: pneumatic
taxonomy_6: hx710b
taxonomy_7: red_pcb
taxonomy_14: aliexpress
intake_queue_id: N159
webpage_aliexpress: https://www.aliexpress.com/item/1005012408575051.html
part_number_aliexpress: '1005012408575051'
sources:
  listing: https://www.aliexpress.com/item/1005012408575051.html
title: HX710B pneumatic pressure sensor
description: Hose-port pressure sensor and eight-lead ADC with four header pads on a red PCB with mounting
  ears.
variant: Single HX710B pressure sensor module
identity_evidence: Single item. Gallery 1 shows AVIA HX710B, gallery 4 confirms pressure port and six
  sensor legs. Different from HX711 load cell module.
listing_review:
  checked: '2026-12-29'
  item: '1005012408575051'
  store: EstarDyn Factory Store
  selected_variant: Single HX710B pressure sensor module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Seller panel 1 describes a 5 kΩ bridge, 0 to 40 kPa, 2.5 mm hose and 3.3 to 5 V. Raw readings require
    calibration.
  - Gallery 2 shows loose straight and angled strips. Gallery 6 shows two additional small openings behind
    the sensor.
  conflicts:
  - Panel 1 states 19 x 18 mm but 18 mm arrows stop at straight body while image proportions suggest overall
    span across ears. Do not infer centres or body height from arrows.
breakout_pcb_width: 19
breakout_pcb_height: 18.37
geometry_evidence:
  source: Description 1 Product Size with port left. Provisional nominal envelope, 18 mm span ambiguous.
    Manual measurements without tolerance.
  fixing_hole_diameter_mm: 2
  fixing_holes: 2
  scale: D1 width arrow 19 mm. D1 overall height 295 x 19 / 305 = 18.38 mm. G6 mirrored rear gives 467
    x 19 / 483 = 18.37 mm. Use the higher-resolution rear estimate. The 18 mm annotation appears rounded
    across the ears despite its arrows ending at the straight shoulders, which measure only about 13.8
    mm. Allow 2 px at each edge plus unknown seller tolerances.
  tabs: G6 body y 308 to 659 in a 250 to 717 extent. Tab crowns x 456, roots near x 380 and 532. Approximate
    each tab by one arc through its crown and omit small root fillets. Square outer corners and 1.6 mm
    thickness assumed. Bore diameter 2 mm per D1, G6 appears closer to 2.2 mm. Check webs on a sample.
  extra_openings: G6 two inner rims about 30 to 31 px across, approximately 1.2 mm. G1 also shows these
    openings. Keep as internal cuts C1 and C2, unrelated to the capacitor references. Function unknown.
    Estimated 0.15 mm left web is within image uncertainty. Verify before fit.
  pitch: G6 202 px over three gaps gives 2.65 mm pitch, D1 about 2.64 mm. Model the observed row. A nominal
    2.54 mm strip would differ by about 0.33 mm across the row. Check physical pitch and housing before
    selecting a footprint.
  drawing_orientation: Rotate the seller front and rear views by half a turn to clear the fixing label
    lanes. Raw G6 and D1 readings above refer to the original orientation. The photo coordinates below
    use rotated full frames, x = width - 1 - original x and y = height - 1 - original y. Mirror the rear
    as usual. The narrow web is now on the right.
observed_interface:
  reference: Gallery 4 component side, port at left, right pads top down
  pins:
  - GND
  - SCK
  - OUT
  - VCC
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sde53b385c9f24bd5baef024a60d38d11t.pdf
  status: Unverified listing link.
open_questions:
- Resolve tab radii, straight body height and overall height, fixing centres, header pitch, thickness,
  sensor code, hose clearance and two small openings.
study_review:
  checked: '2026-12-31'
  option: Single HX710B pressure sensor module
  evidence:
  - EstarDyn Factory Store, single HX710B listing. Specifications identify Estardyn and Sensor. Seven
    gallery and four expanded description image IDs matched the saved media. G1 and G4 show HX710B, R2
    and C1. G2 and G5 show separate straight and bent four-pin strips.
  - D1 dimensioned component face and G6 reverse agree on GND SCK OUT VCC top to bottom, with the two
    fixing ears above and below. G1 and G6 show two further small openings beneath the sensor, purpose
    unconfirmed.
  - D1 states a 5 kohm bridge, 0 to 40 kPa, 2.5 mm hose and 3.3 to 5 V. Verify before use. Raw counts
    require calibration.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes:
- - -1.55
  - 7.49
- - -1.55
  - -7.57
hole_diameter_mm: 2
coordinate_system: Port right. Top-left mm, +Y down. Mounting offsets in mm from centre, +Y up.
photo_metrology:
  views:
  - image: G6 also D4, 1000 square, Sb0176a5b2bea40c58f112c3b880730faR (180 degree rotated frame)
    source: D1 19 mm arrow across outer PCB edges. Tab height estimated from same scale.
    option: Single HX710B pressure sensor module
    face: rear
    straight_on: true
    error_px: 2
    bounds_px:
    - 262
    - 282
    - 745
    - 749
    axis: x
    span_mm: 19
    reference_px:
    - - 262
      - 679
    - - 745
      - 679
    points_px:
      J1.1:
      - 712
      - 415
      J1.2:
      - 712
      - 482
      J1.3:
      - 712
      - 549
      J1.4:
      - 712
      - 617
      H1:
      - 543
      - 325
      H2:
      - 543
      - 708
      C1:
      - 281
      - 596
      C2:
      - 440
      - 437
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
  - image: D1 750 x 1827, lower dimensioned view S83dfdcd0e5024c35bcb5ebbbe0d6d084R (180 degree rotated
      frame)
    source: D1 19 mm arrow across outer PCB edges. Tab height estimated from same scale.
    option: Single HX710B pressure sensor module
    face: front
    straight_on: true
    error_px: 2
    bounds_px:
    - 258
    - 129
    - 563
    - 424
    axis: x
    span_mm: 19
    reference_px:
    - - 258
      - 354
    - - 563
      - 354
    points_px:
      J1.1:
      - 276
      - 214
      J1.2:
      - 276
      - 256
      J1.3:
      - 276
      - 299
      J1.4:
      - 276
      - 341
      H1:
      - 383
      - 157
      H2:
      - 385
      - 398
    rows:
      J1:
        axis: y
        points:
        - J1.1
        - J1.2
        - J1.3
        - J1.4
  corroboration:
  - span:
    - J1.1
    - J1.4
    source: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin footprint as comparison only
    option: Single HX710B pressure sensor module
    independent: false
    mm: 7.62
    error_mm: 0.01
breakout_outline:
  outer:
  - - 19
    - 16.09
  - - 10.94
    - 16.09
  - via:
    - 7.95
    - 18.37
    to:
    - 4.96
    - 16.09
  - - 0
    - 16.09
  - - 0
    - 2.28
  - - 4.96
    - 2.28
  - via:
    - 7.95
    - 0.0
    to:
    - 10.94
    - 2.28
  - - 19
    - 2.28
  cutouts:
  - center:
    - 18.25
    - 12.35
    diameter: 1.2
  - center:
    - 12
    - 6.1
    diameter: 1.2
electronics:
  function: Read a pneumatic bridge through the HX710B pressure ADC.
  placement_assumption: Port on the right, bare four-way row on the left. Both alternate header strips
    omitted.
  matching_notes: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin has 2.54 mm pitch, a rectangular
    first pad and 1 mm drills. Actual all-round row on G6 has uncertain pitch and drilling. No exact sensor
    match.
  unknowns: Check input range, calibration, hose fit, supply and digital levels. No internal routing model.
components:
- item: Pressure transducer
  marking: Six visible leads, upright port, code unknown
  quantity: 1
  status: unmatched
- item: ADC
  marking: AVIA HX710B, eight leads
  quantity: 1
  status: unmatched
- item: Resistors
  marking: R1 and R2, apparent 01A, verify
  quantity: 2
  status: unmatched
- item: Capacitors
  marking: C1 and C2, values unknown
  quantity: 2
  status: unmatched
- item: Header row
  marking: Four bare holes, loose straight and angled strips
  quantity: 1
  status: unmatched
interface:
  kind: mixed
  mask: Red
  orientation: Hose port right, VCC at upper left.
  numbering: Local top to bottom.
  row_order: Left edge from VCC to GND.
  placement: Bare holes on left. Strips separate.
  mounting_note: Two 2 mm ear bores. Two smaller openings under sensor, purpose unknown.
  model_note: Four locations only. Drill, copper and hose fit unverified.
  pinout_note: Verify supply and logic levels. Calibrate raw readings.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header row
    location_only: true
    location_basis: G6 mirrored round holes and D1 front. Pitch estimated from width, copper unknown.
    face: front
    pad1_mm:
    - 1.3
    - 5.23
    pitch_mm: 2.65
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VCC
    - OUT
    - SCK
    - GND
    label_edge: left
  pin_descriptions:
    GND: Ground return
    SCK: Serial clock input
    OUT: ADC data output
    VCC: Supply input, verify rail
  survey:
  - - Sensor
    - Pneumatic bridge
  - - Port
    - Hose above right
  - - Header
    - Four locations only
  - - Fixing
    - Check ear bores
study_geometry:
  contact_relief_mm: 0.04
  basis: D1 dimensioned photo for body centres. G1 and G5 show upright port. Approximate envelopes and
    illustrative heights. No bore through the nozzle or hose fit claim. Contact relief for display only.
  boxes:
  - - Sensor
    - charcoal
    - 15.2
    - 9.18
    - 0
    - 7.45
    - 7.35
    - 4.2
  - - ADC
    - graphite
    - 7.7
    - 9.15
    - 0
    - 5.1
    - 3.95
    - 1.75
  - - R1
    - charcoal
    - 9.7
    - 4.27
    - 0
    - 2.45
    - 1.25
    - 0.65
  - - R2
    - charcoal
    - 9.7
    - 14.17
    - 0
    - 2.45
    - 1.25
    - 0.65
  - - C1
    - ivory
    - 5.85
    - 14.17
    - 0
    - 2.5
    - 1.25
    - 0.95
  - - C2
    - ivory
    - 5.85
    - 4.27
    - 0
    - 2.5
    - 1.25
    - 0.95
  cylinders:
  - - Port
    - charcoal
    - 15.2
    - 9.18
    - 4.2
    - 1.42
    - 5.1
  - - Opening
    - graphite
    - 15.2
    - 9.18
    - 9.3
    - 0.53
    - 0.03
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
| Pressure transducer · Six visible leads, upright port, code unknown | unmatched |
| ADC · AVIA HX710B, eight leads | unmatched |
| Resistors · R1 and R2, apparent 01A, verify | unmatched |
| Capacitors · C1 and C2, values unknown | unmatched |
| Header row · Four bare holes, loose straight and angled strips | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
