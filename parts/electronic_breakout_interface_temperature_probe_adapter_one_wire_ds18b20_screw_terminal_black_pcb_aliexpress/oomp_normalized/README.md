# DS18B20 probe terminal adapter

DS18B20 Adapter option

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
| [Three-position screw terminal · DAT VCC GND](https://oom.lt/electronic_connector_terminal_block_3_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p3_5_mm) (J1) | Candidate — unverified |
| [Three-pin header · DAT VCC GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J2) | Candidate — unverified |
| Passive components · Values and function unverified | unmatched |

## Scope

Seller selected DS18B20 Adapter option image shows a black adapter board with green three-way terminal, resistor and three-pin header; the sensor probe is a separate listing option.

{'estimate': 'Front image spans x 532..798 and y 157..389 px; hole centres about x 767 y 190 and 359. Reverse spans x 532..798 and y 421..660; mirrored terminal solder centres x 722 y 501,543,585 and header centres x 557 y 514,543,572. Separate scales give front holes x 20.7, y 2.9 and 17.7, reverse terminal x 6.7, y 6.8,10.4,13.9 and header x 21.2, y 7.9,10.4,12.8. Round and assume nominal 3.5 and 2.54 mm pitches; two independently photographed faces and image resampling may introduce errors.', 'limits': 'Hole diameter 3.2 mm is a visual estimate; square corners and 1.6 mm thickness are assumptions. Photo suggests rounded corners, omitted from rectangular PCB study. Connector heights, polarity continuity and actual centre coordinates require physical measurement.', 'seller': 'Gallery dimensioned image labels board 23.4 x 20.3 mm. The photo appears to dimension the bare outline; verify on sample.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Candidate connector footprints are pads-only; terminal and bent header represented by estimated clearance bodies. Passives and probe omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress/working.yaml)
