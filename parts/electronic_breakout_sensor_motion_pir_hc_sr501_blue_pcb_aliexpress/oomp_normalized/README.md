# HC-SR501 adjustable PIR motion sensor

HC-SR501-BLUE, 1PCS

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
| Host header · Three posts | unmatched |
| Selector · L beside capped end | unmatched |
| Side contacts · Two unlabelled silver positions | unmatched |
| Inner contacts · Two unlabelled silver positions | unmatched |
| Shunt · Yellow | unmatched |
| PIR assembly · White dome | unmatched |
| Trimmers · Orange wheels | unmatched |
| Controller · BISS0001 appears on package | unmatched |
| Cylindrical capacitors · Black sleeves | unmatched |
| Diode · Red glass body | unmatched |
| Three-lead device · Near HW-416 | unmatched |
| Surface mount passives · Various codes including 103 | unmatched |

## Scope

Selected blue option shows a white Fresnel dome on a blue PCB with two orange trimmers; gallery shows the blue reverse marked HW-416.

Two open holes show the background on both faces. Near inner rims across the lens image at y 598 from x 202 to 249 and y 336 from x 739 to 786 give 2.15 and 2.21 mm. Front vertical spans at x 265 from y 757 to 806 and x 738 from y 275 to 323 give 2.25 and 2.20 mm. Illustrate both at 2.2 mm using the lens-side centres rounded to 0.1 mm. About 0.4 mm of edge material remains in the drawing, within the reading error. Verify both diameters and webs before drilling.

Provisional rectangular bare outline from the seller description. Four lens-side corners set the scale. H2 replaces the front corner hidden by the cap. Reserve H1 on both faces as a check. Front H1 at (1.63,12.05) mm is 0.11 mm from (1.53,12.09) on the lens side. Allow 0.6 mm for two centre readings of roughly 5 px each at about 0.05 mm per pixel. This checks local alignment only. Upper edge observations can differ by 0.8 mm. Reading allowances are 0.99 mm rear and 1.35 mm front (9 px for partly hidden seats). Front control propagation, distortion and seller tolerance are unknown. Material and true thickness unknown. Square corners and 1.6 mm illustrative.

Host estimates use the centres of the three insulator seats at PCB level, excluding raised tips. The cap hides two selector posts. Three distinct solder bases along the lens-side edge project to the two capped positions followed by the exposed post. The electronics face also has two separate pairs of silver contacts with white outlines, one pair near the left edge and one just inside the host. Their holes, copper sizes, purpose and continuity are unknown. Use mean measured intervals within each row. No assumed standard pitch.

HW-416 electronics face up, trimmers along the 32 mm top edge, yellow cap upper right and host at bottom. On the lens photo start at the corner beside the cap and follow the trimmer edge to the left in the raw image. This rotates that view half a turn before the single X reflection. Two trimmers, selector and both bores agree.

Seller description claims board dimensions 32 x 24 mm; width is tentatively assigned along the edge with two trimmers based on the photographed board proportions. Verify orientation and dimensions on the selected unit.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Ten positions only. No copper, lead drills or fitted parts. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress/working.yaml)
