# SHT31-D temperature and humidity breakout

SHT31-D option, purple PCB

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
| Lower row · VIN GND SCL SDA | unmatched |
| Upper row · Two unlabelled openings | unmatched |
| Solder lands · Solid disc or fiducial | unmatched |
| Loose header · Six straight posts | unmatched |
| [Main grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| [Auxiliary grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Candidate — unverified |
| Sensor · SHT31-D option on SHT3X board | unmatched |

## Scope

Seller offers distinct SHT30-D, SHT31-D, SHT35-D and SHT4x options; selected option says SHT31-D and image shows SHT3X-labelled purple board. Fitted chip marking is not legible.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Lower annuli about 64 px across at about 32 to 33 px from bottom edge. Copper clearance unresolved. Two upper annuli about 54 px across. Gold dot near bore has no visible opening. Ignore tiny masked vias as connector evidence. No continuity inferred.

White core X 127 to 237 at Y 395 and Y 341 to 450 at X 182, about 3.1 mm. Exclude surrounding ring. Top and left webs about 0.8 and 1.05. Check plating, fastener function and head clearance to gold disc at [4.57,4.29]. Front disc about 43 px. No rear view to resolve it.

Use purple surface only. 355 x 429 px gives 9.95 x 12.02 mm with reading errors 0.53 and 0.60 excluding pitch uncertainty. Allow about 7 px rounding at corners. Assumed 1.6 mm stock. Material and tolerances unknown. Do not derive height from grey edge.

Selected front VIN to SDA 272 px. Gaps 91, 90, 91 with 1 px vertical drift. Upper pair 90 px projects to 2.521 vs 2.54 mm. Corroborates relative spacing only. IC body about 90 px square at X 308 to 398, Y 406 to 496 projects to 2.52 vs expected 2.5. A 2 mm header hypothesis gives 1.99. Elevated moulding excluded from calibration. No independent dimensions for this carrier.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Seven markers and sensor envelope. No wiring, vent, rear parts or contact drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_sht31_d_purple_pcb_aliexpress/working.yaml)
