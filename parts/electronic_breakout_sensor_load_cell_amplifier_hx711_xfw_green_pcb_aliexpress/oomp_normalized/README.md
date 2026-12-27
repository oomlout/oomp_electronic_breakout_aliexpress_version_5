# HX711 load-cell amplifier, green PCB

Green XFW-HX711 carrier from Only MINI HX711 option; load cell is excluded.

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
| Solder lands · GND DT SCK VCC / E+ E- A- A+ B- B+ | unmatched |
| Loose header accessory · Straight male strip | unmatched |
| ADC · HX711 per seller | unmatched |
| Passive components | unmatched |

## Scope

Selected Only MINI HX711 option shows green PCB marked XFW-HX711 with separate 4-pad host and 6-pad bridge rows and loose header.

{'basis': 'Selected Only MINI HX711 front photograph: PCB spans approximately x196–342 and y136–358 pixels; bottom row centers x209,233,257,281,305,329 at y347, top row x234,258,282,306 at y156. Assuming 2.54 mm pitch gives about 9.45 pixels/mm and provisional 15.5 x 23.5 mm outline.', 'contacts': 'Host centers approximately [4.0,2.1] to [11.62,2.1], bridge centers [1.4,22.3] to [14.1,22.3]; 2.54 mm pitch assumed. 1.8 mm circles approximate visible bright contact region only. Lower row marker bottom edge is about 0.3 mm from estimated outline; the actual copper, drilling and their clearance are unknown.', 'limits': 'Image and assumed pitch are not measurements. Verify board outline and all contacts, especially edge copper and drilled holes, on a specimen. Thickness 1.6 mm and square corners assumed.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. No inferred copper, drills or fitted header; marker sizes approximate visible bright areas, clearance bodies are illustrative. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_load_cell_amplifier_hx711_xfw_green_pcb_aliexpress/working.yaml)
