# HC-05 Bluetooth serial carrier, blue PCB

HC-05 selected option, blue carrier with mounted green radio module; HC-06 is a separate listing option.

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
| Bent header · Six pins from STATE to EN | unmatched |
| Radio · Green module with printed antenna | unmatched |
| Push button · Beside EN | unmatched |
| Indicator · LED function claimed by seller | unmatched |
| [Pitch candidate · Grid comparison only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_6_pin) | Candidate — unverified |

## Scope

Selected HC-05 option image shows a six-pin blue carrier, push button and green radio board with printed antenna.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Six bent pins extend about 6 mm beyond the carrier from the March front view (roughly 42 px versus a 248 px board). Check actual projection, button access, plug insertion, heat shrink, module height and antenna keepout on the selected sample.

Antenna left on raw rear. Reflect horizontally once to show the radio face with antenna right and pins left. Printed EN is next to the button end. J1 spans 16.5, 17, 17.5, 17 and 17 px intervals. Set a regular study row around the observed joints. Error exceeds the left, top and bottom edge margins. No separate mounting holes identified. Do not infer drill or copper dimensions.

March lower rear. Left and right edges near x120 and 368, top and bottom near y215 and 316.5 px. Three px allowance covers soft edges and small perspective. Assuming 2.54 mm on the bent header, 12.7 mm over 85 px gives 0.1494 mm/px. Estimated 37.05 by 15.17 mm. Use 37.1 by 15.2 mm. Reading allowances 3.78 by 2.12 mm exclude pitch uncertainty. A 2 mm grid scales all lengths by 2/2.54. The seller quotes 35.7 by 15.2 mm beside sleeve details without identifying endpoints. This is broadly plausible but cannot calibrate the bare board. Panel 1 describes a 27 by 13 by 2 mm module. Exclude from carrier geometry. Square corners estimated. 1.6 mm thickness for display. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six markers only. Bodies, sleeve, copper and drills omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress/working.yaml)
