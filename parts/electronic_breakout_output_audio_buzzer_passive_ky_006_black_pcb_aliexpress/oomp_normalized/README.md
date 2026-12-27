# KY-006 passive buzzer module

KY-006 passive buzzer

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
| Bent header · S and minus | unmatched |
| [Short candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Sounder · Plus on lid | unmatched |
| Solder lands · Plus and minus | unmatched |

## Scope

Seller title identifies KY-006 passive buzzer and photo shows black three-pin board.

Top opening about 68 px across a 330 px raised lid in gallery 2 and 45 across 233 px in comparison. Use ratio only. Check case diameter, sound path, pin reach and full height physically.

Rear J1 centres from left to right project to [5.16,17.25], [7.86,17.20] and [10.47,17.16]. Straighten at first Y using half the outer span. Check 1.25 mm to bottom edge. Buzzer lands use primary centres only. P1 to P4 along the central axis of the comparison rear may be solder joints or alternate leads. Hidden on primary. Do not assume another connector or replicate unconfirmed holes.

Gallery 2 openings near 48 by 35 and 46 by 33 px. Projected principal diameters about 1.79 by 1.73 and 1.70 by 1.64 mm. Xcluma front about 1.93 and 1.87 mm. Use 1.8 only for illustration. Estimated side webs 0.96 and 0.63, top webs 1.00 and 0.91 mm within reading uncertainty. No fastener fit or purpose established.

Gallery 2 near affine front with one hidden corner. Transfer H2 from rear. Reserved H1 and both buzzer lands differ by 0.11, 0.27 and 0.56 mm. Edge residuals below 0.14 mm. Conservative reading allowances about 1.03, 1.25 and 2.41 mm respectively across three views. These exclude lens distortion, seller error and revision differences.

Use Xcluma explicit PCB dimensions with short side parallel to header. Square corners and 1.6 mm laminate assumed. Material and tolerances unknown. Three exposed primary corners alone give 11.49 mm across openings. Compare 11.74 and 11.77 on the two Xcluma faces. Reflected rear header span 5.31 vs nominal 5.08. Allow 0.70 and 0.65 mm for roughly 3 to 4 px picking uncertainty at both ends and corners.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Five markers. Case and leads approximate. No contact drills or vent cut. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_audio_buzzer_passive_ky_006_black_pcb_aliexpress/working.yaml)
