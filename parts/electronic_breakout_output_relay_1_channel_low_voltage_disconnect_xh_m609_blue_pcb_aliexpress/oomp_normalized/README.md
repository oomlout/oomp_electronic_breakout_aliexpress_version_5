# XH-M609 low-voltage disconnect controller

Single pictured module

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
| [Terminal blocks · Two screws each, green](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm) (J1, J2) | Candidate — unverified |
| [Edge row · Unpopulated](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J3) | Candidate — unverified |
| Relay · HeFeng SRA-S-105DM apparent | unmatched |
| Display · Three digit, 11 visible joints | unmatched |
| Buttons · Plus and minus | unmatched |
| LED · Red LED | unmatched |
| Inductor · Wound toroid | unmatched |
| Capacitors · Electrolytic pair | unmatched |
| IC · Left SO8 code unreadable | unmatched |
| Chip diode · SS34 apparent and two near blocks | unmatched |
| Passives · R and C groups, codes unresolved | unmatched |
| Driver · Small transistor candidate | unmatched |

## Scope

Shop1104927568 Store sole XH-M609. G6 rear code and G2 to G5 layout match. Distinct from XY-J02 timer and XH-M203 water controller. VIN and VOUT by one black case and a toroidal inductor.

Expanded Details panel 57 by 42 mm. G6 rear projected across four virtual edge intersections. Check side pad span separately against three nominal pitch intervals. Bores about 23 px or 3.3 mm. Minor edge skew. Assume thickness 1.6. Slot-like dark features under blocks and relay unmeasured. No fit tolerance.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Drawing only. Verify footprint, drills and clearance on a sample. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

For catalogue connectors the symbol and footprint come from OOMP Electronics and referenced 3D models come from the KiCad library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_relay_1_channel_low_voltage_disconnect_xh_m609_blue_pcb_aliexpress/working.yaml)
