# INMP441 I2S MEMS microphone module, black PCB

MH-ET LIVE INMP441 I2S microphone module, black round PCB with loose header.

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
| Solder lands · Rear legends on six contact rings | unmatched |
| [Possible header sections · Single loose six-pin strip pictured](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Candidate — unverified |
| Microphone · 441 visible and INMP441 per seller | unmatched |
| Small passives · One tan and one dark body. Values unverified. | unmatched |

## Scope

Exact seller listing identifies INMP441 and I2S; images show a circular black PCB with a central acoustic opening on the reverse.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Row spacing 7.71 and 7.75 mm. Use 7.74 mm with a small common right and upper offset. Ring widths 34 to 37 px suggest 1.45 mm illustration diameters. Contact locations only. Copper, drills, tolerances, actual thickness, material and hardware fit remain unknown. Display thickness assumed 1.6 mm. No component height envelope.

The older review mirrored X with the rear top edge held fixed. Here the 441 mark is upright with the metal can on the right. Match the triangular pattern of dots by reflecting Y once. Rear left dot above L/R matches the lower left front dot, inner left dot matches the upper one, and the right dot stays right. Check registration and each signal on a sample before use.

Parent radii 6.90 and 6.92 mm. Use a symmetric 13.56 x 13.66 mm profile with short side flats, notch lips 2.1 mm apart and depths about 0.8 mm. Ignore panel tabs and laminate shadows. Approximated arc joins and flat lengths require measurement. Rear port outer gold ring spans 41 px. Inner rim about 31 px at 24 px/mm suggests a 1.25 mm opening near the centre. Keep the sound path clear. Bore and clearance unknown.

Provisional 2.54 mm pitch. Both faces fit separately using four end holes, circular rim samples and two interior holes as checks. Reading bounds exclude pitch error, departures from circularity, lens distortion and board thickness. Front 13.41 x 13.77 and rear 13.68 x 13.68 mm with about 0.8 mm reading allowance in each axis. Largest disagreement across 17 points is 0.329 mm at the bottom notch depth point. Both middle holes are within 0.03 mm of the predicted centres on each face.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six relief markers only. Microphone, passives and loose strip omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress/working.yaml)
