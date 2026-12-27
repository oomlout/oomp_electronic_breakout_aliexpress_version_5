# MT3608 adjustable boost converter

MT3608 1 pcs four-pad board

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
| Solder lands · Four open contacts and three rear joints | unmatched |
| Trimmer · Blue body with P104 apparent | unmatched |
| Inductor · 220 | unmatched |
| Diode · Faint SS34 | unmatched |
| Converter IC · Six leads and apparent AMB code | unmatched |
| Chip resistor · 222 | unmatched |
| Chip capacitors · Unreadable | unmatched |

## Scope

Seller title identifies adjustable MT3608 boost and selected image shows the compact four-pad layout.

Three filled rear joints below the trimmer form a triangle. Mark visible solder extents around 50 px. No terminal numbering or wiper assignment proven. The screw projects below the long edge, with roughly 16 px visible beyond the edge in panel 8. Verify tool access, height, heat clearance and projection.

Average front and reflected rear centres. The input pair sits about 0.37 mm lower than the output pair. Keep the offset. Shared centres differ by at most 0.23 mm. Bright openings about 51 px across suggest 1.9 mm diameter. Visible rectangles about 130 by 80 px suggest 4.8 by 3 mm. Edge gaps at the input may approach zero. Plating, drills, copper bounds and polarity require verification.

Small rounded transitions about 20 to 27 px give a provisional common radius of 0.9 mm. No dedicated mounting holes on either face. Laminate thickness 1.6 mm is illustrative. Actual material and tolerances unknown.

Panel 16 puts a 16 mm line across the bare short end excluding the screw. The long 37 mm line starts at the far top surface and ends at the bottom of the exposed near sidewall, roughly 35 pixels beyond the upper face. The detached 5 mm line does not isolate laminate thickness. Do not treat this angled image as a scale drawing. The generic 1 to 2 cm disclaimer is unusable as a PCB tolerance. Both front and rear fail a 37 by 16 mm bare aspect check with four pixels of picking error.

Apply only the seller short edge to two square-pixel, near-normal views. Straight sides and near-circular holes support this estimate. Four pixels cover fuzzy cut edges and small side drift. Front spans 951 by 431 px and rear 954 by 429 px, giving 35.304 and 35.580 mm. Use mean 35.44 mm. Endpoint propagation gives about 1 mm length reading error plus unknown systematic and seller errors. Using 37 mm instead would imply 16.77 and 16.64 mm short edges and shift the front VIN- centre about 1.7 mm. Check actual size before fitting.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. No contact drills, copper, fitted bodies or internal wiring. Verify the estimated length. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/working.yaml)
