# XL4015 adjustable CC/CV buck converter

XL4015 Red 2PCS option, two trimmers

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
| Screw blocks · Two ways each | unmatched |
| [Block candidate · 5 mm pitch only](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_blue_4ucon_technology_19866) | Candidate — unverified |
| Auxiliary pair · Square then round | unmatched |
| Converter · XL4015 seller claim | unmatched |
| Capacitors · 470 35V | unmatched |
| Trimmers · Blue top adjust | unmatched |
| Toroid · Upright winding | unmatched |
| Diode · SS56 | unmatched |
| Indicators · One top and two below | unmatched |
| Control parts · Eight leads and small IC | unmatched |
| Possible rear shunt · R050 on comparisons | unmatched |

## Scope

Seller title identifies XL4015 CC/CV board; selected red option image shows two blue trimmers and terminal blocks at opposite ends.

Rear planes use bare corners, reflected once. Hold out front upper bore span 48.13 mm with 1.1 mm screen for two readings at 3 to 4 px per end plus front allowance. Othoba gives 48.71 mm, Make about 48.42. Othoba square and round ends agree within 0.08 mm with primary, neighbouring V1 and V2 within 0.1 mm, winding L1 and L2 within 0.43. Labels L1 and L2 here identify two ends of one inductor. No independent metric calibration. Reading allowances 0.38 mm front and up to 2.08 mm rear include registration error but exclude manufacturing tolerance. All corner webs and J3 edge offsets are within the rear reading error. Use front centres for these six points. Verify edge clearances.

Use only front centres. White openings about 36 px across under square rings giving 2.2 mm nominal. Top webs about 0.62 to 0.68 mm. Very little space for heads beside terminal plastic and capacitors. Check screw access, fastener insulation, diameter and board edge before fit.

Use Othoba upper and lower solder joints down each side with x from first. Make crosses both pairs independently. Front screw heads at [110,401],[110,486],[848,545],[848,630] px follow this order but are above the board plane and offset. Never calibrate from the screws. J3 adjacent openings have a square and a round surround and separate rear lands. Unidentified connections, not mounting holes.

Red gallery 4 bare rectangle, not blue housings. Arrow ends at x79 to 925 and y310 to 741. Aspect 1.963 vs 1.962. Ignore 61.7 x 26.2 x 15 from panel 3. At 61.7 mm the far terminal would shift 9 mm. Assumed square corners and 1.6 mm stock. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six drawing positions and estimated envelopes. No verified drill, copper or wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress/working.yaml)
