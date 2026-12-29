# BME680 temperature, humidity, pressure and gas module

BME680 Board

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
| Header · Six loose pins | unmatched |
| [Sensor · BME680 rear silk](https://oom.lt/electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme680) | Candidate — unverified |
| Regulator candidate · Possible 662K | unmatched |
| Small IC · Six terminals | unmatched |
| Resistor network · 103 | unmatched |
| Resistors · 103 | unmatched |
| Capacitors · Tan, value unknown | unmatched |

## Scope

Selected BME680 Board. Gallery 2 and 6 rear read BME680, matching the two-hole carrier with a sensor tongue in gallery 1. Different outline and model from GY-BME280-3.3.

G2 five gaps average 2.579 front, 2.586 rear. About 0.19 mm reading error on extents per face. Use 2.58 estimated for drawing only. 2.54 remains plausible. VCC interior 20–22 px about 1 mm and round outer near 1.6 mm. Local straight 6-way 2.54 has first square and 1.70 lands, would leave about 0.31 mm to edge at x1.16 against 0.50 target. Reject copper. Strip shown loose.

G2 front white interior x 67 to 112 at y343 and x316 to 361 at y342 about 46 pixels or 2.13 mm. Rear openings about 45 to 48 px. Tentative 2.15 mm. Ring outer diameter about 3.1. Plating, ground connection and fastener head clearance unverified. Average front and mirrored rear centres. Check tip, airflow and mounting strain.

G2 silver square about 66 px at (211,227). Vent near (197,242) in G2 and toward top left in G3. Unreadable code. Three tan parts, three-terminal near VCC, six-terminal package and eight-terminal 103 plus two separate 103. 10 k interpretation provisional. Do not infer level shifter or pull-up nets.

Gallery 3 and identical panel 3. Sensor face up, header left, projection right. Overall 18.50 x 16.0 mm, main body extends 14.0 mm to shoulder and projection is 5.0 mm across. Seller nominal, no tolerance given.

G3 arrows nominal, tolerances and laminate unspecified. Thickness assumed. G2 400 px wide and 345 high after rotation, projection about 106 px across. Main shoulder near pixel y 289 implies 13.74 mm versus 14.0 arrow. Retain G3. Side clips estimated 1.50 and inner radii 1.05. Thickness shadow excluded.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six positions only, no copper or header drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress/working.yaml)
