<!-- oomp:readme:start -->
# L298N dual H-bridge motor driver · AI notes

Part ID `electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/bfd657](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress) · BIP39 **save razor width spot** · MD5-6 `BFD657`

[Exact item](https://www.aliexpress.com/item/1005006208083845.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 43 × 43 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/dc/driver/l298n/dual_h_bridge/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress`.

## Evidence and checks

The selected L298N module option depicts a red HW-095 board with black heatsink, blue motor and supply screw terminals, and a control header.

**Note** · L298N module section gives 43 × 43 × 27 mm peripheral dimensions. Treat 43 mm square as a provisional PCB size only. The Mini dimensions and 2 mm holes do not apply.

**Estimate** · Gallery 3 near-normal view approximately 312 × 312 px. Scale each axis by 43/312. Hole centres span about 269 px horizontally and vertically, or 37 mm, bores about 22 px or 3 mm. Screw spacings about 37 px and inputs about 19 px support candidate pitches of 5 and 2.54 mm. Screw and post centres are rounded placements, independent of the unknown drill offsets.

**Limits** · Moderate confidence in proportions only. Assume square corners and 1.6 mm thickness. Sink top provisionally 25.4 mm above PCB, with 2 mm projection at the top. Check fins, rear tails, wire access, holes and tool clearance. Material and tolerances unknown.

Component side, fins up. Holes from centre with +Y up. Pads and bodies from top left with +Y down. Units mm.

### Connector study · 2026-12-22 · Color: L298N module, actively changed from Mini L298N

- Gallery 1 and 2 compare two sizes. With fins up, gallery 2 reverse reads OUT4 above OUT3 on its left and OUT1 above OUT2 on its right. Supply reads +5V GND +12V on the rear. Mirror horizontally once.
- Gallery 3 and selected option show HW-095, eight striped packages, two cans marked 220 35V VT, a part marked 102 and three shunts. Gallery 4 and 6 show the smaller board and are excluded.
- Gallery 5 and the enlarged description photo show L298N, blue wire entries facing outward and ENA IN1 IN2 IN3 IN4 ENB. The inner contacts of the enable links have no legible label.
- Seller describes a 78M05 and a 5V enable jumper. The horizontal pair behind the supply is a plausible candidate. Neither its orientation electrically nor the function of each post is established.

Seller lists a 5 to 35 V drive range but separately limits its examples to 7 to 12 V and above 12 to 24 V with different regulator arrangements. The +5V direction depends on configuration. No operating limits or safe jumper states are established.

### Physical checks

- Measure the bare PCB and mounting-hole centres, heatsink height and terminal overhangs.
- Verify connector labels, fitted components and safe voltage and current for the selected board.

Count vertical pairs top to bottom and horizontal rows left to right. J2 pad 1 is at the bottom. Component side, heatsink up and supply at lower left. Left motor, right motor, supply, left link, inputs, right link, supply link. Terminal pitch assumed 5 mm. Control and shunt pitch assumed 2.54 mm.

Fins point up, supply at lower left. Each shunt spans a pair of independent contacts. The study labels positions without connecting pads internally. 5 mm Phoenix terminal candidates approximate the blue blocks. Verify 5 versus 5.08 mm. J4 to J6 abut on a 2.54 mm grid. Local courtyards meet at the housing edges on the shared faces. No exact local L298N match. Check the fitted terminals, regulator, shunt functions, power direction, thermal limits and all internal connections on a sample.

### Seller gallery

- Selected option and gallery show a red HW-095 PCB, black heatsink, four mounting holes and blue screw terminals.
- Seller identifies the selected full module as a dual H bridge with L298N control chip; mini-board claims describe a separate option.
- Seller lists peripheral dimensions 43 x 43 x 27 mm without establishing whether the first two dimensions are the bare PCB outline.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
