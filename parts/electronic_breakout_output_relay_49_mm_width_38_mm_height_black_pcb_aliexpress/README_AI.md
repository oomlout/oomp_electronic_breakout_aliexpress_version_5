<!-- oomp:readme:start -->
# Two-channel relay module · black PCB · AI notes

Part ID `electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt](https://oom.lt/electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress) · BIP39 **smile knee join gloom** · MD5-6 `CCAF71`

[Exact item](https://www.aliexpress.com/item/1005002867727977.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated relay interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_relay_49_mm_width_38_mm_height_black_pcb_aliexpress`.

## Evidence and checks

On 2026-12-20 the configured item opened in the visible in-app browser at EARU AUTO Store. Both 2 Way and 12V were actively selected and read back. The selected option photo shows two relays on a black board. This is listing evidence, not confirmation of delivered hardware.

Seller&#x27;s two-way diagram labels 39 mm along the screw row and 51 mm perpendicular to it, conflicting with the legacy 49 × 38 mm ID. The option photo and diagram show four apparent component-side corner bores; the reverse is unavailable. Seller description claims 3.1 mm diameter. Their centres cannot be established defensibly from these perspective views and are omitted from the model. Thickness 1.6 mm and square corners are explicit study assumptions. Component positions are low-confidence clearance approximations: the near-front diagram spans roughly 140 pixels along the 39 mm edge and 180 pixels along the 51 mm edge, giving approximately 0.279 and 0.283 mm per pixel respectively before perspective correction. Two relay centres appear roughly 65 pixels apart along the first axis (about 18 mm). The headers sit near the control edge. Neither these estimates nor seller dimensions are physical measurements. Check all on a sample before use.

Component face, output screws at top; X right and Y up from PCB centre. Study component positions use upper-left origin, X right and Y down.

Output groups by board position, then control and jumper header pins in left-to-right order. Component side, six output screws at top and control headers at bottom. Output screw blocks first, then control header and jumper header; contact functions are unknown. Two centred three-position blocks on approximately 18 mm centres. All pitch, pin and body positions are provisional photo-based approximations.

Connector rows and clearance solids are approximate; no internal copper, relay contact functions or circuitry inferred. The terminal and headers are dimensional candidates, not confirmed models; pitches are assumptions. The local 12 V JQC-3FF candidate is SPST-NO while seller describes SPDT, so it is rejected. The photographed case says 5VDC, not the selected 12V. Confirm delivered coil voltage, contact mapping, header order and spacing, jumper function, isolation, ratings, component codes, bore centres and reverse artwork on a sample.

### Seller gallery

- 01 · Video thumbnail depicts the relay family.
- 02 · Group image depicts multiple relay counts; only one black two-relay board is relevant to this option.
- 03 · A single relay board; different layout and case marking, not evidence for the two-way pinout.
- 04 · Four-relay board; different option.
- 05 · Eight-relay board; different option.
- 06 · Two-way diagram shows 39 mm parallel to the six screws and 51 mm perpendicular. Four apparent corner bores. A is GND, B relay control port, C positive supply according to the diagram.
- 07 · Product-character graphic depicts the one-channel board; its markings and contact diagram are not transferred to this two-channel board.
- 2 Way option · Two blue cases read 5VDC and JQC-3FF-S-Z. Six screw positions appear in two groups of three. Black PCB silk reads 2 Relay Module. Four large corner bores appear on component side; reverse face not shown.
- 2 Way option zoom · Control header silk reads GND, IN1, IN2, VCC along the edge. Separate jumper header silk reads JD-VCC, VCC, GND. Blue shunt bridges two pins; actual circuit unverified. References include Q1, D1, D2, R1, R2, R3, R4, IN1 and IN2; two four-pin black devices appear, but their codes and resistor values are not reliably legible.
- Expanded seller description claims four 3.1 mm mounting holes, SPDT relays, optocoupler isolation and low-level activation. It names VCC, GND, JD_VCC and IN1–IN2 and claims load and current figures; none were physically verified.
- Expanded specifications identify DC electromagnetic relay, list 12V and also 5V 12V 24V, and model 1 2 4 6 8 Way.

### Discrepancies

- 12V is selected, but both pictured relay cases read 5VDC. The photograph does not establish the voltage delivered.
- With the screws at the top the seller diagram says 39 × 51 mm; the legacy taxonomy says 49 × 38 mm. Preserve the ID and check a sample.
- The seller describes Songle relays; the option image reads JQC-3FF-S-Z. Manufacturer and exact delivered part remain unknown.

[Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
