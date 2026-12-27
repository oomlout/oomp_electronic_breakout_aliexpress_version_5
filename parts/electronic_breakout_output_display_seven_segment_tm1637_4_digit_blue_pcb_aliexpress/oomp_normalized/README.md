# TM1637 four-digit red display module

Single 0.36-inch red colon display module on blue PCB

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
| [J1 four-pin row · Square pad at GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1) | Candidate — unverified |
| Four-digit LED · U1 colon display with 12 rear joints | unmatched |
| Driver · U2 TM1637 per listing | unmatched |
| Chip resistors · R1 R2 values unverified | unmatched |
| Chip capacitors · C3 C4 and device near U2 | unmatched |

## Scope

Listing gallery shows four digits with a colon, blue carrier with four mounting holes and a four-pin header; title identifies TM1637 and 0.36 inch.

{'estimate': "Gallery 4 near-normal reverse, rotated in plane. The four header centres span about 52 px. Assume 3 × 2.54 mm over that span, giving 0.147 mm/px. An approximately 270 × 155 px board suggests 40 × 23 mm rounded. Roughly 15 px bores are consistent with the seller's 2.2 mm. Centre spacings about 248 and 131 px scale separately by 40/270 and 23/155 to about 36.7 and 19.4 mm. Model a symmetric 36.6 × 19.4 mm grid. Header inset about 13 px, rounded to 2 mm.", 'limits': 'Square corners, 1.6 mm thickness, bent tails and display package are provisional. Display height uses 0.36 inch × 25.4, independent of the PCB estimate. Materials, tolerances and actual clearances unknown.', 'note': 'Seller description claims four M2 mounting holes of 2.2 mm diameter; verify on the actual module. PCB dimensions and digit window remain unmeasured.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Photo-scaled display clearance study. The segment windows are illustrative. Verify the outline and holes before making a holder. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/working.yaml)
