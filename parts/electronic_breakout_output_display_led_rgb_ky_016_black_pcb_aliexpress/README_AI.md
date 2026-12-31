<!-- oomp:readme:start -->
# KY-016 common-cathode RGB LED · AI notes

Part ID `electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/ca75e9](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress) · BIP39 **skill quantum home swift** · MD5-6 `CA75E9`

[Exact item](https://www.aliexpress.com/item/1005009235505823.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18.8 × 14.9 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/led/rgb/ky_016/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_led_rgb_ky_016_black_pcb_aliexpress`.

## Evidence and checks

Only listed module. KY-016 in description drawing. Gallery 1 to 3 show a clear LED, two fixing holes and a four-pin header with RGB markings on both faces. No addressable ring or controller.

**Outline** · Description 1 dimension arrows along PCB edges with header on right, excludes projecting pins. Tolerance unspecified. Rectangular corners, assumed 1.6 mm thickness. Provisional interface only. Use PCB face corners, excluding thickness shadow.

**Front reference** · {&#x27;image&#x27;: &#x27;G2 800 square, LED up&#x27;, &#x27;corners_px&#x27;: &#91;&#91;43, 384&#93;, &#91;510, 193&#93;, &#91;680, 534&#93;, &#91;201, 735&#93;&#93;, &#x27;corners_mm&#x27;: &#91;&#91;0, 0&#93;, &#91;18.8, 0&#93;, &#91;18.8, 14.9&#93;, &#91;0, 14.9&#93;&#93;, &#x27;via_px&#x27;: &#91;121, 412&#93;, &#x27;via_mm&#x27;: &#91;2.19, 2.21&#93;, &#x27;error_px&#x27;: 3}

**Check** · Reflect X once since header shifts to left on rear. H1 held out from corner fit. Allow 0.55 mm given 3 px front at roughly 0.04 mm/px, 3 px rear at about 0.09 mm/px and corner uncertainty. H2 independently projects to 2.17, 12.72 on G2 versus 1.99, 12.61 on G3. Use rear for joint centres. G2 near inner bore spans roughly 67 px at both holes, about 2.5 mm. Confirm drill sizes and minimum edge web near 0.74 mm.

**Led** · G3 four internal lead joints near &#91;473,449&#93;, &#91;432,495&#93;, &#91;467,517&#93;, &#91;430,561&#93; px. Approximate centre from their centroid. Clear lens projects about 130 px across G1, near 5 mm. Height unknown.

Looking at LED, pins point right, minus uppermost. Connector centres in mm from upper left with Y down. Mounts from board centre with Y up.

### Connector study · 2026-12-31 · Single KY-016 four-pin RGB LED board

- FDKJGECF Authorization Store, single four-pin module. G1 to G3 and D1 match saved images. D1 KY-016 gives 18.8 and 14.9 mm arrows, common cathode, 5 V and PWM. Generic Voltage Regulator category conflicts with pictured RGB LED.
- G1 R1, R2 and R3 read 151. G2 component side pins pointing right reads minus, R, G, B from top to bottom. G3 rear mirrors pin side and confirms minus at square end, B at opposite end. Two fixing holes and offset LED lead group agree.

### Physical checks

- Confirm resistance and LED package, lens centre and height, board thickness, mounting drill and offsets, pin pitch and overhang.

Down right edge from minus to B. Lens up, pins right. Minus, R, G, B. G3 rear joints projected onto component view.

Lens and resistors up, bent pins right. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_4_pin agrees in nominal pitch and first-pad shape, but drill and projection are unverified and long-pin version possible. No copper pattern adopted. 151 suggests 150 ohms. Approximate chip lengths around 3 mm support a 1206 candidate. Confirm LED pinout, actual resistor values, allowed current, lens and header fit.

### Seller gallery

- Seller panel 1 specifies 5 V common cathode and PWM. Gallery 1 resistors R1 to R3 marked 151.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
