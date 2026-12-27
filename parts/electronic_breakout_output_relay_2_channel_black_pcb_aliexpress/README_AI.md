<!-- oomp:readme:start -->
# Two-channel relay module · black PCB · AI notes

Part ID `electronic_breakout_output_relay_2_channel_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/464fe7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_2_channel_black_pcb_aliexpress) · BIP39 **edge left such slogan** · MD5-6 `464FE7` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress)

Legacy holder dimensions differ from the seller outline. Check fit before printing.

[Exact item](https://www.aliexpress.com/item/1005002867727977.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_relay_2_channel_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_relay_2_channel_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 39 × 51 mm

[Taxonomy record](../../navigation/electronic/breakout/output/relay/2_channel/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_relay_2_channel_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_relay_2_channel_black_pcb_aliexpress`.

## Evidence and checks

On 2026-12-20 the exact item was checked in the in-app browser at EARU AUTO Store. Both 2 Way and 12V were actively selected and read back. The selected option image depicts two relay cases on a black PCB. No sample was examined.

Seller two-way diagram labels 39 mm along the screw row and 51 mm perpendicular. Four apparent bores are visible on the front; reverse not shown. Seller claims diameter 3.1 mm. Perspective does not establish dependable centres, so bores are omitted. Thickness 1.6 mm and square corners are study assumptions. In the near-front diagram the 39 mm edge spans roughly 140 pixels and the 51 mm edge 180 pixels, about 0.279 and 0.283 mm/pixel respectively before perspective correction. Relay centres are about 65 pixels apart along the first edge, roughly 18 mm. Envelope and connector positions are low-confidence clearance estimates, not measurements. Check dimensions, bores, pitch and component placements on a sample before manufacturing.

Component face with output screws at top; hole coordinates would be centre-origin, +Y up. Connector and envelope coordinates use upper-left origin, +Y down.

Physical positions left to right, outputs then control and jumper headers. Component side, output screws at top, controls at bottom. Two three-way output groups followed by the control and jumper headers. Input-to-block mapping is a separate check. Candidate terminal blocks on approximately 18 mm centres; all pitch and positions are provisional.

Connector rows and clearance solids are approximate; no internal circuit or traces are inferred. Connector footprints are dimension candidates with assumed pitches. Local 12 V JQC-3FF SPST-NO relay is rejected because the seller describes SPDT and the photo says 5VDC. Confirm delivered coil voltage, each input-to-output block mapping, pin pitch, jumper and isolation, electrical limits, markings, mounting centres and reverse artwork.

### Seller gallery

- 01 · Video thumbnail shows the family. Accepted contact map records the two switch symbols at 00:07–00:08; input-to-block mapping remains open.
- 02 · Group photo includes multiple relay counts, including a black two-relay board.
- 03 · One-relay board, a different option.
- 04 · Four-relay board, a different option.
- 05 · Eight-relay board, a different option.
- 06 · Two-way diagram depicts four apparent corner bores; 39 mm parallel to six output screws, 51 mm perpendicular. Diagram calls A GND, B control port, C positive supply.
- 07 · Product-character graphic depicts a different single-channel board; its terminal diagram is not transferred here.
- 2 Way option · Two blue cases read 5VDC and JQC-3FF-S-Z. Six screws form two three-position groups. PCB silk reads 2 Relay Module. Four apparent mounting bores on the component face. No reverse view was found.
- 2 Way zoom · Four-pin header silk reads GND, IN1, IN2, VCC. Separate three-pin jumper header reads JD-VCC, VCC, GND; blue shunt covers two pins. References include Q1, D1, D2, R1, R2, R3, R4, IN1, IN2. Four-pin device codes and resistor values remain unreadable.
- Expanded description claims four 3.1 mm mounting holes, SPDT contacts, optocoupler isolation, low-level activation and electrical ratings. These are seller claims, not verified limits.
- Expanded specifications identify DC electromagnetic relay and list 12V as well as 5V 12V 24V for the family.

### Discrepancies

- Selected 12V differs from the 5VDC case marking in the option photo; delivered hardware unknown.
- Description says Songle while the photographed relay case says JQC-3FF-S-Z; exact manufacturer and coil are unconfirmed.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
