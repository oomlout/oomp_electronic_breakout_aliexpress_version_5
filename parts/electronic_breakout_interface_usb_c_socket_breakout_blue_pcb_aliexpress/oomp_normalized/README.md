# USB-C female socket breakout, blue PCB

BLUE 1pcs option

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
| Loose header · Straight strip of eight | unmatched |
| USB-C socket · Twelve visible tails | unmatched |
| Solder lands · Shell anchors | unmatched |
| Chip resistors · 512 | unmatched |

## Scope

Seller title describes a Type-C female test board; selected blue option and gallery show a blue board with USB-C receptacle, two mounting holes and loose header.

Corners round over roughly 90 to 110 pixels. Use a common approximate 2.3 mm radius, omitting irregular edge nicks. The four bore openings across both images span about 111 to 114 pixels, approximately 2.6 mm. Centres average both faces. Estimate about 1.1 mm to the nearest straight edge outside the bore. Verify curved webs, screw clearance by the socket and the actual openings.

Panel 9 dimensions apply to the blue board. The two bare outlines span about 873 by 601 and 875 by 603 pixels. Both agree with 20.2 by 14 mm within a six-pixel allowance for uneven cut edges and image masking. The generic width would shift the GND estimate right by about 1.32 mm. Do not apply it. The seller gives no blue-specific tolerance, material or thickness. Use 1.6 mm only for illustration.

The eight-hole row spans 771 pixels on the front and 775 on the rear over seven intervals. Average the projected endpoints and use 2.55 mm as an estimate. The 2.54 title is consistent but does not confirm drill fit. Bright openings about 44 to 47 pixels wide and outer rings about 80 to 85 pixels are optical estimates only. The loose strip, hole plating, net assignments and minimum copper clearance require inspection.

Read the twelve visible solder toes at the lower edge of the shell in panel 10. Outer pairs are wider and further apart than the middle eight. They are separate groups on one socket. Four shell joints are best seen on the back in panel 11, with visible regions approximately 48 by 96 pixels. Front mouth-end tabs are partly hidden. Two small dark features near rear pixels (552,649) and (804,649) may locate the socket. They are not modelled as mounting holes. Socket width appears near 9 mm. Projection beyond the upper edge, height, locating posts and slot sizes are unverified.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 24 estimated locations. No copper, lead drills, connector bodies or internal wiring. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress/working.yaml)
