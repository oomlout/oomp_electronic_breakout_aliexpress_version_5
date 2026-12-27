# VL53L0X V2 time-of-flight distance sensor breakout

GY-VL53L0XV2 purple PCB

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
| Solder lands · Six exposed circular positions | unmatched |
| Loose header · Single row | unmatched |
| Optical sensor · VL53L0X per listing | unmatched |
| Reverse electronics · IC and passives, codes uncertain | unmatched |

## Scope

Selected VL53L0X V2 option and seller listing title identify the module; gallery shows purple PCB with six pads and separate header.

{'estimate': 'Raw FRONT and BACK in one description panel. Allow 2 px for front edges, 3 px for blur and slight rear slope. X scales about 0.069 and 0.070 mm per pixel, Y 0.0674. Reading errors about 0.28 and 0.43 mm before lens and scale uncertainty. Host intervals 2.49 to 2.56 mm in both views. Bore spacing about 20.1 mm.', 'initial': 'Seller dimension image claims 25 by 12.5 mm; verify orientation and whether mounting ears are included before modelling.', 'limits': 'Measure bore diameter and spacing, ear offsets, actual pad construction, optics keepout, signal levels and header fit on a specimen. Material, stack and tolerances unknown.', 'optics': 'Front package projects around image X607..681, Y439..489. Approximate centre X8.3 Y12.5 mm. Optical aperture, field of view, height and keepout unknown.', 'profile': 'Front shoulders at image X525 and 760. Ear width about 74 px, bore about 50 px. Approximate semicircles R2.5 with square roots, small transition fillets unresolved. Use common X6.4 within front and rear uncertainty. Nominal radial web 0.8 mm.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six drawing-only centres. Copper, drills, loose header and sensor body omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/working.yaml)
