# RX470C-V01 433 MHz ASK receiver, green PCB

Green RX470C-V01 receiver PCB from selected 1 set option; transmitter is a separate board.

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
| Fitted four-pin host header · VCC DATA DATA GND per rear view; actual copper and drill geometry unknown | unmatched |
| [Alternative candidate for fitted host header · Candidate for fitted header above; copper and drill geometry unverified](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| Solder lands · ANT and GND per numbered seller image | unmatched |
| Receiver IC · Not legible | unmatched |
| Crystal and chip passives · Metal can and small devices | unmatched |
| Antenna spring · Loose spring; exact assignment unverified | unmatched |

## Scope

Seller gallery shows the long green receiver board with RX470C-V01 marking, four header pins and antenna pads.

{'estimate': 'Gallery 4 front photo spans approximately x224..480 and y190..267 pixels. Separate axis scales 30/256 and 9.5/77 mm per pixel give antenna contact centres about [1.1,8.3] and [2.9,8.3], host first centre about [21.3,8.3]. Use candidate header 2.54 mm pitch; front photo positions approach the right and lower board edges. Contact extents are illustrative only.', 'limits': 'Measure bare outline, host pad centres, copper and drills, antenna contacts and crystal height on selected receiver; antenna spring and mating path are omitted.', 'note': 'Gallery 3 claims receiver outline 30 x 9.5 mm; treat as provisional PCB size. Thickness 1.6 mm and square corners assumed. No mounting holes evident.', 'recovery_estimate': 'From gallery 4 component image, approximately 67 pixels spans three host intervals on a roughly 258-pixel, seller-stated 30 mm board; pitch estimate 67/258*30/3 = 2.60 mm, subject to low-resolution image and board-edge uncertainty. Do not treat as measured pitch.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Fitted host header and two antenna contacts represented as six drawing-only positions. Crystal and IC are approximate clearance boxes; loose antenna, solder and small passives omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_wireless_rf_receiver_ask_433mhz_rx470c_v01_green_pcb_aliexpress/working.yaml)
