# GC9A01 round 1.28 inch SPI display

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
| [Header row · H1 loose straight strip](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (J1) | Candidate — unverified |
| LCD and flex · U2 GC9A01 claimed | unmatched |
| Regulator · U3 per drawing | unmatched |
| Resistors · R6, R8 to R14 | unmatched |
| Capacitors · C3 to C7 per D9 | unmatched |
| Backlight · Two white LEDs claimed | unmatched |

## Scope

Selected 1PCS in gallery 1 and 7. Gallery 4 rear reads 240x240 and IC GC9A01. Seller specifications and panel 7 independently name that model within the listing.

D8 allow 1 px for centreline width. D2 allow 3 px, film covers east point. Least squares circle on blue rim Y210 to 909 every five pixels, B minus R >32, G minus R >16, R<145. Skip right edge Y485–690. Centre (640.18,594.75), R409.09. Largest radial error 2.91 px. Right estimate 1049. D2 top and bottom are PCB edge, excluding substrate shadow. Nominal D8 centres adopted over D2 pin Y about 0.18 mm lower.

PZ254-1-07-Z-8.5 per D9. D8 pitch 2.54, through Ø1, square posts 0.64. D2 VCC square right with six round lands. Local straight OOMP 7 pin machine footprint 1 mm drill and 1.7 lands. D2 roughly 37 px = 1.72. Minimum nominal bottom gap 1.76−0.85=0.91 mm. No fitted posts in 1PCS. D8 rear posts represent one assembly possibility. Verify plating and shoulder. Reject right angle and elongated variants.

D9 U2 bonded flex 12 positions. Under screen in D2. No external terminals on this flex established. D9 U3 candidate XC6206P332MR internal 3.3 rail. Five 1k series positions per diagram and apparent 102 on D4. R6 marked ambiguously, R11 reset pull-up, R8 option. No continuous wiring inferred.

D8 bores Ø2, spacing 19.26, 5.83 above base, 0.83 nominal web to straight side. G1 and D2 holes about 45 px in D2 or 2.09 mm inside about 66 px ring. Ring copper omitted. Check fastener head clearance at flex. No independent tolerance.

D8 38 diameter body, 45.5 overall bare PCB, thickness 1.60. Tab 22.92 across, 11.32 high. R19 circle from (19,19) at X7.54 and 30.46 meets tab at Y34.155 vs dimension 34.18, a 0.025 mm rounding difference. Prefer analytic intersection. D2 corners turn within about 22 px or 1.02 mm. Use provisional R1. D7 overall 45.5 × 48 × 11.5 inconsistent, includes no clear PCB endpoints. Material and production tolerance unknown.

{'image': 'D4 1360 square, subtract 200 from X and 269 from Y for crop coordinates below.', 'lower_px': [[560, 521], [582, 508], [606, 494], [628, 477], [651, 465], [676, 450]], 'method': 'Affine estimate for envelopes only. Map projected disc centre (415,342) and bores (843,458),(545,640) to (19,19), (9.37,39.67), (28.63,39.67). Check unused row ends (870,519) and (634,665) give (11.33,43.91) and (26.67,44.02). Shoulder pixels (444,597),(793,386) project to (30.16,33.94),(7.70,34.05). Allow about 0.5 mm for perspective and raised bodies.', 'upper_px': [[355, 417], [381, 398], [432, 374], [462, 349], [492, 331], [517, 314], [543, 302], [568, 287]]}

Panel 8 PCB arrows give 38 x 45.5 mm and 1.60 PCB thickness. Tongue 22.92 mm wide. Two 2 mm bores spaced 19.26 mm symmetrically about X zero, 5.83 mm up from bottom. X = +/-19.26/2, Y = 5.83 - 45.5/2. Connector Y = 1.76 - 22.75 = -20.99 mm. Seven 1 mm holes at 2.54 mm pitch spanning 15.24 mm. Header pins 0.64 mm square. Backlight 35.6 +/-0.1 by 38.1 +/-0.1 mm, rear SMD max 1.2 mm. Board tolerance unknown.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Seven candidate lands only. No internal routing. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

For catalogue connectors the symbol and footprint come from OOMP Electronics and referenced 3D models come from the KiCad library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress/working.yaml)
