# KY-022 infrared receiver module

KY-022 1PCS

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
| Bent header · Minus plus S | unmatched |
| [Short candidate · Grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify length](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Lower holes · S at right | unmatched |
| Upper holes · Minus at right | unmatched |
| IR receiver · Shielded 1838 family | unmatched |
| Indicator · LED by left edge | unmatched |
| Resistor · R1 331 | unmatched |

## Scope

Seller identifies KY-022 receiver and shows the black three-pin module.

Both bores and six empty positions match within 0.16 mm across straight views. Additional gallery 3 rear at 960 square with corners [181,274] [599,124] [774,663] [360,815] projects reflected H1 [574,197] and H2 [248,314] to [1.47,1.89] and [12.40,1.88]. Header [629,650] [554,680] [480,707] gives X 4.27 to 9.33 at Y 15.93 to 16.00. Agreement within 0.21 mm. Four px reading allowance.

Front shield body about 200 by 100 px and lens extends about 70 px toward upper edge. Approximate 6 mm pin projection. Keep light path clear above spare row. Verify receiver and lead heights.

Rear spans 5.12, 5.15 and 5.15 mm. Use half spans and first pad of each row. Compare to 5.08 mm on bent candidates. RX1 to RX3 at Y 7.38 are fitted shielded receiver joints, not external contacts.

Inner widths 62 to 63 px give 2.11 to 2.14 mm. Estimated side webs 0.33 and 0.36 mm are close to reading uncertainty. Top webs about 0.74 mm. Check both edges and fastener heads before mounting.

Description 11 bare PCB arrows exclude pins. Front 412 by 527 px and reverse 413 by 526 px after rotation. Width predicts 17.91 and 17.83 mm length. Four pixels allowed at edges and joints. Reading estimate 0.28 mm excludes lens distortion and seller error. Assume 1.6 mm laminate and square corners. Material and tolerances unknown. Use rear coordinates throughout. Mirror X once.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Nine location markers and approximate bodies. No copper or contact drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_infrared_receiver_ky_022_black_pcb_aliexpress/working.yaml)
