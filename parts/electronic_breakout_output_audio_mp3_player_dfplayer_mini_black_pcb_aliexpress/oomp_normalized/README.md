# DFPlayer Mini MP3 player module, black PCB

DFPlayer Mini V3.0, black PCB, 1PCS listing option; board image marked MP3-TF-16P.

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
| Fitted eight-contact header strips · Eight pins each; actual copper and drill geometry unknown | unmatched |
| [Alternative candidate for fitted headers · Candidate for the two fitted strips above; footprint and pitch unverified](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| TF card socket · Metal socket | unmatched |
| Rear ICs · Markings not legible | unmatched |
| Chip passives · Several on both sides | unmatched |

## Scope

Seller listing identifies DFPlayer Mini V3.0 and shows a black PCB marked MP3-TF-16P with TF card socket.

{'estimate': 'Gallery 2 front approximately x205..393 y187..375 pixels. Header centres x214 and 382, upper centre y195, lower y365. Scale separately by 20.6/188 and 20.2/188 mm per pixel; estimated row centres x 1.0 and 19.4 mm. Eight contacts span about 18.3 mm visually. Use 2.54 mm candidate pitch (17.78 mm span), centred at y1.21..18.99.', 'limits': 'PCB outline, header pin and copper centres, pitch, solder shape, solder mask, socket overhang and reverse component heights need physical measurements.', 'note': 'Gallery 2 labels 20.6 x 20.2 mm; assume dimensions refer to PCB. Thickness and square corners assumed. No mounting bores visible.', 'recovery_estimate': 'From the previously recorded gallery 2 frame, board y187..375 and row endpoints y195..365: 170/188 * 20.2 = 18.27 mm over seven intervals, or about 2.61 mm; upper centre about 0.86 mm from top. These are image estimates, not a verified 2.54 mm pitch or copper pattern.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Sixteen drawing-only positions; fitted header bodies omitted. Socket is an estimated clearance box; rear ICs, passives, card insertion path and board notch omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_audio_mp3_player_dfplayer_mini_black_pcb_aliexpress/working.yaml)
