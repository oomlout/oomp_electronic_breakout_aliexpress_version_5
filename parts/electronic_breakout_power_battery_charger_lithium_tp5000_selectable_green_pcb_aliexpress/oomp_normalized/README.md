# TP5000 selectable chemistry charger

Onesize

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
| Input lands · IN + and - | unmatched |
| Cell lands · BAT + and - | unmatched |
| Indicator · Three loose leads, LED1 | unmatched |
| Selector · Pair of open square pads | unmatched |
| Charger · TP5000 1914 | unmatched |
| Inductor · 4R7 | unmatched |
| Diode · SS34 | unmatched |
| Sense resistor · R3 R050 | unmatched |
| Resistors · R1 122, R2 0 | unmatched |
| Capacitors · C1 to C4 | unmatched |
| Heatsink · D11 only, inclusion unclear | unmatched |

## Scope

Onesize selected. Gallery 7 U1 reads TP5000 1914. Gallery 1 identifies selector beside LED1, matching the unbridged pair on gallery 7. Differs from N071 TP5100 with 220 and two R100 parts.

Expanded description size 26 x 19 x 6 mm with stated manual error 0 to 2 mm. Plan view oriented as gallery 1. Height describes the product. Estimate rectangle from G6. D11 reverse projected separately, reflected X. Square LED joint held out, agrees within 0.1 mm. LED outer span 5.16 vs 5.28 mm. Foreshortening differs. Raw G7 aspect about 1.45 vs nominal 1.37. Retain seller error and verify. Rough outer power rings 2.3 mm and openings 1.5 mm. Assume square corners and 1.6 mm laminate.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Drawing only. Verify footprint, drills and clearance on a sample. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_battery_charger_lithium_tp5000_selectable_green_pcb_aliexpress/working.yaml)
