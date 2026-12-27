<!-- oomp:readme:start -->
# RCWL-0516 microwave motion sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

RCWL-0516 board from 10-piece listing

Thirteen drawing markers only. Copper, drills, antenna and fitted devices omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/motion/microwave_radar/rcwl_0516/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005004514421669.html)

## Details

[oom.lt/9ed077](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress) · BIP39 **paddle lonely this current** · MD5-6 `9ED077`

PCB outline · 35.8 × 17.3 mm<br>
[Part folder](./) · `electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: motion
taxonomy_5: microwave_radar
taxonomy_6: rcwl_0516
taxonomy_7: green_pcb
taxonomy_14: aliexpress
shortlist_rank: 95
webpage_aliexpress: https://www.aliexpress.com/item/1005004514421669.html
part_number_aliexpress: '1005004514421669'
sources:
  listing: https://www.aliexpress.com/item/1005004514421669.html
  seller_manual: https://ae-pic-a1.aliexpress-media.com/kf/S85c76df3838e42e3a231a2b995fad152B.pdf
  manual_status: On 2026-12-26 the item manual link returned a 100 x 100 JPEG in the in-app browser. No readable PDF or manual evidence.
title: RCWL-0516 microwave motion sensor
description: Green microwave radar motion sensing board with printed antenna and edge
  connection holes.
variant: RCWL-0516 board from 10-piece listing
identity_evidence: Seller title and pack identify RCWL-0516. Enlarged rear silk appears to read REWL-0516. This study identifies the pictured board by layout and listing, pending actual revision confirmation.
listing_review:
  checked: '2026-12-22'
  item: '1005004514421669'
  store: HNX DIY Electronic Store
  selected_variant: 10pcs
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - On 2026-12-26 the four gallery images matched the four description photos in order. The saved originals are 1000 x 1000 pixels. Keep earlier enlarged-view coordinates tied to their original capture.
  - Green rectangular PCB has a printed antenna trace and a row of connection holes
    at one end.
  - No protruding PIR lens is pictured.
  - Seller description identifies RCWL-9196 and claims 4–28 V operating range and
    a 3.3 V output; buyer reports VIN 5–12 V. Both ranges are unverified.
  conflicts:
  - Gallery 3 rear appears marked REWL-0516. Seller calls the module RCWL-0516. Specifications classify it as Voltage Regulator despite the radar description.
  - Seller 4–28 V input claim and buyer 5–12 V advice differ; verify the fitted board
    and regulator.
open_questions:
- Check the actual model and IC codes, regulator, supply range, output drive and all CDS connections. Establish adjustment functions and values independently.
- Measure the narrow webs, all six apertures and intended use before selecting fixings. Keep hardware clear of both antenna faces. Material and tolerances unknown.
- Verify PCB dimensions, edge holes, antenna clearance, connection labels and component
  heights.
breakout_pcb_width: 35.8
breakout_pcb_height: 17.3
geometry_evidence:
  initial: Exact listing dimensioned two-face image labels 35.8 x 17.3 mm PCB. Confirm with independent scale and specimen.
  estimate: Gallery 3 arrows terminate at the lower bare PCB edges. The front spans 362 by 174 pixels, about 0.099 by 0.0994 mm per pixel. Rear spans 362 by 173 pixels. Both pass the aspect test with 2 px picking uncertainty, about 0.41 mm per axis excluding image distortion.
  registration: Five-way edge at right on both images. The diagonal CDS pair goes from upper left to lower left. Rotate the raw rear 180 degrees before mirroring X. This flips only Y and recovers component-side CDS through 3V3.
  spacing: Front four intervals each 26 px, about 2.59 mm. Back 26 to 27 px. Use the front estimate without assuming a header standard. The diagonal CDS pair is two independent positions. Rear adjustment lands are estimated from the rear only.
  apertures: Six repeated large openings are visible through the board in galleries 2 and 4. Model as provisional circular cutouts using the mounting pattern field. White openings about 19 to 20 px across in gallery 3 suggest approximately 1.9 mm with edge uncertainty around 0.4 mm. Fastener use and plating unknown. Thin outer webs fall within reading error. Never drill from this study.
  limits: The two panels share one source. Square corners and 1.6 mm thickness are illustrative assumptions. Verify every size on a sample.
recovery_attempts:
  - checked: '2026-12-23'
    option: 10pcs
    images: 'Exact configured listing enlarged dimensioned two-face image.'
    observations: 'Seller drawing labels the green PCB 35.8 x 17.3 mm. Five edge contacts on the reverse are labelled 3V3, GND, OUT, VIN and CDS; the antenna pattern is distinct. The drawing also shows six larger perimeter holes and two additional positions near CDS on the opposite face.'
    limits: 'photo_measure preliminary worksheet build/rcwl_preliminary_fit.yaml fits the labelled aspect but has no independently stated check span and does not resolve diameters, the additional positions or all six perimeter holes. Seller and buyer input-voltage ranges conflict.'
    needed: 'Independent measured PCB, all five edge contacts and extra positions, six perimeter hole centres and diameters, and verified input-voltage range.'
  - checked: '2026-12-26'
    option: 10pcs
    images: Enlarged gallery 3 with galleries 1, 2 and 4 for orientation.
    observations: Two bare dimensions and matched landmarks support a provisional interface. The extra diagonal pair in the CDS outline is distinct from the five edge contacts. The six larger perimeter circles are separate through openings.
    limits: No physical measurements, confirmed mounting hardware, electrical ratings or continuity.
study_review:
  checked: '2026-12-26'
  option: 10pcs
  evidence:
  - HNX DIY Electronic Store, exact item in visible browser. One ten-piece pack with no variant selector. Quantities below apply to one board. Gallery 1 shows green modules and 10PCS. Gallery 2 shows both faces at an angle and the open perimeter holes.
  - Gallery 3 enlarged shows the upper rear with 3V3 GND OUT VIN CDS top to bottom, U2, R-GN, R-CDS and C-TM. The model text appears REWL-0516. The lower component face and gallery 4 read CDS VIN OUT GND 3V3. Zoom shows two bare holes in a separate CDS outline, a meander, a small three-lead package, passives marked 223 and a 16-lead body with no reliable code.
  - Expanded specifications say SMD, Alarm and Voltage Regulator. Expanded description identifies a Doppler sensor, RCWL-9196, 4-28V and a 3.3V supply output. No numeric voltage in the specification field. Only gallery pictures used for geometry.
  uncertainty: Verify variant, antenna clearance, rear adjustment pads, actual voltage limits, six openings and contact sizes. Model includes no wiring.
photo_metrology:
  views:
  - image: Gallery 3 enlarged 1280 x 720, lower panel
    option: 10pcs
    source: Bare width and height arrows on lower panel
    face: front
    straight_on: true
    size_mm: [35.8, 17.3]
    bounds_px: [479, 427, 841, 601]
    error_px: 2
    points_px:
      J1.1: [830,460]
      J1.2: [830,486]
      J1.3: [830,512]
      J1.4: [830,538]
      J1.5: [830,564]
      J2.1: [502,478]
      J3.1: [527,452]
      H1: [492,437]
      H2: [646,437]
      H3: [829,437]
      H4: [492,587]
      H5: [646,587]
      H6: [829,587]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5]}
  - image: Gallery 3 enlarged 1280 x 720, upper panel
    option: 10pcs
    source: Same PCB as dimensioned lower panel, same right edge and asymmetric apertures
    face: rear
    rotate_cw: 180
    straight_on: true
    size_mm: [35.8, 17.3]
    bounds_px: [479,240,841,413]
    error_px: 2
    points_px:
      J1.1: [831,380]
      J1.2: [831,354]
      J1.3: [831,327]
      J1.4: [831,301]
      J1.5: [831,275]
      J2.1: [502,361]
      J3.1: [528,387]
      J4.1: [674,313]
      J4.2: [693,313]
      J5.1: [711,279]
      J5.2: [711,259]
      J6.1: [790,393]
      J6.2: [790,374]
      H1: [492,404]
      H2: [646,404]
      H3: [829,404]
      H4: [492,252]
      H5: [646,252]
      H6: [829,252]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5]}
      J4: {axis: x, points: [J4.1, J4.2]}
      J5: {axis: y, points: [J5.1, J5.2]}
      J6: {axis: y, points: [J6.1, J6.2]}
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 1.9
mounting_holes: [[-16.6,7.65],[-1.4,7.65],[16.7,7.65],[-16.6,-7.25],[-1.4,-7.25],[16.7,-7.25]]
coordinate_system: Main IC face up with edge row on right. Contacts from top left, X right and Y down. Hole offsets from centre, Y up. All mm.
electronics:
  function: Motion sensing by microwave Doppler effect per listing.
  placement_assumption: Main IC up, meander at left. Rear pads projected through the board.
  matching_notes: No local RCWL match. Bare locations only. No fitted header or established connector pattern.
  unknowns: Supply limits, CDS circuit, output type, timing, component values, grounding and clearance on both faces.
components:
- {item: Edge holes, quantity: 5, marking: CDS VIN OUT GND 3V3, status: unmatched}
- {item: Solder lands, quantity: 2, marking: Diagonal CDS pair, status: unmatched}
- {item: Adjustment pads, quantity: 6, marking: Rear R-GN C-TM R-CDS pairs, status: unmatched}
- {item: Main IC, quantity: 1, marking: Seller says RCWL-9196. Package code unverified, status: unmatched}
- {item: Rear device, quantity: 1, marking: U2, status: unmatched}
- {item: Small front device, quantity: 1, marking: Three leads by meander, status: unmatched}
- {item: Printed antenna, quantity: 1, marking: Meander and circular copper pattern, status: unmatched}
- {item: Passives, marking: Includes 223 markings, status: unmatched}
interface:
  kind: mixed
  mask: Green
  orientation: Main IC up. Antenna left and five contacts right.
  numbering: J1 top down. CDS pair left to right. Rear positions projected to front.
  row_order: J1 CDS VIN OUT GND 3V3. J4 left to right. J5 and J6 top down in front view.
  placement: Estimated from gallery 3. About 0.41 mm image reading error per axis.
  mounting_note: Six estimated openings. Web uncertain. Do not drill.
  model_note: Thirteen drawing markers only. Copper, drills, antenna and fitted devices omitted.
  pinout_note: J4 to J6 on reverse. Verify all functions, polarity and supply limits.
  land_location_note: CDS positions visible. Their drills, copper and connectivity are unverified.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_5, inventory_item: Edge holes, location_only: true, location_basis: Five gallery 3 hole centres without header, pad1_mm: [34.7,3.3], pitch_mm: 2.59, marker_mm: 0.9, angle: 0, direction: 1, pads: [1,2,3,4,5], signals: [CDS,VIN,OUT,GND,V3]}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, outline: circle, pad1_mm: [2.3,5.1], pitch_mm: 1.5, size_mm: [1.4,1.4], angle: 0, direction: 1, pads: [1], signals: [CDS_A], label_edge: left}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: circle, pad1_mm: [4.8,2.5], pitch_mm: 1.5, size_mm: [1.4,1.4], angle: 0, direction: 1, pads: [1], signals: [CDS_B], label_edge: top}
  - {ref: J4, family: contact_row, id: study_contact_row_2, inventory_item: Adjustment pads, face: rear, location_only: true, location_basis: R-GN pair on gallery 3 rear, pad1_mm: [19.3,10], pitch_mm: 1.9, marker_mm: 0.8, angle: 90, direction: 1, pads: [1,2], signals: [GN_A,GN_B], label_edge: bottom}
  - {ref: J5, family: contact_row, id: study_contact_row_2, inventory_item: Adjustment pads, face: rear, location_only: true, location_basis: C-TM pair on gallery 3 rear, pad1_mm: [22.9,13.4], pitch_mm: 2, marker_mm: 0.8, angle: 0, direction: 1, pads: [1,2], signals: [TM_A,TM_B], label_edge: split}
  - {ref: J6, family: contact_row, id: study_contact_row_2, inventory_item: Adjustment pads, face: rear, location_only: true, location_basis: R-CDS pair on gallery 3 rear, pad1_mm: [30.8,2], pitch_mm: 1.9, marker_mm: 0.8, angle: 0, direction: 1, pads: [1,2], signals: [RC_A,RC_B], label_edge: split}
  pin_names: {V3: 3V3, CDS_A: CDS-A, CDS_B: CDS-B, GN_A: GN-A, GN_B: GN-B, TM_A: TM-A, TM_B: TM-B, RC_A: RC-A, RC_B: RC-B}
  pin_descriptions:
    CDS: CDS control marking. Verify function.
    VIN: Supply input. Range unverified.
    OUT: Motion output. Check signal levels.
    GND: Ground marking. Check continuity.
    V3: 3V3 rail. Verify direction and load.
    CDS_A: Left hole of separate CDS pair.
    CDS_B: Upper hole of separate CDS pair.
    GN_A: Rear R-GN left pad. Role unknown.
    GN_B: Rear R-GN right pad. Role unknown.
    TM_A: Rear C-TM upper pad in front view.
    TM_B: Rear C-TM lower pad in front view.
    RC_A: Rear R-CDS upper pad in front view.
    RC_B: Rear R-CDS lower pad in front view.
  survey:
  - [Edge, CDS VIN OUT GND 3V3 top to bottom]
  - [CDS, Two extra holes. Verify connections.]
  - [Rear, R-GN C-TM R-CDS pairs projected to front]
  - [Fit, Six estimated holes. Check thin webs.]
study_geometry:
  contact_relief_mm: 0.04
  basis: Illustrative 0.8 to 0.9 mm markers and 0.04 mm relief. CDS pair shows approximate 1.4 mm visible spans. No electrical drills or copper. Thickness assumed. ICs, passives, antenna and keepouts omitted.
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
| Edge holes · CDS VIN OUT GND 3V3 | unmatched |
| Solder lands · Diagonal CDS pair | unmatched |
| Adjustment pads · Rear R-GN C-TM R-CDS pairs | unmatched |
| Main IC · Seller says RCWL-9196. Package code unverified | unmatched |
| Rear device · U2 | unmatched |
| Small front device · Three leads by meander | unmatched |
| Printed antenna · Meander and circular copper pattern | unmatched |
| Passives · Includes 223 markings | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
