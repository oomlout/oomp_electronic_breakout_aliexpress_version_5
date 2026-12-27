# MCP2515 and TJA1050 CAN bus interface

1PCS MCP2515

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
| Host strip · Seven fitted vertical posts | unmatched |
| [Strip candidate · Seven vertical posts](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Candidate — unverified |
| Terminal · Blue two-way | unmatched |
| Bus pair · H L | unmatched |
| Link pair · Beside R2 | unmatched |
| Controller · MCP2515 | unmatched |
| Transceiver · TJA1050 | unmatched |
| Crystal · Check frequency | unmatched |
| Other devices · D1 and passives | unmatched |

## Scope

Blue MCP2515 and TJA1050 with crystal, screw terminal and two auxiliary pairs. HW-184 has seven host pins. No interchangeability claim.

Asymmetric via next to C5. Reflect X once. Allow 0.75 mm for two 3 pixel readings at about 0.12 mm per pixel. Residual 0.077 mm. Front bores [273,262] [560,273] [213,550] [561,567] agree within 0.29 mm. Rear bore rim widths x229 to 261 at y202, 453 to 483 at 184, 303 to 338 at 501 and 542 to 575 at 475 give 3.14 to 3.28 mm. Recheck edge clearances.

Use rear joint centres. Raised pins unreliable in oblique front views. Terminal spacing estimated 5.26 mm, check actual pitch. Two other joints [423,310] and [472,305] align with crystal near [330,371]. No external contacts there. Component bodies approximate. Allow room for terminal wires, screw access and vertical jumpers.

{'corners_mm': [[0, 0], [28, 0], [28, 40], [0, 40]], 'corners_px': [[249, 247], [589, 259], [596, 592], [174, 571]], 'error_px': 3, 'image': 'Gallery 6 front 800 square', 'via_mm': [20.225, 23.143], 'via_px': [485, 429]}

Assume 28 by 40 mm. Also reported on AliExpress item 1005003301996289 for a seven-position module with green terminal. HW-184 family comparison https://www.destecmex.com/shop/modulo-can-bus-spi-mcp2515-hw-184-aa204-2107 reports 40 by 28 by 11 mm. https://chip-center.ru/product/mcp2515-hw-184-adapter-can-shiny-tja1050-spi-interfeys/ gives 28.5 instead. Different products, no coordinates transferred. Check on selected board using span 15.32 vs 15.24 mm, side pair 2.49 and centre pair 2.57 vs 2.54 mm. Assume square corners and 1.6 mm thickness. Material and tolerances unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Approximate bodies. Posts omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress/working.yaml)
