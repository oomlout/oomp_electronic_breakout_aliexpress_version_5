# WS2812 addressable RGB LED ring, 16 LEDs

16LED option, black PCB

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
| [RGB LEDs · Seller WS2812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Candidate — unverified |
| Small passives · Outboard of LED row | unmatched |
| Solder lands · DI 5V GND DO on matching reverse | unmatched |

## Scope

Seller title identifies WS2812 and selected option says 16LED; selected image shows a black ring with sixteen LED packages.

Reference photos under web_aliexpress/20261227_supplementary. In LED_RGB_ring_dettaglio-anello.jpg (640 by 360, +/-2 px), opening centres clockwise from top left [[207,104],[435,102],[444,259],[199,258]]. Treat as corners of a centred rectangle. Map to (+/-1,+/-1) by homography. Fit squared half-spans a,b by least squares on a*x*x + b*y*y = 34^2 at outer rim [[173,185],[320,42],[471,185],[322,333]]. Gives half-spans 27.01 and 18.22 mm. Independent inner rim [[203,185],[320,69],[440,185],[322,302]] yields radii 27.00 to 27.53 mm. Rear image same calculation gives 18.11 and 27.00 mm. Selected front image independently gives 18.13 and 27.04 mm using apparent extrema [[363,630],[624,423],[889,630],[620,859]] for radial fit only.

Rear projected row gaps 2.57, 2.57 and 2.55 mm. About 12 by 5 px per rectangle with local scale around 0.23 mm/px. No exact copper or drill specification. Four openings are close to the outer edge. Omit drilling and edge tab remnants. Assume 1.6 mm laminate for illustration. Confirm thickness, material, LED orientation, envelope, tolerances, solder and edge clearance on sample.

Use rear frame half-spans 18.1 and 27 mm. Opening offsets approximately (+/-18.1,+/-27) mm. Four centres are controls, not independent checks. Compare actual rim points along rectified axes, not the extrema of a rotated ellipse (those underestimate spans at about 65 mm). Hold out the interior horizontal chord through the centre. Allow 1 mm reference tolerance and 0.5 mm for edge reading. Primary projects 67.88 by 68.00 mm, rear 67.82 by 67.80. Estimated positions only. Front orientation defined by seeing through to the rear pads. A half turn is ambiguous without the back inscription.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Four rear markers only. LEDs and rim bores omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress/working.yaml)
