# HX710B pneumatic pressure sensor

Single HX710B pressure sensor module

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
| Pressure transducer · Six visible leads, upright port, code unknown | unmatched |
| ADC · AVIA HX710B, eight leads | unmatched |
| Resistors · R1 and R2, apparent 01A, verify | unmatched |
| Capacitors · C1 and C2, values unknown | unmatched |
| Header row · Four bare holes, loose straight and angled strips | unmatched |

## Scope

Single item. Gallery 1 shows AVIA HX710B, gallery 4 confirms pressure port and six sensor legs. Different from HX711 load cell module.

Rotate the seller front and rear views by half a turn to clear the fixing label lanes. Raw G6 and D1 readings above refer to the original orientation. The photo coordinates below use rotated full frames, x = width - 1 - original x and y = height - 1 - original y. Mirror the rear as usual. The narrow web is now on the right.

G6 two inner rims about 30 to 31 px across, approximately 1.2 mm. G1 also shows these openings. Keep as internal cuts C1 and C2, unrelated to the capacitor references. Function unknown. Estimated 0.15 mm left web is within image uncertainty. Verify before fit.

2

2

G6 202 px over three gaps gives 2.65 mm pitch, D1 about 2.64 mm. Model the observed row. A nominal 2.54 mm strip would differ by about 0.33 mm across the row. Check physical pitch and housing before selecting a footprint.

D1 width arrow 19 mm. D1 overall height 295 x 19 / 305 = 18.38 mm. G6 mirrored rear gives 467 x 19 / 483 = 18.37 mm. Use the higher-resolution rear estimate. The 18 mm annotation appears rounded across the ears despite its arrows ending at the straight shoulders, which measure only about 13.8 mm. Allow 2 px at each edge plus unknown seller tolerances.

Description 1 Product Size with port left. Provisional nominal envelope, 18 mm span ambiguous. Manual measurements without tolerance.

G6 body y 308 to 659 in a 250 to 717 extent. Tab crowns x 456, roots near x 380 and 532. Approximate each tab by one arc through its crown and omit small root fillets. Square outer corners and 1.6 mm thickness assumed. Bore diameter 2 mm per D1, G6 appears closer to 2.2 mm. Check webs on a sample.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Four locations only. Drill, copper and hose fit unverified. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_pressure_pneumatic_hx710b_red_pcb_aliexpress/working.yaml)
