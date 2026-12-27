# MAX3232 RS232 to TTL female DB9 adapter

RS232 Female option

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
| TTL header · VCC RXD TXD GND | unmatched |
| Female D-sub · 9P | unmatched |
| Solder lands · Shell retention joints | unmatched |
| Converter · U1 MAX3232 family | unmatched |
| Capacitors · C1 to C5 | unmatched |
| Diode and resistor · D1 and R1 | unmatched |
| [Pitch comparison · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |

## Scope

Seller title identifies MAX3232 and option identifies female RS232; image shows blue PCB with right-angle D-sub connector facing outward and a header on the opposite edge.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

White apertures at both upper corners in gallery 5, bright cores equivalent to 26.2 and 25.5 px above 218 on all RGB channels, approximately 2.36 and 2.30 mm. Gallery 6 right aperture 19.4 px or about 2.5 mm. Estimate 2.4 mm for display, excluding silver surrounds. Verify plating and use. Projected centres rounded to [1.7,1.9] and [28.8,1.6] from upper left. Minimum nominal web 0.4 mm. All X and Y webs, host and lug edge margins are within photo uncertainty. No screw, drill or clearance recommendation.

Seller image labels 31.3 by 28.0 mm. Arrows detached on assembly photo. Supersede old unconfirmed PCB values.

In gallery 5, shell lip endpoints near [495,596] and [604,506] project near Y 35 to 36 mm in the PCB frame, posts by [414,638] and [656,431] near Y 33 to 34 mm. Allow roughly 9 mm beyond bottom in this view. Gallery 6 suggests less, about 7 mm. Off-plane parallax and height unknown. Socket faces outward parallel to board. Plug approaches from +Y. Verify complete envelope, jackscrews, TTL post length and cable clearance on a specimen.

Rotate gallery 5 rear to TTL up and mirror X once. At three assumed 2.54 mm steps in 84.4 px, laminate estimates 31.05 x 26.71 mm. Reading allowances 2.96 and 2.63 mm. Gallery 6 gives 31.19 x 27.26 mm with 3.56 and 3.20 mm uncertainty. Use larger gallery 5 and retain the other as a consistency check. Both may share artwork. Material unknown, square corners and 1.6 mm thickness assumed.

Five-tail span 11.06 and 11.11 mm, four-tail span 8.45 and 8.47 mm. Estimate 3.05 mm between row axes. Two distinct retention joints about 48 by 23 px in gallery 5, 25.08 mm between centres. No grounding assumed. Front header legends viewed directly. A and B indices describe solder positions left to right, not numbered sockets or signal assignments.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 15 rear markers only. Bodies, copper and drills omitted. Check DB9 overhang. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress/working.yaml)
