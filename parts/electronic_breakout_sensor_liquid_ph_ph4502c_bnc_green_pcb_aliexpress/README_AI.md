<!-- oomp:readme:start -->
# PH4502C pH electrode interface · AI notes

Part ID `electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/0049e0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress) · BIP39 **able excuse cupboard work** · MD5-6 `0049E0`

[Exact item](https://www.aliexpress.com/item/1005012842330749.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 42 × 32 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/liquid/ph/ph4502c/bnc/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_liquid_ph_ph4502c_bnc_green_pcb_aliexpress`.

## Evidence and checks

Single pictured kit. Title and seller description identify PH4502C. Gallery 5 shows BNC on left, two W103 trimmers above and six-pin right-angle header on right. No comparable BNC pH board in the catalogue.

Matched ThinkRobotics nominal PCB extent. 153 px over five gaps implies 2.52 mm, use nominal 2.54. G5 lower bores about 26 px on 650 px preview vs 300 px centre separation, giving 3.1 mm. G5 lower mounting span about 85 percent of PCB width as in comparison. Screw centres used for hidden bores. Right angle pins project about 6 mm, BNC about 20 mm. Assume sharp corners and 1.6 mm board.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- Benni makeu online Store. Single PH4502C green probe kit. All six gallery IDs match. G2 has four fasteners. G5 S6afd75fa268 shows two W103 controls, three ICs, BNC and right angle header. Expanded text warns of batch variations.
- Eleven drawing-only positions. Pin mapping from matching comparison, no continuity, copper or drill claim.

### Physical checks

- Obtain header legend and signal assignments, component codes, side and rear views, board outline and thickness, fixing hole geometry, BNC overhang and trimmer height.

Local positions in physical order. BNC left, trimmers at top. Header projects right. J1 top down. J2 to J6 are rear lands of one BNC viewed through front. BNC left, trimmers at top. Header projects right.

BNC left, trimmers at top. Header projects right. electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_6_pin and long version unresolved. No local BNC candidate. Two square joint pairs surround one central joint. Confirm V+, temperature function, ground roles and jack continuity.

### Seller gallery

- Gallery 3 confirms the board and probe set. Gallery 4 shows the probe alone. Gallery 5 shows four corner mounting holes, three eight-lead packages and a black disc near header.

### Discrepancies

- Seller warns that batch markings may differ. No clear rear view or readable IC codes.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
