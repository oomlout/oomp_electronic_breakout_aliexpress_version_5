# MAX6675 K-type thermocouple amplifier

MAX6675 board-only option with screw terminal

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
| Bent header · GND to SO | unmatched |
| [Short candidate · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_5_pin) | Candidate — unverified |
| [Long candidate · Verify reach](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_5_pin) | Candidate — unverified |
| Screw block · Plus and minus | unmatched |
| Converter · MAX6675 apparent | unmatched |
| Chip passive · No value seen | unmatched |

## Scope

Seller selected MAX6675 option and images show the terminal-block board.

Trace near edge of opening A to L in gallery 6. Projected extents 3.91 by 3.89 mm, radii 1.93 to 2.10 mm around H1. Estimate 4 mm diameter. Outer ring spans about 6.5 mm. No plating assumption. Allow room for fastener head and isolation from nearby circuitry.

Estimate bent lead extension about 6 mm beyond header edge. Assume block height 12.4 above board from comparison 14 overall. Check the larger assembly claim, wire access, tool clearance and overhang.

Header intervals about 2.51, 2.63, 2.60 and 2.43 mm. Outer span 10.17 vs 10.16 candidate, Y 30.57 to 30.74. Straighten at 30.65 with rounded 2.54 pitch. Terminal span 7.57 with 0.10 Y drift. Use mean Y 2.08. Confirm spacing, 1.35 mm header edge clearance, pad shape and drill centres. Do not take the raised tail tips as holes.

Primary 6 rear, bare plane excluding pale wall. Start at minus corner and reflect X once. Apply Jin Hua PCB dimensions. Four pixels for edges and joint bases, roughly 0.30 mm per end plus corner uncertainty for a 0.75 mm span test. Conservative calculator allowance 1.18 mm excludes source uncertainty and distortion. No verified tolerances, material or thickness. Assume square corners and 1.6 mm laminate.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Seven drawing markers and estimated bodies. No contact drills or wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress/working.yaml)
