# NEO-6M GPS receiver carrier with ceramic antenna

GY-NEO6MV2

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
| Header holes · VCC RX TX GND | unmatched |
| [Loose strip · Check length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| Solder lands · Exposed rear patches | unmatched |
| Receiver · NEO-6M family | unmatched |
| Antenna socket · Coaxial snap type | unmatched |
| External patch · Wired ceramic | unmatched |
| Backup cell · Near VCC | unmatched |
| Memory candidate · Eight leads | unmatched |
| Other devices · LED and passives | unmatched |

## Scope

Blue GY-NEO6MV2, VCC RX TX GND, separate wired patch, four corner holes and a fifth opening opposite the row. Rejected black five-pin alternative 1005013110344503.

Gallery 3 VCC to GND at [221,249] [250,230] [279,211] [309,191] span 7.59 mm. Rear span 7.50 versus 7.62 on candidate strip. Front bore centres [154,309] [391,151] [420,655] [660,485]. All nine common features within 0.17 mm. Use rear centres.

Front shield near [412,400], antenna connector [607,513], cell [196,370] and eight-lead device [304,508]. Approximate envelopes. Verify height and allow cable and external patch clearance.

Four unpopulated contacts. Represent four rear rectangles as unidentified patches, no continuity assumed. Upper left rear patch in front coordinates from pixels [539,368] [611,318] [644,359] [565,411], roughly 3.8 by 6.9 mm. Other patches similar.

{'corners_mm': [[0, 0], [25, 0], [25, 35], [0, 35]], 'corners_px': [[110, 305], [398, 112], [705, 492], [414, 699]], 'error_px': 3, 'image': 'Gallery 3 front 800 square. Hold out fifth opening.', 'via_mm': [10.68, 32.24], 'via_px': [515, 578]}

Rear inner widths imply 3.41 to 3.52 mm for four corners, fifth opening 4.25 mm. Front widths x126 to 181 at y309, 365 to 417 at 151, 392 to 449 at 655 and 633 to 688 at 485 suggest 3.67 to 3.85 mm including uncertain rims. Fifth x483 to 547 at 578 gives 4.35 mm. Model rear estimates. Neither seller 3 mm claim nor old item 2 mm used. Minimum web about 0.35 mm. Check before mounting.

Selected carrier dimensions in description. Gallery 3 and 4 match on corner layout, fifth hole and square VCC pad. Reflect rear X once. Allow 0.5 mm cross-face residual for two 3 px readings at about 0.075 mm per pixel. Recheck with --via-reflection x. Assume 1.6 mm thickness and square corners. Unknown material and tolerances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Approximate bodies. Loose strip and patch omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress/working.yaml)
