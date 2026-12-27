<!-- oomp:readme:start -->
# USB-C female socket breakout, blue PCB · AI notes

Part ID `electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/af87ce](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress) · BIP39 **question dinosaur pipe rural** · MD5-6 `AF87CE`

[Exact item](https://www.aliexpress.com/item/1005009015653966.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20.2 × 14 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/usb_c/socket_breakout/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress`.

## Evidence and checks

Seller title describes a Type-C female test board; selected blue option and gallery show a blue board with USB-C receptacle, two mounting holes and loose header.

**Note** · Panel 9 dimensions apply to the blue board. The two bare outlines span about 873 by 601 and 875 by 603 pixels. Both agree with 20.2 by 14 mm within a six-pixel allowance for uneven cut edges and image masking. The generic width would shift the GND estimate right by about 1.32 mm. Do not apply it. The seller gives no blue-specific tolerance, material or thickness. Use 1.6 mm only for illustration.

**Edges** · Corners round over roughly 90 to 110 pixels. Use a common approximate 2.3 mm radius, omitting irregular edge nicks. The four bore openings across both images span about 111 to 114 pixels, approximately 2.6 mm. Centres average both faces. Estimate about 1.1 mm to the nearest straight edge outside the bore. Verify curved webs, screw clearance by the socket and the actual openings.

**Row** · The eight-hole row spans 771 pixels on the front and 775 on the rear over seven intervals. Average the projected endpoints and use 2.55 mm as an estimate. The 2.54 title is consistent but does not confirm drill fit. Bright openings about 44 to 47 pixels wide and outer rings about 80 to 85 pixels are optical estimates only. The loose strip, hole plating, net assignments and minimum copper clearance require inspection.

**Socket** · Read the twelve visible solder toes at the lower edge of the shell in panel 10. Outer pairs are wider and further apart than the middle eight. They are separate groups on one socket. Four shell joints are best seen on the back in panel 11, with visible regions approximately 48 by 96 pixels. Front mouth-end tabs are partly hidden. Two small dark features near rear pixels (552,649) and (804,649) may locate the socket. They are not modelled as mounting holes. Socket width appears near 9 mm. Projection beyond the upper edge, height, locating posts and slot sizes are unverified.

Socket on front opening upward, CC2 lower left. Millimetres from upper left, X right, Y down. Mounting offsets from centre, positive Y up.

### Connector study · 2026-12-26 · BLUE 1pcs

- Good Luck Electronic Products Store. Blue single board selected and confirmed after one reload. Inspected the option, all 14 gallery entries and the expanded description and specifications. No seller manual seen.
- Gallery 1 compares colours. Gallery 3 and 9, 10 and 14 show the blue part with a loose straight eight-pin strip and two chip parts marked 512. Remaining images show green two-row or red six-pad boards. No fitted header in the blue images.
- Text in the nested seller panel says 21.6 by 14.2 mm, 2.54 mm spacing, 1 mm holes and 1.6 mm FR-4 with a red finish. The specification calls the part a voltage regulator. Neither establishes blue PCB geometry.
- Description 3 compares all three layouts. Panels 4 to 7 are green, 8 to 11 blue and 12 to 15 red. Panel 9 shows arrows along the blue board. Panels 10 and 11 match by bore pair, eight pads, four shell joints and asymmetric vias. Reverse reads USB C Breakout and downstream with partly covered text.
- Local capture 20261226T210657352446Z includes all product panels 3 to 15, gallery 3 saved directly and the option image. Decorative strips 1 and 2 were rejected. Gallery 1, 2 and 4 to 6 inspected on screen only.

No electrical tests. Verify role, current, data rate, routing and resistor values before use.

### Physical checks

- Verify exact pad labels and order, connector pin mapping, resistor population, board dimensions and mounting-hole geometry.
- Measure selected blue bare board, mounting holes and socket location; verify all receptacle-to-header connections and resistor values and USB speed claims.

J1 and socket tails read left to right. Tabs in pairs. Socket opens upward. CC2 lower left. Rear tabs projected. Eight breakout holes, left pair of tails, centre eight, right pair, upper then lower shell anchors. Socket front. J2 to J8 belong to one receptacle. Read projected tabs from the front.

Receptacle and two 512-marked parts on the front. Loose header pictured separately. Local electronic_connector_header_2_54_mm_pitch_through_hole_8_pin and electronic_connector_header_long_2_54_mm_pitch_through_hole_8_pin have straight eight-position models. Neither lead length, aperture, land pattern nor installed orientation is confirmed. The two right-angle variants do not match the loose strip. The local electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073 lacks symbol, footprint and model here and the socket maker is unknown. No accepted match. The two 512 markings suggest 5.1 kΩ each. Verify resistance, configuration and continuity to every contact. No supported USB speed or power rating.

### Seller gallery

- Image labels include CC, SBU, USB data, VBUS and GND; exact pad order and electrical routing need confirmation.
- Blue, red and green options have visibly different board layouts and should not be merged.
- Enlarged blue photo shows eight pads labelled left to right CC2 SBU1 D+ D- CC1 SBU2 VBUS GND, with separate header and two mounting bores; a pair of small parts appears beside the receptacle.
- Expanded seller description claims 21.6 x 14.2 mm, 2.54 mm hole spacing and 1.6 mm FR-4, but explicitly refers to red oil finish and does not identify which of the differently shaped colour variants the dimensions describe.

### Discrepancies

- Seller claims USB 3.1 but visible pad labels do not establish high-speed pair routing or performance.
- Dimensions in generic description may describe red variant, whereas selected blue board and green board have distinct layouts; no dimensioned blue view or socket contact routing was found.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
