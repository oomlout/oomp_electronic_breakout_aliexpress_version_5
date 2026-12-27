# TMC2209 V2.0 stepper motor driver carrier

TMC2209 V2.0 Module option, black PCB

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
| Pink strip · Eight fitted pins | unmatched |
| Black strip · Eight fitted pins | unmatched |
| Solder lands · Three holes and rear thermal area | unmatched |
| Driver · U1 seller TMC2209 | unmatched |
| Trimmer · RP1 on rear | unmatched |
| Heatsink · Blue fins | unmatched |
| Passives · R and C positions including two R110 markings | unmatched |
| [Pitch candidate · Comparison grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |

## Scope

Seller option and title identify TMC2209 V2.0; selected image shows black carrier, two rows of pins and blue heatsink. Chip marking is not readable.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

RP1 near the VM end is visible against the lower edge. On panel 2 the adjustment centre is about [511,364] px, approximately [10.3,18.3] mm from the chip-face upper left. Verify tool access. Keep the finned blue sink, adhesive thickness, exposed tab, driver clearance, mating depth and overhang unmodelled until measured.

Three open positions immediately beside RP1. Unlabelled auxiliary holes A1 to A3 in increasing X. The middle sits above the outer pair. Outer annuli appear about 60 px across in the 1000 px photo, about 1.5 mm. Unknown plating, drill, net and jumper function. Use location circles only. J6 THM marks the rear thermal area for inspection before fitting the sink. The panel 2 rectangle spans about [480,166,620,311] px. TwoTrees rear about [300,855,687,1227] px before rotation. Approximate rectangular envelope 9.6 by 9.9 mm. Omit notches, internal vias and any electrical connection. This area is not a header or a verified ground terminal.

Orient the TMC2209 chip face with pink strip left and auxiliary triangle below. Gallery 3 requires 180 degrees, the upper panel 2 inset one X reflection. The asymmetric triangle is near EN. DIR and VM have the square rear joints. The previous alignment used the opposite top edge. Inspecting the solder face avoids scaling from plastic and pin tips. Use the two rear views as consistency checks only, not two independent measurements.

V2.0 only. Description panel 2 shows the unobscured laminate around the rear solder joints. Assume seven 2.54 mm steps over 260 px for J1. Bare 222 by 290 px yields 15.18 by 19.83 mm, rounded to 15.2 by 19.8. Black strip also spans 260 px. In the larger TwoTrees image, seven steps span 690 px, giving 15.23 by 19.84 mm. Row separation 12.82 and 12.81 mm respectively. Keep 12.8 mm. Neither image verifies pitch. A 2 mm pitch rescales lengths by 2/2.54. Reading errors about 0.52 by 0.59 mm exclude systematic scale error. Assume a 1.6 mm rectangular carrier for display. Verify actual thickness, substrate, edge margins, corner finish and tolerances. No mounting pattern seen.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 20 markers. No bodies, copper, drills or heatsink. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress/working.yaml)
