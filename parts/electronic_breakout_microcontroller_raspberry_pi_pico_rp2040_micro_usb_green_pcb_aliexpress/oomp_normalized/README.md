# Raspberry Pi Pico RP2040 with Micro-USB

RP2040 micro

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
| Castellated contact rows · Two twenty-way rows and three DEBUG contacts | unmatched |
| Solder lands · TP1 through TP6 underside | unmatched |
| Micro-B socket · USB with four shell joints | unmatched |
| Processor · RP2-B1, RP2040 family | unmatched |
| QSPI flash · 2 MB seller claim | unmatched |
| Crystal · Metal package beside processor | unmatched |
| Switch · BOOTSEL | unmatched |
| Indicator · LED | unmatched |
| Regulator section · IC, inductor and capacitors by USB | unmatched |
| Surface passives · Multiple sizes, values unknown | unmatched |

## Scope

Selected Color RP2040 micro matches gallery 4 and 12. Green PCB, Micro-USB, unpopulated edge holes, no wireless shield. Description panel 4 reads Raspberry Pi Pico © 2020 and RP2-B1.

All four nominal bores have 0.95 mm minimum web to the routed profile including edge scallops. Check on hardware before drilling or clamping.

Reference bores 2.1 ±0.05 mm per maker. Other tolerances, mounting hardware clearance, laminate composition, plating and actual copy unknown. Verify before fit.

Use D4 front and D5 back, raw pixels before mirroring. Four end pad centres control each plane. Hold out 11.4 mm transverse mounting span at debug end. Allow 0.36 mm for two rim picks at about 14 px/mm with oblique holes. Bound picks use exposed edges. Image reading allowance 3 px front and 4 px softer rear. No heights derived from the perspective views.

Use Pico Rev3 nominal 51 × 21 mm based on both maker files. Corners R0.5 and 43 half holes R0.5 encoded in outer contour. Outer row notch axes inset 0.01 mm as in STEP. Header pitch 2.54, occupied span 48.26. Half of remaining length is 1.37 mm at each end. Figure 3 typical end legend is rounded. Bare row drilling nominal 1 mm recorded separately from unverified land and plating construction. No fabrication pattern.

Selected photo and gallery 4 dimension arrows along the bare board with Micro-USB left and DEBUG right, component side up. Seller nominal mm only. Verify outline independently before CAD. Header pitch claim 0.1 inch (2.54 mm). Thickness, tolerances, bore sizes and centres unmeasured.

D4 50.744 × 20.772 mm, D5 50.774 × 20.963 mm. Conservative reading errors 0.594 and 0.769 mm. Holdout residuals 0.030 and 0.029 mm. Largest difference across 46 common points 0.358 mm. Debug pitches 2.553 and 2.547 mm. The images cannot resolve 51 versus 51.2. Use maker reference length with seller discrepancy open.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 49 contact markers only. Castellated profile and four bores. No contact drilling, copper or routing. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress/working.yaml)
