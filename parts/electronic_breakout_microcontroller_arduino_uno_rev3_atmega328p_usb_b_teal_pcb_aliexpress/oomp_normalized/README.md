# Uno Rev3 A000066 with socketed ATmega328P

Red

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
| Shield sockets · 10, 8, 8 and 6 way | unmatched |
| Programming strips · ICSP and ICSP1 | unmatched |
| Expansion pads · JP2 unfitted | unmatched |
| USB-B socket · 4 pins, two anchors | unmatched |
| DC jack · Three tabs, side entry | unmatched |
| Solder lands · Jack side tab | unmatched |
| Solder links · RESET-EN and GROUND | unmatched |
| DIP controller · ATMEGA328P U, 28 pins | unmatched |
| Bridge candidate · U3, possible 16U2 | unmatched |
| Reset switch · Above USB | unmatched |
| Other parts · See reference inventory | unmatched |

## Scope

Red is the standalone R3 package with clear base in gallery 8. Blue selects a sensor kit in 4 and 9. Gallery 2 names A000066. Panels 3-4 show UNO R3 and panel 3 reads ATMEGA328P U.

Arduino UNO R3 A000066 Rev3e, Arduino, CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/ . Adapted perimeter and positions for this simplified, unrouted study. Adapted geometry under the same licence.

Inspected OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin, 8_pin and 10_pin. Male strips with 1.70 round and square lands on 1.00 drill disagree with 8.5 high sockets with long pads and 0.85 drill in CAD. Dual_row_6_pin 2 × 3 header pitch matches but 1.7 mm mixed round and square on 1.00 drills differs from octagonal 1.55 on 0.95. No dual_row_4_pin local machine footprint. Retain markers only, not seller copper.

D3 and D4 allow 3 pixels for joint glare, shadow, edge chamfer and raised solder. Reading bounds ±0.61 and ±0.59 mm. D4 mean pitches on each shield row 2.547, 2.543, 2.543, 2.554. Gap IO8 to IO7 4.16 versus drawing 4.064. JP2 and four mounting holes compared across faces. D3 raised socket openings excluded as controls. PCB-side joints on D4 set the comparison.

G6 width 12 USB and 8.9 jack close to reference packages. D3 USB extends about 78 px or 7.71 mm, DC extends about 31 px or 3.06 mm. Package silk estimates 6.34 and 1.80. D4 USB projects 66 px (6.38) and DC 21 px (2.03). Use larger front projection for clearance. Post height and connector depths uncertain.

CAD nominal 3.2. D3 upper left rim about 33 pixels or 3.26 mm. Minimum web by straight right side 0.94 mm. H3 lower right near shoulder. Verify clearance.

Layer 20 converted as X,53.34−Y in mm with R1 on three corners and chamfers on the right. D3 and D4 outer limits exclude USB, DC and removable clear base. G6 old 68.4 × 53.2 would shift far limits 0.18 and 0.14 mm. Use Rev3e, supported by D4 silk. Nominal 1.6 illustrative stack. Material and tolerance unknown.

Gallery 6 gives 68.4 x 53.2 mm with USB left, USB width 12 mm and jack width 8.9 mm. Comparison only as artwork differs. Exclude removable base and port overhangs from bare board dimensions.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 61 markers, no copper or drills on contacts. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress/working.yaml)
