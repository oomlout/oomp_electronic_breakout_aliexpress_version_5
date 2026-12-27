# CJMCU-226 INA226 power monitor breakout

no welding option, red PCB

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
| Host and power contacts · Five host and four power holes in seller artwork | unmatched |
| Loose connectors · Header and two terminal blocks in selected image | unmatched |
| Monitor IC and shunt · INA226 claimed; R010 photo, R10 artwork | unmatched |
| Configuration bridges and passives · A0/A1 artwork; state and continuity unknown | unmatched |

## Scope

Seller identifies CJMCU-226 INA226; selected no-welding photo shows a red PCB, shunt marked R010 and separate green and blue two-position terminals.

{'estimate': 'Expanded seller artwork, viewport 1253 x 705, bare bounds [125,186,626,558]; photo_measure gives 0.05389 by 0.05376 mm/px and approximately 0.22 mm reading error. Host intervals 2.527, 2.581, 2.527, 2.527 mm; power intervals 5.0, 5.054, 5.0 mm. The 20.1 mm alternative moves the furthest hole about 0.088 mm.', 'initial': 'Gallery image states 20.1 x 27 mm; description and artwork say 20 x 27 mm. The longer edge is horizontal in the expanded artwork; artwork R10 versus selected photo R010 requires sample verification.', 'limits': 'The artwork is illustrative. Verify actual board, shunt marking, geometry, bores, pitch, pads and continuity. Loose terminals and header are not represented as fitted.', 'mounting': 'The 16.00 mm dimension runs from the left PCB edge to the upper bore centre. The lower bore aligns at the same X in the drawing. Both estimated X values round to 16.01 mm from pixels. Use 16.00 mm for the common axis and estimate Y from the artwork. Square corners assumed.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Nine drawing-only contact locations; copper, drills and loose connector bodies omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/working.yaml)
