# W5500 Ethernet module with RJ45 socket

W5500, 1 Pcs option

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
| Yellow headers · J1 and J2 with six posts each | unmatched |
| Shielded jack · HR961160C 2449 | unmatched |
| Solder lands · Broad shield tabs | unmatched |
| Ethernet controller · W5500 | unmatched |
| Metal can · Timing part candidate by J1 | unmatched |
| Indicators · Active and Link legends | unmatched |
| Surface mount parts · Includes two marked 202 | unmatched |

## Scope

Seller title identifies W5500 Ethernet module compatible with WIZ820io; photograph shows green carrier with large RJ45 socket and two yellow pin rows.

Gallery 3 controller side. Two dark circles beside Active and Link at pixels (222,310) and (283,507) project to approximately (2.35,5.23) and (2.40,18.27) mm. Possible occupied jack locator holes. Diameter and depth unknown. No confirmed free mounting holes. Omit from cut geometry.

Six joints each row span 12.72 mm. J1 gaps 2.48 to 2.57 mm, J2 gaps 2.50 to 2.61 mm. Cross-axis spreads under 0.08 mm. Approximate row separation 20.72 mm. Twelve jack feet in one line along the far edge include two wider-spaced ends at each side and eight closer middle positions. Keep middle observations in two groups of four for printing. Tabs are broad silver rectangles estimated at about 4.5 by 2.5 mm each from their visible portions, partially covered by the folded shield. No confirmed copper extent or drill.

Gallery 6 shows 25 mm along header rows and 23 mm across. The description separately states 23 by 25 mm PCB and 28.5 by 23 by 24 mm assembly. About 3.5 mm extra overall length toward the jack opening if the header end stays flush. Do not use this as a plug clearance. Material, thickness, corner finish and tolerances unknown. Draw square corners and 1.6 mm thickness for illustration only.

Gallery 3 has all four controller-side corners. Transfer the small through via beside V455 to each reverse photo, swapping which via is held out. Gallery 6 is rotated relative to gallery 2. Three exposed corners and one via support a local affine fit. Test a different via, all four visible edge segments and the two shared jack feet. The 0.45 mm check threshold allows about six pixels at the photographed PCB scale. Largest edge or held-out residuals 0.129 and 0.160 mm respectively. End pair agrees to 0.21 mm. Gallery 2 shows only a short top edge by the first corner. No contacts inferred by the hidden corner. Approximate reading allowances of 1.37 and 1.32 mm exclude seller error, distortion and part variation. Verify J1, J2 and every jack tail against actual edges and copper. No edge clearance is established.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 26 estimated centres only. No lead drills, copper, connector bodies or wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/working.yaml)
