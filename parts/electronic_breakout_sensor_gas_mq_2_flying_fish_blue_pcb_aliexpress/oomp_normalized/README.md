# MQ-2 gas sensor module

MQ-2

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
| Bent header · Four rear positions | unmatched |
| Sensor · MQ-2 | unmatched |
| Comparator · Eight leads | unmatched |
| Trimmer · Blue | unmatched |
| Indicators · Rear LEDs | unmatched |
| Passives · Rear chip parts | unmatched |

## Scope

Single MQ-2 blue Flying Fish with four contact strip, corner bores and rear trim. Delivery colour remains unverified.

Front inner rim widths x135 to 183 at y385, 605 to 651 at 404 and 497 to 545 at 559 give 3.08 to 3.16 mm. Assume fourth bore same size. Verify thin webs especially near header.

Gallery 1 far corner estimated by extending [108,393] to [250,233] and [670,395] to [502,319]. Gallery 3 hidden corner estimated along edges through [286,131] [480,332] and [492,655] [519,596]. Reflect rear X once. Allow 0.8 mm for two readings at roughly 0.08 mm per pixel plus hidden corner error. H1 and H4 seen on both faces agree within 0.13 mm. Use H2 from rear only. Do not mix the different via pattern in gallery 2.

Approximate base near [334,360] on gallery 1. Rear trim near [502,418] and IC near [442,493] on gallery 3. Height split uncertain. Do not use product height as bare can height.

Reverse AO DO GND VCC left to right, so VCC at left on can side. Marker positions show solder centres. Allow for bent pins below PCB projecting beyond lower edge and trim access on rear.

Interpret product L and W as approximate PCB dimensions in mm. Front header span 7.55 mm vs 7.62 candidate confirms scale. Do not use raised can or free pin ends. Assume square corners, 1.6 mm thickness. Unknown material and tolerances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Approximate bodies. Bent pins omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress/working.yaml)
