# CD74HC4067 16-channel multiplexer

1pcs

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
| Control row · 8 holes, square GND | unmatched |
| Channel row · 16 round positions | unmatched |
| Switch IC · HC4067, 24 leads | unmatched |
| Resistor · 103, likely 10 kΩ | unmatched |
| Capacitor candidate · Unmarked by VCC | unmatched |

## Scope

Selected 1pcs. Galleries 2-6 and description panel 1 agree on a blue board, two holes flanking the shorter row, a 24-lead IC and 16-Channel Analog Multiplexer legend.

Local electronic_connector_header_2_54_mm_pitch_through_hole_8_pin with square at GND and 16_pin with square at either end both have 1.7 mm lands and 1 mm drills. Top measured centres at 1.09 to 1.11 mm from edge give only 0.24 to 0.26 mm candidate gap versus 0.50 rule. Lower row ends measured 1.25 and 1.30 mm from side edges give 0.40 and 0.45 mm. Both lower endpoints are round. No fitted strips. Contact copper, plating and bores unresolved. Retain observed locations only.

G5 detailed D1 view projects 15 channel intervals to 38.45 mm. G3 reverse projects 38.49. Both within 0.6 mm of 38.10 comparison. Controls mean 2.560 front, 2.566 rear. Channel means 2.564 and 2.566. Mirrored square GND at upper right and both corner openings align. Use the clearer front centres and projected pitch rounded to 2.56, with reading allowances 1.13 front and 1.23 mm rear. Row pitch is an estimate, not a revised header standard.

Front near inner left rim (76,3192)–(156,3192) and (116,3155)–(116,3230) give 3.73 and 3.82. Back same bore (285,7629)–(368,7629) and (327,7593)–(327,7667) give 3.75 and 3.72. Right opening appears same size. Use 3.75 mm tentative diameter. Web at top 0.675 mm and right 0.715 mm within image uncertainty. Check both before mounting.

Gallery 6 and panel 1 give 41 mm along the 16 contacts and 18 mm across the board. Component side up, two bores at top, C15 at lower left. Seller nominal only. Tolerance unknown.

D1 and G6 arrows at bare PCB edges. Use separate projective frames on 1000 × 7798 D1, actual corners excluding edge thickness. Allow ±3 px per pick for edge blur, glare and opening wall. Nominal dimensions, no stated tolerance. Square corners per G3–5, 1.6 mm thickness illustrative. Material unspecified.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 24 markers. No header copper or drills. Bodies illustrative. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress/working.yaml)
