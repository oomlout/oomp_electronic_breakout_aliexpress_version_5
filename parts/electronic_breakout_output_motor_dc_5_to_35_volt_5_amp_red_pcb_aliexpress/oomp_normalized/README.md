# DC motor speed controller · PWM

Red PCB with switched rotary control and a blue four-way terminal. Sold as a pack of three. The inventory describes one board.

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
| [Screw terminal · 4 positions · 5 mm study](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_4_pin_screw_terminal_1x04_p5_mm) (J1) | Candidate — unverified |
| Switched rotary control · 5 joints · resistance unknown | unmatched |
| Q1 power device · D4184? · tabbed package | unmatched |
| Bulk electrolytic · Chenxing · value obscured | unmatched |
| U1 controller · Under capacitor · code obscured | unmatched |
| D3 indicator · SMD · colour unknown | unmatched |
| D1 and D2 · Glass bodies · type unknown | unmatched |
| D4 diode · Black SMD · code obscured | unmatched |
| C1 and C2 · Chip capacitors · values unknown | unmatched |
| [R4 · 222? · 2.2 kΩ if read correctly](https://oom.lt/electronic_resistor_0603_2200_ohm) | Candidate — assumed, unverified |
| [Resistor near Q1 · 100? · 10 Ω if read correctly](https://oom.lt/electronic_resistor_0603_10_ohm) | Candidate — assumed, unverified |
| R1 and R2 · Designators visible · population unclear | unresolved |

## Scope

The configured AliExpress page loaded in the in-app browser on 2026-12-20. UMLIFE Store displayed the 3pcs option under AOKIN. The first image shows three modules. The second pairs top and reverse views. No revision or actual manufacturer was legible.

The model uses an outline of 30.5 × 26.5 mm. The seller image shows approximately 30 × 26 mm. The reverse image spans roughly 320 × 280 pixels. Hole centres sit about 25 pixels in from each side and 31 pixels above the terminal edge. The two visible holes give an estimated 26 mm span with 2.7 mm bores, unlike the legacy four-hole pattern. Check before drilling. Thickness and square corners are study assumptions. The panel bushing and knob overhang are excluded from PCB dimensions.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Photo-based fit study with approximate component shapes. Check the two mounting holes, pin order and clearances on a sample. No internal circuit is modelled. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/working.yaml)
