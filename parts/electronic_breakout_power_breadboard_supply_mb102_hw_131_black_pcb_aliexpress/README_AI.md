<!-- oomp:readme:start -->
# MB102 HW-131 breadboard power supply, black PCB · AI notes

Part ID `electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/42aaf9](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress) · BIP39 **dress fit goat scorpion** · MD5-6 `42AAF9`

[Exact item](https://www.aliexpress.com/item/1005007792148930.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 51.9 × 30.8 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/power/breadboard_supply/mb102/hw_131/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress`.

## Evidence and checks

Exact listing calls the module MB102; seller images show black board marked HW-131 and a breadboard rail fit.

**Scale** · Provisional. Gallery 5 auxiliary column J7 spans 77 px over three assumed 2.54 mm intervals, giving 7.62/77 mm per pixel. Rear bare bounds 524 by 311 px imply 51.86 by 30.78 mm. Use 51.9 by 30.8 mm. The second column and the two four-post selectors span about 77, 80 and 78 px. These support regularity only. Check actual pitch, thickness and full outline before use.

**Discrepancy** · Gallery 3 bare face about 536 by 320 px. The 55 by 35 mm claim has a different aspect and exceeds the conditional dimensions by 3.1 and 4.2 mm. The vertical arrow starts above the laminate. Keep 55 by 35 by 20 mm as a disputed assembly claim. Do not use it for the PCB, height clearance or connector overhang.

**Profile** · Rear edge x214 to 738 and y320 to 631. The bottom recess reaches y601 from x308 to 642. Lower feet run from x227 to 278 and x673 to 722. Outer corners turn at y614. Approximate straight diagonals and ignore tiny edge radii. No mounting bores seen. Assume 1.6 mm for display. Tolerances and substrate unknown.

**Frame** · Gallery 5 reflected horizontally with jack and USB at the top. Gallery 3 is face-on with the same top. Register by bare bounds, checking both step shoulders, outer turns and the midpoint of the USB shield joint pair. Use the front solder centres for downward rail pins, never the tips above the plastic in the rear view. J1-J4 are shown on the rear. Their apparent spans of 28 to 29 px correspond to about 2.7 to 2.8 mm. Use centred pairs at the candidate 2.54 mm pitch with physical spacing unconfirmed.

**Reading limits** · Five shared checks agree within 0.31 mm. Reading bounds about 5.03 by 3.25 mm rear and 5.92 by 4.13 mm front from a 3 px allowance and short reference. Pitch and lens errors additional. The uncertainty reaches past edges for rail pairs J1-J4, outer selector joints J5.1-2 and J6.3-4, and jack J15. Check all edge margins, especially the lower feet, on a sample. This drawing cannot establish fit.

**Rejected registration** · With initial rear left edge at 215 px the front USB flanks at &#91;437,240&#93; and &#91;583,240&#93; disagree with the rear tab centres by 0.416 and 0.730 mm. The latter exceeds the 0.7 mm alignment check. The shell hides the inside of each joint and the separation appears too wide. Use only the exposed rear joint centres to locate J9. Compare the front midpoint at &#91;510,240&#93; with &#91;341.5,430&#93; on the rear as an axis check. The midpoint cannot establish tab spacing. Use x214 for the leftmost rear edge at the outer turn.

**Connectors** · Rear joints determine J5-J8 at an assumed 2.54 mm pitch. The two auxiliary columns are approximately 2.7 mm apart. Physical labels 5V OFF 3.3 span each four-pin selector. The two middle posts are separate positions. Do not infer the link wiring. J9 is the pair of USB tabs. The nonuniform USB tails and jack terminals use individual contacts. The three USB intervals between adjacent positions are not assumed equal. Both ports face out across the top. Gallery 3 suggests about 14 by 15 mm for USB and 10 by 15 mm for the jack in plan. Heights, setbacks, cutouts, protrusion past the laminate and plug clearances need measurement. No actual copper, drill or slot sizes inferred from solder.

**Scope** · The six switch joints, LED and capacitor are internal component connections. No connectivity implied. Confirm wiring including rail plus/minus, auxiliary voltages, barrel polarity and USB power path on this board before use.

Component face. Top left origin. All XY in mm, positive right and down.

### Connector study · 2026-12-27 · Single item, no selector

- Rechecked exact AOKIN item and all six distinct gallery photos. The enlarged front and rear resolve 33 external locations.
- DC-in at left, HW-131 at right, 5V OFF 3.3 above each selector. Lower rail pairs show + then - on both sides.
- The 950 px rear resolves both selector strips and port terminals. Earlier low-resolution limitations are retained below.
- Gallery 1 and 2 show black HW-131 with barrel socket, USB-A socket, switch, capacitor and jumper posts; gallery 3 marks 55 x 35 x 20 mm overall and shows a stepped board edge.
- Gallery 4 and 5 show the underside with four separate two-pin breadboard contact groups. The angled face and low-resolution reverse do not reliably establish each pin centre or polarity; selector shunts also obscure posts. Gallery 6 shows board fitted to a breadboard.
- Seller describes independent 5 V / OFF / 3.3 V selection and 1117 regulators. The listing-linked one-page PDF is a generic safety notice and does not give geometry or pin wiring.

Measure bare stepped outline, rear rail pin centres and polarities, selector contacts, barrel-jack pins and dimensions, USB direction and electrical limits.

### Physical checks

- Measure PCB outline and rail-pin centre spacing and polarity against the actual breadboard.
- Confirm barrel connector size and polarity, power-path behaviour, voltage and current limits.
- Verify component and pin clearances and the seller dimension claims on the exact HW-131 board.

Physical positions only. Read left to right or down a column. Component face. DC jack at top left, USB at top right. Rear rail pairs, selectors, auxiliary posts, USB shell tabs, USB tails and DC terminals. J1 to J4 rear viewed through board. Remaining markers on front. Jack side is left.

Top view with DC jack upper left, USB upper right and stepped feet down. Local OOMP straight 1x4 and 1x2 headers have credible counts and pitch. Exact product, row spacing, tail length and drills unresolved. The pictured auxiliary block has two columns. Neither generic single row identifies it. No confirmed USB-A or barrel footprint. All locations are drawing markers only. Verify every terminal, switch function, controller markings, output limits and short protection.

### Seller gallery

- Images show black PCB, barrel socket, USB-A socket, push switch, LED, independent rail jumpers and downward rail pins.
- Seller diagram labels overall dimensions 55 by 35 mm and height 20 mm; claims require confirmation.
- Seller describes independent 5 V, off and 3.3 V selection for each rail.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
