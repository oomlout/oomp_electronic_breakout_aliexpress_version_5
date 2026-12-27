# KY-040 rotary encoder module

One black KY-040 encoder module with knob cap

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
| [Five-pin header · GND + SW DT CLK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) (J1) | Candidate — unverified |
| Rotary encoder and switch · shaft with flat side | unmatched |
| Knob cap · black | unmatched |
| Chip passives · reverse unseen | unmatched |

## Scope

Selected 1 PCS photograph shows a black PCB with rotary shaft, separate black knob, two mounting holes and a five-pin header marked CLK DT SW + GND.

{'estimate': 'Gallery 1 near-normal front: board spans x approximately 213 to 394 and y 184 to 391 pixels. Five header centres span approximately 100 px; assuming four 2.54 mm intervals gives 10.16/100 = 0.1016 mm/px. Outline estimates 181 by 207 px, or about 18.4 by 21 mm. Hole centres near (239,214) and (239,349) give approximately [2.6,3.1] and [2.6,16.8] mm from upper left; visible openings roughly 27 px suggest 2.7 mm diameter. Header at about x 6.5 through 16.66 mm, y 18.4 mm. Optical perspective and uncertain pixel positions limit accuracy.', 'limits': 'Dimensions, assumed 2.54 mm pitch, 1.6 mm thickness, square corners, hole diameter and shaft and knob geometry require physical verification.', 'note': 'No board, bore or shaft measurements supplied in the selected listing. Estimates are based on assumed header pitch.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Encoder housing and shaft are estimated clearance shapes; separate knob and encoder terminals omitted. Header footprint is pads-only with illustrative bent tails. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress/working.yaml)
