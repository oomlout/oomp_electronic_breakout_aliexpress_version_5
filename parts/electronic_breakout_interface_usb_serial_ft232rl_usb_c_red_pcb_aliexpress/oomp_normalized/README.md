# FT232RL USB-C serial adapter, red PCB

Red Type-C option with six-pin output header; Mini USB is a separate option.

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
| Left holes · Nine exposed positions | unmatched |
| Right holes · Nine exposed positions | unmatched |
| Programming strip · Six bent posts | unmatched |
| Selector · Three posts and one link | unmatched |
| USB socket · Type-C | unmatched |
| Bridge chip · Apparent FT232RL | unmatched |
| [Pitch comparison · Assumed grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Candidate — unverified |

## Scope

Selected Type-C option shows red board with USB-C socket, six-pin header and voltage jumper; seller identifies FT232RL.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Front J3 projects about 5.7 mm beyond the bottom edge. DTR and GND at the two ends appear plausible. Middle legends obscured, so use local H1 to H6 throughout. Selector left and middle appear linked. Left 5V and right 3.3V markings do not establish continuity or logic voltage. J1 first two legends run together. Keep RSD literally as seen. Check every assignment and the actual chip.

USB up. Project the four rear edges of the review photo and reflect horizontally. Left and right side holes withheld from the fit agree to within 0.36 mm on the assumed scale. J3 span 12.41 mm and J4 span 4.83 mm against assumed 12.70 and 5.08. Regularise about the observed row midpoints at nominal pitch. Use front centres for J1 and J2. Reading allowances about 0.63 x 0.92 mm front, 1.90 x 2.20 mm rear exceed some edge margins including J3 at 1.3 mm from the lower edge. No known drill diameter, copper, mounting holes or safe clearance.

Gallery 7, 750 px. 247 px between the first and last left holes at an assumed 8 x 2.54 mm gives 0.08227 mm/px. Bare edges 213 x 430 px give 17.52 x 35.37 mm. Use 17.5 by 35.4 mm. Right span 248 px gives 20.40 mm. Seller 43 by 17 mm lacks endpoints and disagrees with bare aspect. No independent metric standard. If actual pitch is 2 mm, rescale by 2/2.54. Material and tolerances unknown. Red mask. Square corners estimated. Thickness 1.6 mm for display.

{'limits': 'Check lip, insertion space, tab geometry, shell height and mating clearance. Four support joints separate from fine solder tails. Internal USB mating positions and routing unknown. No USB footprint or fit solid.', 'projected_bounds_ltrb_mm': [4.3, -0.5, 13.2, 6.7], 'source': 'Gallery 7 front shell projection only. USB enters from top edge towards positive Y.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 27 markers only. Bodies, copper and drills omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress/working.yaml)
