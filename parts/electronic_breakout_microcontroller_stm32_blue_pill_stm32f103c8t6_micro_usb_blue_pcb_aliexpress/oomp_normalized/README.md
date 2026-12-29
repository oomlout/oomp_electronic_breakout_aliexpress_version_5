# STM32F103C8T6 Blue Pill with Micro-USB

STM32F103C8T6 Micro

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
| [Edge banks · P4 and P3, strips loose](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) (J1, J2) | Candidate — unverified |
| Debug header · P2 SWD, bent | unmatched |
| Boot bank · P1, 2 × 3 posts | unmatched |
| Shorting caps · Yellow at 0 end | unmatched |
| USB socket · Micro, five tails | unmatched |
| Controller · C8T6 per SKU, 48 leads | unmatched |
| Reset switch · Red RESET | unmatched |
| Indicators · PWR D1 and PC13 D2 | unmatched |
| Main crystal · Y2 8.000 | unmatched |
| Watch crystal · D6 32.768K | unmatched |

## Scope

Explicit STM32F103C8T6 Micro selection read back in gallery 4 with loose strips, Micro-USB and red reset switch. Gallery 2 is the default C6 option, 3 is C8 Type-C. Panels 1-2 distinguish the memory variants.

G4 annular lands about 14–15 px. Square copper at bottom of each 20-way. Candidate OOMP machine 20 pin 1.7 mm lands and 1 mm drills. Bottom gap 52.8−50.64−0.85 = 1.31 mm, top gap 1.53 mm. Verify hole size, plating and web. No loose strips fitted.

G4 threshold L >175 connected bright regions, confirm 20 hole centres per bank with silk. ±2 px at bare edges. D6 ±3 px. D6 P3.15–17 covered by jumper projection, omit these centres from the comparison. Angled P3.1 and P4.1 square centres read by eye. SWD and boot positions from G4 only. Both front views lack underside verification.

Top lip steps down about 10 px over 10 px either side of Micro cutaway. G4 X310,321,414,424 and Y252 to 262. Inner edge under USB interpolated straight between shoulders. Confirm cut depth and socket engagement. No visible independent through bores.

J3 metallic exits at edge of plastic block on P2, x336 to 404. No drill assignment. J4 and J5 estimated centres under yellow caps from shunt windows and exposed pins. G4 spans 46 px. Allow another ±0.6 mm at projecting parts. J6 five tails left to right with average pitch 0.643 mm. Outer shell lugs visible, no unambiguous shield drill centres. No unseen terminals inferred.

Panel 1 claims 2.54 mm header pitch. Two 20-position rows observed in selected image. No independent bores apparent from top.

D1 seller 2.54 mm pitch. G4 P4 full 19 intervals. P3 average 2.538 mm. G4 22.302 × 52.765 mm. D5 and G1 left repeat this artwork. D6 different angle 22.414 × 52.995 via G4 transverse spacing 15.16 and D1 length, dependent check. STM32-base length agrees, nominal 23 mm width 0.7 mm wider. Retain G4 rounded to 0.1 mm. No mechanical tolerance. Thickness 1.6 and finish illustrative. Material unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 40 candidate pads and 15 markers. No internal wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

For catalogue connectors the symbol and footprint come from OOMP Electronics and referenced 3D models come from the KiCad library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress/working.yaml)
