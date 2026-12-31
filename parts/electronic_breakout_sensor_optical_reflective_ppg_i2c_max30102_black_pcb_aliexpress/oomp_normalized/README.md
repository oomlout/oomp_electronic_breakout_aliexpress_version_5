# MAX30102 reflective optical sensor

Single MAX30102 black module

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
| Optical package · MAX30102 per listing, exact silicon unverified | unmatched |
| Three-pin device · Appears 6SK5, possible regulator | unmatched |
| Six-pin device · Indistinct | unmatched |
| Chip resistors · Marking unclear | unmatched |
| Capacitor-like chips · Unmarked | unmatched |
| Small chip · Unclear | unmatched |
| Header sites · Four positions with adjacent scallops | unmatched |
| Selector · 1V8 and 3V3 | unmatched |

## Scope

Only item, MAX30102 in title and pin descriptions. Galleries 2 to 4 show black PCB with pulse legend, two long slots and castellated edges. Distinct from gesture and interrupter sensors.

D3 pitch means 2.54 and 2.56 mm, D9 about 2.63 on both. Prefer D3 for alignment, nominal 2.54. D3 selector intervals 0.87 and 0.76 mm. Mirroring places selector by left resistor bank, consistent with small via near D9 [230,257] and D3 [433,296]. Confirm face registration before wiring.

Seller 0.5 x 8.5 mm slots, centred approximately 1.4 mm from sides in D3. Apparent width near 0.7 mm may include plating. Round bores span about 26 px in D3, estimated 1.4 mm, no fastener claim. Approximate 1 mm wide edge scallops at projected contact centres. Verify notch radii, plating and electrical continuity.

Description image 5, 20 mm along header rows, 15 mm parallel to slots. Tolerance unspecified. D3 and D9 straight edge fits independently reproduce seller 8.5 mm slot length within 0.14 mm. Allow 0.45 mm from blurred ends and edge fit, 3 px per pick. Thickness 1 mm assumed. Corner arcs roughly 1.8 mm from photo tangencies.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Bare board and position markers only. Verify header and optical clearance. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_optical_reflective_ppg_i2c_max30102_black_pcb_aliexpress/working.yaml)
