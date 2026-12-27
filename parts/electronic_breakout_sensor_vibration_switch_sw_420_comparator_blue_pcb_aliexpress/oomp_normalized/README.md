# SW-420 vibration switch module

Normally closed SW-420 blue PCB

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
| Bent header · DO ground VCC | unmatched |
| [Header candidate · Pitch comparison](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Header alternative · Length unknown](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Solder lands · Between switch leads | unmatched |
| Switch · SW-420 per listing | unmatched |
| Comparator · LM393 per schematic | unmatched |
| Trimmer · 3362 and seller schematic 10k | unmatched |
| LEDs · Signal and power | unmatched |
| Resistors · Two 102 and two 103 | unmatched |
| Capacitors · 104 per schematic | unmatched |

## Scope

Seller title identifies normally closed SW-420 vibration module; photo shows blue PCB with cylindrical vibration switch, trimmer and three-pin header.

Two extra round lands between the switch ends. Gallery 5 at [195,403] and [213,428] appear unfilled, gallery 4 may have solder at one or both. Mark as possible alternate switch seats, distinct from the outer fitted switch leads. Unknown net and drill. No external connections inferred from schematic.

Allow 3 px for solder centres and edges, about 0.25 mm per pick. Check outer joints within 0.55 mm of the 5.08 candidate, or H1 within 0.65 mm including the front reading. Rear gallery 4 and 5 spans 5.37 and 5.42 mm. Both are long against the candidate. At 13.45 height they would become 5.16 and 5.21. Panel 1 projects post centres y103 to 188 at about 5.15 mm by horizontal scale. Keep 2.70 mm nominal image spacing for markers only. Never use as a drill grid. Rear switch joints S1 and S2 and trimmer triangle P1 to P3 agree between views within about 0.25 mm. Masked vias excluded.

Description 1 centre [260,140] and white inner x231 to 288 at y140, about 3.45 mm. Do not measure the grey wall. Front at 7.2 right and 6.8 down agrees with both rear estimates near [7.3,6.75]. Estimated opening, confirm function and screw head clearance to both LED packages, leads and traces.

Description 1 horizontal dimension from x139 to 670 excludes pins. Vertical y26 to 254 reaches just above the laminate, potentially including the sensor lead. Blue extents x141 to 669 and y32 to 254 give 13.45 mm at 32 mm length. Keep seller nominal 14 with about 0.6 mm height uncertainty. Rear aspect ratios about 2.36 also suggest nearer 13.5. Corners treated as square. Stock 1.6 assumed, material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Five markers and major bodies. No wiring, contact drills, bends or passives. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_vibration_switch_sw_420_comparator_blue_pcb_aliexpress/working.yaml)
