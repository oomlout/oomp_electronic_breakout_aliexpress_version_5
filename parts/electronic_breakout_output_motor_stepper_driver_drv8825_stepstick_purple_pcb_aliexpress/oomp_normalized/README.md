# DRV8825 StepStick stepper driver carrier

DRV8825 StepStick with heatsink from five-piece lot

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
| Straight strips · Eight posts each | unmatched |
| [Standard candidate · Pitch check only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| [Long candidate · Check length](https://oom.lt/electronic_connector_header_long_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Solder lands · Ring and rear pad | unmatched |
| Driver · DRV8825 | unmatched |
| Trim · Top left | unmatched |
| Sense parts · R100 apparent | unmatched |
| Passives · Values unverified | unmatched |
| Heatsink · Loose or fitted | unmatched |

## Scope

Seller title specifies DRV8825 and listing specifies purple carrier.

Fitted pins below board in gallery 3 and 5. Use illustrative profile from similar carrier. Gallery 4 loose sink shown separately on adhesive side. Reserve fitted envelope over IC as in gallery 3, omit adhesive and check thermal contact, trim access and overhang.

Gallery 4 gives left X 1.10 to 1.17 and right X 14.11 to 14.21. Use straight rows at 1.15 and 14.17 with rounded observed mean pitches 2.58 and 2.62. Edge margins near 1 mm are within reading uncertainty of 1.33 mm. Verify before fitting. No mounting holes. Small gold feature beside left passives marked TP locally. No drill or function asserted. Spot near GND on reverse appears below front capacitor. May be via or solder. No separate connector established.

Gallery 5 carrier edges partly covered by header plastic. Local registration uses two visible corners opposite trimmer, ViaA at end of the right-hand three-via line and partly exposed TP ring. Reserve two other vias and both ends of the six-via run near short edge. Allow 0.75 mm for picking on both oblique views. Held-out errors under 0.26 mm. Estimated centre of exposed rectangle inside control polygon at [7.23,14.02]. EdgeA to B and A to C about 5.8 and 6.7 mm. Pins obscure one edge. Use smaller display rectangle. Reading allowance about 2.46 mm, excludes shared scale and control uncertainty. Do not extrapolate to hidden header positions.

Pololu outside dimensions are a matched layout estimate only. Gallery 4 projected near and far row separations about 13.08 and 12.96 mm versus 12.70. Seven intervals give 18.08 and 18.35 vs 17.78 mm. At 3 px reading allowance about 0.28 mm per endpoint plus edge ambiguity, use 0.68 mm limit. Ratios of longitudinal to transverse pitch counts agree with seven to five. Top trimmer near [4.24,2.18] and offset ring [4.60,9.56] compare with trimmer near [4.3,2.9] and hole [4.06,9.02] in reference. Trimmer elevated and ring differs by about 0.76 mm. Retain sold board locations. Assume square corners, 1.6 mm laminate. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Eighteen drawing positions. Fitted sink example. No copper, contact drills or nets. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_stepper_driver_drv8825_stepstick_purple_pcb_aliexpress/working.yaml)
