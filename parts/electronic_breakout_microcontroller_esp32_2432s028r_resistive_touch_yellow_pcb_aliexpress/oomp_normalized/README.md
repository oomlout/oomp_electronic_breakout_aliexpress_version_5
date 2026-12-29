# ESP32-2432S028R resistive touch display

1 display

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
| Four-way sockets · P1 CN1 P3 | unmatched |
| Speaker socket · P4 | unmatched |
| Test lands · S1 to S5 | unmatched |
| Card socket · TF | unmatched |
| USB socket · Micro USB | unmatched |
| Radio · ESP-WROOM-32 | unmatched |
| TFT and touch · ILI9341 per seller | unmatched |
| Touch controller · XPT2046 | unmatched |
| USB bridge · CH340C | unmatched |
| Audio amplifier · 8002A | unmatched |
| Flash · 25Q32 | unmatched |
| Regulators · AMS1117 | unmatched |
| Buttons · BOOT and RESET | unmatched |
| RGB LED · LED1 | unmatched |
| Light sensor · R21 | unmatched |
| Small transistors · A29T and J3Y | unmatched |
| Passives · 103, 102 and tan parts | unmatched |

## Scope

Gallery 11 selected 1 display. Four corner bores and exposed yellow PCB. Panel 6 rear has ESP32 radio, Micro-USB and expansion sockets. Excludes default case and separate ILI9341 display without ESP32.

P1 P4 CN1 P3 locations on D6 soldered ends. D6 says PH1.25, D8 corroborates four joints per expansion socket. Assume 1.25 grid, means 1.22,1.22,1.31,1.28 mm. D6 voltage test lands S5 S1 S3 and S2 S4 near R1 retained as separate positions. USB five tails top down per D7, 0.66 pitch estimate. TF nine visible joints D6 mean 1.075. Read D6 labels in the socket crop from left to right as CD DAT1 DAT0 VSS CLK VDD CMD CD DAT2. Second CD is annotated IO5 TF_CS. First CD function unverified. Thin shell anchors and unseen contacts omitted. No mating pin numbering or drill sizes inferred. Case hardware and display bond pads under glass excluded.

D6 Espressif module reads ESP-WROOM-32 Revision 3, CH340C, XPT2046 and 25Q32 printed annotations, 8002A and 2 × AMS1117 per diagram. D6 cap positions C1–13 include multiple 10uF callouts. 103 and 102 resistors, three R G B series sites and R21 at IO34. Confirm values and actual fitted models, including flash, on unit.

Seller module size 50 x 86 mm assigned in landscape as shown on panel 6, rear up, USB left. Nominal only. Confirm bare outline, four bores and tolerance.

Nominal module size confirmed by bare board dimensions in Jingcai p6. D6 spans x29–949 and y25–557 excluding socket overhang, about 10.7 pixels per mm. Error allowance 5 px for edge blur, slight perspective and annotations. Tail steps read to about 1–2 px locally. D6 H1 to H2 about 78.71 and H1 to H3 42.21. Use dimension arrows. No thickness or tolerance given. Material unknown.

Jingcai p6 embedded image 800 by 800, clockwise 90 into reading frame. Display face, notch on right. Corner tangents near 4 mm inset. Antenna step at x670 compared to x719 edge, y314 to 452. Estimate 6.6 mm deep from y15.8 to 34.4. D6 antenna starts near x881. Bore diameter 3.20 from R1.60. Verify before assembly. USB tabs, TFT flex and antenna clearance require physical inspection.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 33 contact markers. No conductor or header drill geometry. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress/working.yaml)
