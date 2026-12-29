# ESP8266 D1 Mini with Micro-USB

D1 MINI CH340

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
| Expansion strips · Bare 8-way rows | unmatched |
| Sleep jumper · SLEEP | unmatched |
| Micro USB · 5 tails, 4 retainers | unmatched |
| Radio module · ESP-12 family | unmatched |
| Bridge · 16 leads | unmatched |
| Reset switch · RESET | unmatched |
| Glass parts · Unmarked | unmatched |
| Regulator candidate · Five leads | unmatched |
| Other small ICs · Three leads | unmatched |
| Indicator · Near antenna | unmatched |
| Passives · Values unreadable | unmatched |

## Scope

Selected D1 MINI CH340, gallery 3 repeated in 6 and panel 3. Micro-USB, edge notch, two glass packages, 16-lead bridge and SLEEP pads distinguish this revision.

D6 nominal 25.4 by 34.1. Reject four-edge calibration as reset recess ends straight side before final fifth. Instead test conditional D1-compatible grid with actual RST, TX, 5V, 3V3 centres and reflected rear. Independent second pair A0 to RX within 0.06 of reference. Allow 0.45 mm from two centre readings and grid uncertainty. Front bounds 25.21 by 33.71, rear 24.82 by 33.88 agree within reading allowances 0.67 and 0.91. Other edge samples in edge_readings ordered top right bottom left. Span hypothesis only. Retain seller outline. Check grid and both edge margins on actual board.

G1 loose 8-pin strips. OOMP straight 8-way 1.70 first square and 1 mm drill inconsistent with round first lands. Left web just 0.05, below 0.5, right edge uncertain across views. No fit claim. J3 SLEEP appears open. J4 local indices of five rear socket tails. J5 and J6 round and elongated shell sites from D6 projected onto front. No shell net assumed. Dark pair (311,658) (339,645) adjacent to side actuator appears to be retention, not labelled contacts. Verify drill status.

D6 antenna corners reach straight edges near (765,426) and (1090,682). Estimate R2. Reset step (365,596) to (368,619) and (263,667) at base. USB relief from (340,734) through (452,830). Simplified radii and depth. Thickness illustrative. Material and tolerances unknown.

D6 8+8 side castellations and six bottom pads on daughter module. Soldered internal joints, not expansion header positions. G3 back two orange glass parts, five-lead regulator with partly readable code, SLEEP pads and RESET silk. Seller title CH340G but no separate crystal obvious. Suffix unverified. No flash size confirmation.

Gallery 4 selected Micro-USB layout. Seller marks 25.4 mm across antenna edge and 34.1 mm along side. Radio face up and USB down. Confirm bare edge and tolerances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 27 markers. No copper, drills or internal wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_esp8266_d1_mini_ch340_micro_usb_blue_pcb_aliexpress/working.yaml)
