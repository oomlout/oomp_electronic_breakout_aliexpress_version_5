# PCF8574 I2C character LCD backpack

1PCS 1602 and 2004 LCD backpack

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
| LCD strip · Sixteen pins underneath | unmatched |
| Host strip · J1 bent | unmatched |
| Link and shunt · LED | unmatched |
| [LCD candidate · Check length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Candidate — unverified |
| [Host candidate · Check bend](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_4_pin) | Candidate — unverified |
| [Link candidate · Check pitch](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_2_pin) | Candidate — unverified |
| Expander · PCF8574T | unmatched |
| Trimmer · P103 | unmatched |
| Transistor · 8050 nearby | unmatched |
| Passives and LED · 102 / 472 / POWER | unmatched |
| Address links · A2 A1 A0 | unmatched |

## Scope

Seller title identifies PCF8574 LCD adapter and pictures the black backpack layout.

{'A0': [[11.55, 2.07], [11.57, 3.49]], 'A1': [[9.11, 1.94], [8.97, 3.54]], 'A2': [[6.64, 2.02], [6.63, 3.56]], 'basis': 'Panel 1 open-looking configuration pairs, estimated pad centres in mm. Confirm fitted state and address logic.'}

Rear trim triangle under blue adjuster. Keep screwdriver access clear. Reserve space below for display pins, left for host socket and right for fitted shunt. Check standoff and shunt removal travel.

Panel 4 LCD gaps about 2.47 to 2.64, cross spread 0.23 mm. Show 2.592 mm average on a straight line at Y 17.52. Panel 1 end positions differ by up to 0.44 mm. J1 follows the printed host reference. J2 and J3 are local names. Power and display nets unknown. L1 at host end is local numbering only.

Panel 3 uses three visible corners and via near T1 in panel 4. Allow 4 px on rear and 5 on front, 0.8 mm combined for shared holes. Check two vias next to display, one near POWER and one near MH. Held-out differences 0.05 to 0.29 mm. Host and link spans 7.92 and 2.66 versus nominal 7.62 and 2.54 mm. Link just beyond control polygon but between the two end-edge segments. Reading estimates 2.60 front and 3.60 rear include accumulated residuals, larger than the margins and some gaps. Do not drill or assume a standard grid. Verify with calipers and continuity.

Correction to previous attempt. Panel 4 arrows 42 mm (1.65 in) parallel to LCD row and 19 mm (0.75 in) across the ends. Offset arrows follow the board edges, excluding the host and shunt. Estimate a rectangular laminate with square corners. Front readings allow 5 px at obscured solder bases and edges, roughly 0.4 mm per end plus 0.2 mm for rounding over a long span. Limit 1.0 mm. Panels 1 and 4 each give 38.88 against 38.10 mm for fifteen nominal intervals. Both exceed nominal by 2 percent. Keep the seller outline and pictured spacings as estimates. A nominal display connector cannot establish the exact scale. Assume 1.6 mm laminate. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Drawing positions and estimated envelopes only. No copper, contact drills or wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_display_adapter_i2c_pcf8574_lcd_backpack_black_pcb_aliexpress/working.yaml)
