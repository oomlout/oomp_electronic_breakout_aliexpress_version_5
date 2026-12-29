# RP2040 Pico W-2023 with USB-C

TYPE-C PICO W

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
| Edge banks · 20 castellations each | unmatched |
| Debug row · DEBUG | unmatched |
| Solder lands · Unlabelled by BOOTSEL | unmatched |
| Type-C socket · 12 tails, four tabs | unmatched |
| [Controller · RP2-B2](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Candidate — unverified |
| Radio · ESP8285 | unmatched |
| Flash · 8 pins | unmatched |
| Crystal cans · 12 and 26 MHz | unmatched |
| Buttons · BOOTSEL and BOOT | unmatched |
| Regulator · AG3P likely | unmatched |
| LED candidates · Near USB and antenna | unmatched |
| Passives · Values unverified | unmatched |

## Scope

TYPE-C PICO W in gallery 5 and 9 reads RP2040 Pico W-2023. The antenna, USB-C, middle debug row and second button distinguish it from the registered Micro-USB Pico and the wired version in gallery 2.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Local electronic_connector_header_2_54_mm_pitch_through_hole_20_pin and 3 pin equivalents fit nominal pitch only. 1.7 mm lands leave 1.50−0.85−0.54 = 0.11 mm at edge recesses. Bare rows. DEBUG physically square at clock end. No verified copper. Rear four shell joints, front twelve tails. Front circular land near BOOTSEL unassigned. No generic test pad row copied.

40 edge recesses roughly 14 to 16 px wide. Use 0.54 mm semicircles, omit slight corner rounding. Bare top edge Y151, shell lip Y132, ignore green step at rear Y147 below socket. Visual overhang 1.4 mm. No separate mount holes. Rear dark pair at (612,218) and (688,218) likely alignment features, no clear openings. Thickness illustrative.

None

G5 front 20.76 × 50.81 mm and rear 20.73 × 50.73 conditional. DEBUG pitch 2.51 and 2.54. G5 RP2 body 94 px about 7.04 and ESP8285 body 69 px about 5.17. Use RP2040 nominal 264 KB SRAM. Flash probably 2 MB. Verify actual chip. No board tolerances or material given.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 60 positions only. No copper or header drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_rp2040_pico_w_2023_usb_c_green_pcb_aliexpress/working.yaml)
