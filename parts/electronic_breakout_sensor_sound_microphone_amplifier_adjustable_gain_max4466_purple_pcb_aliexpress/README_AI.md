<!-- oomp:readme:start -->
# MAX4466 adjustable gain microphone amplifier · AI notes

Part ID `electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/95d8ea](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress) · BIP39 **noise shrug pattern daring** · MD5-6 `95D8EA`

[Exact item](https://www.aliexpress.com/item/1005010728064894.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 13.8 × 20.8 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/sound/microphone_amplifier/adjustable_gain/max4466/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress`.

## Evidence and checks

Seller title and PCB silkscreen identify MAX4466 adjustable-gain microphone module.

**Note** · Gallery 4 is the sole size source. Intersect four straight sections on the near surface in each photo. Four pixels allow for blur, cutout and solder glare. Mirror rear X once. H2 projects to 11.73,1.98 mm from the rear and OUT to 4.31,19.64 mm from the front (9.49,19.64 in the raw rear frame). Use those predictions as cross-checks independent of the edge samples. All four shared centres agree within 0.17 mm. This does not bound distortion or seller dimension error. Material and tolerances unknown. Thickness 1.6 mm for illustration only.

**Edges** · Rounded transitions about 2 mm from the virtual corners, modelled uniformly. Rear opening chords &#91;528,386&#93; to &#91;582,411&#93; and &#91;679,469&#93; to &#91;734,499&#93; project to about 3.33 and 3.34 mm. Front H2 chord &#91;537,318&#93; to &#91;614,364&#93; gives about 3.37 mm. Rims uncertain. Only about 0.35 mm estimated web at top right. Check actual holes and screw clearance next to the can before mounting.

**Row** · Front and rear outer centres span about 5.12 and 5.26 mm. Use 2.59 mm estimated mean interval and y 19.6 mm. Do not infer a nominal pitch or a drill from the supplied strip or the bright centres.

**Rear** · Two solder mounds below MAX4466 are consistent with microphone leads. The unlabelled round land near the right rear edge repeats in gallery 2. Visible diameters roughly 1.6 to 1.8 mm. Check polarity, connections, apertures, plating and land sizes on a sample.

**Access** · Can faces forward and occupies much of the upper width. Rear adjuster faces out above the header, near &#91;505,645&#93; in gallery 1. Both are raised. Do not use their projected tops for plane measurements. Leave access on both sides. Heights, can diameter, tool access and fitted header clearance unknown.

Microphone at top on front. Origin upper left, X right, Y down in mm. Mount offsets from board centre with Y up.

### Connector study · 2026-12-26 · Single pictured module

- Aitver Electronics Store, no option selector. Checked all five gallery panels, expanded specifications and description. Local capture 20261226T213954464511Z. No manual displayed.
- Galleries 1 to 3 show a straight loose header and purple PCB. Gallery 2 explicitly identifies front and back. Front silk OUT GND VCC, VCC 2.4-5.5V and adjustable gain. GY MAX4466 on the back with VCC GND OUT.
- Gallery 4 has arrows extending along both PCB axes. The can obscures most of the front left hole. Use the reverse for that centre. Gallery 5 shows OUT to A0, GND to GND and VCC to 5V on an Uno. Its JP1 drawing puts supply at 1 and output at 3. Local numbering follows the front silk instead.
- Seller text describes an electret microphone, adjustable gain, analogue audio output and DC 2.4 to 5.5 V. Specifications identify a module without dimensions. The circuit diagram and illustrated connections do not prove actual parts or wiring.

No tested supply range, gain, microphone polarity, ADC limits, auxiliary pad function or clearance.

### Physical checks

- Verify PCB size, hole spacing, microphone envelope, pin numbering and trimmer access on a sample.

Local order from front. Seller JP1 reverses 1 and 3. Microphone uppermost. OUT at lower left on front. OUT to VCC, two filled joints, unlabelled rear disc. Header loose. Rear features projected onto front.

Microphone on front. Amplifier, passives and gain trimmer on back. Header loose. Local electronic_connector_header_2_54_mm_pitch_through_hole_3_pin and electronic_connector_header_long_2_54_mm_pitch_through_hole_3_pin are plausible straight strips. Reject socket and right-angle options. Pitch, length and land pattern unconfirmed. No supported fitted OOMP match. Seller drawing names MAX4466EXK+T and a 100k trimmer. Verify actual markings, wiring, gain and supply limits.

### Seller gallery

- Purple board has microphone on one face and a small gain trimmer on the reverse near the three pads.
- Existing MAX9814 AGC microphone board is a different device and circuit.
- Seller diagram labels contacts OUT GND VCC and describes 2.4–5.5 V supply; pin orientation, mechanical dimensions and component identity must be checked on the selected specimen.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
