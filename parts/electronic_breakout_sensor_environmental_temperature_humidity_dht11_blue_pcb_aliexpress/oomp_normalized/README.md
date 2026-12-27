# DHT11 temperature and humidity module

DHT11 Module option with LED on blue PCB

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
| [Three-pin header · VCC DATA GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J1) | Candidate — unverified |
| Vented sensor · seller identifies DHT11 | unmatched |
| Red LED · value and function unverified | unmatched |
| Chip resistors · values unverified | unmatched |

## Scope

Selected DHT11 Module image shows a blue vented sensor, red LED, three-pin header and central mounting hole on a blue carrier.

{'estimate': 'Gallery image of both faces: front PCB corners roughly (271,170), (338,199), (246,367), (181,334) pixels; apparent header first-to-last centre span roughly 28 pixels. Assume 2.54 mm pitch, so 5.08/28 is about 0.181 mm per pixel. Projecting onto the rotated board edges gives approximately 73 by 187 pixels, or 13.2 by 34 mm. Hole centre near (275,239) projects to approximately [5.6,10.6] mm from the upper left; hole opening about 19 pixels suggests 3.5 mm. Header estimated at x 5.16, 7.7, 10.24 and y 1.5 mm.', 'limits': 'These are approximate screen-image proportions with perspective and low-resolution uncertainty, not measurements. Header pitch, PCB dimensions, bore centre and diameter, 1.6 mm thickness, square corners and sensor envelope require a sample.', 'note': 'No bare-board dimensions or bore diameter stated in the selected listing. Dimensions below are photo estimates only.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Sensor and LED are clearance envelopes. Vents, leads and board traces are omitted; all dimensions require verification. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_dht11_blue_pcb_aliexpress/working.yaml)
