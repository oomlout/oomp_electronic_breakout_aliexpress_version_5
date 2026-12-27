# TXS0108E eight-channel logic level shifter

1pcs option, blue MRC008A board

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
| Solder lands · Two rows of ten; UA to OE and UB to GND | unmatched |
| [Loose ten-pin header strips · Straight headers shown separately](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Candidate — unverified |
| Logic level converter IC · TXS0108E per seller | unmatched |
| Small passives | unmatched |

## Scope

Seller title identifies TXS0108E eight-channel converter; image shows blue board marked MRC008A with two rows of pads and loose headers.

{'estimate': 'Rotate front photo clockwise. Its outline corners approximately (577,211), (888,428), (756,614), (445,397) px; bore centres near (541,326) and (794,503). Affine interpolation against this outline gives long-axis offsets about 2.6 and 24.0 mm and short-axis centre about 7.9 mm. Contact rows estimated at x 1.3 and 14.5 mm, y 1.72 through 24.58 on assumed 2.54 mm pitch.', 'limits': 'Bore diameter 3.2 mm estimated; board thickness 1.6 mm and square corners assumed. Markers 1.2 mm diameter show contact locations, not measured copper or drills.', 'seller': 'Dimensioned gallery image labels 26.3 x 15.8 mm. Expanded text instead claims 21 x 15 mm; 21 mm is shorter than nine 2.54 mm intervals (22.86 mm) in the pictured ten-contact rows, so the dimensioned image is provisional.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Twenty contact markers are illustrations, not copper or drills; loose headers and passives omitted. Chip is a rough clearance box. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_logic_level_shifter_bidirectional_txs0108e_8_channel_blue_pcb_aliexpress/working.yaml)
