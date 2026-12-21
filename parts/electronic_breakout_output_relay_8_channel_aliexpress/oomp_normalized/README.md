# Eight-channel relay module · blue PCB

8 Way, 12V selected; one board. No physical sample examined.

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
| Relay cases · Case code and delivered coil voltage unconfirmed | unmatched |
| [Output screw blocks · Three positions each · 5 mm assumed](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J1, J2, J3, J4, J5, J6, J7, J8) | Candidate — unverified |
| [Control header · Ten positions estimated · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) (J9) | Candidate — unverified |
| Jumper shunt · Blue; header count and legends obscured | unmatched |
| Four-pin devices · Black packages · codes unreadable | unmatched |
| Drivers and diodes · Repeated parts, codes and values unknown | unmatched |
| Chip resistors and indicators · Values and LED colours unverified | unmatched |

## Scope

On 2026-12-21 exact item 1005002867727977 was reviewed in the in-app browser at EARU AUTO Store. 8 Way and 12V were actively selected and read back. The option photo shows eight relay cases on a blue PCB.

The eight-way option image labels 138 mm along the screw row and 56 mm perpendicular. Four apparent component-side corner holes; reverse not shown. Family description claims 3.1 mm bore diameter, but perspective prevents dependable centres so they are omitted. Thickness 1.6 mm and square corners are assumptions. Eight provisional blocks use 17.5 mm centre spacing to fit the labelled width: 7 × 17.5 + 15 = 137.5 mm. This is a low-confidence fit approximation, not a measurement; check actual board outline, pitch, clearances and hole centres on a sample.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Provisional connector and clearance study. No internal circuit or contact functions inferred. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_relay_8_channel_aliexpress/working.yaml)
