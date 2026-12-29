# Pro Micro ATmega32U4 5 V USB-C

TYPE-C USB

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
| Header rows · 12 each, strips loose | unmatched |
| Solder bridge · J1 appears open | unmatched |
| USB-C socket · 12 visible joints | unmatched |
| Controller · MEGA32U4 -MU | unmatched |
| Crystal · 16.000 MHz | unmatched |
| Regulator candidate · Five leads | unmatched |
| Protection parts · Diode and fuse possible | unmatched |
| Large capacitors · 106C | unmatched |
| Indicators · Likely LEDs | unmatched |
| Resistors · 103, 102 and 220 | unmatched |
| Other passives · Values unverified | unmatched |

## Scope

Selected TYPE-C USB in gallery 9. Enlarged IC reads MEGA32U4 -MU, crystal 16.000 MHz, J1 beside USB and pro Micro at opposite end. Specifications and panels 2-3 say 5 V.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

J3 represents the printed J1 open link at upper left, net and state untested. J4 to J6 single Type C tail run with 2 wide, 8 narrow and 2 wide. Outer marker pitches 0.65 and 0.60, middle 0.40. Reading uncertainty means they are not true pitches. No shell contacts accessible separately in G9. Dots near TXO and crystal appear vias, no labels or matching ring. Inspect rear. Exclude the extra hole on the long variant.

G9 starts TXO left and RAW right, round lands on both. About 46 px = 2.13 mm outer, bright centre 33 px = 1.53 mm with glare. OOMP 12-way 2.54 has 1.70 and first square with 1.00 bore. Candidate at estimated centres would leave minimum bottom and right webs about 0.37 and 0.42 mm respectively. Reject footprint, retain locations only.

G9 MEGA32U4 -MU with diagonal QFN and upper dot. Crystal 16.000 MHz. SL marking ambiguous. Two 106C blocks, two 220 and pairs of 102 close to indicator positions, plus 103 and 102 beside USB. Do not infer CC population, fuse rating, header solder side or LED roles. Regulator marking unreadable.

Gallery 3 gives 32.9 x 18.4 mm and 3.61 g for a Micro-USB board only. No transfer to selected Type-C variant.

G9 selected. Error 2 px on centres and edges. At assumed 2.54 mm, G9 gives 17.839 × 32.666 with reading bounds 0.306 × 0.405. G2 left 17.909 × 32.863 with bounds 0.408 × 0.541. G9 transverse span 326 px about 15.11 vs 15.24 for six pitches. IC diagonal about 212 px or 9.82 mm, side 6.95 vs 7 for QFN44. Retain G9 estimates over a nominal grid. Thickness illustrative. Material, radius below image resolution and tolerance unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 38 positions only. No copper or drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress/working.yaml)
