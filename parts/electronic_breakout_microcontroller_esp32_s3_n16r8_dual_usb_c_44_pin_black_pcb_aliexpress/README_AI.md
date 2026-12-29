<!-- oomp:readme:start -->
# ESP32-S3 N16R8 with dual USB-C · AI notes

Part ID `electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/64f235](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress) · BIP39 **gossip museum glow weekend** · MD5-6 `64F235`

[Exact item](https://www.aliexpress.com/item/1005006418608267.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 27.94 × 57.15 mm

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/esp32/s3/n16r8/dual_usb_c/44_pin/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress`.

## Evidence and checks

Gallery 9 shows the selected S3-N16R8 board alone with ESP32-S3 and N16R8 on the shield, two unpopulated 22-way rows and dual USB-C.

**Scale** · D13 dimension sheet. 1100 × 2250 mil = 27.94 × 57.15 mm at the bare purple outline. Header spans 1000 × 2100 mil give 25.40 × 53.34 mm, 21 intervals of 2.54 mm. Centre both banks as drawn at x1.27 and 26.67, y1.905 to 55.245 mm. Width fraction by G9 is 397/817 vs 27.94/57.15. Seller arrow errors, edge offsets and laminate tolerances unspecified.

**Checks** · G9 bare edges x82–479 y104–921. Allow 3 px per pick for blurred edge, hole reflections and slight roll. Transverse residual +0.429 mm, both length residuals +0.522 mm within combined two-axis allowance about 0.60 mm. This is not independent corroboration. The 2495.63 mil arrow reaches past the antenna to the substrate bottom (63.39 mm). Applying that overall height to the substrate would shift the last contact about 6 mm. G9 antenna projects about 6 mm, both shells about 1.4 mm. No separate bores visible. Square corners assumed from G9. Thickness 1.6 mm illustrative, material unknown.

**Tails** · G9 two groups of twelve visible joints behind the mouths, each 2 wider, 8 fine and 2 wider. Outer pair intervals 0.77–0.85 mm, inner mean 0.50–0.51. Local identifiers describe physical positions only. On each socket the visible shell flanks near x140/269 and x297/424 at y838 and 900 px are separate mechanical anchors. No slot or bond model. G9 shows devices at the link areas. No exposed jumper pair confirmed on this option.

**Candidate review** · With centred rows at 1.27 and 26.67 mm, candidate 1.7 mm copper gives 0.42 mm on both sides vs 0.50 mm limit. All 44 pads failed copper_edge_clearance. At G9 measured centres the same assumed copper leaves roughly 0.21 mm left and right. No adjustment to outline, centres or rules. G9 top lands have rounded ends, roughly 29 by 24 px including highlights and white opening about 17 px across. D13 top symbols square. PDF p1 square pads on another version. Actual copper and drill dimensions unresolved. D13 still supports centre spacing.

G9 component side up, antenna at top. Upper left carrier origin, +X right and +Y down, mm.

### Connector study · 2026-12-29 · S3-N16R8

Top Tech Store 1005006418608267. Changed S3-N8R2 to S3-N16R8. Checked eleven positions including repeated video cover, selected enlarged G9, expanded specifications and all 18 description panels. Capture 20261229T131546440603Z. G9 shield ESP32-S3 with N16R8 suffix, markings 1117 3.3 and CH343P, RET and BOOT buttons, large white LED, three smaller indicators, three diode cases and zero link near 12. Two rows of 22 empty holes. G3 labels left native USB and right serial with antenna up. G5 shows loose strips. G4 and G7 describe the family. D13 matches contact sequence, component orientation and asymmetric features but labels RST, RGB and IN-OUT. D18 clearly shows N8R2. Exclude its jumper instructions, green adapter and alternate chip.

### Physical checks

- Check rear, row pitch and spacing, bare dimensions, dual USB overhangs and antenna clearance.
- Compare gallery 7 and the linked manual to this exact board. Confirm header supply, USB routing, PSRAM pin usage, component marks and reset label.

Left bank and socket first, then right bank and socket. J1 and J2 correspond to the schematic header names. Antenna up. A left USB, B right serial per G3. Headers top down. Tails left to right on each port. G3 assigns native USB to A and serial to B. G9 bare rows and G5 separate headers. No installed posts.

G5 loose strips. G9 shows unpopulated holes with oval rings. Record positions without declaring a land pattern. USB opens downward. electronic_connector_header_2_54_mm_pitch_through_hole_22_pin local symbol and machine-solder footprint with 22 positions 0 through 53.34 mm, 1.7 mm lands and 1 mm drills. Nominal side gap 0.42 mm, end 1.055. D13 top square, shape obscured on G9. Referenced straight STEP available, omitted for loose strips. Right-angle and long variants unsupported. USB-C 12 and 16 position library candidates lack a local machine pattern to confirm these tails. 8 MB S3-WROOM-1-N8 is a different memory option. Reject the candidate copper. G9 oval end lands differ from D13 and from the square first pads of the local part. No source defines the actual width or drill. Retain contact locations only. Actual flash, PSRAM, component models, header drill and plating, USB shell slots, link states, rear contacts, RET connection, voltage levels, LED assignment, pin use and continuity.

### Seller gallery

- Gallery 2 advertises dual core Wi-Fi and Bluetooth. Gallery 3 labels native USB/OTG on the left with ports down and CH343P USB serial on the right. Markings appear CH343P and 1117 3.3. The large white LED is advertised as WS2812.
- Gallery 4 gives a pin chart, 5 shows loose headers, 6 covers programming and 7 shows a schematic. Galleries 8, 10 and 11 show the alternate memory or cable packs. Seller specifies 5 V and claims 16 MB flash and 8 MB PSRAM for the selection.
- No separate mounting bores apparent on the front. Check back and antenna projection independently.

### Discrepancies

- Reset legend at the switch looks like RET, while the row reads RST. Verify the connection.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
