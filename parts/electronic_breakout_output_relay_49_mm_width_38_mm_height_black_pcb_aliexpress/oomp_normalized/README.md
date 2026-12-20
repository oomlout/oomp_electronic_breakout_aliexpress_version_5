# Two-channel relay module · black PCB

2 Way, 12V selected; one board. The option image depicts 5VDC relay cases.

AI-generated reference. Check the physical board before using the dimensions or pinout.

| Board reference | Two-page survey | Pin map |
| :---: | :---: | :---: |
| <a href="presentation/contact_sheet.png"><img src="presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](presentation/contact_sheet.png) · [Print A4](presentation/board_reference.pdf) | <a href="presentation/contact_sheet.pdf"><img src="presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](presentation/contact_sheet.pdf) · [Full image](presentation/survey.png) | <a href="presentation/pinout.csv"><img src="presentation/previews/pinout.webp" width="245" alt="Pin map"></a><br>[CSV](presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="presentation/images/pcb_isometric.png"><img src="presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](presentation/images/pcb_isometric.png) · [STEP](oomp/interface.step) | <a href="presentation/images/pcb_front.png"><img src="presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](presentation/images/pcb_front.png) · [PCB](oomp/working.kicad_pcb) | <a href="presentation/images/pcb_back.png"><img src="presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="presentation/images/dimensions.png"><img src="presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](presentation/images/dimensions.png) · [SVG](presentation/images/dimensions.svg) · [Bare STEP](oomp/bare.step) | <a href="presentation/images/dimensions_a4.png"><img src="presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](presentation/images/dimensions_a4.png) · [SVG](presentation/images/dimensions_a4.svg) · [PDF](presentation/images/dimensions_a4.pdf) | <a href="presentation/images/schematic.png"><img src="presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](presentation/images/schematic.png) · [SVG](presentation/images/schematic.svg) · [KiCad](oomp/working.kicad_sch) |

[Component CSV](presentation/bom.csv) · [KiCad project](oomp/working.kicad_pro) · [Matches](oomp/matches.json) · [DRC](oomp/working.kicad.drc) · [ERC](oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| Relay cases · JQC-3FF-S-Z · 5VDC in photo; delivered coil unknown | unmatched |
| [Output screw blocks · 3 positions each · 5 mm assumed](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm) (J1, J2) | Candidate — unverified |
| [Control header · GND IN1 IN2 VCC · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J3) | Candidate — unverified |
| [Jumper header · JD-VCC VCC GND · 2.54 mm assumed](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) (J4) | Candidate — unverified |
| Jumper shunt · Blue · bridges two positions | unmatched |
| Four-pin devices · Black packages · codes unreadable; seller claims optocouplers | unmatched |
| Driver devices · Q references visible; codes unreadable | unmatched |
| Diodes · D1 and D2 · codes unreadable | unmatched |
| Chip resistors · R1 R2 R3 R4 · values unreadable | unmatched |
| Indicators · IN1 and IN2 silk; colour and part unknown | unmatched |

## Scope

On 2026-12-20 the configured item opened in the visible in-app browser at EARU AUTO Store. Both 2 Way and 12V were actively selected and read back. The selected option photo shows two relays on a black board. This is listing evidence, not confirmation of delivered hardware.

Seller's two-way diagram labels 39 mm along the screw row and 51 mm perpendicular to it, conflicting with the legacy 49 × 38 mm ID. The option photo and diagram show four apparent component-side corner bores; the reverse is unavailable. Seller description claims 3.1 mm diameter. Their centres cannot be established defensibly from these perspective views and are omitted from the model. Thickness 1.6 mm and square corners are explicit study assumptions. Component positions are low-confidence clearance approximations: the near-front diagram spans roughly 140 pixels along the 39 mm edge and 180 pixels along the 51 mm edge, giving approximately 0.279 and 0.283 mm per pixel respectively before perspective correction. Two relay centres appear roughly 65 pixels apart along the first axis (about 18 mm). The headers sit near the control edge. Neither these estimates nor seller dimensions are physical measurements. Check all on a sample before use.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Provisional connector and relay fit study. No internal circuitry or verified contact functions. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library. Housing colour adapted for this study. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress/working.yaml)
