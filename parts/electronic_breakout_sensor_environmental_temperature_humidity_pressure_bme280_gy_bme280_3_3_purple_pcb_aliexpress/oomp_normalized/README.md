# GY-BME280-3.3 environmental sensor breakout

BME280-3.3V option, purple PCB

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
| Signal row · Six open positions | unmatched |
| Loose header · Six straight posts | unmatched |
| Sensor · Vented metal lid with unreadable code | unmatched |
| Resistors · Apparent 103 markings | unmatched |
| Capacitors · Unmarked ceramic appearance | unmatched |
| [Pitch candidate · Grid comparison only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Candidate — unverified |

## Scope

Selected BME280-3.3v option is distinct from BMP280 options; seller describes BME280 as measuring pressure, humidity and temperature. Chip marking on photographed module is not independently legible.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Rear legends run from VCC to SDO, with GY-BM, E/P and 280 markings. Front starts at SDO, with a capacitor at the VCC end. The common artwork cannot distinguish the sensor die. No verified electrical ratings or address.

{'convention': 'Left, top, right and bottom on each original image before rectification.', 'gallery_05': {'H1': [[434, 608], [471, 579], [508, 608], [471, 639]], 'H2': [[620, 485], [656, 457], [691, 485], [656, 515]]}, 'gallery_06': {'H1': [[634, 392], [667, 366], [699, 392], [667, 420]], 'H2': [[521, 551], [555, 523], [589, 551], [555, 580]]}}

Two large plated openings opposite the header appear to be mounting holes. Read the near inner rim in the board plane, excluding the bright far opening and copper annulus. Project each endpoint below with the same four-edge transform. Orthogonal image chords give H1 3.07 and 3.04 mm, H2 3.04 and 3.10 mm on front. Rear H1 3.16 and 3.05 mm, H2 3.16 and 3.01 mm. Use estimated 3.1 mm openings. Rear centres (2.31,9.01) and (12.54,8.92) mm from front top left. Approximate minimum remaining web 0.75 mm is below reading uncertainty. Verify webs, plating connections, mounting use and fastener clearance on sample.

Header at top. Gallery 5 component side and gallery 6 reverse. V1 is a small via between the first two positions toward the board interior. Reflect rear X once. V1 agrees within 0.15 mm, all six pads and two bore centres within 0.24 mm. Check rim H2 is round to within the nominated reading error on both faces. Alignment supports carrier correspondence, not an independent metric scale.

Provisional 2.54 mm row spacing between successive pins. Header is loose. Use 12.70 mm over five intervals on each photographed PCB, never the loose strip. Fit four edges on the visible surface and estimate height relative to width from the presumed circular outer rim at H1. H2 and an asymmetric via are held out. Front 14.76 by 11.31 mm, rear 15.01 by 11.52 mm. Use the clearer labelled rear rounded to 15.0 by 11.5 mm. A 2 mm strip would scale estimates by 2/2.54. Rear reading allowances approximately 1.05 by 4.04 mm exclude pitch error. Thickness 1.6 mm and square corners for display. Actual thickness, slight corner rounding, substrate and tolerances unmeasured. Purple solder mask.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six markers only. Loose header, bodies, contact copper and drills omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress/working.yaml)
