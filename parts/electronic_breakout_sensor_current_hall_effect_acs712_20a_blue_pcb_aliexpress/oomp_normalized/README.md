# ACS712 20 A current sensor module

ACS712-20A option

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
| Signal header · Black three-pin male | unmatched |
| Current terminal · Green two-position screw block | unmatched |
| Hall sensor · U1 appears ACS712T ELC-30A on shared photo | unmatched |
| Indicator · D1 | unmatched |
| Resistor · R1 appears 102 | unmatched |
| Capacitors · C1 and C2 | unmatched |

## Scope

Selected ACS712-20A option is distinct from 5A and 30A options; photo shows blue board with green terminal and three-pin header. Chip range marking is not legible.

Use solder fillet bases, not projecting tips. J1 gaps 2.72 and 2.56 mm with 0.11 mm X spread. Average to 2.64 mm for the three-pin drawing. J2 gap 5.45 mm with 0.12 mm X spread. Estimate centres only. Solder obscures drills and copper boundaries. The nominal 1.1 mm J1 centre-to-edge distance is not a copper clearance. Repeated photos do not add independent measurements.

{'corners_mm': [[0, 0], [31, 0], [31, 13], [0, 13]], 'corners_px': [[177, 194], [762, 402], [657, 605], [48, 371]], 'image': 'Gallery 2, as supplied, header left', 'via_mm': [12.96, 6.95], 'via_px': [349, 375]}

Photo estimates only. The calculator gives a 1.21 mm reading allowance before lens distortion or reference tolerances. This exceeds the narrowest header edge margin. Verify joint centres, PCB dimensions, clearances and heights on a sample.

Turn gallery 2 through 180 degrees for the study. Keep gallery 4 upright and mirror X once. The header then lies on the right. The D1 end is above the C2 end.

Gallery 2 front and gallery 4 rear are distinct oblique views at 800 x 800 px. Use the near PCB surface in each. Project the front independently from its four blue corners to the stated rectangle using a planar homography. The isolated plated via between the IC and passives is excluded from both fits. It is not a mounting hole or a connector. In the raw front image it projects to (12.96,6.95) mm. Both photos show the terminal on the right, so reflect Y for the rear check (12.96,6.05). The observed rear position gives (13.06,5.95), about 0.14 mm apart. Allow 0.6 mm for two views with roughly 3 to 4 px corner ambiguity at up to 0.1 mm/px. This tests registration independently of the rear corner fit, not the absolute seller dimensions.

Seller states the same 31 x 13 mm PCB in all three range sections. No instrument measurement or tolerance. Square corners and 1.6 mm thickness are illustrative. Material unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Five drawing-only positions. No copper, lead drills or bodies. Heights unknown. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/working.yaml)
