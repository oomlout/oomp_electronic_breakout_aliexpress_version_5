# INA219 current and voltage monitor breakout

Red PCB with dual side connectors and R100 shunt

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
| Solder lands · Four host and two power locations | unmatched |
| Side sockets · White four-way, outward openings | unmatched |
| Loose pin header · Four-way | unmatched |
| Monitor IC · A219 marking, INA219 on rear | unmatched |
| Shunt · R100 | unmatched |
| Configuration and passives · A0 A1 and pullup markings | unmatched |

## Scope

Seller title identifies INA219; image shows red PCB, central R100 shunt, dual side sockets and two terminal holes. Description spells chip INA19, likely a typo, but chip marking is not independently legible.

Gallery 6 X 0.087 and Y 0.086 mm per pixel. About 0.3 to 0.4 mm reading uncertainty excluding distortion. Front top corners about 2 mm radius. Lower ear radii about 2.35 mm from 54 px. White bore openings about 33 px. Notches about 14 px wide with tops at Y348. Centre tongue spans X261 to 353 and ends at Y380. Front host pitch about 2.55 mm, terminal span 2.6 mm, tail gaps 0.95 to 1.04 mm.

Seller dimension image gives 20 by 16 mm; description gives 20 by 16.4 mm. Verify physical board before modelling.

Check outline, bore diameter and web, socket retention pads, plug keying, power polarity, A0/A1 state, pullups and shunt rating on specimen. Material, stack and tolerances unknown.

Illustrative symmetric circular fits through photographed tangencies. Ear radii 2.35 mm, notch return radius 0.65 mm and tongue fillets about 1 mm. Estimated 0.9 mm radial bore web. Verify before drilling.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 14 drawing-only positions. Copper, drills, fitted bodies and internal contacts omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/working.yaml)
