# MB102 HW-131 breadboard power supply, black PCB

MB102 breadboard power supply, black PCB marked HW-131; single listing with no variant selector shown.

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
| Rail pairs · Rear posts with front solder joints | unmatched |
| Selector strips · Four posts each with yellow shunt | unmatched |
| Auxiliary header · Two columns of four posts | unmatched |
| USB-A socket · Four tails and two tabs | unmatched |
| Barrel jack · DC-in with three terminals | unmatched |
| Solder lands · USB tails and jack locations only | unmatched |
| Push switch · Six joints apparent | unmatched |
| Regulators · Seller describes 1117-5.0V and 1117-3.3V | unmatched |
| Indicator · Green LED | unmatched |
| Capacitor · Upright can | unmatched |
| Small passives · Values unknown | unmatched |
| [Selector pitch candidate · Assumed 2.54 mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |

## Scope

Exact listing calls the module MB102; seller images show black board marked HW-131 and a breadboard rail fit.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Rear joints determine J5-J8 at an assumed 2.54 mm pitch. The two auxiliary columns are approximately 2.7 mm apart. Physical labels 5V OFF 3.3 span each four-pin selector. The two middle posts are separate positions. Do not infer the link wiring. J9 is the pair of USB tabs. The nonuniform USB tails and jack terminals use individual contacts. The three USB intervals between adjacent positions are not assumed equal. Both ports face out across the top. Gallery 3 suggests about 14 by 15 mm for USB and 10 by 15 mm for the jack in plan. Heights, setbacks, cutouts, protrusion past the laminate and plug clearances need measurement. No actual copper, drill or slot sizes inferred from solder.

Gallery 3 bare face about 536 by 320 px. The 55 by 35 mm claim has a different aspect and exceeds the conditional dimensions by 3.1 and 4.2 mm. The vertical arrow starts above the laminate. Keep 55 by 35 by 20 mm as a disputed assembly claim. Do not use it for the PCB, height clearance or connector overhang.

Gallery 5 reflected horizontally with jack and USB at the top. Gallery 3 is face-on with the same top. Register by bare bounds, checking both step shoulders, outer turns and the midpoint of the USB shield joint pair. Use the front solder centres for downward rail pins, never the tips above the plastic in the rear view. J1-J4 are shown on the rear. Their apparent spans of 28 to 29 px correspond to about 2.7 to 2.8 mm. Use centred pairs at the candidate 2.54 mm pitch with physical spacing unconfirmed.

Rear edge x214 to 738 and y320 to 631. The bottom recess reaches y601 from x308 to 642. Lower feet run from x227 to 278 and x673 to 722. Outer corners turn at y614. Approximate straight diagonals and ignore tiny edge radii. No mounting bores seen. Assume 1.6 mm for display. Tolerances and substrate unknown.

Five shared checks agree within 0.31 mm. Reading bounds about 5.03 by 3.25 mm rear and 5.92 by 4.13 mm front from a 3 px allowance and short reference. Pitch and lens errors additional. The uncertainty reaches past edges for rail pairs J1-J4, outer selector joints J5.1-2 and J6.3-4, and jack J15. Check all edge margins, especially the lower feet, on a sample. This drawing cannot establish fit.

With initial rear left edge at 215 px the front USB flanks at [437,240] and [583,240] disagree with the rear tab centres by 0.416 and 0.730 mm. The latter exceeds the 0.7 mm alignment check. The shell hides the inside of each joint and the separation appears too wide. Use only the exposed rear joint centres to locate J9. Compare the front midpoint at [510,240] with [341.5,430] on the rear as an axis check. The midpoint cannot establish tab spacing. Use x214 for the leftmost rear edge at the outer turn.

Provisional. Gallery 5 auxiliary column J7 spans 77 px over three assumed 2.54 mm intervals, giving 7.62/77 mm per pixel. Rear bare bounds 524 by 311 px imply 51.86 by 30.78 mm. Use 51.9 by 30.8 mm. The second column and the two four-post selectors span about 77, 80 and 78 px. These support regularity only. Check actual pitch, thickness and full outline before use.

The six switch joints, LED and capacitor are internal component connections. No connectivity implied. Confirm wiring including rail plus/minus, auxiliary voltages, barrel polarity and USB power path on this board before use.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 33 contact markers only. All bodies, copper, drills and internal circuit omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress/working.yaml)
