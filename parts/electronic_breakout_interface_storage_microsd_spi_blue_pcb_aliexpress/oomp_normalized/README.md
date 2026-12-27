# microSD SPI reader with level conversion

TF Card option, blue rectangular microSD reader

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
| [Six-pin header · CS SCK MOSI MISO VCC GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) (J1) | Candidate — unverified |
| microSD socket · metal card slot | unmatched |
| Logic package · illegible; seller claims level conversion | unmatched |
| Three-lead tabbed package · illegible; seller claims regulator | unmatched |
| Chip resistors and capacitors · values unverified | unmatched |

## Scope

Selected TF Card image shows the 42 x 24.2 mm blue microSD reader with six-pin header, socket, two IC packages and four corner holes.

Expanded seller description shows an approximately face-on rotated component-side board, roughly 207 px across the header edge and 360 px along the side. Four holes appear near the corners. Their rough offsets are about 2 mm on each axis, giving an approximate symmetric 20.2 by 38 mm centre grid. Six visible pins span five assumed 2.54 mm pitches; centre the row at X 12.1 mm with Y about 2.6 mm. Perspective, housing occlusion and image resolution limit these estimates.

1.6 mm thickness and square corners assumed; the visible small notch on the card edge is omitted from the rectangular outline. Hole positions, pitch, exact copper geometry, socket dimensions and insertion clearance require physical measurement.

Selected TF Card option and gallery 2/6 show 24.2 mm across the header and 42 mm perpendicular. Seller text claims four 2.2 mm mounting holes. These are unverified seller claims.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Socket and devices are estimated clearance envelopes; edge notch, slot opening and card insertion path omitted. Check mounting and electrical limits on a sample. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

For catalogue connectors the symbol and footprint come from OOMP Electronics and referenced 3D models come from the KiCad library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress/working.yaml)
