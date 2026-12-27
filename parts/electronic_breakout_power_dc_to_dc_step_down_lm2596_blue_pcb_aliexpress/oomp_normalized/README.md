# LM2596 adjustable step-down converter

1PCS LM2596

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
| Solder lands · Four power and seven rear positions | unmatched |
| Regulator · Apparent LM2596S | unmatched |
| Inductor · 470 | unmatched |
| Input capacitor · 100 50V | unmatched |
| Output capacitor · 220 35V | unmatched |
| Trimmer · Blue with brass screw | unmatched |
| Diode · Dark body by lower edge | unmatched |
| Indicator · By OUT positive | unmatched |
| Passives · Includes 102 by LED | unmatched |

## Scope

Selected LM2596 option is described as an adjustable buck module and photographed as a blue PCB with a trimmer and input/output contacts.

Mirror rear X only. Held-out H1 residual 0.071 mm. Front H2 [541,564] maps to [37.13,18.93], 0.53 mm from reverse. Front input minus [167,413], output plus [679,431] and minus [591,593] give [1.43,19.56], [41.85,1.52], [42.18,19.64], within 0.36 mm of rear. Input plus obscured on front in 3 but named in 5. Use all rear centres. Both views use the same scale. Reproduce with kicad_agents.photo_measure and --via-reflection x.

Approximate centres from solder bases. Capacitors over rear pairs, trimmer over three rear joints, IC and inductor near front printed boxes. Inductor frame from about [371,506] to [499,566] on lower edge and [560,460] at right in gallery 3. Check component heights, underside solder, brass screw access and thermal clearance.

Four light corner patches about 30 px wide or 3 mm. Centres measured on bright openings. Illustrate with inset 2.6 mm squares, actual edge gaps unresolved. Rear open pairs by cans about 15 px across and three filled joints about 17 px. Use 1.5 and 1.6 mm discs. Trimmer joints span 5.09 mm. Keep nets and drills unknown. Tiny regular via arrays excluded. No connector pitch assumed.

{'corners_mm': [[0, 0], [43.3, 0], [43.3, 21.2], [0, 21.2]], 'corners_px': [[252, 239], [702, 424], [595, 612], [144, 421]], 'error_px': 4, 'image': 'Gallery 3 at 800 square. Use input-side bore for registration.', 'via_mm': [6.49, 2.2], 'via_px': [307, 285]}

Rear near-plane widths 35 and 36 px give 3.30 and 3.32 mm. Front at y285 x288 to 326 and y564 x522 to 561 give 3.33 and 3.32 mm. Estimated upper and lower webs 0.57 and 0.85 mm within uncertainty. Verify both and screw head clearance by capacitors.

Gallery 3 arrows run parallel to the two outside laminate edges below and at right. The light grey corner lands end at board edges. Exclude laminate thickness. Four pixels on front and three on rear. Allow 0.55 mm for registration, about one diagonal reading in the less clear front view. Rear reading uncertainty about 1.03 mm excludes seller tolerance and lens errors. Stack assumed 1.6 mm, square corners. Material and actual tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Estimated bodies with eleven markers. No copper, contact drills or routing. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress/working.yaml)
