# A4988 StepStick stepper driver carrier

A4988 Red option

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
| Control strip · EN through DIR | unmatched |
| Motor strip · VMOT through GND | unmatched |
| Driver · A4988 claim and HR4988 variant photo | unmatched |
| Trimmer · Between DIR and GND | unmatched |
| Passives · Paired R100 and large capacitor | unmatched |
| Heatsink · Separate silver fins | unmatched |
| [Grid comparison · Pitch candidate only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |

## Scope

Seller offers red and green variants; selected A4988 Red option shows red plug-in carriers and separate silver heatsinks.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Independent of the bare edge fit, map four end joints in panel 6 to the assumed 17.78 by 12.91 mm header rectangle. Projected intermediate centres deviate under 0.2 mm. Approximate outer corners in local clockwise order [[344,644],[211,514],[409,347],[546,470]] give widths around 15.16 and 14.89 mm, sides 19.6 to 20.0 mm. Shares assumed grid. No fit claim.

Thickness 1.6 mm and square corners illustrative. Check material, radius, laminate edge, drills, pin length, socket clearance, heat flow and all component heights. No confirmed mounting holes. Do not use thermal vias as mechanical holes.

NZ top photo displayed in the 655 by 720 browser crop with EN at top left. At seven assumed 2.54 mm steps in 363 px, 306 by 404 px implies 14.99 by 19.79 mm. Other row also spans 363 px. Row separation about 264 px or 12.9 mm. Archived 144 px copy has about 104 px between first and last joints, and 88 by 116 px outline. These observations are not independent.

Panel 6 in original 1000 by 1000 coordinates. Map four bare edge fits onto unrounded provisional rectangle. Reserve all sixteen observed joints. Limit 0.50 mm from +/-4 px at 0.049 mm/px plus +/-3 px near 0.08 mm/px and edge reading. Largest difference about 0.48 mm at EN. Upper left solder centre projected at [1.38,0.82], lower left [1.26,18.67], upper right [14.01,0.92], lower right [14.09,18.80]. Use rounded primary row positions, not reference board offsets. No sample or tolerance data. The 1.91 mm horizontal reading error exceeds the edge distance on both rows. The 2.02 mm vertical error also exceeds the end margins at positions 1 and 8 on each side. Verify all sixteen centres.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Sixteen location markers. No bodies, copper, drills or sink. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress/working.yaml)
