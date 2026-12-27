# ENS160 air quality sensor sold as AHT21 pair

ENS160+AHT21 blue PCB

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
| Interface bank · VIN through INT | unmatched |
| [Loose strip · Eight straight posts](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| Gas sensor · 160 visible | unmatched |
| Humidity sensor · AHT30 pictured vs AHT21 title | unmatched |
| Three-terminal packages · Functions unknown | unmatched |
| Six-terminal devices · Unreadable | unmatched |
| Resistor arrays · 822 | unmatched |
| Chip resistor · 103 | unmatched |
| Chip capacitors · Values unknown | unmatched |

## Scope

Seller title identifies ENS160 and AHT21; product photo shows blue board with two sensor packages and a sensor on a U-shaped isolated PCB tongue.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Front horizontal inner rim X 255 to 320 at Y 140. Rear X 638 to 703 at Y 546. Allow roughly 66 px or 3.2 mm. Metal ring excluded. Top and left webs 1.06 and 0.92 mm estimated. Check head clearance, fastener and edge web on sample. No mechanical rating.

Gallery 5 front and rear surfaces each 488 x 385 px. Ratio 1.268 versus 1.263 from comparison. Assume square corners and nominal 1.6 mm stock. Material and tolerances unknown. Relative scale only. Seven gaps span 367 px on each face. Front steps 52 52 53 53 52 53 52, rear in VIN order 52 52 53 52 53 53 52. Drift under two pixels. Reflected rear centres agree within 0.11 mm. At the assumed pitch both views predict 23.64 x 18.65 mm, about 0.36 and 0.35 below comparison. Reading errors 0.46 and 0.40 exclude pitch uncertainty.

White aperture measured on gallery 5 upper at Y 206, edges X 528, 556, 656 and 684. Rear at Y 612 X 276, 305, 405 and 432. Upper run Y 113 to 139 vs 520 to 545 on rear. Front outer turn starts about [528,161] and ends near [577,113]. Outer right turn near [636,113] to [684,161]. Inner turn Y 139 to 161. At Y 252 front spans X 531 to 567 and 645 to 679, at 261 X 537 to 570 and 644 to 673, rounded ends near [558,274] and [656,272]. Smooth symmetric arc estimates. About 1.3 mm top web and slot, 1.94 mm right web, 4.85 mm tongue, 3.6 mm neck between rounded ends. Inspect actual cutter radii and neck before mounting.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Eight markers and package envelopes. No contact drills, copper, vents or small passives. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_environmental_air_quality_temperature_humidity_ens160_aht21_blue_pcb_aliexpress/working.yaml)
