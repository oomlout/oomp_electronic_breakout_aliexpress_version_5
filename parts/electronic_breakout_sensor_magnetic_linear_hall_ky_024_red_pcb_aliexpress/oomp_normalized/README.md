# KY-024 linear Hall sensor module

KY-024 red PCB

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
| Bent header · AO G + DO | unmatched |
| [Header candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin) | Candidate — unverified |
| [Header alternative · Same model](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin) | Candidate — unverified |
| Solder lands · S G plus and five uncertain | unmatched |
| Hall sensor · Three leads | unmatched |
| Comparator · LM393 in gallery 5 | unmatched |
| Trimmer · W 104 | unmatched |
| LEDs · L1 L2 | unmatched |
| Resistors · R1 to R6 | unmatched |

## Scope

Seller identifies four-pin KY-024 linear Hall module; image shows red fork-ended board with Hall package, blue trimmer and four-pin header.

Rear intervals about 2.63, 2.71, 2.61. Use 2.65 markers. J2 and J3 fork S and G, J4 plus. J5 hole beside R3, J6 rear by trimmer. J7 and J8 lie in upper and lower elongated sensor lands, lower appears soldered. Q1 and Q2 dark rear features between them align with sensor footprint. Verify switch connections from sample. J9 bright disc at lower left may be a fiducial. No contact inferred for small masked vias. J2, J3, J4, J6 and J9 within rear edge uncertainty. Check clearances before drilling.

Red arrows span left edge to fork tips and between their outer edges. Ignore header pins, Hall body and top screw. Nominal 35.1 by 15. Assume square external corners and 1.6 stock. Unknown laminate and tolerances. Allow 4 px each for solder blur and sidewall at about 17 px/mm, 0.65 mm for span comparison including rounding. Rear header 7.95 vs candidate 7.62. VR1 to VR3 joints span about 5.11 vs 5.08. Front plus opening [27.93,0.87] vs rear [27.89,0.87]. Reading allowances about 1.34 rear and 0.77 front excluding scale.

A to B opening 9.57 rear and 9.45 front. Return at C and D near X 30.2. Estimate internal R0.7 on rounded transitions, leaving 4.9 mm recess. Straight tips. Verify radius, web around S and G, and sensor projection before fit.

Rear H1 at [8.35,7.43] vs front [8.58,7.76]. Near aperture spans about 3.8 by 4.1 rear, 3.56 by 3.81 front. Model nominal 3.8 at [8.45,7.6]. Check drill, fastener purpose and head clearance to L1, L2 and trimmer. No mounting hardware assumed.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Twelve markers. No contact drills, copper, LEDs or resistors. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_magnetic_linear_hall_ky_024_red_pcb_aliexpress/working.yaml)
