# TCRT5000 infrared reflectance sensor module

1 piece option, blue PCB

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
| Bent header · VCC GND D0 A0 | unmatched |
| [Header candidate · Grid comparison](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin) | Candidate — unverified |
| [Header alternative · Same model](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin) | Candidate — unverified |
| Optical sensor · TCRT5000 family per seller | unmatched |
| Comparator · LM393 per diagram | unmatched |
| Trimmer · VR1 10K per diagram | unmatched |
| Indicator LEDs · Power and switch | unmatched |
| Resistors · Values unverified | unmatched |
| Capacitors · Diagram 104 | unmatched |

## Scope

Seller title identifies TCRT5000; selected option photograph shows elongated blue board, end-mounted optical sensor, adjustment potentiometer and four-pin header.

Gallery 6 projects X 29.71 to 29.83, Y 2.72 to 10.63, gaps 2.66, 2.57, 2.68 mm. Electrica X 29.68 to 29.82, Y 3.24 to 11.16. Front gallery 4 pin shafts at Y 593, 619, 645, 672 px support centred row but are above laminate. Use X 29.75 and centred illustrative 2.6 mm intervals. Header side margins about 1.25 mm within 2.05 and 1.43 mm reading allowances. Confirm drill, copper, pitch, edge margin and wire clearance. Do not derive X from elevated pin ends.

Gallery 4 four solder joints IR1 to IR4 about 2.64 by 5.28 mm across centred near [3.5,6.9]. Consistent with transverse sensor. Black dome toward VCC and blue toward AO as seen in gallery 5. Visible gap between reverse and sensor housing. Check optical axis, installed height and reach.

Gallery 6 shows rear solder side. Rotate so header left, VCC at top. Map four corners to seller dimensions and mirror X once. Hold out H1 from the dimensioned plan. Limit 0.8 mm for 4 px of blur in a foreshortened image and drawing reading error. Residual about 0.42 mm. Electrica rear uses 0.6 mm at higher resolution, residual about 0.43 mm. These tests support correspondence, not fabrication accuracy.

Description 1 plan terminates at PCB, 527 x 240 px. Layout H1 at 24.03,6.94 mm. Same trimmer, comparator below it, paired LEDs, bore, right header and two pairs of optical joints identify the quantity illustration in gallery 4. One board only, 306 x 138 px, ratio 2.217 vs 2.214 nominal, H1 at 24.01,7.00. White core 29.36 px equivalent diameter above 180 on all channels, about 3.0 mm. Across central row about 30 px. Plan circle about 51 px or 3 mm. Use 3 mm estimate, not a guaranteed clearance hole. Check plating, screw, head clearance to both indicators and nut. No part tolerances. Assume square corners and 1.6 mm stock. Material unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Four rear markers and approximate bodies. No copper, contact drills or small passives. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_reflectance_infrared_tcrt5000_comparator_blue_pcb_aliexpress/working.yaml)
