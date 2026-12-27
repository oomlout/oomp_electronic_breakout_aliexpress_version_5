<!-- oomp:readme:start -->
# Six-channel relay module · blue PCB · AI notes

Part ID `electronic_breakout_output_relay_6_channel_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/0b59af](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_6_channel_aliexpress) · BIP39 **area sniff stay hen** · MD5-6 `0B59AF`

[Exact item](https://www.aliexpress.com/item/1005002867727977.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_relay_6_channel_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_relay_6_channel_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 106 × 56 mm

[Taxonomy record](../../navigation/electronic/breakout/output/relay/6_channel/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_relay_6_channel_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_relay_6_channel_aliexpress`.

## Evidence and checks

On 2026-12-21 the exact item was reviewed in the in-app browser at EARU AUTO Store. 6 Way and 12V were actively selected and read back. The option image shows six relay cases on a blue PCB.

The six-way option image labels 106 mm parallel to the screw row and 56 mm perpendicular. Four apparent front-side bores; reverse not shown. Seller family description claims 3.1 mm bores, but perspective prevents dependable centres, so the model omits them. Thickness 1.6 mm and square corners are assumptions. Six provisional terminal blocks on 18 mm centres nearly span the 106 mm board: 5 × 18 + 15 = 105 mm; actual centre spacing, margins and pitch are unmeasured. Component positions are low-confidence approximations, not measurements.

Component side, output screws at top. Hole centres would use board centre origin and +Y up; connector and envelope coordinates use upper-left origin and +Y down.

Six output groups left to right, then control header. Component side, output screws at top and control edge at bottom. Output groups first, then control header. Contact functions and input mapping unverified. Six candidate blocks on 18 mm centres. Header positions and connector pitches are approximate.

Only external connectors and approximate clearance shapes modelled; no wiring or internal traces inferred. Output blocks and control header use unverified candidate footprints with assumed pitches. Yellow shunt is shown as an envelope only; its header count and labels are not established. Confirm relay coil, every terminal and input mapping, connector pitch, jumper, isolation, ratings, hole positions and reverse side.

### Seller gallery

- 01–02 · Video and family overview show multiple variants.
- 03–07 · Gallery contains one-, four-, eight- and two-way views, and a single-way explanatory graphic; do not transfer contact order.
- 6 Way option · Six relay cases and eighteen output screws on blue PCB. Seller labels 106 mm along the screw row and 56 mm perpendicular. Four apparent corner mounting bores; reverse not shown.
- 6 Way zoom · The relay cases appear marked SONGLE SRD-12VDC-SL-C. The control header has eight positions with silk appearing GND, IN1 through IN6, VCC; exact delivered markings and spacing require confirmation.
- 6 Way zoom · Yellow shunt near control edge; underlying header count and labels are obscured. Six black four-pin devices and repeated small drivers, diodes, resistors and indicator positions; most codes unreadable.
- Expanded family description claims SPDT contacts, optocouplers, low-level control and four 3.1 mm holes; no electrical rating or isolation was physically verified.
- Expanded specifications list DC electromagnetic relay and a family range of 5V, 12V, 24V.

### Discrepancies

- Earlier visual count of eight was an error; on reinspection the selected option image shows six cases.
- Family descriptions apply across variants and do not establish the delivered hardware, exact contact order or electrical limits.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
