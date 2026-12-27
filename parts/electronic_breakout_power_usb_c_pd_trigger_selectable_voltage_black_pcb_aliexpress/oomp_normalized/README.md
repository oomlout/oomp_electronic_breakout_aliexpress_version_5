# USB-C PD trigger board with voltage selection

Five-piece 12 V-capable board option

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
| USB-C socket · Twelve tails and four tabs | unmatched |
| Selector pairs · 9V 12V 15V 20V | unmatched |
| Solder lands · Plus and minus | unmatched |
| Controller · Ten leads | unmatched |
| Resistors · Four selectors and 473 | unmatched |
| Glass device · Red and blue | unmatched |
| Capacitor · Below IC | unmatched |
| Possible LED · Beside USB | unmatched |

## Scope

Seller title identifies a 12 V USB-C PD/QC trigger; board image shows 9 V, 12 V, 15 V and 20 V selection markings by small solder pads.

Unused output centre span 206 px in 3 and 196 px in 2 gives 9.67 mm in both. Selector row spacing and lower via agree after rotation. Gallery 3 shows 12 individual toes at x311. From top the outer two gaps are 18 and 19 px, steps to inner bank 14 px and inner gaps about 11 px each. Use three separate groups. Gallery 2 shows both pairs of flank tabs. Gallery 6 confirms the upper pair partly hidden in 3. Verify metal edges, actual toe pitch and joints on underside.

Each output is one continuous visible silver rectangle about 58 x 26 px in 3 with two bright dimples. Centres about x580 and 611 on each. Use 2.70 x 1.22 mm display outlines. Nominal right gap 0.37 and lower gap 0.28 mm are near reading uncertainty. No board mounting bore identified. Check dimples, clearances, continuity and selector links.

Recheck supersedes the Dec 23 visibility assessment. Gallery 2 at 800 px shows exposed black board corners flanking the socket at y644, grey wall to y651. Long arrow tips about y186 and 642 agree with the board top plane y183 to 644. No measurable extra length from shell. Width arrow spans bare board but only states 1.2 cm. Both seller sources give 23 mm length. Bare aspect predicts 11.63 mm in 2 and 11.38 in 3 vs text 11.5 and rounded diagram 12. Use 11.5. At 12 the minus centre in 3 would move 0.46 mm down. Reading allowances about 0.41 and 0.29 mm exclude lens, rounding and production error. Both photos share seller. No independent calibration. Stock 1 mm assumed in 4 mm assembly, square corners assumed. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 26 positions with socket and IC envelopes. No verified copper, drills, internal contacts or wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress/working.yaml)
