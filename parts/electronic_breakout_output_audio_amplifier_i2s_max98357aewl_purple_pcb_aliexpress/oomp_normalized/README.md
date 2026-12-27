# MAX98357AEWL I2S audio amplifier module

MAX98357AEWL BGA, unsoldered terminal and header.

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
| Solder lands · LRC BCLK DIN GAIN SD GND VIN and speaker - + | unmatched |
| [Loose seven-pin header · 2.54 mm pitch assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| [Loose two-pole screw terminal · Green two-position block, candidate 3.5 mm spacing](https://oom.lt/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_green_screw_terminal_1x02_p3_5_mm_green) | Candidate — unverified |
| Amplifier · MAX98357AEWL per seller | unmatched |
| Passive components | unmatched |

## Scope

Seller selected MAX98357AEWL and pictures the purple I2S amplifier board.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Gallery 7 left and gallery 8 rear yield 17.14 x 18.48 and 17.26 x 18.54 mm. Use 17.2 x 18.5 mm as a working outline. Reading bounds are about 0.74 x 0.77 and 1.09 x 1.13 mm respectively. Maximum difference among eleven projected centres is 0.174 mm at Vin. The two speaker holes span 3.53 and 3.54 mm, plausible for a separate 3.5 mm terminal candidate. Neither footprint confirms the true scale.

Use rounded centres from both projections. Seven signal markers at 2.54 mm intervals span the observed row. Apparent rings about 31 px and 36 px suggest marker diameters 1.75 and 2.0 mm for signals and speaker. Individual guide spans use those diameters. Check the outer two signals against the edges. Rear reading error exceeds their margins. No contact copper, drills, hardware or internal connections. Assume 1.6 mm thickness for display. Material, tolerance, clearance and physical fit unknown.

The older comparison below remains withdrawn. See withdrawn_geometry for its original values.

Front upper clips run about 15 px along each edge. Lower corners turn over about 16 to 19 px with softened transitions. Approximate all four with 0.9 mm chamfers. Model the two upper openings at about 3 mm from roughly 52 px front and 36 px rear. Verify plating, local edge webs, drill sizes and clip shape before use.

The following older estimates used a different package. Withdrawn from the build on 26 December pending a scale for AEWL. All 11 centres agree between the two photos to within 0.009 of the width and 0.008 of the height. The endpoint span of the seven signal holes is about 89 percent of board width. These ratios from photo_alignment cannot establish millimetres.

Provisional geometry for the unsoldered AEWL only. Six intervals across seven observed holes correspond to a candidate OOMP straight header at an assumed 2.54 mm pitch. The loose header does not set the photo scale by its apparent size. No dimension transferred from the TQFN.

Seller dimension image labels adjacent assembled variant 18 x 19 mm; selected unsoldered BGA board has visually matching outline. Estimated positions scaled from image, assuming matching 18 x 19 mm outline; bores approx x2.2/15.8 y2.4, diameter 3.2 mm. Contact centres x1.1 to 16.9 y17.0 at assumed 2.54 mm pitch; outputs approx x7.1/10.8 y3.4 mm.

Dimensions are stated for adjacent assembled variant; confirm selected BGA board, clipped corners, hole centres, diameter, copper and drill. 1.6 mm thickness and square outline are assumptions; markers are illustrative.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Contact relief markers only; amplifier, passives and loose hardware omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress/working.yaml)
