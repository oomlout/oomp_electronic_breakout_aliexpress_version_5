# MCP23017 16-line I2C I/O expansion board

MCP23017 option, blue PCB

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
| Solder lands · Two ten-way port rows and six exposed positions | unmatched |
| PH2.0 socket · White six-way cable socket | unmatched |
| Expander · MCP23017 per seller, package unconfirmed | unmatched |
| Address links · A2 A1 A0 | unmatched |
| Passives · Markings unresolved | unmatched |
| Loose cable · Multicolour | unmatched |

## Scope

Seller title identifies MCP23017 and 16 I/O lines; reverse photo is marked MCP23017 IO Expansion Board.

{'address_links': {'A0': [5.1, 15], 'A1': [5.1, 11.4], 'A2': [5.1, 7.8], 'basis': 'Drawing estimates of bridge pair centres, mm. No claim of electrical state.'}, 'corner_radius_mm': 1, 'estimate': 'Dimensions panel x175..672 and y262..563. Bore centres (201,288) and (201,537), headers centred about Y11.5. J3 at X1.35 and J4 at X30.6 estimated from drawing, both centred vertically. Allow about 0.2 mm for picking centres. PH2.0 pitch agrees with visible spacing.', 'initial': 'Expanded seller specification and drawing state 38 x 23 mm, 2.0 mm mounting-hole size and 2.54 mm row pitch. Verify whether extent includes cable socket or mounting outline; photo shows connector protrusion.', 'limits': 'Check socket overhang, mating order, link states, rail continuity, drill sizes and all estimates on a specimen. Material, stack and tolerances unknown.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 32 drawing-only centres. Copper, drills, socket body and links omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/working.yaml)
