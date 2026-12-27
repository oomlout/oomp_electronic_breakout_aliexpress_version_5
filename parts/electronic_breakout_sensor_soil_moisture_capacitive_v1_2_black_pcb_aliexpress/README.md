<!-- oomp:readme:start -->
# Capacitive soil moisture probe V1.2

AI-generated CAD images and instructions. Errors possible.

## Summary

1pc option, V1.2 black PCB

Six rear markers with illustrative socket and ICs. No copper, drills, passives or lead.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/soil_moisture/capacitive/v1_2/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005010018899273.html)

## Details

[oom.lt/abb3f8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_soil_moisture_capacitive_v1_2_black_pcb_aliexpress) · BIP39 **produce panther cabbage stick** · MD5-6 `ABB3F8`

PCB outline · 98.4 × 23 mm<br>
[Part folder](./) · `electronic_breakout_sensor_soil_moisture_capacitive_v1_2_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: soil_moisture
taxonomy_5: capacitive
taxonomy_6: v1_2
taxonomy_7: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 52
webpage_aliexpress: https://www.aliexpress.com/item/1005010018899273.html
part_number_aliexpress: '1005010018899273'
sources:
  listing: https://www.aliexpress.com/item/1005010018899273.html
title: Capacitive soil moisture probe V1.2
description: Black capacitive soil moisture sensor with integral pointed PCB probe
  and top cable connector.
variant: 1pc option, V1.2 black PCB
identity_evidence: Seller identifies capacitive soil sensor; selected option and gallery
  show black pointed probe marked Capacitive Soil Moisture Sensor V1.2, with three-wire
  connector at top.
listing_review:
  checked: '2026-12-22'
  item: '1005010018899273'
  store: AYX Garden Supplier Store
  selected_variant: 1pc
  source: Exact AliExpress listing in visible in-app browser, selected option and
    insertion guide.
  observations:
  - Seller diagram places connector and exposed components above a warning line and
    illustrates a recommended soil-depth range without numeric dimensions.
  - PCB itself forms the probe and is supplied with a three-wire cable in the option
    image.
  - Gallery wiring diagram marks 3.9 x 0.63 inches for the illustrated probe (approximately
    99.1 x 16.0 mm), with connector included in the length span.
  - Expanded seller description claims 98 x 23 x 3 mm, 3.3 V supply, 0 to 3.0 V output
    and PH2.54-3P interface; the label and dimensions need independent confirmation.
  conflicts:
  - Gallery width 0.63 inch (about 16 mm) conflicts with description width 23 mm;
    neither establishes pointed bare PCB dimensions or exact plug-contact mapping.
open_questions:
- Measure board outline, insertion depth, connector position and cable interface;
  verify board revision, supply and analog output behaviour.
- Obtain measured pointed PCB outline and socket contact order, resolve width and
  connector type, then add tested nonrectangular board support.
recovery_attempts:
  - checked: '2026-12-23'
    option: 1pc
    images: 'Exact configured listing enlarged wiring graphic, separate dimensioned photo and separate oblique probe photograph.'
    observations: 'The wiring graphic labels 3.9 x 0.63 inches and includes the plug in its long span; its approximate 1280 x 720 viewport bounds [415,122,868,227] have aspect 4.31 versus the labelled 6.19. A separate dimensioned image labels 98.4 mm, 87.3 mm and 23.0 mm; arrow endpoints and connector inclusion need confirmation. The description independently says 98 x 23 x 3 mm.'
    limits: 'photo_measure rejects the 99.06 x 16.002 mm calibration with aspect mismatch (worksheet build/soil_probe_rejected_fit.yaml). Width claims conflict, the wiring graphic is not to scale, and physical plug contact mapping is unresolved; no coordinates accepted.'
    needed: 'Measured pointed bare PCB outline and connector overhang, confirmed socket contacts and signal order; reconcile 16.0 versus 23.0 mm width.'
  - checked: '2026-12-27'
    option: 1pc
    images: Gallery 5 metric drawing, 3 front and 6 rear. Selected 7 confirms variant.
    observations: Recovered shoulder and tip positions independently on both faces. Three solder joints and three separate flats beside them.
    limits: No calibration from inch arrows, inconsistent V2.0 manual or connector catalogue. Joint plating and flat functions unknown.
    needed: Check exact taper, notches, pitch, wire assignment, socket clearance and usable depth on the delivered board.
study_review:
  checked: '2026-12-27'
  option: 1pc
  cache: web_aliexpress/20261227T155538578493Z
  evidence:
  - Re-selected 1pc on AYX Garden Supplier Store item 1005010018899273 and verified gallery 7. Black V1.2 with paired side notches, pointed tip and separate three-wire lead.
  - Nine positions. Gallery 1 pack, 2 insertion illustration, 3 wiring and face, 4 cabled oblique face, 5 metric graphic, 6 rear, 7 single, 8 and 9 other packs. Four description panels repeat 1, 4, 3 and 2.
  - Gallery 5 enlarged silkscreen GND VCC AOUT with point to left. Gallery 3 repeats these. At rear in 6, three soldered pins plus a square and two round silver features nearer the connector edge. No visible mounting bore.
  - Expanded specifications say analog capacitance sensor. Seller description says PH2.54-3P, 3.3 V in and 0 to 3 V out. Unverified. Do not transfer ratings or the illustrated wiring.
  - Two-page linked manual names V2.0 with PH2.0-4P cable and different voltage claims. Disregard material, wiring and insertion instructions for this three-pin V1.2.
  manual: https://ae-pic-a1.aliexpress-media.com/kf/Sf33d94c94700411ea4540fd7f46e8d76S.pdf
  uncertainty: Confirm thickness, notches, tip radius, pad functions, plug projection, cable mapping and supply. No waterproofing or insertion depth established.
supplementary_reviews:
- checked: '2026-12-27'
  option: 1pc
  primary: https://www.aliexpress.com/item/1005010018899273.html
  question: Which width fits the V1.2 and what does the three-position connector establish?
  sources:
  - url: https://mantech.co.za/datasheets/products/csms-v1.2-200237.pdf
    status: candidate
    match: CSMS-V1.2 / 200237. Same lettering, pointed profile, GND VCC AOUT, two side notches, U1 and U2. Rounded notches and extra printed boundary differ.
    finding: Single sheet gives 99 x 87 x 23 mm without endpoints. Saved as mantech.pdf.
    use: Consistent with separate overall, shoulder and transverse dimensions. No geometry transfer.
  - url: https://shillehtek.com/blogs/shillehtek-product-manuals/capacitive-soil-moisture-sensor-v1-2-manual
    status: candidate
    match: V1.2 three-pin analog probe. Printed line and exact artwork uncertain.
    finding: Explicit approximate PCB length 98 and width 23 mm.
    use: Cross-check only. Do not import wiring or claims.
  - url: https://make.net.za/product/0me1751/
    status: conflict
    match: Generic V1.2 using three-way XH. Claims a mounting hole absent on selected photos.
    finding: Approximate 98 x 23 x 9.2 mm and 2.5 mm XH. Mentions a 3.4 mm bore.
    use: Header comparison only. No bore or housing transfer.
  next_check: Measure the socket and both pad rows, identify the terminal series and test continuity to the cable.
board_revision: V1.2
breakout_pcb_width: 98.4
breakout_pcb_height: 23
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
breakout_outline:
  outer:
  - [0,11.5]
  - [10,1.2]
  - [11,0.4]
  - [12.3,0]
  - [75.2,0]
  - [76.6,1.4]
  - [79,1.4]
  - [80.4,0]
  - [98.4,0]
  - [98.4,23]
  - [80.4,23]
  - [79,21.6]
  - [76.6,21.6]
  - [75.2,23]
  - [12.3,23]
  - [11,22.6]
  - [10,21.8]
coordinate_system: Text upright, point left and socket right. XY in mm right and down from bounding upper left. Rear positions projected through front.
geometry_evidence:
  dimensions: >-
    Gallery 5 metric arrows. In a 45 degree clockwise rotation with origin
    offset [245,810] in expanded frame, arrow endpoints near X 220 to 1380
    for shoulder to PCB end, 33 to 1391 for tip to PCB end. White socket
    lip extends to about 1430. Read 87.3 for straight portion, 98.4 full PCB
    and 23.0 across, so virtual shoulders 11.1 from point. Do not scale
    this graphic as a square pixel photo. Ratio about 1355/289 or 4.69 vs
    4.28 nominal. Description 98 x 23 x 3 mm is rounded product information
    with a 1 to 2 cm disclaimer. No thickness tolerance or material known.
    Use assumed 1.6 mm laminate. Reject 3.9 x 0.63 inch in gallery 3.
    650 x 150 px with plug is 4.33 not 6.19. Bare midspan near 620 x 147 px
    is consistent with 98.4 by 23 to about 2 percent, allowing some skew.
  projection: >-
    Apply gallery 5 dimensions only to matching V1.2 faces. Intersect
    orthogonal least-squares line fits for each long side and adjacent straight
    taper, excluding rounded transitions and the apex. Use these virtual sharp
    shoulders and both exposed socket-end corners as a plane 87.3 x 23.
    Hold out the tip at 11.1 beyond the shoulders and half width. Allow
    1 mm for 2 to 3 px picks of about 0.35 mm each and blended shoulder
    extrapolation. This checks shape, not independent absolute calibration.
    Tip residuals about 0.21 mm rear and 0.40 mm front. Projected lengths
    98.31 and 98.39 mm. Reading allowances 1.58 and 1.79 mm exclude artwork
    and control uncertainty. Rear mirrored X once with square land uppermost.
  shoulder_line_samples_px:
    gallery_6:
      top: [[50,257],[180,337],[350,441],[500,534],[590,590],[680,646],[755,693]]
      top_taper: [[25,145],[24,155],[23,165],[22,175],[21,185],[20,195]]
      bottom: [[250,161],[350,217],[440,268],[500,302],[680,406],[800,476]]
      bottom_taper: [[40,134],[60,134],[80,133],[100,132],[120,131],[140,130],[160,130]]
    gallery_3:
      top: [[200,82],[300,79],[420,77],[560,75],[665,75],[720,74]]
      top_taper: [[115,139],[140,109],[160,88]]
      bottom: [[200,222],[300,223],[420,224],[560,224],[665,223],[720,223]]
      bottom_taper: [[115,162],[140,187],[164,210]]
  profile: >-
    Gallery 3 upper notch pixels [571,75] [582,85] [597,85] [606,75]
    project around X 75.2 76.9 79.1 80.5, inset 1.4 mm. Lower notch
    [573,225] [581,216] [597,216] [606,225] similar. Rear upper notch
    [541,559] [562,559] [581,571] [582,586] near X 75.2 to 79.8.
    Lower notch [711,424] [711,441] [734,454] [760,452] near X 74.7 to 80.2.
    Use symmetric provisional contour with straight facets for curved shoulders.
    Gallery 3 [159,90] and [170,83] near [10,1.35] and [11.86,0.26] mm.
    No numeric wetting boundary from gallery 2. Keep electronics dry.
  contact_checks: >-
    Projected rear J1 gaps 2.66 and 2.75, total 5.41 vs 5.08 from seller
    wording. Front span about 5.54. At 16 mm board width these photos would
    predict roughly 3.8 mm total. Use rear positions and rounded nominal 2.7 mm
    for drawing only. J2 to J4 separate pads at X 96.2 in the same frame.
    Roughly 18 to 20 px across compared with about 26 px spacing, so mark
    about 1.9 mm. Nominal end gap 1.25 mm after these illustrative radii,
    within photo uncertainty. Verify copper, clearance, plating and continuity.
    Lone small via near lower notch excluded.
photo_metrology:
  views:
  - image: Gallery 6, 960 x 960 rear, plug exits lower right
    option: 1pc
    source: Gallery 5 bare 87.3 x 23 mm rectangle from virtual shoulders to socket end. Check tip against 98.4.
    face: rear
    error_px: 3
    plane:
      px: [[758,694],[15.96,235.38],[194.99,128.27],[928,550]]
      mm: [[0,0],[87.3,0],[87.3,23],[0,23]]
      check_px: [26,134]
      check_mm: [98.4,11.5]
      max_error_mm: 1
    bounds_px: [[758,694],[15.96,235.38],[26,134],[928,550]]
    points_px:
      J1.1: [779,611]
      J1.2: [798,594]
      J1.3: [818,577]
      J2.1: [803,626]
      J3.1: [823,609]
      J4.1: [843,592]
      Via: [787,486]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3]}
  - image: Gallery 3, 950 x 950 upper front
    option: 1pc
    source: Same layout and gallery 5 metric dimensions. Ignore conflicting inch annotations.
    face: front
    error_px: 2
    plane:
      px: [[165.23,81.42],[727,74],[723,224],[176.82,222.74]]
      mm: [[11.1,0],[98.4,0],[98.4,23],[11.1,23]]
      check_px: [105,151]
      check_mm: [0,11.5]
      max_error_mm: 1
    bounds_px: [[105,151],[727,74],[723,224],[176.82,222.74]]
    points_px:
      J1.1: [694,133]
      J1.2: [694,150]
      J1.3: [694,169]
      U1: [637,150]
    rows:
      J1: {axis: y, points: [J1.1,J1.2,J1.3]}
  corroboration:
  - {option: 1pc, source: Seller PH2.54-3P interpreted as two 2.54 mm steps only., independent: false, span: [J1.1,J1.3], mm: 5.08, error_mm: 0.2}
electronics:
  function: Capacitive soil probe with analog output per seller.
  placement_assumption: Plug enters from right along board axis. Ground silk toward top when V1.2 text is upright.
  matching_notes: >-
    Both local right angle candidates have symbols and models. Three pads on
    2.5 mm XH and 2 mm PH centres. XH model 9.9 mm wide extends 9.2 from
    the joint axis, PH 7.9 wide extends 6.25. Gallery 3 projects roughly
    12 mm housing width with lip about 9 mm from J1. XH closer, neither
    confirmed. PH2.54 is ambiguous. No library footprint, drill or mate assumed.
  unknowns: Verify additional rear contacts, cable polarity, oscillator and regulator codes, analog limits and soil-specific calibration.
components:
- {item: Probe socket, quantity: 1, marking: GND VCC AOUT, status: unmatched}
- {item: Solder lands, quantity: 3, marking: One square and two round, status: unmatched}
- {item: Lead, quantity: 1, marking: Three wires with black and white ends, status: unmatched}
- {item: Integrated circuits, quantity: 2, marking: U1 eight pins and U2 three pins, status: unmatched}
- {item: Capacitors, quantity: 6, marking: C1 through C6, status: unmatched}
- {item: Resistors, quantity: 4, marking: R1 through R4, status: unmatched}
- {item: Glass device, quantity: 1, marking: T4 area. Verify legend., status: unmatched}
- {item: Sensor area, quantity: 1, marking: Pointed PCB, status: unmatched}
- {item: XH comparison, marking: Pitch and envelope, status: candidate, oomp: electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a}
- {item: PH comparison, marking: Ambiguous seller text, status: candidate, oomp: electronic_connector_jst_ph_2_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_ph_k_s}
interface:
  kind: mixed
  mask: Black
  guide_layout: indexed_rows
  key_columns: 1
  orientation: Text upright. Tip left, socket right.
  numbering: Inner row down, then outer lands down.
  row_order: Socket joints then square and two round lands.
  placement: Rear contacts projected through the text face. Socket opens to right.
  mounting_note: No fixing holes visible. Side notches are edge features.
  land_location_note: Three exposed rear features. Copper, holes and purpose unknown.
  model_note: Six rear markers with illustrative socket and ICs. No copper, drills, passives or lead.
  pinout_note: Rear positions through front. Check cable polarity and unlabelled lands.
  survey:
  - [Socket, GND VCC AOUT.]
  - [Rear, Three additional lands.]
  - [Probe, Keep circuit end dry.]
  - [Fit, Check notches and plug.]
  pin_descriptions:
    GND: Ground marking.
    VCC: Supply. Verify rating.
    AOUT: Analog output.
    P1: Square land. Unknown.
    P2: Middle land. Unknown.
    P3: Lower land. Unknown.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_3, inventory_item: Probe socket, location_only: true, face: rear, location_basis: Three rear solder joints below socket., pad1_mm: [93.6,8.7], pitch_mm: 2.7, marker_mm: 1.45, angle: 0, direction: 1, pads: [1,2,3], signals: [GND,VCC,AOUT]}
  - {ref: J2, family: solder_land, id: study_solder_land, location_only: true, outline: rect, face: rear, size_mm: [1.9,1.9], pitch_mm: 1.9, angle: 0, direction: 1, pad1_mm: [96.2,8.6], pads: [1], signals: [P1]}
  - {ref: J3, family: solder_land, id: study_solder_land, location_only: true, outline: circle, face: rear, size_mm: [1.9,1.9], pitch_mm: 1.9, angle: 0, direction: 1, pad1_mm: [96.2,11.3], pads: [1], signals: [P2]}
  - {ref: J4, family: solder_land, id: study_solder_land, location_only: true, outline: circle, face: rear, size_mm: [1.9,1.9], pitch_mm: 1.9, angle: 0, direction: 1, pad1_mm: [96.2,14.1], pads: [1], signals: [P3]}
study_geometry:
  basis: >-
    Gallery 3 upper front at roughly 6.5 px/mm near electronics. White
    housing near [695,117] to [754,196], so allow about 9 x 12 mm and
    around 4 mm overhang past board. Height illustrative only. Keep cable
    and extraction space clear toward +X. U1 and U2 approximate plastic
    blocks. No trace pattern, coating, lead, fillets or wet service envelope.
    Marker outlines and relief for display only. Check both faces on hardware.
  contact_relief_mm: 0.05
  boxes:
  - [Socket, ivory, 98.3, 11.5, 0, 9, 12, 6]
  - [U1, charcoal, 85.2, 11.4, 0, 4.9, 4, 1.6]
  - [U2, graphite, 81, 3.8, 0, 3, 1.5, 1.1]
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
| Probe socket · GND VCC AOUT | unmatched |
| Solder lands · One square and two round | unmatched |
| Lead · Three wires with black and white ends | unmatched |
| Integrated circuits · U1 eight pins and U2 three pins | unmatched |
| Capacitors · C1 through C6 | unmatched |
| Resistors · R1 through R4 | unmatched |
| Glass device · T4 area. Verify legend. | unmatched |
| Sensor area · Pointed PCB | unmatched |
| [XH comparison · Pitch and envelope](https://oom.lt/electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a) | Candidate — unverified |
| [PH comparison · Ambiguous seller text](https://oom.lt/electronic_connector_jst_ph_2_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_ph_k_s) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
