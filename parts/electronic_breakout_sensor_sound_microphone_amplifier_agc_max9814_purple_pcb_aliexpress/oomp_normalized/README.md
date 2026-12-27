# MAX9814 automatic gain microphone amplifier

MAX9814 option, purple PCB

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
| Microphone board contacts · Five round contacts | unmatched |
| [Loose five-pin strip · GND V+ G Out AR](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Candidate — unverified |
| Microphone · Electret capsule | unmatched |
| Amplifier · MAX9814 per seller and silk | unmatched |
| Resistors · 104 154 222 appear visible | unmatched |
| Chip capacitors · Values unconfirmed | unmatched |
| Ferrites · By GND and V+ per reference | unmatched |

## Scope

Seller separates MAX9814 from MAX4466; selected option shows purple microphone board with MAX9814 marking and gain-related labels.

Independent row span 10.611 vs 10.16 mm. Residual 0.451 within 0.5 mm limit for two centres at about 16 px/mm and four pixels per reading. Intervals 2.68, 2.63, 2.68, 2.62. X spread 0.046. Last contact projects 0.50 mm lower than nominal. Overall estimated reading uncertainty 1.68 mm. Use documented layout only as a comparison model. Exclude elevated parts and loose strip as scales. Check possible board size difference before mating. The IC centre is above the calibration plane.

Projected [23.77,2.04], [23.66,12.45] vs nominal [23.368,2.032], [23.368,12.065]. Use reference drill as an estimated opening only. Edge web about 0.93 mm. Capsule to bore edge about 1.3 mm. Confirm plating, head, washer, nut, acoustic access and PCB edge clearances. Small gold discs are fiducials on reference, excluded from drilling.

Reference aspect 1.802. Gallery 3 projected edge lengths roughly 450 by 218 px with greater foreshortening on the short axis. Intersect straight sections at [86,427], [440,149], [581,318], [208,607]. Exclude bevel, shadow and rounded corners. Both gold discs project to [5.41,12.58] and [15.76,1.64] against fiducials [5.461,12.192], [15.494,1.651]. Projected solder pair at X 20.5 and Y 5.89/8.58 matches nominal X 20.161 and Y 5.685/8.285 within 0.5 mm each. Gallery 2 turns over about the long axis, reversing the row top to bottom. Capsule hides an edge there. No second calibration. Retain reference precision only for registration. Assumed 1.6 mm stock. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Five position markers, rear microphone and amplifier envelopes. No contact drills or copper. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress/working.yaml)
