# Waveshare 2.13 inch monochrome e-Paper HAT

2.13 e-paper Hat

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
| Pi socket · 2 × 20 SMT | unmatched |
| SPI cable port · 8 pins | unmatched |
| Mode selector · BS 1 / 0 | unmatched |
| Display flex · 24 fingers | unmatched |
| Panel · 2.13 inch monochrome | unmatched |
| Translator · YE08, TXB0108 candidate | unmatched |
| Regulator · 5 leads | unmatched |
| Transistors · J3Y and small packages | unmatched |
| Diodes · B series marks | unmatched |
| Inductor · 680 | unmatched |
| Link resistor · 0 | unmatched |
| Capacitors and resistors · Refer to D38 | unmatched |

## Scope

Selected 2.13 e-paper Hat in gallery 14, marked black and white 250 x 122 with cable and hardware. Gallery 3 shows it stacked, 7 shows the rear. Exclude case, raw displays and B variants.

D38 24 fingers through translucent fold, y173–297 mean 0.506 mm. x161 is the exposed finger line at insertion edge, not the solder row on the opposite side of the latch. Count corroborated by G7 rear joints and Waveshare schematic. Model the 0.50 mm contact series about midpoint. G7 shows flex tails on right of housing after rotation. Cable exits left. Omit shell tabs as electrical positions. No flex pin 1 assignment.

D38 rotated counterclockwise reads TI YE08 06K CKV9, consistent with TXB0108. D39 indistinct. TXS0108E per reference only. Three B3 or B8 body marks, 680, J3Y and 0 link visible. 103 and 472 resistor readings tentative. 8050, AO3401, Si1308EDL, RT9193-33, 3 × MBR0530 are schematic candidates. Confirm controller and actual fitted values.

Panel 45 outline for black and white HAT, two greys 250 x 122. Landscape rear from panel 38, flex left, Pi socket down. Confirm bare edges and tolerances before use.

D41 x102 to 833 and y100 to 437 arrows at laminate ends. Exclude gold flex beyond x833. D38 x135 to 826 y76 to 398 about 10.64 px/mm. D38 to D41 approximate 3 mm rounded corners, tangent 32 to 34 px. Board material, 1.6 thickness and tolerances unverified. No independent holes in D38, stack hardware in G14 not evidence of holes.

D38 sockets measured at mating apertures not solder feet. Mean 2.570, cross 2.533. A centred 2.54 grid fits within about 0.30 mm per end. D16 display up Pi ports left, red posts at lower right. Reflect horizontally for D38, estimate Pi1 at inner left and Pi2 at outer left. Confirm keying physically. D38 8 tails 2.016 mean. G7 side opening at top edge. BS option resistor joins centre to 0 near 1.69 spacing.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 75 location markers. No copper, drills or flex routing. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress/working.yaml)
