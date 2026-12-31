# KY-016 common-cathode RGB LED

Single KY-016 four-pin RGB LED board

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
| RGB LED · Clear four-lead lens, common cathode per D1 | unmatched |
| [Resistors · R1-R3 151](https://oom.lt/electronic_resistor_1206_150_ohm) | Candidate — unverified |
| Bent header · - R G B | unmatched |

## Scope

Only listed module. KY-016 in description drawing. Gallery 1 to 3 show a clear LED, two fixing holes and a four-pin header with RGB markings on both faces. No addressable ring or controller.

Reflect X once since header shifts to left on rear. H1 held out from corner fit. Allow 0.55 mm given 3 px front at roughly 0.04 mm/px, 3 px rear at about 0.09 mm/px and corner uncertainty. H2 independently projects to 2.17, 12.72 on G2 versus 1.99, 12.61 on G3. Use rear for joint centres. G2 near inner bore spans roughly 67 px at both holes, about 2.5 mm. Confirm drill sizes and minimum edge web near 0.74 mm.

{'corners_mm': [[0, 0], [18.8, 0], [18.8, 14.9], [0, 14.9]], 'corners_px': [[43, 384], [510, 193], [680, 534], [201, 735]], 'error_px': 3, 'image': 'G2 800 square, LED up', 'via_mm': [2.19, 2.21], 'via_px': [121, 412]}

G3 four internal lead joints near [473,449], [432,495], [467,517], [430,561] px. Approximate centre from their centroid. Clear lens projects about 130 px across G1, near 5 mm. Height unknown.

Description 1 dimension arrows along PCB edges with header on right, excludes projecting pins. Tolerance unspecified. Rectangular corners, assumed 1.6 mm thickness. Provisional interface only. Use PCB face corners, excluding thickness shadow.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Joint markers and approximate bent header envelope. No header copper or drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress/working.yaml)
