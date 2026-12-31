<!-- oomp:readme:start -->
# KY-025 reed switch comparator · AI notes

Part ID `electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/e6ca97](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress) · BIP39 **traffic feed shadow treat** · MD5-6 `E6CA97`

[Exact item](https://www.aliexpress.com/item/1005005240752465.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15 × 36 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/magnetic/reed_switch/ky_025/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_magnetic_reed_switch_ky_025_red_pcb_aliexpress`.

## Evidence and checks

1PCS selected. Gallery 2–4 show two wire leads on the fork tips and a glass switch across the notch. Similar carrier to KY-024 but a different sensing assembly and mounting at the fork. No Hall package fitted.

Provisional 15 x 36 from AZ-Delivery comparison. D4 upper surface rear corners in fork-up orientation. Header spans 7.80 vs 7.62 mm, VR1 outer joints (461,374) to (545,315) about 5.37 vs 5.08 mm candidate 3296-style. Allow 0.55 mm from 4 px per point at about 19 px/mm and nominal rounding. Fork inner tips (219,551) and (349,729) give X 2.71 and 12.18. Inner turns near (308,508) and (416,674). Estimate 4.9 depth and 0.65 radius. Bore span (666,321) to (747,337) 4.05 mm, estimate 3.9. Outer corners square, 1.6 mm thickness assumed. Glass projects about 5 mm past tips, allow extra for wires.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · 1PCS

- HESAI 3C Electronic components Store. 1PCS selected. G3, G6 and D3 show the glass reed, two indicator chips and AO and DO endpoints. D4 S80a70b154d6 shows fork, square first joint and centre bore. Same unrelated PDF. Expanded text names LM393 and warns of batch changes.
- Four header locations plus two reed ends and four exposed round features around the notch. These six extra locations are not additional header pins. No electrical assignment for unused positions.

### Physical checks

- Confirm middle header legends and analog function, comparator marking, PCB dimensions, notch radii, mounting bore, pitch and glass capsule clearance.

Local positions in physical order. Reed above fork, VR1 left. Right-angle posts below. J1 left to right, then reed pair, arm pair and centre pair. Reed above fork, VR1 left. Right-angle posts below.

Reed above fork, VR1 left. Right-angle posts below. electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin candidate only. Pin reach, leads and aperture uncertain. Check supply, contact behaviour and glass overhang.

### Seller gallery

- G2 and G6 show VR1, U1, LED1, LED2 and resistors. Seller calls U1 LM393 and states 3.3–5 V operation. No confirmed IC suffix.
- G3 shows AO and DO at opposite ends of the header. G4 rear has four solder joints, a square end pad, one central mounting opening near header and two narrow PCB arms.

### Discrepancies

- Category says voltage regulator. Actual seller description and gallery show a reed comparator. Prose describes digital output only despite AO marking. Seller warns shape or colour may vary.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
