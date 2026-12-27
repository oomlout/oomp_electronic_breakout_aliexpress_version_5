# XY-MOS V921 MOSFET trigger switch

1pcs MOSFET Trigger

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
| Output sites · OUT pair | unmatched |
| Supply sites · VIN pair | unmatched |
| Small holes · Control row | unmatched |
| Large holes · Control pair | unmatched |
| Switch devices · Check markings | unmatched |
| Terminal blocks · Check fitted count | unmatched |
| Other devices · LED and passives | unmatched |

## Scope

Both legible reverse images show XY-MOS V921, with two power pairs, four small control sites and two large control holes.

Rear gallery 6 x36 to 79 at y418 and x75 to 124 at y642 give 2.32 and 2.37 mm. Gallery 1 x475 to 514 and x678 to 716 at y618 imply 2.60 and 2.54. Use 2.4 estimate. Minimum web about 0.12 mm, below photo uncertainty. Check both edges before mounting.

Gallery 1 rear 816 by 862, duplicated in still 2. Corners [455,151] [701,151] [720,641] [465,642]. Before reflection, square control [538,583] at 4.96 by 30.06. Allow 0.65 mm for two readings within 4 pixels. Gallery 6 residual 0.144 mm. Other points [516,194] [517,266] [658,194] [661,265] [577,583] [615,583] [654,583] [558,621] [635,621] [495,618] [697,618]. All twelve positions within 0.29 mm. Reflect X once for front. Do not reflect signs.

Reserve top 12 mm for possible paired screw blocks. Verify wire entry direction, screwdriver clearance and height. Rear VIN at left projects to front right. TRIG/PWM and GND legends are group hints, no continuity assumed between the four small and two large sites.

Use assembly width and length from description 2 as an estimated PCB outline. See supplementary comparison for the 18 by 35 mm manual alternative and pitch checks. Prefer 17 by 34 mm from the selected listing because both intervals near 5.08 and control row near 2.54 agree better. Assume 1.6 thickness and square corners. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Terminal blocks omitted. Approximate switch bodies. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_switch_mosfet_pwm_trigger_xy_mos_v921_blue_pcb_aliexpress/working.yaml)
