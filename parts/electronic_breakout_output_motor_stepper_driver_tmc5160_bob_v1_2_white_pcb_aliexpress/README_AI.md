<!-- oomp:readme:start -->
# TMC5160-BOB V1.2 stepper controller · AI notes

Part ID `electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/10ca12](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress) · BIP39 **awkward explain rally mad** · MD5-6 `10CA12`

[Exact item](https://www.aliexpress.com/item/1005012041940583.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 38.1 × 27.94 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/stepper/driver/tmc5160/bob_v1_2/white_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_stepper_driver_tmc5160_bob_v1_2_white_pcb_aliexpress`.

## Evidence and checks

Single 1pcs choice. G2 front TMC5160-BOB-V1.2 and G3 rear TMC5160 BOB 1.2 with Chip TMC5160-TA. Eleven positions per side, unpopulated polarity pair and four power packages distinguish it from TMC2209 and eight-per-side StepStick carriers.

Reference inch outline and grid converted to mm. G2 tangent corners, left row span 25.25 mm, right 25.59 mm against 25.4. Observed row spacing about 35.6. G2 mode pads estimated individually. Small corner breaks approximated R0.5 and 1.6 mm nominal laminate.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · 1pcs

- AllChip Electronics Store 1pcs. G2 S11bfe822087 TMC5160-BOB-V1.2 and G3 S2b28427f994 rear BOB 1.2 CLK16. Expanded D1 to D3 match. Audio category disregarded. Loose heat sink separate.
- G2 zoom near DRV_ENN shows unstuffed pads then 0 link. Plus sign adjacent to left hole of unfilled capacitor. G3 gold thermal field with vias behind IC. Treat as thermal feature. No mounting bores.

### Physical checks

- Confirm row pitch and spacing, CLK lettering, thermal land access, polarity pair function, package markings, strip quantity, physical outline and heatsink clearance.

Local positions in physical order. Front, VCC_IO upper left, VS upper right. Loose heatsink not placed. Down left, down right, across capacitor, then down each link. Front, VCC_IO upper left, VS upper right. Loose heatsink not placed.

Front, VCC_IO upper left, VS upper right. Loose heatsink not placed. No confirmed strip or cap drill dimensions. Thermal field behind controller in G3 about 4.5 mm square centred near (11.6,13.3) projected through front. Keep clear. Verify mode links, sense values, thermal path and voltage limits.

### Seller gallery

- G1 shows loose black strip and blue finned heatsink. G2–3 mirrored views show plated edge rows and a separate two-hole circular footprint. Rear has exposed square via field.
- Rear supply and phase claims 9–36 V and 2.8 A RMS are silk only. Expanded seller panels repeat first three views.

### Discrepancies

- Audio equipment category conflicts with the stepper board photos and title.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
