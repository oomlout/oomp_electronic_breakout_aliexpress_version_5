# RAMPS horizontal mechanical endstop

Single pictured module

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
| Lever switch S1 · C, NO, NC on casing | unmatched |
| Right-angle J2 · Three-way V G S | unmatched |
| Resistor R4 · 0, possible link | unmatched |
| Diode D2 · Likely LED | unmatched |
| Resistor R5 · 101, likely 100 ohm | unmatched |
| Capacitor C2 · Value unknown | unmatched |
| Cable · Separate, ends vary | unmatched |

## Scope

Single listing. Gallery 1, 2 and 4 show the S1 lever switch fitted to the black board. Gallery 5 matches description panel 3 with J2 and two ears.

{'H1': 'X504–565 at Y556 and Y530–583 at X536 gives 3.49 and 3.33.', 'H2': 'X232–292 at Y348 and Y324–375 at X262 gives 3.41 and 3.26. Dark rim to exposed upper bore, ignore displaced white background.', 'J2': '510,398 to 441,346 gives 5.07 vs 5.0.', 'S1': '455,508 to 320,405 gives 9.87 vs 10.0.', 'controls_mm': [[3.5, 3.5], [23.5, 3.5], [20, 13], [7, 13]], 'controls_px': [[536, 556], [262, 348], [414, 274], [590, 407]], 'image': 'description-04.avif 800 square', 'method': 'plane_projector using metal ring centres and two lower tongue corners. Error about 4 px for solder and edge readings. Held out S1 span within 0.65 mm (two reading errors plus extrapolation). Not independent of D3 scale.'}

D3 observed centred J2 pad boxes about 1.8 × 3.0 with square on S at right. J2 V to S span 4.99. Measured mean 2.495. Cannot rule out 2.54. electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a has 0.95 drill, 1.7 × 1.95 lands, first roundrect on left, then two ovals when shroud points down. Does not match the right hand square on D3. Candidate pad bottom gap about 1.43 mm vs drawn 0.87. No copper or drilling. S1 appears oblong, no slot sizes known. Small circle at D3 (263,295) also seen G1 near C. Possible via, no indication of terminal or mount.

D3 grey circles about 135 px = 6.02 mm represent rings. D4 near-rim transects suggest 3.25 to 3.49 mm openings. G1 about 48 to 49 pixels across opening vs 89 across metal, about 3.3. Use provisional 3.3 ±0.4 reading allowance, not an inferred tolerance or fastener guarantee. Web about 1.85 nominal, ring to edge about 0.5.

D3 bar height 13−6=7. Equal semicircular ends R3.5 inferred from 27−20 and symmetry. Tongue from X7 to 20. Width scale 27/606 and height scale 13/291 agree within 0.3 percent. Lower corners appear square. Thickness 1.6 illustrative. Substrate, plating, tolerances and underside unknown.

Gallery 5 and panel 3, switch up and J2 down. Overall 27 x 13 mm, 20 mm bore spacing, central tongue 13 mm wide and 6 mm long. Assuming centred ears, bar height 13 - 6 = 7 mm and radius 3.5 mm give tentative hole centres (-10,3) and (10,3) mm from outline centre with Y up. Large drawn rings appear to be annuli, not drill diameters. Tolerance unknown.

G1 and D4 C, NO, NC on body left to right with actuator above. Three joints line up with S1. Roles inferred at switch only, not cable output logic or voltage. Black package marking appears 1A 125V AC. No verified switch identity or module rating. Local switch search found no verified lever model.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six joint centres. No copper or contact drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress/working.yaml)
