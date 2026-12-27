# DS3231 AT24C32 real-time clock module, blue PCB

Blue DS3231 Module option with coin-cell holder; distinct from Mini DS3231 Module.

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
| [Six-pin host header · 32K SQW SCL SDA VCC GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) (J1) | Candidate — unverified |
| Solder lands · SCL SDA VCC GND auxiliary row | unmatched |
| Coin-cell holder · Battery not included per listing | unmatched |
| RTC and memory · DS3231 and AT24C32 per seller | unmatched |
| Passives | unmatched |

## Scope

Selected DS3231 Module option shows blue rectangular board with coin-cell holder, three visible mounting holes, fitted six-pin header and four exposed end contacts; seller identifies DS3231 and AT24C32.

{'connections': 'Right fitted header top to bottom 32K SQW SCL SDA VCC GND, center x about 36.6, y=5.2 to 17.9 mm. Left exposed contacts SCL SDA VCC GND, estimated x=1.7, y=7.4 to 15.02 mm. Both pitch assumed 2.54 mm.', 'limits': 'Dimensions and placement need specimen measurement, including edge clearance, corner chamfers and holder size. Board thickness 1.6 mm and square corners are assumptions; chamfers are omitted.', 'photo': 'Straight-on gallery image spans x163–409, y205–351 pixels, with visible hole centers approximately (190,218), (361,218), (361,340), equivalent to [4.1,2.0], [30.6,2.0], [30.6,20.3] mm. Approximate hole diameter 2.1 mm. No fourth hole is visible at lower left.', 'seller': 'Seller description states 38 x 22 x 14 mm overall; outline taken as provisional 38 x 22 mm.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Header candidate uses pads only; bent tails and holder are estimated clearance solids. Auxiliary contacts are markers, not copper. Chamfers and small parts omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress/working.yaml)
