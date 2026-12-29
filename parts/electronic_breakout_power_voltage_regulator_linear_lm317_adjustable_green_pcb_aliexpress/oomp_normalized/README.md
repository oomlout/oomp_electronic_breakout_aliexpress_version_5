# LM317 adjustable regulator with heatsink

1pcs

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
| Blue screw terminal · JX02 and JX01 | unmatched |
| Meter socket · + - +9 per G3 callouts | unmatched |
| Adjustable regulator · LM317 silk | unmatched |
| Fixed regulator · 7809 silk | unmatched |
| Finned heatsink · Black, screw mounting | unmatched |
| Rotary potentiometer · Possible B50K | unmatched |
| Rectifier bridge · 3 A annotation, part unknown | unmatched |
| Electrolytic C1 · 2200 µF 50 V | unmatched |
| Smaller electrolytics · One appears 10 µF | unmatched |
| Disc capacitor · 104 silk | unmatched |
| Rectifier diode · RL207 silk | unmatched |
| Small transistor · Q1 silk | unmatched |
| Indicator · Red LED | unmatched |
| Axial resistor · R1 R2 R3 | unmatched |

## Scope

Selected 1pcs. Galleries 1-5 and panels 2-4 show the same finned board, LM317 silkscreen, two offset holes, output JX02 and input JX01.

G4 H1 at 458,377 H2 at 125,349 project to 22.81,14.02 and 49.38,31.69. Approximate rim spans H1 x443–476 y365–390 H2 x109–141 y336–362. Estimated 2.88–3.14 mm. G3 component side under light perspective x118–663 y325–647 shows H1 324,450 H2 558,606 corresponding to 23.25,13.98 and 49.65,31.42. Use 3 mm and verify rims, plating and screw access. Soldered heatsink tabs excluded.

Potentiometer centre X10, shaft above board. G3 knob diameter roughly 16 length 18 and neck roughly 6. From G2/G5 six fins including sides. Heatsink feet X18.2 and 36.3 near Y30.2. REG leads and bridge contacts on G4. AUX contacts run down page. D leads 10.08 mm span supports RL207 family. Confirm chip markings, tab isolation and wiring. Resistor bands uncertain. No evidence for complete protection circuit.

Gallery 2 and panel 2 PCB edge arrows, component side knob at top with heatsink below. Two bores confirmed on reverse panel 4. Assembly envelope is separate. Tolerance unknown.

G2 arrows and G4 four bare corners. G6 62 × 38 × 30 assembled excluding handle distinct. G4 held out 7809 end pins project 5.123 versus 5.08 candidate, 0.55 mm threshold for three-pixel centre estimates. Other regulator 5.135 mm. JX02 interval 5.186 and JX01 5.205. Meter span 5.088, individual X gaps 2.643 and 2.441. Regularize each row at measured mean, retain unknown drills. Square corners and assumed 1.6 thickness. No board material or tolerance confirmed.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Seven solder locations only. Drills, heat and clearance unverified. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_voltage_regulator_linear_lm317_adjustable_green_pcb_aliexpress/working.yaml)
