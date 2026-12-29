# HLK-LD2410C V1.1 presence radar

Blue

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
| Rear header · Five straight posts | unmatched |
| Rear service lands · VIN and GND apparent | unmatched |
| Patch antennas · Front pair | unmatched |
| Front IC · Code obscured | unmatched |
| Rear IC · Code obscured | unmatched |
| Regulator candidate · Rear three-lead | unmatched |
| Metal packages · Rear, functions unknown | unmatched |
| Optical candidates · Opposite lower corners | unmatched |
| SMD passives · Values unreadable | unmatched |

## Scope

Blue option, galleries 1-2 show two patches. Galleries 3-5 identify HLK-LD2410C V1.1 with a fitted straight header and four round rear contacts. Distinct from RCWL-0516.

Local electronic_connector_header_2_54_mm_pitch_through_hole_5_pin is straight with symbol, STEP and pad 1 square, pitch 2.54, drill 1.00 and width 1.70. Manual 0.9 mm holes on earlier version disagree. Pin length and underside copper unknown. Reject long and right-angle alternatives. Model fitted body and posts as illustration only. Rear lands are flush. No strip or copper transfer.

G2 solder bases, not tops. Span 10.341 vs 10.16. Mean 2.585 mm. Use 2.54 pitch about projected centre contact at 11.22, 1.46. Reading allowance 0.83 mm.

G3 insufficient left edge coverage under regulator, excluded from fit. G5 lower right and opposite upper left limits of header footprint at board surface approximately (539,458) and (326,534). Use diagonal midpoint (432.5,496) as estimated central joint registration against projected G2 OUT reflected once. Residual 0.251 mm, subject to silk and perspective bias. Checks orientation only. VIN through GND 7.654 mm. G5 mean 2.551, use 2.55 with X 0.95. Reading allowance 1.17 mm. All four 0.95 mm edge offsets are within reading uncertainty. Check before layout. Front and rear rows are distinct with no common contact IDs. No separate mounting holes apparent.

Seller says minimum 16 x 22 mm without edge arrows. Header edge appears longer. Verify bare outline before assigning axes. No tolerance established.

Seller nominal minimum with Hi-Link Fig 5 edge assignments. G2 and G5 fit distinct edge frames. Allow 3 pixels for solder glare, compression and rim blur and 0.55 mm for span or centre residual on a 16 mm high tilted board. Rounded corners about 1.5 mm from G2 tangent runs near 30 px. Thickness 1.2 illustrative. Material PCB and metal, stack and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Nine markers only. Antennas and posts illustrative. No copper or drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_motion_microwave_radar_hlk_ld2410c_v1_1_blue_pcb_aliexpress/working.yaml)
