<!-- oomp:readme:start -->
# Two-channel relay module · black PCB

[oom.lt/464fe7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_2_channel_black_pcb_aliexpress) · BIP39 **edge left such slogan** · MD5-6 `464FE7` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress)

Legacy holder dimensions differ from the seller outline. Check fit before printing.

AI-generated reference, made primarily for reuse with AI tools. Check the details against the physical part.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [AliExpress listing](https://www.aliexpress.com/item/1005002867727977.html)

2 Way, 12V selected; one board. The option photo depicts 5VDC cases.

Provisional fit study with accepted contact order. No internal circuitry or continuity test is implied.

**Accepted contact order, left to right:** NC1 / COM1 / NO1 · NC2 / COM2 / NO2

- **NC1:** Connected to COM1 at rest. Opens when the coil energises.
- **COM1:** Switches from NC1 at rest to NO1 when energised.
- **NO1:** Open at rest. Connects to COM1 when the coil energises.
- **NC2:** Connected to COM2 at rest. Opens when the coil energises.
- **COM2:** Switches from NC2 at rest to NO2 when energised.
- **NO2:** Open at rest. Connects to COM2 when the coil energises.

Blocks are numbered from the left. Input-to-block mapping is a separate check.

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/contact_sheet.png"><img src="oomp_normalized/presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](oomp_normalized/presentation/contact_sheet.png) · [Print A4](oomp_normalized/presentation/board_reference.pdf) | <a href="oomp_normalized/presentation/contact_sheet.pdf"><img src="oomp_normalized/presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](oomp_normalized/presentation/contact_sheet.pdf) · [Full image](oomp_normalized/presentation/survey.png) | <a href="oomp_normalized/presentation/images/pinout.png"><img src="oomp_normalized/presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](oomp_normalized/presentation/images/pinout.png) · [PDF](oomp_normalized/presentation/images/pinout.pdf) · [SVG](oomp_normalized/presentation/images/pinout.svg) · [CSV](oomp_normalized/presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/pcb_isometric.png"><img src="oomp_normalized/presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](oomp_normalized/presentation/images/pcb_isometric.png) · [STEP](oomp_normalized/oomp/interface.step) | <a href="oomp_normalized/presentation/images/pcb_front.png"><img src="oomp_normalized/presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](oomp_normalized/presentation/images/pcb_front.png) · [PCB](oomp_normalized/oomp/working.kicad_pcb) | <a href="oomp_normalized/presentation/images/pcb_back.png"><img src="oomp_normalized/presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](oomp_normalized/presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/dimensions.png"><img src="oomp_normalized/presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](oomp_normalized/presentation/images/dimensions.png) · [SVG](oomp_normalized/presentation/images/dimensions.svg) · [Bare STEP](oomp_normalized/oomp/bare.step) | <a href="oomp_normalized/presentation/images/dimensions_a4.png"><img src="oomp_normalized/presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](oomp_normalized/presentation/images/dimensions_a4.png) · [SVG](oomp_normalized/presentation/images/dimensions_a4.svg) · [PDF](oomp_normalized/presentation/images/dimensions_a4.pdf) | <a href="oomp_normalized/presentation/images/schematic.png"><img src="oomp_normalized/presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](oomp_normalized/presentation/images/schematic.png) · [SVG](oomp_normalized/presentation/images/schematic.svg) · [KiCad](oomp_normalized/oomp/working.kicad_sch) |

[Component CSV](oomp_normalized/presentation/bom.csv) · [KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [DRC](oomp_normalized/oomp/working.kicad.drc) · [ERC](oomp_normalized/oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| Relay cases · JQC-3FF-S-Z · 5VDC in photo; delivered coil unknown | unmatched |
| [Output screw blocks · Three positions each · 5 mm assumed](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J1, J2) | Candidate — unverified |
| [Control header · GND IN1 IN2 VCC · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J3) | Candidate — unverified |
| [Jumper header · JD-VCC VCC GND · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J4) | Candidate — unverified |
| Jumper shunt · Blue · bridges two positions | unmatched |
| Four-pin devices · Black packages · codes unreadable | unmatched |
| Driver devices · Q references · codes unreadable | unmatched |
| Diodes · D1 D2 · codes unreadable | unmatched |
| Chip resistors · R1 R2 R3 R4 · values unreadable | unmatched |
| Indicators · IN1 IN2 silk · colour unknown | unmatched |

[Package notes](oomp_normalized/README.md)
<!-- oomp:readme:end -->
