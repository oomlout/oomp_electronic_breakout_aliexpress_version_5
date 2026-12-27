# Capacitive soil moisture probe V1.2

1pc option, V1.2 black PCB

AI-generated reference. Check the physical board before using the dimensions or pinout.

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="presentation/contact_sheet.png"><img src="presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](presentation/contact_sheet.png) · [Print A4](presentation/board_reference.pdf) | <a href="presentation/contact_sheet.pdf"><img src="presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](presentation/contact_sheet.pdf) · [Full image](presentation/survey.png) | <a href="presentation/images/pinout.png"><img src="presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](presentation/images/pinout.png) · [PDF](presentation/images/pinout.pdf) · [SVG](presentation/images/pinout.svg) · [CSV](presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="presentation/images/pcb_isometric.png"><img src="presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](presentation/images/pcb_isometric.png) · [STEP](oomp/interface.step) | <a href="presentation/images/pcb_front.png"><img src="presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](presentation/images/pcb_front.png) · [PCB](oomp/working.kicad_pcb) | <a href="presentation/images/pcb_back.png"><img src="presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="presentation/images/dimensions.png"><img src="presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](presentation/images/dimensions.png) · [SVG](presentation/images/dimensions.svg) · [Bare STEP](oomp/bare.step) | <a href="presentation/images/dimensions_a4.png"><img src="presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](presentation/images/dimensions_a4.png) · [SVG](presentation/images/dimensions_a4.svg) · [PDF](presentation/images/dimensions_a4.pdf) | <a href="presentation/images/schematic.png"><img src="presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](presentation/images/schematic.png) · [SVG](presentation/images/schematic.svg) · [KiCad](oomp/working.kicad_sch) |

[Component CSV](presentation/bom.csv) · [KiCad project](oomp/working.kicad_pro) · [Matches](oomp/matches.json) · [DRC](oomp/working.kicad.drc) · [ERC](oomp/working.kicad.erc)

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

## Scope

Seller identifies capacitive soil sensor; selected option and gallery show black pointed probe marked Capacitive Soil Moisture Sensor V1.2, with three-wire connector at top.

Projected rear J1 gaps 2.66 and 2.75, total 5.41 vs 5.08 from seller wording. Front span about 5.54. At 16 mm board width these photos would predict roughly 3.8 mm total. Use rear positions and rounded nominal 2.7 mm for drawing only. J2 to J4 separate pads at X 96.2 in the same frame. Roughly 18 to 20 px across compared with about 26 px spacing, so mark about 1.9 mm. Nominal end gap 1.25 mm after these illustrative radii, within photo uncertainty. Verify copper, clearance, plating and continuity. Lone small via near lower notch excluded.

Gallery 5 metric arrows. In a 45 degree clockwise rotation with origin offset [245,810] in expanded frame, arrow endpoints near X 220 to 1380 for shoulder to PCB end, 33 to 1391 for tip to PCB end. White socket lip extends to about 1430. Read 87.3 for straight portion, 98.4 full PCB and 23.0 across, so virtual shoulders 11.1 from point. Do not scale this graphic as a square pixel photo. Ratio about 1355/289 or 4.69 vs 4.28 nominal. Description 98 x 23 x 3 mm is rounded product information with a 1 to 2 cm disclaimer. No thickness tolerance or material known. Use assumed 1.6 mm laminate. Reject 3.9 x 0.63 inch in gallery 3. 650 x 150 px with plug is 4.33 not 6.19. Bare midspan near 620 x 147 px is consistent with 98.4 by 23 to about 2 percent, allowing some skew.

Gallery 3 upper notch pixels [571,75] [582,85] [597,85] [606,75] project around X 75.2 76.9 79.1 80.5, inset 1.4 mm. Lower notch [573,225] [581,216] [597,216] [606,225] similar. Rear upper notch [541,559] [562,559] [581,571] [582,586] near X 75.2 to 79.8. Lower notch [711,424] [711,441] [734,454] [760,452] near X 74.7 to 80.2. Use symmetric provisional contour with straight facets for curved shoulders. Gallery 3 [159,90] and [170,83] near [10,1.35] and [11.86,0.26] mm. No numeric wetting boundary from gallery 2. Keep electronics dry.

Apply gallery 5 dimensions only to matching V1.2 faces. Intersect orthogonal least-squares line fits for each long side and adjacent straight taper, excluding rounded transitions and the apex. Use these virtual sharp shoulders and both exposed socket-end corners as a plane 87.3 x 23. Hold out the tip at 11.1 beyond the shoulders and half width. Allow 1 mm for 2 to 3 px picks of about 0.35 mm each and blended shoulder extrapolation. This checks shape, not independent absolute calibration. Tip residuals about 0.21 mm rear and 0.40 mm front. Projected lengths 98.31 and 98.39 mm. Reading allowances 1.58 and 1.79 mm exclude artwork and control uncertainty. Rear mirrored X once with square land uppermost.

{'gallery_3': {'bottom': [[200, 222], [300, 223], [420, 224], [560, 224], [665, 223], [720, 223]], 'bottom_taper': [[115, 162], [140, 187], [164, 210]], 'top': [[200, 82], [300, 79], [420, 77], [560, 75], [665, 75], [720, 74]], 'top_taper': [[115, 139], [140, 109], [160, 88]]}, 'gallery_6': {'bottom': [[250, 161], [350, 217], [440, 268], [500, 302], [680, 406], [800, 476]], 'bottom_taper': [[40, 134], [60, 134], [80, 133], [100, 132], [120, 131], [140, 130], [160, 130]], 'top': [[50, 257], [180, 337], [350, 441], [500, 534], [590, 590], [680, 646], [755, 693]], 'top_taper': [[25, 145], [24, 155], [23, 165], [22, 175], [21, 185], [20, 195]]}}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six rear markers with illustrative socket and ICs. No copper, drills, passives or lead. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_soil_moisture_capacitive_v1_2_black_pcb_aliexpress/working.yaml)
