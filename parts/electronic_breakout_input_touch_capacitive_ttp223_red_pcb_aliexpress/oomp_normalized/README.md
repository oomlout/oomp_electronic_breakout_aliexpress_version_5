# TTP223 capacitive touch button module

One red HW-763 module from the selected 10pcs pack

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
| [Three-hole connection row · GND I/O VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Candidate — unverified |
| Solder lands · Three connection holes, A and B bridges and two unlabelled edge areas | unmatched |
| Touch controller · 223 | unmatched |
| Indicator and chip passives · resistor marked 121 and other values unverified | unmatched |
| Capacitive touch electrode · TOUCH on reverse | unmatched |

## Scope

Seller gallery shows red HW-763 boards with a circular TOUCH electrode, three connection holes and A/B pads; listing identifies TTP223.

{'contact_review': 'The candidate header has 1.7 mm copper and 1 mm drills; its assumed footprint at estimated 1.15 mm inset failed three 0.30 mm edge clearances against a 0.50 mm rule. The photo shows connection holes but does not establish copper or drill sizes. Preserve their centres as illustrative locations, not copper or drill geometry.', 'estimate': 'Gallery 5 near-normal image rotated clockwise: apparent board x=128..470 and y=180..379 pixels, header centres x=442 and y=325,280,235. Separate scaling by 14/342 and 11/199 gives header centres approximately [2.99,12.85], [5.47,12.85], [7.96,12.85]. Model 2.54 mm candidate pitch centred on 5.5 mm. Two unlabelled edge solder areas are estimated at [1.3,2.1] and [1.3,4.1]. A/B bridge positions estimated from the same image. These estimates are not measurements.', 'limits': 'Square corners, contact extents and component heights are assumed. The photos do not establish copper dimensions, drill sizes, internal traces or edge clearances.', 'note': 'Gallery 3 claims 11 mm across three-hole edge, 14 mm perpendicular and 1 mm thick. Verify whether outline includes panel breakaway.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Simplified controller envelope and nine contact markers; electrode, traces and small parts omitted. No copper or drills are modelled. Confirm geometry before fabrication. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_input_touch_capacitive_ttp223_red_pcb_aliexpress/working.yaml)
