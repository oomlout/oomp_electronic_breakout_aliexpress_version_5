# RP2040-Zero with USB-C and loose headers

1PCS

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
| Edge banks · 9, 9 and 5 holes | unmatched |
| Loose strips · 9, 9 and 5 pins | unmatched |
| Rear pads · GP51 disputed | unmatched |
| Type-C socket · 12 joints and 4 tabs | unmatched |
| Controller · RP2040 per D7 | unmatched |
| Flash · W25Q16JVUXIQ per D7 | unmatched |
| Regulator · ME621 per D7, check | unmatched |
| Buttons · BOOT and RESET | unmatched |
| RGB LED · WS2812 per D7 | unmatched |
| Crystal · Metal can on rear | unmatched |
| SMD passives · Values unclear | unmatched |

## Scope

Selected 1PCS in gallery 7. RP2040-Zero and V1083 markings, USB-C and two white switches with central LED. Three edge rows and a reverse processor distinguish this from Pico.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Local 5 and 9 way 2.54 through hole OOMP footprints have 1.7 mm pads and 1 mm drills. With 0.47 relief at x1.29, nominal web to copper −0.03 mm. Reject for castellated edge. No through header model fitted.

J4 353 px across nine gaps gives 1.267 mm at rear scale. USB tail span front 6.23 mm. Four rear anchor centres about 4.16 mm apart vertically. No internal bores established at shield. Check all clearances.

G3 15 to 17 px radii edge cuts, corner rounding around 22 px. Use 0.47 mm semicircles and 0.7 mm corner approximations. Lower edge excludes breakoff remnants. Socket projection about 44 px. Estimate 1.4 mm overhang. Thickness 1.2 mm illustrative, material, drills and tolerances unknown.

None

Provisional 2.54. G3 right front 17.48 × 22.78, left rear 17.83 × 23.23 mm. Prefer the less distorted rear. Eight spans front left recover 19.87 and rear right 20.42 mm against 20.32 nominal. ±4 px covers rough edge and fuzzy centres. Compare row separation 14.98 and 15.18 to 15.24 reference. D6 and D7 reuse G3, not independent. No hardware measurement.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 49 markers only. Castellations approximate. No copper or drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress/working.yaml)
