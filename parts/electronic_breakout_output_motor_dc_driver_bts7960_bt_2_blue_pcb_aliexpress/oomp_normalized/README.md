# BTS7960 BT_2 motor driver module, blue PCB

Blue BT_2 module from the BTS7960 43A single-board option.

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
| Four-position power terminal · Rear legend M- M+ B+ B- | unmatched |
| Two-row four-column control housing · Offset eight-signal legend; physical assignments unknown | unmatched |
| Power driver packages · BTS7960 claimed by seller; markings unverified | unmatched |
| Rear heatsink · Black finned metal assembly | unmatched |
| Capacitor, logic and passives · Dimensions and markings unverified | unmatched |

## Scope

Selected BTS7960 43A option shows blue BT_2 PCB, two power devices, four-screw terminal and black heatsink.

Heatsink, board corners, bores, every contact centre, pitches, terminal construction and all electrical ratings must be checked physically; no claim of measured geometry.

Recovery uses component and rear views: approximate PCB 50 mm bounding square, clipped corners about 2 mm, mounting centres 4.5/45.5 mm across and 5.6/47.2 mm down, bore diameter about 3 mm. Rear view mirrored once. Control row about x31.1 to 39.0 mm, y45.5 and 48.3 mm; power contacts x23.5 to 38.4 mm, y5.2 mm. Pixel resolution and assembly overhang limit precision; all coordinates and features are illustrative estimates requiring a specimen.

Gallery dimension claim 5 cm by 5 cm; assumed bare PCB bounding box. Thickness 1.6 mm assumed.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. All twelve contacts are drawing-only. Power terminal, control housing, components and heatsink omitted; no thermal envelope. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_motor_dc_driver_bts7960_bt_2_blue_pcb_aliexpress/working.yaml)
