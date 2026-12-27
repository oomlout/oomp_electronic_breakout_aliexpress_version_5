<!-- oomp:readme:start -->
# HC-SR04 ultrasonic ranging module · AI notes

Part ID `electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/4f81dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress) · BIP39 **exhibit auction knife spare** · MD5-6 `4F81DD`

[Exact item](https://www.aliexpress.com/item/1005007252904201.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 45 × 20 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/distance/ultrasonic/hc_sr04/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress`.

## Evidence and checks

The selected 1PCS image shows two cylindrical transducers and a four-pin header on a blue PCB marked HC-SR04; the gallery identifies an HC-SR04 2022 revision.

Provisional only. Use the first two seller module dimensions as the outline. Gallery 3 front crop spans about 210 × 100 px. Corner offsets of 7 px each way give 7 × 45/210 and 7 × 20/100 mm, rounded to 1.5 mm. Openings near 9 px suggest about 2 mm. J1 is centred about 7 px above the lower edge. A roughly 35 px three-pitch span supports a 2.54 mm candidate. Can centres are near 40 and 170 px from left, diameters about 80 px. Thickness, square corners, depth, bent pins and U1 body are study assumptions. No measured dimensions, material, fit tolerance or verified keepout is available.

Transducers facing viewer, T left and J1 down. Hole pairs are centre-origin mm with +Y up. Connector positions are mm from upper left with +Y down.

### Connector study · 2026-12-22 · 1pcs Module

- Selected zoom and gallery pack views show two cans, a bent four-way row and a blue HC-SR04 board. Quantity pictures repeat the same view.
- Gallery 2 advertises HC-SR04P. Gallery 3 shows HC-SR04, T on the left, R on the right and VCC, Trig, Echo, Gnd in the front view. Smaller alternate legends are indistinct.
- Gallery 3 rear shows RCWL-9610 design, 2022, U1, J1, M1, M2 and GPIO, IIC, UART, 1-WIRE. Do not infer a fitted controller code or strap state.
- Four corner openings appear on both faces. Gallery 4 shows an oblique laptop view. The pack count does not change the board inventory.
- Expanded description lists a 10 us trigger, echo pulse and 45 × 20 × 15 mm module. Specifications agree on size, but quote up to 450 cm versus 400 cm in the description.

Photo graphic also says 2.8–5.5 V. Confirm the delivered revision and logic levels separately.

### Physical checks

- Confirm the PCB outline, mounting-hole positions and pin order on the selected revision.
- Verify the operating voltage and 3.3 V logic compatibility from the actual board.

Left to right on the transducer face. Transducers facing you, T at left and header below. J1 from VCC to GND. Centred on the lower edge, 1.5 mm provisional inset.

Assumed GPIO mode. Pin positions follow the transducer face. The local 1x04 straight part supplies only a candidate pad pattern. The photograph shows a bent header. No verified local transducer or controller match. Confirm can centres, header bend, controller marking, mode straps and logic thresholds.

### Seller gallery

- The selected image shows the HC-SR04 marking, two transducers and a four-pin header on a blue PCB.
- The overview gallery labels the product HC-SR04P and 3-5.5V; another gallery image labels it HC-SR04 2022 and depicts the two faces.
- Seller specifications and description state module size 45 x 20 x 15 mm; this is not confirmed to be the bare PCB size.
- The seller description identifies trigger and echo and claims a 5 V working voltage.

### Discrepancies

- The title and gallery claim 3-5.5 V while the description specifies 5 V; confirm the actual revision and voltage range.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

Still open in the source record — `board_revision`, `measurements`, `component_review`, `connections`, `continuity_review`, `pinout_review`, `schematic_review`, `verification`.
<!-- oomp:readme:end -->
