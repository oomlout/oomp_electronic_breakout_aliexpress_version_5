# Three-pin infrared obstacle sensor, blue PCB

Blue three-pin infrared obstacle sensor from the 5pcs option; one board is the catalogued item.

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
| [Three-pin header · OUT GND VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J1) | Candidate — unverified |
| Optical devices · One black and one clear forward-facing package | unmatched |
| Comparator · LM393 per seller | unmatched |
| Trimmer · Blue screw-adjustable | unmatched |
| Indicators and passives · Small components | unmatched |

## Scope

Exact listing selected 5pcs; gallery shows blue boards with two optical devices, trimmer, one mounting hole and three-pin header.

{'estimate': 'Expanded description front-on photo with optical ends left: bare board x112..315 y291..382 pixels and hole centre roughly (270,338). Separate scales 31/203 and 15/91 mm per pixel; rotate clockwise to optical end up. Hole centre approximately [7.25,24.1] from upper left, rounded to [7.4,24.1]. Header row centre near x306, equivalent y about 29.6 mm after rotation; 2.54 mm spacing assumed.', 'limits': 'Measure board, hole centre and diameter, row pitch and edge gap, bent header projection, optical devices and component heights on the selected board. Optical overhangs are envelopes only.', 'note': 'Seller description and gallery state board 31 x 15 mm and 3 mm screw hole. Use as provisional PCB dimensions. Thickness 1.6 mm and square corners assumed.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Candidate header is pads-only; bent tails, optical devices and trimmer are estimated clearance bodies. Small parts and optical leads omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_proximity_infrared_obstacle_lm393_blue_pcb_aliexpress/working.yaml)
