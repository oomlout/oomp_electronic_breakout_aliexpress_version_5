# RC522 SPI RFID reader module

RC522 standard blue reader board; not MINI RC522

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
| [Eight-position header footprint · SDA square pad](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) (J1) | Candidate — unverified |
| Reader controller · unreadable; seller says MFRC522 | unmatched |
| Metal resonator · OSC silkscreen; value unverified | unmatched |
| Chip passives · multiple R and C references; values unverified | unmatched |
| PCB loop antenna · RFID-RC522 | unmatched |

## Scope

Selected RC522 option shows a blue rectangular RFID-RC522 board marked HW-126, an eight-position header row and PCB antenna, alongside a card and key fob.

{'estimate': 'Gallery 2 near-normal component face: PCB spans approximately x=95..249 and y=165..401 pixels. Applying seller 40/154 and 60/236 mm per pixel separately, estimated hole centres at (107,227), (237,227), (122,373), (223,373) correspond to roughly (3.1,15.8), (36.9,15.8), (7.0,52.9), (33.2,52.9) mm from upper left. Bores about 12 pixels suggest approximately 3 mm; all estimates are low confidence. Header spans roughly 68 pixels between outer pad centres, consistent with assumed 7 x 2.54 mm.', 'limits': 'Seller gives module size, not a dimensioned bare PCB drawing; thickness 1.6 mm and square corners are study assumptions. Photo estimates are not measured, and backside is not shown.', 'note': 'Seller description claims 40 x 60 mm for standard RC522. Width is assigned parallel to the short header edge and height along the long board edge based on the selected image; verify on the actual PCB.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Photographic estimate of bare board and component envelopes, not a mechanical measurement. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/working.yaml)
