# IRF520 MOS driver module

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
| Two way terminal · V+ V- and VIN GND per D1 | unmatched |
| Bent header · SIG VCC GND | unmatched |
| Power MOSFET · IRF520 | unmatched |
| Resistor · 102 nominal 1 kΩ | unmatched |
| Indicator · LED-like, polarity unknown | unmatched |

## Scope

Gallery 1 enlarged reads IRF520 and gallery 2 shows MH and MOS Module. Two side bores and one tabbed transistor distinguish this board from XY-MOS V921.

D1 external contact zones. Terminal bodies x257–483 and 550–774, y79–259, divided into equal bays per G2 paired screws. G2 left base x247,y469 to 302,574 projects x5.34–5.37, y2.35–10.60 vs D1 x5.14 y2.76–10.90. Right base at 650,432 projects 28.72,10.83 vs D1 28.44,10.90. G2 three post housing lower corners 628,678 and 737,629 give x19.84–27.18 vs D1 19.43–27.09. No raised screw or lead tip used as a board-plane joint. D1 markers locate access, not drilled pins. 5.08 and 2.54 display intervals. Terminal depth, post length, overhang and height need measurements.

D1 diagram omits holes. G2 near rim H1 x240–296 y597–645, H2 x677–731 y416–462. Projected diameters near 3.3 mm. Estimated H1 at 2.24,12.66 and H2 at 31.49,12.75. Nominal webs 0.59 and 0.26 inside image uncertainty. Verify both positions and plating. Do not size screws from study. No third hole established.

Description and panel 1 arrows. Component side with terminals at top, 33.4 mm across, 25.6 mm high. Excludes protruding control pins. Tolerances unknown.

D1 independent scales 0.04507 and 0.04523 mm per px, seller outline arrows and text. G2 fitted four exposed straight sections. Check G2 outer IRF520 solder joints against OOMP TO-220 5.08 mm span at 0.45 limit for two four-pixel readings. Observed 5.19 mm. Q1 locations local only. Smaller radius than D1 schematic based on G2 roughly 22 px transitions. Thickness 1.6 illustrative. Verify board dimensions, laminate and tolerances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Seven access markers. Tail positions and drills unknown. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_switch_mosfet_irf520_red_pcb_aliexpress/working.yaml)
