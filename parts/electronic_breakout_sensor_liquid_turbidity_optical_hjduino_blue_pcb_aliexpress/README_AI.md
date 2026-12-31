<!-- oomp:readme:start -->
# HJduino turbidity sensor interface · AI notes

Part ID `electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/4b362b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress) · BIP39 **enroll rally tower manual** · MD5-6 `4B362B`

[Exact item](https://www.aliexpress.com/item/1005009317379325.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 41 × 24 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/liquid/turbidity/optical/hjduino/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_liquid_turbidity_optical_hjduino_blue_pcb_aliexpress`.

## Evidence and checks

Selected module alone, G6. Blue HJduino PCB with four small corner bores, three larger openings in a vertical line and a 3362 trimmer. Distinct from the existing TDS, pH and conductive water level carriers. Exclude separate probe and cable packages.

Selected G6 arrows and D1 give 41 × 24 mm PCB, 48 mm across projecting connectors. Four smaller corner holes and three larger openings. Seller nominal without tolerance. G3 rear reflected. Small openings 40 px or 3.2 mm. Larger circles about 67 px clear. Separate cutouts, purpose unknown. Bevels 0.8 to 1.2 mm estimated from G6. Assumed 1.6 mm laminate. P2 tips about 4.7 mm out, P1 body about 3 mm. Study rotated 180 degrees relative to registration for label clearance. G6 overhangs follow the connector. Original P1 right becomes left.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · module

- SUNMINDS Electronic Store module selected. G6 Sea4a5fb9891 repeated D1 S1a5760a3d60. G3 Sf9deea23482 rear. Five panels and generic manual match. Seller L1 indicates threshold and DOUT goes low. No calibration supplied.
- G6 HJduino, MCP6002-like eight-lead IC, 3362, L1 L2. Left P2 G T V and right P1 A D V G. G3 mirrored rear gives square AOUT top, square probe V bottom. Do not substitute kit.

### Physical checks

- Check probe roles and keyed orientation, IC suffix, signal ranges, calibration, opening diameters and centres, edge bevels and connector overhang.

Local positions in physical order. G6 rotated 180 degrees. P2 right and P1 left. Read rows downward. J1 is P2 and J2 is P1. V T G and G V D A from top. G6 rotated 180 degrees. P2 right and P1 left. Read rows downward.

G6 rotated 180 degrees. P2 right and P1 left. Read rows downward. G3 spans 64 and 97 px consistent with nominal 2.54. P1 2.5 possible. No exact housing match. Check probe roles, keyed cable, trip threshold and output range.

### Seller gallery

- G6 and D1 show an MCP6002-like code on an eight-lead device, L1 and L2, left bent P2 pins and right white P1 socket. G3 rear confirms AOUT DOUT +5 GND with square AOUT pad.
- Seller describes potentiometer adjustment and an active-low threshold event on DOUT. No calibrated turbidity transfer function established.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
