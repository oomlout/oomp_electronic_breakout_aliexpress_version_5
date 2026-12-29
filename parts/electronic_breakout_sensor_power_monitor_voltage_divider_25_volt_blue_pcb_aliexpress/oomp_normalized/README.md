# Voltage Sensor 0-25 V divider

1PCS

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
| Screw terminal · GND VCC | unmatched |
| Vertical header · S + - | unmatched |
| Upper resistor · 3002 | unmatched |
| Lower resistor · 7501 | unmatched |

## Scope

1PCS in gallery 7. Gallery 5 reads Voltage Sensor and VCC<25V, with a large central hole surrounded by eight smaller features. Rear gallery 6 reads MH-Electron.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

G6 H1 at 785,805 projects 14.01,6.48. White opening at RGB channels above 227 gives 115 × 102 px, 3.36 × 2.98. D3 114 × 111 px conditional about 3.0 mm. Assume 3.1. Peripheral openings 33–34 × 31–33 in G6. Use 0.95 cutouts, not extra fixes. D6 and G6 show six, D3 eight. Omit disputed left and right pair. G7 cannot establish these. Thin webs and finish unconfirmed. Avoid assuming insulation, plating or hardware clearance.

D3 reads 3002 above and 7501 below. Nominal 30 kΩ and 7.5 kΩ. If lower resistor to ground and no load, 0.2. No circuit confirmation. VCC<25V on board, conflicting description, not a rated input. Confirm polarity and divider output range. G6 solder bases. G5 screws and post tops are above the measuring plane.

None

G6 1600 square. Header 174 px for 2 intervals. 27.035 × 13.196 conditional on 2.54. Terminal repeat 5.168 mm under same scale, within image uncertainty for 5.00 or 5.08. Candidate centred within 0.09 each. Front D3 PCB x280–1300 y536–1035 gives aspect 2.044 vs G6 2.049. Square corners. Thickness 1.6 illustrative, no material or tolerance specified.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Five position markers only. No connector copper or drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_power_monitor_voltage_divider_25_volt_blue_pcb_aliexpress/working.yaml)
