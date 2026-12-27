# MAX485 TTL to RS485 module

Single blue MAX485 module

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
| [Four-position header rows · RO RE DE DI; VCC B A GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1, J2) | Candidate — unverified |
| [Two-position screw terminal · Green two screw; seller claims 5.08 mm pitch](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm) (J3) | Candidate — unverified |
| Transceiver IC · MAX485 per seller | unmatched |
| Chip resistors, capacitor and indicator · Several small parts visible | unmatched |

## Scope

Seller gallery shows a blue narrow PCB with an eight-pin device, two-position green screw terminal and header pads; title identifies MAX485.

{'estimate': 'Seller description diagram shows board x 147..733 and y 172..360 pixels, with RO/RE/DE/DI centres x168 y214,248,282,315 and VCC/B/A/GND centres x711 at the same y. Two terminal contacts x612 y233 and 300. Separate axis scales 44/586 and 14/188 mm/px give row x about 1.6 and 42.4, first y about 3.1 and terminal x about 34.9, first y about 4.5. Header pitch assumed 2.54 mm. Seller claims 5.08 mm terminal pitch; 5 mm footprint is a provisional close candidate, not a measurement.', 'limits': 'Diagram proportions, all centre coordinates, assumed board outline and thickness, terminal pitch and footprint, wire entry and height require checking on a physical sample.', 'note': 'Seller gallery labels outline 44 x 14 mm; assume it is the bare PCB. Thickness 1.6 mm and square corners assumed. No mounting bores visible.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Candidate connector footprints are pads-only; estimated terminal housing is clearance only. IC, passives and copper tracks omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_rs485_transceiver_max485_blue_pcb_aliexpress/working.yaml)
