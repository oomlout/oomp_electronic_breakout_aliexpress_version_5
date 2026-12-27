<!-- oomp:readme:start -->
# Four-channel relay module · blue PCB · AI notes

Part ID `electronic_breakout_output_relay_4_channel_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/771c20](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_4_channel_aliexpress) · BIP39 **jacket three critic primary** · MD5-6 `771C20`

[Exact item](https://www.aliexpress.com/item/1005002867727977.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_relay_4_channel_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_relay_4_channel_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 76 × 56 mm

[Taxonomy record](../../navigation/electronic/breakout/output/relay/4_channel/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_relay_4_channel_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_relay_4_channel_aliexpress`.

## Evidence and checks

Exact AliExpress item 1005002867727977 viewed at EARU AUTO Store on 2026-12-20. Both 4 Way and 12V were actively selected and read back. The option image shows four relay cases on a blue PCB; no physical sample was examined.

Four-way option image labels 76 mm along the screw row and 56 mm perpendicular. Four apparent component-side corner bores; reverse not shown. Seller family description claims 3.1 mm bore diameter. Perspective does not establish dependable hole centres, so no bores are modelled. Thickness 1.6 mm and square corners are study assumptions. Four block centres are placed on 18 mm centres as a visual approximation; actual pitch and all component positions require sample measurements. These are estimates, not physical measurements.

Component side with output screws at top; board centre-origin hole coordinates use +Y up, component-envelope coordinates upper-left origin and +Y down.

Output groups left to right, then the control header. Component side, output screws at top, controls at bottom. Four output groups then control header. Output contacts and input-to-block mapping unverified. Four candidate three-position blocks on 18 mm centres; connector pitches and coordinates are provisional.

Connector positions and case envelopes approximate the option photograph; no internal circuit or output order inferred. Terminal blocks and control header are unverified dimensional candidates with assumed pitches. The jumper has no assigned pin locations. The local 12V JQC-3FF SPST-NO candidate conflicts with seller SPDT description and is rejected. Verify actual coil voltage, all contact and input mapping, header silk, jumper, dimensions, bores, device markings, isolation and reverse artwork.

### Seller gallery

- 01–02 · Video thumbnail and group photo show the relay family; multiple variants appear.
- 03 · One-way board, different layout.
- 04 · Four-way component-side board view; four relays and twelve output screws.
- 05–07 · Eight-way, two-way and one-way explanatory images depict other variants; do not transfer their contact order.
- 4 Way option · Seller arrows show 76 mm along the screw row and 56 mm perpendicular. Four relay cases, twelve screws, blue PCB and four apparent corner holes. No reverse view observed.
- 4 Way zoom · Case reads JQC-3FF-S-Z and 5VDC. Control header silk appears GND, IN1, IN2, IN3, IN4, VCC. A blue jumper shunt is visible at the right end, but its pin count and legends are obscured; it is not assigned connector pins in the model.
- 4 Way zoom · Four black four-pin devices, individual indicator positions, diodes and chip resistors appear; device codes and values are unreadable. K, Q, D, R and IN references appear, but not all suffixes are reliably legible.
- Expanded description claims four 3.1 mm fixing holes, SPDT relays, optocoupler isolation and low-level pull-in. Seller electrical limits are not verified.
- Expanded specifications list DC electromagnetic relay, 12V and 5V 12V 24V for the family.

### Discrepancies

- 12V selected, but the pictured relay cases read 5VDC. Delivered coil voltage is unconfirmed.
- Description says Songle while photo says JQC-3FF-S-Z; exact delivered component remains unknown.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
