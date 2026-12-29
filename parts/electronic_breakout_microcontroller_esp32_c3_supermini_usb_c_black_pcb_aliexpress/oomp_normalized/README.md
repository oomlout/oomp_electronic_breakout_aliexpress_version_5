# ESP32-C3 SuperMini with loose headers

ESP32-C3 Unwelded, 1pcs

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
| Edge rows · 8 castellations per side | unmatched |
| Loose strips · 8-way, omitted | unmatched |
| Controller · ESP32-C3, suffix unclear | unmatched |
| Antenna · C3 ceramic candidate | unmatched |
| USB-C socket · Shell tabs visible | unmatched |
| Switches · RST and BOOT | unmatched |
| Metal can · Crystal candidate | unmatched |
| Regulator candidate · Five leads | unmatched |
| Indicator candidates · Near buttons | unmatched |
| SMD passives · Values unknown | unmatched |

## Scope

Gallery 3 matches ESP32-C3 Unwelded, 1pcs. Red C3 part opposite the USB-C socket, diagonal exposed controller, BOOT text and corner legends 0 and 21.

OOMP electronic_connector_header_2_54_mm_pitch_through_hole_8_pin loose 8-way strip pitch plausible. Normal 1.7 mm lands and 1 mm drill with first pad square cannot represent castellations. With x0.98 and 16.68, 0.13 and 0.47 mm to straight edges, approximately −0.32 and 0.02 to scallops rather than 0.50 required. No attempt to manufacture the header pattern.

Hold out the left row length on each front, allowed discrepancy 0.65 mm. Allow ±3 px at the substrate surface. G1 left 18.22 and right 18.30 are longer, within photo uncertainty. G3 selected takes priority. D1 diagram rear with USB up. 305 by 387 px substrate and seven intervals about 305 px agree in proportion. The schematic rear drawing is not a physical photograph. Omit its unlabelled dots. Top legends, RST, BOOT, red C3 antenna, metal can and 5V orientation agree across views.

G3 16 side recesses. At right near pin 21 the edge is interrupted about 13 px along an interval of 34 px in X. Use illustrative 0.45 mm radius semicircles aligned to plated holes. Left side opening and marker have about 0.11 mm nominal gap, below image uncertainty. Top and bottom residual panel nubs omitted. Width, relief, substrate thickness 1 mm, contact holes, shell wings, tolerances and material require physical verification.

Gallery 3 component side with USB-C down, 18 mm across antenna end and 22.5 mm along castellated sides. Gallery 4 agrees. Seller nominal only. Verify if USB projection is included. Thickness and tolerance unknown.

G3 dimension endpoints at projecting tabs are ambiguous. For 18 × 22.5 mm including tabs, corners (562,344) (801,495) (479,708) (235,550) give 16.322 and 16.333 mm over seven intervals. Reject that fit against 17.78 mm. Project using visible perforation lines, which recover 17.746 and 17.784. G1 lower left unwelded board shows the corresponding edge after separation. Confirm trimmed size and corner finish. G3 projects tab tips to Y24.46 and 24.50, about 2 mm extra on both sides of socket. Exclude those panel remnants from the finished board.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 16 positions only. No contact copper or drills. Finished edge after separation. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_esp32_c3_supermini_usb_c_black_pcb_aliexpress/working.yaml)
