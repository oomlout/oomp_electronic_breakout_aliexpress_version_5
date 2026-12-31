# PAM8610 stereo amplifier with volume control

Single listed PAM8610 two-channel amplifier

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
| Speaker terminal · Green four-way, -OUTR+ +OUTL- | unmatched |
| Mute socket · Short Mute | unmatched |
| DC jack · Barrel connector, polarity unknown | unmatched |
| Audio socket · IN, 3.5 mm seller claim | unmatched |
| Solder lands · Three DC tails and five exposed audio tabs | unmatched |
| Volume control · Green body, metal shaft | unmatched |
| Amplifier · PAM logo, exact top code unclear | unmatched |
| Electrolytic capacitor · C3 | unmatched |
| Diode · D1 | unmatched |
| Indicator · D2 | unmatched |
| Loose hardware set · Knob, nut and washer | unmatched |
| Chip passives · C and R references around amplifier, values unknown | unmatched |

## Scope

Single PAM8610 item. Gallery 6 shows PAM branding, rotary shaft opposite four green terminals. Distinct from blue XY-502 six-terminal and green PAM8403 layouts.

Two small white discs, near IN and V5, unclassified. D1 shows dark spots behind the audio port, not counted as external signals. Stereo pot joints and capacitor leads are internal. No continuity inferred from their positions.

Gallery 6 manual dimensions in mm, speaker terminals along upper edge, shaft below excluded. Unspecified measurement error. Use as a provisional envelope for the D1 / D4 HW-634 pictured on this single listing. D4 front spans about 329 by 361 px. Interpret D1 rear rectangular interruption at the audio inlet as a clearance notch, about 5 x 3 mm. Depth and edge finish need sample confirmation. Square corners and 1.6 mm thickness assumed.

D4 front face-on rotated in plane. D1 reverse projected from corners with X mirrored. H4 at [490,318] in the raw D1 rear crop next to the shaft is a held-out check against D4 in rear coordinates. Allow 0.95 mm from about 3 px at 0.13 mm/px plus 2.5 px at 0.18 mm/px and corner uncertainty. D4 holes approximately 26 px inner diameters or 3.5 mm. Prefer D1 solder joints to raised screw and mute contacts. Audio tab locations estimated on D4. Confirm drill sizes and all edge distances.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Locations only. Fitted connector envelopes, no land patterns or copper. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress/working.yaml)
