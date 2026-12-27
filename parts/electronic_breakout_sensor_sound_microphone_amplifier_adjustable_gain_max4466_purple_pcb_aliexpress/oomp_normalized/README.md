# MAX4466 adjustable gain microphone amplifier

GY-MAX4466 adjustable gain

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
| Loose header · Straight three-pin strip | unmatched |
| Solder lands · Two filled joints and a gold disc | unmatched |
| Electret microphone · Silver can | unmatched |
| Gain trimmer · Rear adjuster | unmatched |
| Amplifier · Seller identifies MAX4466 | unmatched |

## Scope

Seller title and PCB silkscreen identify MAX4466 adjustable-gain microphone module.

Can faces forward and occupies much of the upper width. Rear adjuster faces out above the header, near [505,645] in gallery 1. Both are raised. Do not use their projected tops for plane measurements. Leave access on both sides. Heights, can diameter, tool access and fitted header clearance unknown.

Rounded transitions about 2 mm from the virtual corners, modelled uniformly. Rear opening chords [528,386] to [582,411] and [679,469] to [734,499] project to about 3.33 and 3.34 mm. Front H2 chord [537,318] to [614,364] gives about 3.37 mm. Rims uncertain. Only about 0.35 mm estimated web at top right. Check actual holes and screw clearance next to the can before mounting.

Gallery 4 is the sole size source. Intersect four straight sections on the near surface in each photo. Four pixels allow for blur, cutout and solder glare. Mirror rear X once. H2 projects to 11.73,1.98 mm from the rear and OUT to 4.31,19.64 mm from the front (9.49,19.64 in the raw rear frame). Use those predictions as cross-checks independent of the edge samples. All four shared centres agree within 0.17 mm. This does not bound distortion or seller dimension error. Material and tolerances unknown. Thickness 1.6 mm for illustration only.

Two solder mounds below MAX4466 are consistent with microphone leads. The unlabelled round land near the right rear edge repeats in gallery 2. Visible diameters roughly 1.6 to 1.8 mm. Check polarity, connections, apertures, plating and land sizes on a sample.

Front and rear outer centres span about 5.12 and 5.26 mm. Use 2.59 mm estimated mean interval and y 19.6 mm. Do not infer a nominal pitch or a drill from the supplied strip or the bright centres.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Location study only. No bodies, contact drills, copper or internal wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress/working.yaml)
