# RCWL-0516 microwave motion sensor

RCWL-0516 board from 10-piece listing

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
| Edge holes · CDS VIN OUT GND 3V3 | unmatched |
| Solder lands · Diagonal CDS pair | unmatched |
| Adjustment pads · Rear R-GN C-TM R-CDS pairs | unmatched |
| Main IC · Seller says RCWL-9196. Package code unverified | unmatched |
| Rear device · U2 | unmatched |
| Small front device · Three leads by meander | unmatched |
| Printed antenna · Meander and circular copper pattern | unmatched |
| Passives · Includes 223 markings | unmatched |

## Scope

Seller title and pack identify RCWL-0516. Enlarged rear silk appears to read REWL-0516. This study identifies the pictured board by layout and listing, pending actual revision confirmation.

Six repeated large openings are visible through the board in galleries 2 and 4. Model as provisional circular cutouts using the mounting pattern field. White openings about 19 to 20 px across in gallery 3 suggest approximately 1.9 mm with edge uncertainty around 0.4 mm. Fastener use and plating unknown. Thin outer webs fall within reading error. Never drill from this study.

Gallery 3 arrows terminate at the lower bare PCB edges. The front spans 362 by 174 pixels, about 0.099 by 0.0994 mm per pixel. Rear spans 362 by 173 pixels. Both pass the aspect test with 2 px picking uncertainty, about 0.41 mm per axis excluding image distortion.

Exact listing dimensioned two-face image labels 35.8 x 17.3 mm PCB. Confirm with independent scale and specimen.

The two panels share one source. Square corners and 1.6 mm thickness are illustrative assumptions. Verify every size on a sample.

Five-way edge at right on both images. The diagonal CDS pair goes from upper left to lower left. Rotate the raw rear 180 degrees before mirroring X. This flips only Y and recovers component-side CDS through 3V3.

Front four intervals each 26 px, about 2.59 mm. Back 26 to 27 px. Use the front estimate without assuming a header standard. The diagonal CDS pair is two independent positions. Rear adjustment lands are estimated from the rear only.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Thirteen drawing markers only. Copper, drills, antenna and fitted devices omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/working.yaml)
