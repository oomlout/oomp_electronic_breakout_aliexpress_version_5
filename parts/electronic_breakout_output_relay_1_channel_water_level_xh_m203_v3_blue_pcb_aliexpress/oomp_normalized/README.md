# XH-M203 V3 water level controller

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
| Relay · Songle SRD-12VDC-SL-A, G2 G5 | unmatched |
| [Two-pole screw blocks · Blue, two screws each. G2 G3. 5 mm candidate.](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm) (J3, J5) | Candidate — unverified |
| [Probe sockets · White shrouded two-pin. G5 G6. Header pads only.](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) (J1, J2) | Candidate — unverified |
| [Bare pad row · G2 plus at square end. Empty four-position row.](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J4) | Candidate — unverified |
| Loose probe leads · Red and black pairs with white plugs, G2 G3. Not installed. | unmatched |
| Controller · U2 ST logo, 20 leads. G3 appears 8S003F3P6, verify. | unmatched |
| Regulator · U1 tabbed package, G2. Code unclear. | unmatched |
| Bridge package · BD1 near AC/DC block, G3. Four leads, suffix unclear. | unmatched |
| Small transistors · Q3 Q2 Q5 Q4 Q1, G2. Three terminals each. | unmatched |
| Diode · D1 marked M7, G5. Band visible. | unmatched |
| Electrolytics · C1 C2 upright, G2. Check polarity and values. | unmatched |
| Chip capacitors · C4, C6 to C9, C11 to C14 visible in G2. Values unknown. | unmatched |
| Chip resistors · R1 through R13 positions in G2. Values partly obscured. | unmatched |
| Level LEDs · G2 green, G silk | unmatched |
| Power LED · Red, G2 power indicator legend | unmatched |

## Scope

Single pictured XH-M203 V3. G2 and G3 show one blue Songle case beside two shrouded probe sockets. Distinct from the general purpose relay boards and N170 display timer.

Seller 6 × 3.8 cm with M3 mounting, 1–3 mm measurement caveat. Portrait 38 × 60 mm supported by both face ratios. No production tolerances. G2 front CCW 90 and D7 rear CW 90 then reflect X. Raw photo bounds exclude cables. G2 38/362 and 60/568 mm per px. D7 38/512 and 60/796. Shared three bores and four pads differ by at most 0.25 mm. Reading estimates about 0.64 mm exclude seller and lens errors. Approximate 3.3 mm bores from 43–44 px on rear and 31–32 px on front, consistent with M3 description. Square corners and 1.6 mm thickness assumed. Unknown material and clearances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Probe sockets use plain clearance boxes. Bare pads have no fitted header. No internal wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

For catalogue connectors the symbol and footprint come from OOMP Electronics and referenced 3D models come from the KiCad library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress/working.yaml)
